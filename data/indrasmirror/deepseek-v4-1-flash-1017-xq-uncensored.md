# IndrasMirror/DeepSeek-V4.1-Flash-1017-XQ-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1017-XQ-Uncensored es una cuantizacion mixta de precision extrema del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario IndrasMirror. Se trata de un modelo de arquitectura MoE (mixture of experts) con 552.000 millones de parametros totales segun la model card, comprimido hasta una media de 2,25 bits por peso en sus expertos enrutados mediante una combinacion de formatos ternario (PTQ1_0), 2-bit (Q2_0), 3-bit (Q3_K) y FP4 nativo (MXFP4). El objetivo declarado es ejecutar un modelo de escala frontera en hardware de consumo: una unica RTX 4090 de 24 GB junto con 90 GB de RAM y almacenamiento NVMe.

La relevancia de esta publicacion radica en su estrategia de cuantizacion por capas de "temperatura" (hotness): los expertos mas activos conservan mayor precision (FP4 nativo sin tocar), mientras que los expertos frios se degradan a ternario, liberando bytes que se reinvierten en los mas utilizados. El autor reporta una tasa de coincidencia top-1 del 85,7 % con el modelo completo en texto retenido, lo que situa la perdida de calidad en un rango util para tareas de agente y generacion asistida.

El modelo requiere un motor de inferencia especifico, Xolotl (antes Strata-DSV4.1), construido sobre Strata, porque los formatos por experto no son compatibles con llama.cpp, Ollama ni LM Studio. La licencia es MIT y el autor lo etiqueta como "uncensored", lo que implica ausencia de ajuste de rechazo sobre el modelo base. El repositorio ocupa 532,5 GB e incluye varias compilaciones (V2, V3, V4 y un modo rapido opcional).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa CSA, Hyper-Connections y memoria n-gram Engram |
| Parametros totales | 552.000 millones (model card); 35.405.824 en safetensors del repo |
| Parametros activos | top-6 de 384 expertos enrutados por capa (40 capas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 ternario (1,75 bits), Q2_0 (2,25 bits), Q3_K (3,44 bits), MXFP4 nativo (4,25 bits); denso en Q8_0 con re-cuantizacion opcional a Q6_K; embeddings/compresor/indexer en F16; normas/router/mHC en F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF modificado por experto (no compatible con llama.cpp/Ollama/LM Studio); requiere Xolotl |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con 384 expertos enrutados por capa y seleccion top-6 por token, lo que suma 15.360 expertos enrutados con 543.600 millones de pesos, mas un experto compartido. Incorpora atencion dispersa CSA, Hyper-Connections y una memoria n-gram denominada Engram. La cuantizacion XQ asigna un formato distinto a las proyecciones gate/up y down de cada experto segun su frecuencia de activacion: el 57,7 % de los pesos de expertos queda en ternario, el 22,7 % en 2-bit, el 12,7 % en 3-bit y el 6,9 % (los 1.056 expertos mas calientes) se conserva en FP4 nativo de DeepSeek como repack sin perdida. La mitad densa (atencion, experto compartido, cabeza de salida) se almacena en Q8_0 y se re-cuantiza a Q6_K en carga por defecto, liberando unos 1,7 GB de VRAM.

El proceso de calibracion usa un conjunto ampliado de datos reales de agente y codigo, y el modo rapido opcional (`v4-fast/`) aplica una copia 2-bit (Q2_K) de los dos formatos de experto mas grandes, construida con una matriz de importancia derivada de 120 prompts de codigo y agente. El autor cita la idea "compress-then-correct" del proyecto PROMETHEVS. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-turno con modo de pensamiento (etiquetas think) activable.
- Codificacion y tareas de agente multi-paso: el autor reporta resolucion de 8 de 12 tareas en el benchmark Gauntlet v3-small con pruebas ocultas.
- Soporte de tool calling y function calling heredado del modelo base (no verificado de forma independiente en la informacion disponible).
- Ejecucion en hardware de consumo: RTX 4090 mas 90 GB de RAM y NVMe.
- Variante "uncensored": sin ajuste de rechazo, lo que amplia el rango de respuestas pero elimina salvaguardas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Agentes de codificacion autonoma: el modelo resuelve tareas de varios turnos con pruebas ocultas (8/12 en Gauntlet v3-small) y decodifica a 32,6 tok/s en modo normal o 41,1 tok/s en modo rapido, adecuado para bucles de edicion-ejecucion-correccion en un unico PC.
- Asistente de programacion local en estaciones de trabajo con una sola GPU: cabe en 24 GB de VRAM mas RAM del sistema, permitiendo autocompletado y refactorizacion sin depender de la nube.
- Generacion de borradores y chat de larga duracion: el modo rapido (`v4-fast/`) prioriza throughput (33,0 frente a 26,1 tok/s en prompt de 8K) con perdida de calidad acotada (top-1 86,16 % frente a 87,01 %).
- Investigacion sobre cuantizacion extrema: el repositorio documenta por experto los formatos y las metricas de coincidencia, util para estudiar el compromiso bits-calidad en MoE de gran escala.
- Experimentacion sin censura en entornos controlados: la variante elimina el ajuste de rechazo, apropiada para estudios de alineacion y red teaming con supervision.
- Despliegue en laboratorios con presupuesto de hardware limitado: sustituye a clusters multi-GPU para prototipos de agentes, a costa de mayor latencia y consumo de NVMe durante la decodificacion.

## Benchmarks y rendimiento

| Metrica | V4 | V3 |
|---|---|---|
| Coincidencia top-1 con el modelo completo (7 filas retenidas, ruta de referencia Python) | 85,7 % | 81,5 % (dato truncado en la fuente) |
| Top-1 en short34 (modo normal, denso Q6_K) | 87,01 % | no disponible |
| NLL en short34 (modo normal) | 0,512 | no disponible |
| Top-1 en short34 (modo rapido) | 86,16 % | no disponible |
| NLL en short34 (modo rapido) | 0,540 | no disponible |
| Decodificacion, prompt 8K, RTX 4090 | 26,1 tok/s (normal) / 33,0 tok/s (rapido) | no disponible |
| Gauntlet v3-small, tareas resueltas | 8/12 | no disponible |
| Gauntlet v3-small, puntuacion | 4,99 | no disponible |
| Decodificacion durante tareas de agente | 32,6 tok/s (normal) / 41,1 tok/s (rapido) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 24 GB en una RTX 4090, con unos 90 GB de RAM del sistema y almacenamiento NVMe para los pesos (163 GB en V4, 152 GB en V2, mas 40 GB adicionales si se usa el modo rapido).
- GPU recomendadas: RTX 4090 como referencia declarada; no se documentan otras configuraciones.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) segun el autor.
- Despliegue: exclusivamente con el motor Xolotl (sobre Strata), mediante `ds41-engine.sh`; no es compatible con llama.cpp, Ollama, LM Studio, vLLM ni TGI.
- Throughput: 26,1 tok/s en modo normal y 33,0 tok/s en modo rapido con prompt de 8K; 32,6 y 41,1 tok/s respectivamente durante tareas de agente.
- Almacenamiento: lectura intensiva de NVMe durante la decodificacion, ya que los expertos se leen del disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-XQ (este) | 552B (MoE, top-6) | no disponible | Mixta 1,75-4,25 bits por experto | MIT | Xolotl en RTX 4090 + 90 GB RAM |
| DeepSeek-V4.1-Flash-1017 (base) | 552B (MoE, top-6) | no disponible | FP4/FP8 nativo | no disponible | Multi-GPU de datacenter |
| DeepSeek-V4.1-Flash-1017 V3 | 552B (MoE, top-6) | no disponible | Mixta sin FP4 nativo | MIT | Xolotl |
| DeepSeek-V4.1-Flash-1017 V2 | 552B (MoE, top-6) | no disponible | Mixta, 152 GB | MIT | Xolotl |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible: la coincidencia top-1 con el modelo completo es del 85,7 %, no del 100 %; el modo rapido baja aun mas (86,16 % frente a 87,01 % en short34).
- Compatibilidad restringida: solo funciona con Xolotl; cualquier intento de cargarlo en llama.cpp, Ollama o LM Studio fallara.
- Requiere NVMe: la decodificacion lee expertos del disco, por lo que un SSD lento degrada drasticamente el throughput.
- Etiqueta "uncensored": sin ajuste de rechazo, con riesgo de generar contenido danino o inapropiado; no apto para produccion sin capa de moderacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion extrema puede amplificarlo en dominios especializados.
- Idiomas y contexto: no documentados; no se puede garantizar comportamiento multilingue ni ventanas largas.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el modelo base ni sobre los datos de calibracion.
- Datos inconsistentes: la model card declara 552B de parametros mientras el repo safetensors reporta 35.405.824; conviene verificar antes de desplegar.
- Benchmarks limitados: las metricas proceden del propio autor y de conjuntos internos (short34, Gauntlet), sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/IndrasMirror/DeepSeek-V4.1-Flash-1017-XQ-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Strata: https://github.com/Niko1221/Strata
- Documentacion del modo rapido: https://github.com/Indras-Mirror/Xolotl/blob/main/docs/XOLOTL_FAST.md
- Benchmark Gauntlet: https://github.com/Indras-Mirror/Xolotl/tree/main/tools/gauntlet
- PROMETHEVS (idea compress-then-correct): https://github.com/Magnvs7/Promethevs
