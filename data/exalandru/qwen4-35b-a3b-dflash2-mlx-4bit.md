# exalandru/Qwen4-35B-A3B-Dflash2-MLX-4bit

## Resumen

Qwen4-35B-A3B-Dflash2-MLX-4bit es un modelo auxiliar (drafter) de decodificacion especulativa creado por el usuario exalandru y publicado en Hugging Face. No es un modelo generativo de uso general: su funcion es acelerar la inferencia del modelo Qwen4-35B-A3B (en sus versiones cuantizadas de la familia oQ4e/oQ5e/oQ6e/oQ8e) dentro del motor de inferencia oMLX sobre hardware Apple Silicon. El drafter predice de golpe los 7 tokens siguientes y el modelo principal los verifica en una sola pasada, descartando los que no coinciden; el resultado es identico al que se obtendria sin especulacion, solo que mas rapido.

El modelo base es incoai/Qwen4-35B-A3B-DFlash2, el drafter DFlash 2 de Inco AI, a su vez una version afinada del drafter original de RadixArk con entrenamiento adicional en datos de contexto largo. Esta ficha es la version cuantizada a 4 bits (afino, group size 64) en formato MLX/safetensors, que ocupa unos 405 MB frente a los 790 MB del original BF16. Es relevante porque reduce el coste de memoria del drafter sin penalizar la velocidad, con aceleraciones de hasta 1,7x en decodificacion medida en un M3 Ultra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa DFlash 2 para Qwen4-35B-A3B (47 capas lineales: fc, attention q/k/v/o, MLP gate/up/down, proyecciones de kernel conv y selector de candidatos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo objetivo Qwen4-35B-A3B se ha probado con prompts de 125.000 tokens) |
| Tipos de cuantizacion | Afina 4 bits, group size 64 (codebooks del selector de candidatos en BF16, normas y kernels base de conv en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), 405 MB |

## Arquitectura y entrenamiento

El modelo es un drafter de especulacion tipo DFlash 2: en lugar de un modelo lenguaje completo mas pequeno, genera 7 tokens candidatos a la vez mediante 47 capas lineales junto con dos codebooks de seleccion de candidatos (2 x 248.320 x 256) que permanecen en BF16, lo que explica que el tamano apenas cambie entre niveles de cuantizacion. El modelo objetivo verifica los candidatos en una unica pasada y conserva los aceptados, garantizando salida identica al muestreo greedy sin especulacion.

El drafter fue entrenado por RadixArk sobre el Qwen4-35B-A3B original y posteriormente reentrenado por Inco AI con datos de contexto largo, dando lugar a la revision c5a91526 de incoai/Qwen4-35B-A3B-DFlash2. Esta ficha aplica cuantizacion afina de 4 bits con group size 64, el mismo esquema que oMLX genera al cuantizar el drafter en tiempo de carga, pero guardado de antemano para ahorrar ese paso.

## Capacidades

- No genera texto de forma autonoma: es un acelerador de inferencia para Qwen4-35B-A3B en oMLX.
- Predice bloques de 7 tokens candidatos por paso de decodificacion.
- Compatible con las cuantizaciones oQ4e, oQ5e, oQ6e, oQ8e y sus equivalentes oQh del modelo objetivo.
- Compatible con fine-tunes de Qwen4-35B-A3B, aunque la tasa de aceptacion puede ser menor que con el modelo original.
- Integracion con mlx-vlm ademas de oMLX.
- Requiere oMLX 0.8.6 o posterior (soporte DFlash2) y desactivar el MTP integrado (solo un metodo de especulacion a la vez).

## Casos de uso

- Aceleracion de chat local en Apple Silicon: al usarlo como drafter junto a Qwen4-35B-A3B en oMLX, respuestas de 512 tokens se generan hasta un 1,7x mas rapido sin cambiar ni una palabra del resultado.
- Revision de codigo con prompts largos: con un prompt de 125.000 tokens de codigo Swift, la decodificacion pasa de 75 a 115 tok/s (1,54x) en la configuracion oQ4e.
- Servidores locales con pocas peticiones concurrentes: con 2 peticiones simultaneas el throughput combinado sube alrededor de un 1,2-1,3x; con 4 peticiones la GPU ya esta saturada y no hay ganancia.
- Reduccion de latencia en agentes y pipelines de razonamiento multi-paso en Mac, donde cada token ahorrado se multiplica por el numero de pasos del agente.
- Despliegue ligero del drafter: al pesar solo 405 MB en 4 bits, cabe en memoria unificada junto al modelo grande sin apenas coste, util en Macs con RAM ajustada.
- Integracion en mlx-vlm para acelerar tambien flujos multimodales basados en Qwen4-35B-A3B.

## Benchmarks y rendimiento

Mediciones del propio autor en oMLX 0.8.6rc1 sobre un M3 Ultra, muestreo greedy, KV cache afina 8 bits, PLE SSD offload activado. Tok/s de decodificacion (factor de aceleracion entre parentesis).

**Una peticion (prompts cortos de 512 tokens; prompt largo de 124.776 tokens, 1.024 generados):**

| Configuracion | oQ8e, prompts cortos | oQ4e, prompts cortos | oQ8e, prompt 125K | oQ4e, prompt 125K |
|---|---:|---:|---:|---:|
| Sin especulacion | 100 (1,0x) | 109 (1,0x) | 70 (1,0x) | 75 (1,0x) |
| MTP integrado | 155 (1,55x) | 167 (1,53x) | 91 (1,30x) | 110 (1,47x) |
| DFlash, drafter 4 bits (esta ficha) | 158 (1,58x) | 184 (1,68x) | 94 (1,34x) | 113 (1,51x) |
| DFlash, drafter 6 bits | 160 (1,60x) | 185 (1,70x) | 96 (1,38x) | 115 (1,54x) |

**Varias peticiones simultaneas (512 tokens cada una, throughput combinado):**

| Configuracion | oQ8e, 2 peticiones | oQ8e, 4 peticiones | oQ4e, 2 peticiones | oQ4e, 4 peticiones |
|---|---:|---:|---:|---:|
| Sin especulacion | 144 (1,00x) | 210 (1,00x) | 167 (1,00x) | 241 (1,00x) |
| MTP integrado | 173 (1,20x) | 210 (1,00x) | 189 (1,13x) | 235 (0,97x) |
| DFlash, drafter 4 bits (esta ficha) | 189 (1,31x) | 212 (1,01x) | 203 (1,21x) | 244 (1,01x) |

Notas del autor: DFlash es la opcion mas rapida en oQ4e y empata con el MTP integrado en oQ8e con una peticion; con dos peticiones lidera en ambas; con cuatro no hay ganancia. Las diferencias entre niveles de cuantizacion del drafter estan dentro del ruido. Las ganancias dependen del prompt (matematicas gana mas). No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) al no ser un modelo generativo.

## Requisitos de hardware

- El propio drafter ocupa unos 405 MB en 4 bits (790 MB en BF16), despreciable frente al modelo objetivo.
- Esta pensado para Apple Silicon (oMLX, Splash de Inco); las mediciones de referencia provienen de un Apple M3 Ultra.
- Debe ejecutarse junto al modelo objetivo: la familia oQ4e de Qwen4-35B-A3B (cuantizacion 4 bits del modelo de 35B con 3B activos) cabe en Macs con memoria unificada suficiente; el autor no detalla la VRAM/RAM minima exacta.
- No aplica a GPUs NVIDIA en su formato MLX; para otras plataformas habria que buscar pesos equivalentes del drafter.
- Despliegue: oMLX 0.8.6 o superior (obligatorio para DFlash2), con MTP desactivado, DFlash activado y cuantizacion del drafter desactivada (ya viene cuantizado). Tambien compatible con mlx-vlm. Splash descarga su propio drafter, por lo que estas copias cuantizadas son especificas de oMLX y mlx-vlm.
- Latencia/throughput: ver tablas de benchmarks; hasta ~185 tok/s con una peticion en oQ4e.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Notas |
|---|---|---|---|---|
| exalandru/Qwen4-35B-A3B-Dflash2-MLX-4bit (esta ficha) | Drafter DFlash 2 cuantizado 4 bits | 405 MB | Apache 2.0 | Hasta 1,68x con una peticion en oQ4e |
| incoai/Qwen4-35B-A3B-DFlash2 | Drafter DFlash 2 BF16 | 790 MB | Apache 2.0 | Mismo rendimiento en las pruebas del autor; requiere cuantizar en carga o mas memoria |
| Drafter BF16 de RadixArk (revision anterior) | Drafter DFlash 2 BF16 | 790 MB | Apache 2.0 | Version sin reentrenamiento en contexto largo; ~1,54-1,67x en las mismas pruebas |
| MTP integrado de Qwen4-35B-A3B | Especulacion nativa | Integrado | no disponible | Empata o pierde frente a DFlash con 1-2 peticiones |

## Limitaciones y advertencias

- No es un modelo de proposito general: inutil por si solo para generar texto o responder preguntas.
- Solo acelera el muestreo greedy o configuraciones donde la verificacion preserve la salida; con otras estrategias de muestreo el comportamiento puede variar (no documentado en la ficha).
- Al emparejarlo con fine-tunes de Qwen4-35B-A3B (como los quants uncensored), la tasa de aceptacion puede ser menor que con el modelo original, reduciendo la ganancia.
- El reentrenamiento en contexto largo de Inco no mostro mejoras medibles en el prompt de revision de codigo probado.
- Con 4 o mas peticiones concurrentes no hay ganancia: la GPU ya esta saturada.
- Requiere oMLX 0.8.6+; versiones anteriores no soportan DFlash2.
- Solo un metodo de especulacion a la vez: hay que desactivar el MTP integrado del modelo objetivo.
- Numero de parametros y longitud de contexto del drafter no publicados; el recuento de parametros del repositorio no esta verificado.
- Idiomas soportados no declarados en la model card.
- Licencia Apache 2.0: sin restricciones para uso comercial.

## Enlaces

- Ficha del modelo: https://huggingface.co/exalandru/Qwen4-35B-A3B-Dflash2-MLX-4bit
- Modelo base (drafter de Inco AI): https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Drafter original de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo oQ4e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Modelos objetivo alternativos: oQ8e (https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8e-mtp), oQ6e (https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6e-mtp), oQ5e (https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5e-mtp)
- Motor oMLX: https://github.com/jundot/omlx
- Motor Splash de Inco: https://github.com/incoai/splash
