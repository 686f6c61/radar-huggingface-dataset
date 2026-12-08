# alifejon/Qwen3-8B-2bit-Looped-OpenChannel-MLX

## Resumen

Qwen3-8B-2bit-Looped-OpenChannel-MLX es un conjunto de adaptadores ligeros de tipo LoRA recurrente publicados por el desarrollador independiente alifejon, disenados para mitigar la degradacion extrema que sufre el modelo Qwen3-8B cuando se cuantiza a 2 bits (group_size=32, aproximadamente 2,7 GB de pesos). El modelo base sobre el que se aplican es Qwen/Qwen3-8B-MLX-4bit, la variante de 8 mil millones de parametros de la familia Qwen3 de Alibaba, adaptada al framework MLX de Apple Silicon.

La innovacion principal es la tecnica que el autor denomina Open-Channel Recurrent Depth: en lugar de reentrenar el modelo completo, se anaden adaptadores que hacen pasar el estado oculto varias veces (T = 2, 3 o 4) por las capas L18 a L33, introduciendo mecanismos de mezcla entre pasadas (CrossPassMixer, ZeroInitCrossPassResidual) y una entrada de workspace (WorkspaceEntry). El objetivo es recuperar buena parte de la calidad perdida por la cuantizacion agresiva sin modificar los pesos de atencion ni de las MLP.

Se distribuyen dos adaptadores: uno de 22,59 millones de parametros (coadapt, con QLoRA compartido) y otro de 11,01 millones (zero_lora, sin tocar pesos de atencion ni MLP). Ambos estan pensados exclusivamente para ejecucion en Apple Silicon mediante MLX, con licencia Apache-2.0 y soporte declarado de ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con adaptadores recurrentes de profundidad (looped transformer) sobre capas L18-L33 |
| Parametros totales | 8 mil millones (base Qwen3-8B); adaptadores de 22,59 M o 11,01 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 2 bits (group_size=32, ~2,7 GB); base de referencia en 4 bits (~4,6 GB) |
| Idiomas soportados | Ingles y coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptadores) sobre base MLX; libreria mlx |

## Arquitectura y entrenamiento

El modelo base es Qwen3-8B, un transformer denso de 8 mil millones de parametros. Sobre el se aplican adaptadores que implementan un esquema de profundidad recurrente: el estado oculto atraviesa las capas 18 a 33 un numero configurable de veces (T = 2, 3 o 4). El adaptador coadapt combina un Core LoRA compartido de rango 10 activo en todas las pasadas (p >= 0) con una WorkspaceEntry de inicializacion cero (rango 128) y 16 puentes ZeroInitCrossPassResidual (rango 64) activos desde la segunda pasada (p >= 1). El adaptador zero_lora prescinde por completo de modificaciones en atencion y MLP: solo anade WorkspaceEntry (1,64 M) y 16 CrossPassMixers (9,37 M).

El entrenamiento se realizo por destilacion sobre un corpus de cuatro dominios estrictamente descontaminado por n-gramas de 13 tokens, con el modelo Qwen3-8B-MLX-4bit congelado como profesor. No se menciona el numero total de tokens de entrenamiento ni el uso de RLHF o DPO. La innovacion tecnica destacable es la extrapolacion de profundidad zero-shot: el adaptador entrenado con un numero de pasadas puede ejecutarse con T=4 sin reentrenamiento, mejorando ligeramente la perplejidad.

## Capacidades

- Generacion de texto en ingles y coreano.
- Razonamiento aritmetico y resolucion de problemas de matematicas (GSM8K en ingles y coreano).
- Generacion de codigo (evaluado en HumanEval+).
- Razonamiento de sentido comun y preguntas de opcion multiple (ARC-Challenge).
- Recuperacion de calidad tras cuantizacion extrema a 2 bits mediante pasadas recurrentes configurables.
- Extrapolacion de profundidad: un mismo adaptador puede ejecutarse con T=2, 3 o 4.
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue de Qwen3-8B en Macs con memoria unificada limitada: la cuantizacion a 2 bits reduce los pesos a unos 2,7 GB, y los adaptadores recuperan parte de la calidad perdida, permitiendo ejecutar un modelo de 8B en equipos Apple Silicon de gama media.
- Razonamiento matematico en produccion sobre Apple Silicon: con T=3, el adaptador zero_lora eleva GSM8K del 6,5% al 36,5% respecto al modelo 2-bit sin adaptar, lo que lo hace util para asistentes de calculo y tutoria en ingles y coreano.
- Generacion de codigo asistida: HumanEval+ pasa del 10,37% al 28,66% con zero_lora (T=3), y el modelo corrige el colapso repetitivo del 2-bit, reduciendo el tiempo real por problema pese a la ralentizacion por token.
- Evaluacion e investigacion sobre cuantizacion extrema: el repositorio incluye 12 experimentos reproducibles y analisis causal de McNemar, util para estudiar tecnicas de recuperacion de calidad en modelos cuantizados.
- Prototipado local de asistentes bilingues ingles-coreano: el modelo declara soporte de ambos idiomas y mejora la perplejidad en coreano de 8,54 a 5,19 con coadapt (T=3).
- Experimentacion con arquitecturas recurrentes de profundidad: sirve como banco de pruebas para estudiar looped transformers y mezcla de estado entre pasadas sin reentrenar el modelo base.
- Inferencia en entornos sin GPU dedicada: al depender de MLX, se ejecuta en Apple Silicon sin necesidad de CUDA ni de hardware NVIDIA.

## Benchmarks y rendimiento

Resultados publicados por el autor (evaluacion sin limite de tokens, McNemar bilateral exacto frente al 2-bit original):

| Modelo / variante | Parametros extra | ARC-C (400Q) | HumanEval+ (164Q) | En-GSM8K (100Q) | Ko-GSM8K (100Q) | GSM8K total (200Q) | Ko-PPL | En-PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Profesor 4-bit (~4,6 GB) | — | 54,75% | 75,61% | 87,0% | 83,0% | 85,00% | 3,73 | 12,85 |
| 2-bit original (T=1, ~2,7 GB) | 0 | 33,00% | 10,37% | 12,0% | 1,0% | 6,50% | 8,54 | 29,14 |
| zero_lora (T=2) | 11,01 M | 37,25% | 22,56% | — | — | — | 5,91 | 20,12 |
| zero_lora (T=3) | 11,01 M | 42,00% | 28,66% | 48,0% | 25,0% | 36,50% | 5,73 | 20,24 |
| QLoRA 1 pasada 12M (T=1) | 12,12 M | 41,50% | 34,76% | — | — | — | 5,41 | 18,99 |
| QLoRA doble presupuesto 24M (T=1) | 24,25 M | 42,25% | 34,15% | 53,0% | 32,0% | 42,50% | 5,25 | 18,28 |
| coadapt (T=2) | 22,59 M | 42,50% | 32,32% | — | — | — | 5,20 | 18,01 |
| coadapt (T=3) | 22,59 M | 43,50% | 32,32% | 57,0% | 27,0% | 42,00% | 5,19 | 18,03 |

Velocidad de decodificacion en M2 Max: 47,5 tok/s con T=1, 31,9 tok/s con T=2 y 23,4 tok/s con T=3. En HumanEval+, el tiempo real por problema baja de 13,19 s (2-bit original) a 6,91 s (T=2) y 9,80 s (T=3) gracias a la correccion del colapso repetitivo.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 2,7 GB para los pesos 2-bit, mas el overhead de los adaptadores (86 MB en FP32 para coadapt, 94 MB para zero_lora).
- Hardware objetivo: Apple Silicon (probado en M2 Max). La libreria MLX no soporta GPUs NVIDIA ni CUDA.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables; el modelo no esta pensado para CUDA en su formato actual.
- Cabe en Macs consumer con memoria unificada de 16 GB o superior; con 8 GB el margen es ajustado.
- Despliegue: mlx y mlx-lm; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 47,5 tok/s (T=1), 31,9 tok/s (T=2) y 23,4 tok/s (T=3) en M2 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | HumanEval+ | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen3-8B 2-bit + coadapt (T=3) | 8B + 22,59 M | No disponible | 42,00% | 32,32% | Apache-2.0 | MLX (Apple Silicon) |
| Qwen3-8B 2-bit + zero_lora (T=3) | 8B + 11,01 M | No disponible | 36,50% | 28,66% | Apache-2.0 | MLX (Apple Silicon) |
| Qwen3-8B 2-bit original | 8B | No disponible | 6,50% | 10,37% | Apache-2.0 | MLX (Apple Silicon) |
| Qwen3-8B 4-bit (profesor) | 8B | No disponible | 85,00% | 75,61% | Apache-2.0 | MLX (Apple Silicon) |

No se dispone de comparacion con otros modelos de la misma categoria fuera de la familia Qwen3-8B en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits sigue degradando el modelo de forma severa: incluso con los adaptadores, el rendimiento queda muy por debajo del profesor 4-bit (42% frente a 85% en GSM8K).
- La decodificacion es entre 1,5 y 2 veces mas lenta por token al aumentar el numero de pasadas (T), aunque en tareas de codigo el tiempo real por problema puede mejorar.
- Solo funciona en Apple Silicon con MLX; no hay soporte para CUDA, ROCm ni otras plataformas.
- Idiomas limitados a ingles y coreano; no se declara soporte de castellano.
- No se menciona soporte de tool calling, agentes, vision ni audio.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, y fue creado en diciembre de 2026; se trata de un artefacto de investigacion sin validacion externa.
- Riesgo de alucinacion y sesgos: no documentado en la informacion proporcionada, pero inherente a un modelo de 8B cuantizado a 2 bits.
- La licencia Apache-2.0 permite uso comercial, pero el rendimiento en tareas criticas puede no ser adecuado tras la cuantizacion extrema.
- El adaptador coadapt queda estadisticamente empatado con el QLoRA de doble presupuesto en HumanEval+ y GSM8K, por lo que la ventaja no es universal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alifejon/Qwen3-8B-2bit-Looped-OpenChannel-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-MLX-4bit
- Repositorio con codigo, registro de 12 experimentos y analisis de McNemar: https://github.com/alifejon/looped-transformer
