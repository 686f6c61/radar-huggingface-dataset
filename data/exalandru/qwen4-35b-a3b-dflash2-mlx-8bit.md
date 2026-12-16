# exalandru/Qwen4-35B-A3B-Dflash2-MLX-8bit

## Resumen

`exalandru/Qwen4-35B-A3B-Dflash2-MLX-8bit` es una cuantización en 8 bits (formato MLX, safetensors) del drafter DFlash 2 de Inco AI para el modelo Qwen4-35B-A3B. No es un modelo generativo completo, sino un modelo auxiliar de decodificación especulativa: predice hasta 7 tokens consecutivos que el modelo objetivo (Qwen4-35B-A3B, de arquitectura MoE con 35B parámetros totales y 3B activos) verifica en una sola pasada, aceptando únicamente los que coinciden. El resultado es una aceleración de la decodificación sin cambios en la salida: el texto generado es idéntico al del modelo objetivo sin especulación.

El checkpoint está pensado para el runtime oMLX (versión 0.8.6 o superior) sobre Apple Silicon, y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 1,1 GB, de los cuales 539 MB corresponden a los pesos cuantizados en 8 bits con grupo de 64, y el resto a los codebooks del selector de candidatos y a las capas de normalización en BF16. La revisión actual (actualizada el 10 de diciembre de 2026) se construye sobre el drafter de Inco AI, reentrenado con datos de contexto largo a partir del drafter original de RadixArk.

Su relevancia radica en que permite reducir la latencia de inferencia de un MoE de 35B en hardware de consumo Apple sin sacrificar calidad, algo crítico en despliegues locales de modelos grandes donde el ancho de banda de memoria es el cuello de botella.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo auxiliar de decodificación especulativa (drafter DFlash 2) para Qwen4-35B-A3B; 47 capas lineales, atención q/k/v/o, MLP gate/up/down, proyecciones de kernel de convolución y proyección de selector |
| Parámetros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (el drafter se entrenó con datos de contexto largo; el modelo objetivo soporta prompts de al menos 124.776 tokens según las pruebas publicadas) |
| Tipos de cuantización | Afín de 8 bits con grupo de 64 en las 47 capas lineales; codebooks del selector y normas/convoluciones en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa que predice 7 tokens de golpe; el modelo objetivo Qwen4-35B-A3B los verifica en una única pasada y conserva los que coinciden. La arquitectura interna incluye 47 capas lineales (proyecciones `fc`, atención q/k/v/o, MLP gate/up/down, proyecciones de kernel de convolución y proyección de selector), además de dos codebooks de selector de candidatos de dimensiones 2 × 248.320 × 256 que permanecen en BF16 (254 MB) y explican por qué el tamaño del repo apenas varía entre niveles de cuantización. Las normas y los kernels base de convolución también se mantienen en BF16.

El entrenamiento parte del drafter original de RadixArk (`RadixArk/Qwen4-35B-A3B-Dflash2`), que Inco AI reentrenó con datos de contexto largo y publicó bajo Apache 2.0 como `incoai/Qwen4-35B-A3B-DFlash2` (revisión `c5a91526`). El drafter se entrenó sobre el Qwen4-35B-A3B original; al emparejarlo con fine-tunes (como los quants uncensored de exa-quants) la tasa de aceptación puede ser menor. La cuantización de este checkpoint reproduce el diseño que oMLX genera al cargar el drafter, pero guardado de antemano: 8 bits afines con grupo de 64.

## Capacidades

- Decodificación especulativa de hasta 7 tokens por paso para Qwen4-35B-A3B, con verificación en una sola pasada del modelo objetivo.
- Salida idéntica a la del modelo objetivo sin especulación: no introduce cambios en el texto generado.
- Compatible con los quants oQ8e, oQ6e, oQ5e, oQ4e y sus equivalentes oQh del modelo objetivo.
- Funciona con prompts de contexto largo (probado con un prompt de 124.776 tokens en una revisión de código).
- Soporta procesamiento por lotes de varias peticiones simultáneas (2 y 4 peticiones en las pruebas publicadas).
- Integración con oMLX 0.8.6 o superior y con mlx-vlm; no está pensado para Splash (el motor de Inco AI descarga su propio drafter).
- No es un modelo de propósito general: no genera texto por sí solo, no soporta tool calling ni agentes, y no tiene capacidades multimodales propias.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: emparejado con Qwen4-35B-A3B en oMLX, reduce el tiempo de decodificación entre 1,56x y 1,70x en prompts cortos y entre 1,37x y 1,54x en prompts de 125K tokens, manteniendo la salida idéntica.
- Despliegue de asistentes de código en Mac: con prompts largos de revisión de código (probado con 124.776 tokens de fuentes Swift), el drafter mantiene ganancias de 1,37x a 1,54x, útil para herramientas de análisis estático asistido por IA en local.
- Servicio multiusuario en estación de trabajo: con 2 peticiones simultáneas el drafter mejora el throughput combinado entre 1,20x y 1,33x; con 4 peticiones la GPU ya está saturada y no hay ganancia, por lo que es adecuado para cargas de 1 a 2 usuarios concurrentes.
- Evaluación de modelos Qwen4-35B-A3B en investigación: permite iterar más rápido sobre prompts y fine-tunes en hardware de consumo sin cambiar los resultados obtenidos.
- Generación de matemáticas y explicaciones: las pruebas indican que las matemáticas son el dominio donde más se gana con DFlash, por lo que es adecuado para tareas de razonamiento numérico en local.
- Integración en pipelines de mlx-vlm: al estar en formato MLX safetensors, puede cargarse directamente en flujos de generación de texto con modelos de visión-lenguaje que usen Qwen4-35B-A3B como backbone.
- Benchmarking de estrategias de especulación: útil para comparar DFlash frente a MTP integrado en oMLX en distintas configuraciones de cuantización del drafter (BF16, 8, 6, 5 y 4 bits).

## Benchmarks y rendimiento

Las cifras publicadas miden velocidad de decodificación (tokens/s) en oMLX 0.8.6rc1 sobre un M3 Ultra, en modo greedy, con caché KV cuantizada a 8 bits afines y PLE SSD offload activado. Cada cifra promedia dos rondas en orden inverso. La salida es idéntica en todas las configuraciones.

**Una petición, prompts cortos (3 prompts de 512 tokens: código, explicación, matemáticas):**

| Configuración | oQ8e (tok/s) | oQ8e (x) | oQ4e (tok/s) | oQ4e (x) |
|---|---:|---:|---:|---:|
| Sin especulación | 100 | 1,00x | 109 | 1,00x |
| MTP integrado | 155 | 1,55x | 167 | 1,53x |
| DFlash, drafter BF16 | 156 | 1,56x | 177 | 1,62x |
| DFlash, drafter 8 bits | 156 | 1,56x | 183 | 1,68x |
| DFlash, drafter 6 bits | 160 | 1,60x | 185 | 1,70x |
| DFlash, drafter 5 bits | 160 | 1,60x | 178 | 1,63x |
| DFlash, drafter 4 bits | 158 | 1,58x | 184 | 1,68x |
| DFlash, drafter BF16 de RadixArk | 154 | 1,54x | 182 | 1,67x |

**Una petición, prompt largo (124.776 tokens de revisión de código, 1.024 tokens de salida, solo decodificación):**

| Configuración | oQ8e (tok/s) | oQ8e (x) | oQ4e (tok/s) | oQ4e (x) |
|---|---:|---:|---:|---:|
| Sin especulación | 70 | 1,00x | 75 | 1,00x |
| MTP integrado | 91 | 1,30x | 110 | 1,47x |
| DFlash, drafter BF16 | 95 | 1,35x | 110 | 1,46x |
| DFlash, drafter 8 bits | 96 | 1,37x | 114 | 1,52x |
| DFlash, drafter 6 bits | 96 | 1,38x | 115 | 1,54x |
| DFlash, drafter 5 bits | 96 | 1,38x | 113 | 1,50x |
| DFlash, drafter 4 bits | 94 | 1,34x | 113 | 1,51x |
| DFlash, drafter BF16 de RadixArk | 94 | 1,34x | 111 | 1,48x |

**Varias peticiones simultáneas (throughput combinado, tok/s):**

| Configuración | oQ8e, 2 pet. | oQ8e, 4 pet. | oQ4e, 2 pet. | oQ4e, 4 pet. |
|---|---:|---:|---:|---:|
| Sin especulación | 144 (1,00x) | 210 (1,00x) | 167 (1,00x) | 241 (1,00x) |
| MTP integrado | 173 (1,20x) | 210 (1,00x) | 189 (1,13x) | 235 (0,97x) |
| DFlash, drafter BF16 | 187 (1,30x) | 208 (0,99x) | 202 (1,21x) | 239 (0,99x) |
| DFlash, drafter 8 bits | 187 (1,30x) | 207 (0,99x) | 201 (1,20x) | 241 (1,00x) |
| DFlash, drafter 6 bits | 189 (1,31x) | 217 (1,03x) | 203 (1,22x) | 240 (1,00x) |
| DFlash, drafter 5 bits | 190 (1,33x) | 209 (1,00x) | 201 (1,20x) | 236 (0,98x) |
| DFlash, drafter 4 bits | 189 (1,31x) | 212 (1,01x) | 203 (1,21x) | 244 (1,01x) |

Conclusiones del autor: DFlash es la opción más rápida sobre oQ4e y empata con MTP integrado sobre oQ8e con una petición; con dos peticiones lidera en ambos; con cuatro la GPU ya está saturada y ninguna especulación aporta ganancia. Las diferencias entre niveles de cuantización del drafter están dentro del ruido entre ejecuciones. El drafter reentrenado de Inco AI y el original de RadixArk rinden igual en este prompt de revisión de código, por lo que el entrenamiento en contexto largo no se manifiesta aquí. Las ganancias dependen del prompt (matemáticas es donde más se gana).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo completo; el drafter cuantizado ocupa 539 MB en disco y su tamaño en memoria es similar. El modelo objetivo Qwen4-35B-A3B requiere memoria adicional no especificada en la información disponible.
- GPU recomendadas: Apple Silicon; las pruebas se realizaron en un M3 Ultra. No se proporcionan datos para GPUs NVIDIA (A100, H100, RTX 4090) ni AMD.
- Compatibilidad con GPU de consumo: sí, en chips Apple Silicon mediante MLX; no hay datos sobre GPUs de consumo NVIDIA o AMD.
- Opciones de despliegue: oMLX 0.8.6 o superior (con soporte DFlash2) y mlx-vlm. No es compatible con Splash (que descarga su propio drafter) ni se mencionan vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: 156-160 tok/s con oQ8e y 178-185 tok/s con oQ4e en prompts cortos sobre M3 Ultra; 96 tok/s (oQ8e) y 114-115 tok/s (oQ4e) en prompts de 125K tokens; 187-190 tok/s con 2 peticiones y 207-217 tok/s con 4 peticiones (oQ8e).
- Configuración necesaria: desactivar MTP en el modelo objetivo (oMLX ejecuta un solo método de especulación a la vez), activar DFlash y dejar la cuantización del drafter desactivada (el checkpoint ya está cuantizado).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `exalandru/Qwen4-35B-A3B-Dflash2-MLX-8bit` | Drafter DFlash 2, 8 bits, MLX | No disponible | No disponible | 1,56-1,70x en prompts cortos; 1,37-1,54x en 125K | Apache 2.0 | Hugging Face, 1.926 descargas |
| `incoai/Qwen4-35B-A3B-DFlash2` | Drafter DFlash 2, BF16 | No disponible | No disponible | Mismo rendimiento que el 8 bits (diferencias dentro del ruido) | Apache 2.0 | Hugging Face |
| `RadixArk/Qwen4-35B-A3B-Dflash2` | Drafter DFlash 2, BF16 original | No disponible | No disponible | Igual que el reentrenado en el prompt de revisión de código | No disponible | Hugging Face |
| MTP integrado en Qwen4-35B-A3B | Especulación nativa del modelo objetivo | No aplica | No disponible | 1,53-1,55x en prompts cortos; 1,30-1,47x en 125K; 1,20x con 2 peticiones | Apache 2.0 (modelo objetivo) | Integrado en oMLX |

## Limitaciones y advertencias

- No es un modelo de propósito general: solo funciona como drafter de Qwen4-35B-A3B y no genera texto por sí solo.
- Entrenado sobre el Qwen4-35B-A3B original: al emparejarlo con fine-tunes (como los quants uncensored de exa-quants) la tasa de aceptación puede ser menor.
- Requiere oMLX 0.8.6 o superior con soporte DFlash2; no funciona en Splash ni en runtimes que no sean MLX.
- Hay que desactivar MTP en el modelo objetivo y no activar la cuantización del drafter al cargar, porque el checkpoint ya está cuantizado.
- Las ganancias dependen del prompt: matemáticas es el dominio con mayor beneficio; en prompts de 125K tokens la mejora se reduce a 1,37-1,54x.
- Con 4 peticiones simultáneas la GPU se satura y la especulación no aporta ganancia (incluso puede degradar ligeramente el throughput en algunas configuraciones).
- Las diferencias entre niveles de cuantización del drafter (BF16, 8, 6, 5 y 4 bits) están dentro del ruido entre ejecuciones, por lo que no hay justificación clara para elegir un nivel distinto del 8 bits.
- El recuento de parámetros del repositorio no está verificado y no debe inferirse del tamaño de los pesos.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni riesgos de alucinación del drafter, ya que su salida es verificada por el modelo objetivo.
- La licencia Apache 2.0 permite uso comercial, pero el uso está condicionado a la licencia del modelo objetivo y del runtime oMLX.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Dflash2-MLX-8bit
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Drafter original de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime oMLX: https://github.com/jundot/omlx
- Motor Splash de Inco AI: https://github.com/incoai/splash
- Quant oQ8e del modelo objetivo: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Quant oQ6e del modelo objetivo: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Quant oQ5e del modelo objetivo: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Quant oQ4e del modelo objetivo: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
