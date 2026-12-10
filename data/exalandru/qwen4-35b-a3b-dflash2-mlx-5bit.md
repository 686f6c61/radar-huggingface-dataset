# exalandru/Qwen4-35B-A3B-Dflash2-MLX-5bit

## Resumen

Qwen4-35B-A3B-Dflash2-MLX-5bit es una cuantizacion en 5 bits del drafter especulativo DFlash2 desarrollado por RadixArk para el modelo Qwen4-35B-A3B. No se trata de un modelo generativo autonomo, sino de un modelo auxiliar (draft model) de 395 millones de parametros que acelera la decodificacion del modelo objetivo mediante decodificacion especulativa: propone bloques de 8 tokens que el modelo grande verifica en una sola pasada. El autor de esta version cuantizada es el usuario exalandru, que la publica en formato MLX para su uso con el runtime oMLX en Apple Silicon.

La relevancia de esta ficha radica en que ejemplifica una tecnica de optimizacion de inferencia cada vez mas extendida: en lugar de reducir el modelo principal, se anade un modelo pequeno que predice varios tokens por paso y se valida en paralelo. Segun la model card, las respuestas son identicas a las del modelo base, solo que mas rapidas, con ganancias medidas de hasta 2,2x en decodificacion sobre objetivos oQh y de hasta 1,7x sobre objetivos oQe en hardware Apple Silicon.

El checkpoint ocupa 439 MB (frente a 790 MB en BF16) y emplea cuantizacion afina de 5 bits con grupo de 64 en las 47 capas lineales, manteniendo en BF16 los codebooks del selector de candidatos y las normas. Requiere oMLX 0.8.6 o superior y desactivar el MTP integrado del modelo objetivo, ya que oMLX solo ejecuta un metodo de especulacion a la vez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 drafter: 5 capas GQA con sliding window; lee capas 19, 23, 27, 31 y 35 del modelo objetivo |
| Parametros totales | 395.158.784 (395M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afina 5 bits, group size 64 (capas lineales); BF16 en codebooks del selector, normas y kernels conv base |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un drafter especulativo DFlash2 para Qwen4-35B-A3B. Consta de 5 capas de atencion GQA con ventana deslizante que leen las activaciones de las capas 19, 23, 27, 31 y 35 del modelo objetivo, reutilizando sus embeddings, su cabeza de salida y su tokenizer. En cada paso de verificacion propone un bloque de 8 tokens: un token ancla mas 7 propuestas. El modelo objetivo valida el bloque completo en una sola pasada y conserva el prefijo de tokens con el que concuerda, lo que reduce el numero de pasos de decodificacion necesarios.

El entrenamiento original lo realizo RadixArk sobre Qwen4-35B-A3B (revision `cb9d9b21`). Segun la model card del autor original, la longitud media de aceptacion es de 4,35 tokens por paso de verificacion con T=1.0 y 4,66 en modo greedy, medida sobre GSM8K, MATH-500, AIME 2026, HumanEval, MBPP y MT-Bench en SGLang. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion a 5 bits la realizo exalandru con el mismo esquema que oMLX aplica en tiempo de carga, pero guardada de antemano; los dos codebooks del selector de candidatos (2 x 248.320 x 256, 254 MB en total) se mantienen en BF16, lo que explica que el tamano apenas baje entre niveles de cuantizacion.

## Capacidades

- Decodificacion especulativa: propone bloques de 8 tokens (1 ancla + 7 propuestas) para que el modelo objetivo los verifique en paralelo.
- Aceleracion de inferencia sin alterar la salida: segun la model card, las respuestas son identicas palabra por palabra a las del modelo Qwen4-35B-A3B sin especulacion.
- Compatibilidad con multiples niveles de cuantizacion del objetivo: oQ8h, oQ6h, oQ5h, oQ4h y sus equivalentes oQe.
- Integracion con oMLX 0.8.6 o superior mediante el modo DFlash.
- Reutilizacion de embeddings, cabeza de salida y tokenizer del modelo objetivo, sin vocabulario propio.
- No es un modelo generativo autonomo: no puede usarse sin el modelo objetivo Qwen4-35B-A3B.
- Capacidades multilingues, de codigo, matematicas o tool calling: no disponibles en este checkpoint, ya que dependen integramente del modelo objetivo.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: desplegar Qwen4-35B-A3B con oMLX y este drafter para reducir el tiempo de decodificacion hasta 2,2x en objetivos oQh, manteniendo la calidad exacta del modelo grande.
- Asistentes de codigo en estacion de trabajo: con prompts de codigo las ganancias de especulacion son notables; el drafter permite generar bloques de codigo con menor latencia en equipos Mac con memoria unificada.
- Razonamiento matematico interactivo: la model card reporta ganancias de hasta 2,9x en prompts de matematicas, por lo que resulta adecuado para flujos de resolucion de problemas paso a paso donde la latencia percibida importa.
- Despliegue de bajo consumo en produccion ligera: al ocupar solo 439 MB adicionales sobre el modelo objetivo, permite habilitar especulacion en entornos con presupuesto de memoria ajustado.
- Evaluacion y benchmarking de tecnicas de decodificacion especulativa: sirve como referencia para comparar DFlash2 frente al MTP integrado en distintos niveles de cuantizacion del objetivo.
- Prototipado de pipelines de generacion de texto de larga duracion: respuestas de 512 tokens o mas se benefician de la reduccion de pasos de decodificacion, util en generacion de documentacion o resumenes extensos.
- Fine-tunes del modelo base: la model card indica que el drafter fue entrenado sobre Qwen4-35B-A3B original y puede emparejarse con fine-tunes (por ejemplo, las variantes uncensored), aunque la tasa de aceptacion puede ser inferior a las cifras de RadixArk.

## Benchmarks y rendimiento

Rendimiento de decodificacion medido en oMLX 0.8.6rc1 sobre Apple Silicon (peticion unica, greedy, 3 prompts de codigo, explicacion y matematicas, media de tok/s sobre 448 tokens, una ejecucion por configuracion, KV cache en 8 bits afines, PLE SSD offload activado):

| Configuracion | oQ8e | oQ8h | oQ6e | oQ6h | oQ4e | oQ4h |
|---|---:|---:|---:|---:|---:|---:|
| Sin especulacion | 97 (1.0x) | 64 (1.0x) | 90 (1.0x) | 81 (1.0x) | 109 (1.0x) | 85 (1.0x) |
| MTP integrado | 130 (1.35x) | 99 (1.55x) | 122 (1.35x) | 112 (1.4x) | 157 (1.45x) | 129 (1.5x) |
| DFlash, drafter BF16 | 151 (1.55x) | 117 (1.8x) | 145 (1.6x) | 140 (1.7x) | 179 (1.65x) | 156 (1.8x) |
| DFlash, drafter 8 bits | 155 (1.6x) | 132 (2.1x) | 154 (1.7x) | 148 (1.8x) | 177 (1.6x) | 157 (1.85x) |
| DFlash, drafter 6 bits | 158 (1.6x) | 139 (2.2x) | 166 (1.85x) | 139 (1.7x) | 176 (1.6x) | 154 (1.8x) |
| DFlash, drafter 5 bits | 163 (1.7x) | 140 (2.2x) | 165 (1.8x) | 134 (1.65x) | 178 (1.65x) | 157 (1.85x) |
| DFlash, drafter 4 bits | 162 (1.65x) | 143 (2.2x) | 169 (1.85x) | 135 (1.65x) | 175 (1.6x) | 158 (1.85x) |

Segun la model card, las diferencias entre niveles de cuantizacion del drafter estan dentro del ruido entre ejecuciones. Las ganancias dependen del prompt (aproximadamente 1,3x en prosa y hasta 2,9x en matematicas). DFlash acelera mas los objetivos oQh que los oQe a 8 y 4 bits (aproximadamente 2,1x frente a 1,6x y 1,8x frente a 1,6x), y de forma similar a 6 bits, aunque los objetivos oQe siguen siendo mas rapidos en terminos absolutos en todos los niveles. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para este checkpoint, ya que su funcion es preservar la salida del modelo objetivo.

## Requisitos de hardware

- VRAM adicional: 439 MB para el drafter cuantizado a 5 bits (790 MB en BF16), sumados a la memoria del modelo objetivo Qwen4-35B-A3B.
- Hardware objetivo: Apple Silicon (MLX); la model card reporta mediciones en Mac con memoria unificada, sin especificar el chip.
- GPU CUDA (A100, H100, RTX 4090): no soportadas por este checkpoint en formato MLX; para esos entornos habria que usar el drafter original en BF16 con SGLang u otro runtime compatible.
- Cabe en GPU de consumo: el drafter por si solo si, pero requiere el modelo objetivo de 35B-A3B, que condiciona el requisito real de memoria.
- Opciones de despliegue: oMLX 0.8.6 o superior (unico runtime documentado para este checkpoint); el drafter original de RadixArk se midio en SGLang.
- Latencia y throughput: ver tabla de benchmarks; ganancias de 1,3x a 2,9x segun el prompt, con medias de hasta 2,2x sobre objetivos oQh.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Dflash2-MLX-5bit (este) | 395M | no disponible | Drafter especulativo DFlash2 en MLX 5 bits | no disponible | Hugging Face (exalandru) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 395M | no disponible | Drafter especulativo DFlash2 en BF16 | no disponible | Hugging Face (RadixArk) |
| MTP integrado de Qwen4-35B-A3B | no disponible | no disponible | Prediccion multi-token integrada en el objetivo | no disponible | Incluido en el modelo objetivo |

La comparativa se limita a las variantes del mismo drafter y al MTP integrado, ya que no se dispone de informacion sobre otros drafters especulativos comparables para Qwen4-35B-A3B. Segun los datos de la model card, DFlash supera al MTP integrado en todos los objetivos medidos (por ejemplo, 2,2x frente a 1,55x en oQ8h), y el drafter cuantizado a 5 bits rinde de forma equivalente al BF16 dentro del ruido de medicion.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo Qwen4-35B-A3B y no puede generar texto por si mismo.
- Dependencia de runtime: solo funciona con oMLX 0.8.6 o superior; no es compatible con llama.cpp, vLLM ni TGI en su formato actual.
- Exclusivo de Apple Silicon: el formato MLX no se ejecuta en GPUs CUDA.
- Requiere desactivar el MTP del modelo objetivo, ya que oMLX solo ejecuta un metodo de especulacion a la vez.
- La cuantizacion del drafter debe permanecer desactivada en la configuracion, porque el checkpoint ya esta cuantizado.
- Menor tasa de aceptacion con fine-tunes: el drafter se entreno sobre Qwen4-35B-A3B original; con variantes uncensored u otros fine-tunes la aceptacion puede ser inferior a las cifras de RadixArk.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar la licencia del modelo base y del drafter original.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: heredados integramente del modelo objetivo, no del drafter.
- Mediciones de rendimiento limitadas: una sola ejecucion por configuracion, tres prompts y hardware no especificado; las diferencias entre niveles de cuantizacion estan dentro del ruido.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/exalandru/Qwen4-35B-A3B-Dflash2-MLX-5bit
- Modelo base (drafter original): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime oMLX: https://github.com/jundot/omlx
- Objetivo oQ5h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Objetivo oQ8h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Objetivo oQ6h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Objetivo oQ4h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
