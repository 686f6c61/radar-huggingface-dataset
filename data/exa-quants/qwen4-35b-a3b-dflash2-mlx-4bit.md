# exa-quants/Qwen4-35B-A3B-Dflash2-MLX-4bit

## Resumen

`exa-quants/Qwen4-35B-A3B-Dflash2-MLX-4bit` es un modelo borrador (drafter) de decodificación especulativa, cuantizado en formato MLX affine de 4 bits, diseñado para acelerar la inferencia de los modelos objetivo Qwen4-35B-A3B en el motor oMLX sobre hardware Apple Silicon. No es un modelo generativo autónomo: es un componente auxiliar que predice hasta 7 tokens futuros de golpe, que el modelo grande verifica en una sola pasada y acepta o descarta. El resultado, según el autor, es una salida idéntica a la del modelo objetivo sin especulación, pero con mayor velocidad.

Lo desarrolla exa-quants, un publicador de cuantizaciones comunitarias, a partir del modelo base `incoai/Qwen4-35B-A3B-DFlash2` (revisión `c5a91526`), que a su vez deriva del drafter original de RadixArk reentrenado por Inco AI con datos de contexto largo y publicado bajo Apache 2.0. La arquitectura subyacente es la de un drafter DFlash 2 para Qwen4, con 47 capas lineales y dos codebooks de selector de candidatos que se mantienen en BF16.

La relevancia actual es práctica: la decodificación especulativa se ha consolidado como la técnica estándar para reducir la latencia de modelos grandes sin degradar la calidad, y esta ficha ofrece una versión pre-cuantizada lista para usar en oMLX 0.8.6 o superior, evitando la cuantización en tiempo de carga. El repo ocupa 0.8 GB y el checkpoint pesa 405 MB en 4 bits (frente a 790 MB en BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa DFlash 2 para Qwen4-35B-A3B (47 capas lineales, selector de candidatos con codebooks) |
| Parametros totales | 395.158.784 (segun safetensors) |
| Parametros activos | no disponible (no es un modelo MoE en si mismo; es un drafter para un objetivo MoE) |
| Longitud de contexto | no disponible de forma explicita; entrenado con datos de contexto largo y probado con prompts de 124.776 tokens |
| Tipos de cuantizacion | Affine 4-bit, group size 64 (checkpoint ya cuantizado); codebooks del selector en BF16; normas y kernels conv base en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa de la familia DFlash 2, pensado para emparejarse con el modelo objetivo Qwen4-35B-A3B. Su función es proponer hasta 7 tokens candidatos por paso; el modelo grande los verifica en una única pasada y conserva solo los que acepta, garantizando la misma distribución de salida que la inferencia sin especulación. La arquitectura interna incluye 47 capas lineales (`fc`, atención q/k/v/o, MLP gate/up/down, proyecciones del kernel de convolución y proyección del selector) y dos codebooks de selector de candidatos de dimensiones 2 × 248.320 × 256, que se conservan en BF16 porque dominan el tamaño del checkpoint (254 MB de los 405 MB totales).

El entrenamiento parte del drafter de RadixArk, que Inco AI reentrenó con datos de contexto largo y publicó bajo Apache 2.0. Según la model card, el drafter se entrenó sobre el Qwen4-35B-A3B original y puede emparejarse con fine-tunes del mismo (como las variantes uncensored de exa-quants), aunque la tasa de aceptación puede ser inferior en esos casos. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Predicción especulativa de hasta 7 tokens por paso para acelerar la decodificación del modelo objetivo Qwen4-35B-A3B.
- Verificación en una sola pasada por parte del modelo grande, con salida idéntica a la inferencia sin especulación.
- Funcionamiento con prompts cortos (código, explicación, matemáticas) y con prompts de contexto muy largo (probado con 124.776 tokens en una revisión de código).
- Compatibilidad con los cuantizados objetivo oQ8e, oQ6e, oQ5e y oQ4e (y sus equivalentes oQh) de exa-quants.
- Soporte en oMLX 0.8.6 o superior (con soporte DFlash2) y en mlx-vlm.
- No soporta tool calling, agentes, visión, audio ni modo thinking por sí mismo: es un componente de aceleración, no un modelo de propósito general.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: se descarga junto al modelo objetivo Qwen4-35B-A3B y se activa DFlash en oMLX, reduciendo el tiempo de generación sin cambiar las respuestas.
- Revisión de código sobre repositorios grandes: con prompts de hasta 125K tokens, el drafter mantiene ganancias de decodificación de 1,34x a 1,54x según la cuantización del objetivo, lo que lo hace útil para analizar fuentes completas en una sola pasada.
- Asistentes de programación interactivos: en prompts cortos de código las ganancias llegan a 1,58x–1,70x, lo que reduce la latencia percibida en autocompletado y generación de fragmentos.
- Razonamiento matemático y explicaciones: la model card indica que las matemáticas son el tipo de prompt que más se beneficia, por lo que encaja en flujos de resolución de problemas paso a paso.
- Despliegue con múltiples peticiones concurrentes: con 2 peticiones simultáneas se obtienen ganancias de hasta 1,33x en el objetivo oQ8e y 1,22x en oQ4e; a 4 peticiones la GPU ya está saturada y la especulación no aporta.
- Integración en pipelines de generación de texto con mlx-vlm: al ser un checkpoint MLX pre-cuantizado, se puede cargar directamente sin cuantizar en tiempo de ejecución, simplificando el despliegue en entornos de investigación con Mac.
- Evaluación comparativa de técnicas de especulación: sirve para medir DFlash frente al MTP integrado en distintos objetivos y longitudes de prompt con una configuración reproducible.

## Benchmarks y rendimiento

Los datos de la model card miden velocidad de decodificación en oMLX 0.8.6rc1 sobre un M3 Ultra, greedy, con caché KV cuantizada a affine 8-bit y PLE SSD offload activado. Cada cifra promedia dos rondas en órdenes opuestos. La salida es idéntica en todas las configuraciones.

**Una petición (tokens/s y factor de aceleración):**

| Configuracion | oQ8e, prompts cortos | oQ4e, prompts cortos | oQ8e, prompt de 125K | oQ4e, prompt de 125K |
|---|---:|---:|---:|---:|
| Sin especulacion | 100 (1,0x) | 109 (1,0x) | 70 (1,0x) | 75 (1,0x) |
| MTP integrado | 155 (1,55x) | 167 (1,53x) | 91 (1,30x) | 110 (1,47x) |
| DFlash, drafter BF16 | 156 (1,56x) | 177 (1,62x) | 95 (1,35x) | 110 (1,46x) |
| DFlash, drafter 8-bit | 156 (1,56x) | 183 (1,68x) | 96 (1,37x) | 114 (1,52x) |
| DFlash, drafter 6-bit | 160 (1,60x) | 185 (1,70x) | 96 (1,38x) | 115 (1,54x) |
| DFlash, drafter 5-bit | 160 (1,60x) | 178 (1,63x) | 96 (1,38x) | 113 (1,50x) |
| DFlash, drafter 4-bit | 158 (1,58x) | 184 (1,68x) | 94 (1,34x) | 113 (1,51x) |
| DFlash, drafter BF16 de RadixArk (antes del reentrenamiento) | 154 (1,54x) | 182 (1,67x) | 94 (1,34x) | 111 (1,48x) |

**Varias peticiones simultaneas (tok/s combinados):**

| Configuracion | oQ8e, 2 peticiones | oQ8e, 4 peticiones | oQ4e, 2 peticiones | oQ4e, 4 peticiones |
|---|---:|---:|---:|---:|
| Sin especulacion | 144 (1,00x) | 210 (1,00x) | 167 (1,00x) | 241 (1,00x) |
| MTP integrado | 173 (1,20x) | 210 (1,00x) | 189 (1,13x) | 235 (0,97x) |
| DFlash, drafter BF16 | 187 (1,30x) | 208 (0,99x) | 202 (1,21x) | 239 (0,99x) |
| DFlash, drafter 8-bit | 187 (1,30x) | 207 (0,99x) | 201 (1,20x) | 241 (1,00x) |
| DFlash, drafter 6-bit | 189 (1,31x) | 217 (1,03x) | 203 (1,22x) | 240 (1,00x) |
| DFlash, drafter 5-bit | 190 (1,33x) | 209 (1,00x) | 201 (1,20x) | 236 (0,98x) |
| DFlash, drafter 4-bit | 189 (1,31x) | 212 (1,01x) | 203 (1,21x) | 244 (1,01x) |

Observaciones de la model card: DFlash es la opción más rápida sobre oQ4e y empata con el MTP integrado en oQ8e con una petición; con dos peticiones lidera en ambos objetivos; con cuatro la GPU está saturada y ningún método gana. Las diferencias entre niveles de cuantización del drafter están dentro del ruido entre ejecuciones. El drafter reentrenado por Inco y el original de RadixArk rinden igual en esta prueba. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) porque el modelo es un drafter y no un generador autónomo.

## Requisitos de hardware

- VRAM/almacenamiento: 405 MB para el checkpoint en 4 bits (790 MB en BF16); el repo completo ocupa 0.8 GB.
- Hardware objetivo: Apple Silicon. Las mediciones de la model card se hicieron en un M3 Ultra.
- GPU recomendadas: no aplica a GPUs NVIDIA/AMD; el modelo es específico de MLX y oMLX. No se dispone de datos para A100, H100 o RTX 4090.
- Cabe en cualquier Mac con Apple Silicon que pueda ejecutar el modelo objetivo Qwen4-35B-A3B; el drafter en sí es muy ligero.
- Opciones de despliegue: oMLX 0.8.6 o superior (con soporte DFlash2) y mlx-vlm. El motor Splash de Inco descarga su propio drafter Qwen4, por lo que estas copias cuantizadas están pensadas para oMLX y mlx-vlm.
- Configuración: desactivar MTP en el modelo objetivo (oMLX ejecuta un solo método de especulación a la vez), activar DFlash, apuntar al directorio de este drafter y dejar la cuantización del drafter desactivada (ya viene cuantizado).
- Latencia y throughput: ver la tabla de benchmarks; las ganancias van de 1,30x a 1,70x en una petición y de 1,13x a 1,33x con dos peticiones, sin ganancia a cuatro peticiones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| exa-quants/Qwen4-35B-A3B-Dflash2-MLX-4bit | Drafter DFlash 2 cuantizado MLX 4-bit | 395 M | no disponible (probado a 125K) | Apache 2.0 | Hugging Face (MLX) | 405 MB; para oMLX y mlx-vlm |
| incoai/Qwen4-35B-A3B-DFlash2 | Drafter DFlash 2 original (BF16) | no disponible | no disponible | Apache 2.0 | Hugging Face | Base de esta cuantizacion; reentrenado con contexto largo |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter DFlash 2 original | no disponible | no disponible | no disponible | Hugging Face | Version previa al reentrenamiento de Inco |
| MTP integrado en Qwen4-35B-A3B | Metodo de especulacion del modelo objetivo | no aplica | no disponible | no disponible | Integrado en oMLX | Alternativa sin drafter externo; DFlash lo supera en oQ4e |

No se dispone de datos de benchmarks de calidad para una comparación más amplia, ya que los drafters no se evalúan con métricas de generación sino por tasa de aceptación y velocidad.

## Limitaciones y advertencias

- No es un modelo de propósito general: solo funciona como drafter de decodificación especulativa emparejado con Qwen4-35B-A3B en oMLX o mlx-vlm; no genera respuestas por sí mismo.
- Dependencia de versión: requiere oMLX 0.8.6 o superior con soporte DFlash2; versiones anteriores no lo cargarán.
- Conflicto con MTP: hay que desactivar el MTP del modelo objetivo, ya que oMLX ejecuta un único método de especulación a la vez.
- Tasa de aceptación variable: el drafter se entrenó sobre el Qwen4-35B-A3B original; con fine-tunes (por ejemplo, variantes uncensored) la aceptación puede ser menor y las ganancias de velocidad se reducen.
- Ganancias dependientes del prompt: las matemáticas se benefician más; con cuatro peticiones concurrentes la GPU se satura y la especulación no aporta nada.
- Sin datos de sesgos, alucinación o idiomas: la model card no documenta comportamiento multilingüe ni evaluación de sesgos; al ser un componente auxiliar, esos riesgos recaen en el modelo objetivo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base y del objetivo con el que se empareja.
- Cuantización: el checkpoint ya está en affine 4-bit; no debe volver a cuantizarse al cargar, y los codebooks en BF16 limitan la reducción de tamaño entre niveles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Dflash2-MLX-4bit
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Drafter original de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Objetivo oQ4e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Objetivo oQ8e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Objetivo oQ6e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Objetivo oQ5e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Motor oMLX: https://github.com/jundot/omlx
- Motor Splash de Inco AI: https://github.com/incoai/splash
