# minseo25/2dsd-nanbeige4.2-3b-shared-kv-dflash-drafter

## Resumen

El modelo `minseo25/2dsd-nanbeige4.2-3b-shared-kv-dflash-drafter` es un drafter de decodificacion especulativa (DFlash) entrenado para acelerar la inferencia del modelo objetivo Nanbeige4.2-3B con comparticion de KV en el ultimo bucle (W = 64). Lo desarrolla Minseo Kim y colaboradores en el contexto del proyecto 2DSD (Two-Dimensional Speculative Decoding for Looped Language Models), publicado por SqueezeAILab, y se distribuye bajo licencia Apache 2.0.

El drafter tiene 5 capas Transformer con el ancho oculto del objetivo (3072) y un tamano de bloque k = 16. Un unico drafter sirve para todos los niveles de bucle r = 1, ..., R (con R = 2). El modelo pesa aproximadamente 1.273 millones de parametros (1.27B) y ocupa 2.5 GB en el repositorio de Hugging Face en formato safetensors.

Su relevancia radica en que permite acelerar la generacion de modelos con bucles (looped language models) manteniendo la distribucion de muestreo y las salidas greedy del modelo objetivo. Segun la model card, el sistema 2DSD con este drafter alcanza una aceleracion media de 2.48x en throughput de decodificacion frente a la inferencia autorregresiva del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (drafter de decodificacion especulativa DFlash, 5 capas, ancho oculto 3072, block size k = 16) |
| Parametros totales | 1.273.271.552 (~1.27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter es un Transformer de 5 capas con el ancho oculto del modelo objetivo (3072) y un tamano de bloque k = 16. Un unico drafter sirve para todos los niveles de bucle r = 1, ..., R, con R = 2 en la configuracion descrita. Las entradas de contexto de bucle provienen de cinco capas del objetivo por bucle (indices 0-based 1, 6, 10, 14 y 19 de 22): al redactar en el bucle r, el contexto combina caracteristicas del bucle R de los tokens confirmados con caracteristicas del bucle r de los tokens en vuelo.

El drafter utiliza los embeddings y la LM head congelados del modelo objetivo; el mask embedding es aprendido. Se entreno sobre rollouts de 13K prompts durante seis epocas con block size 16, con profundidades de entrenamiento r en {1, 2} muestreadas uniformemente. El modelo objetivo asociado es `minseo25/2dsd-nanbeige4.2-3b-shared-kv`, una variante de Nanbeige4.2-3B con comparticion de KV en el ultimo bucle (W = 64). La decodificacion es greedy por defecto, y 2DSD verifica con el ultimo bucle, por lo que conserva las salidas greedy y la distribucion de muestreo del objetivo.

## Capacidades

- Decodificacion especulativa para modelos con bucles: predice multiples tokens por paso para acelerar la generacion del modelo objetivo Nanbeige4.2-3B shared-KV.
- Soporte de multiples niveles de bucle: un unico drafter sirve para r = 1 y r = 2 (R = 2).
- Preservacion de la distribucion del objetivo: la verificacion con el ultimo bucle mantiene las salidas greedy y el muestreo del modelo base.
- Generacion de texto en tareas de razonamiento, matematicas y codigo (evaluado en GSM8K, MATH-500, HumanEval+, MBPP+, AIME24/25, GPQA-Diamond y OlympiadBench).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Aceleracion de inferencia en produccion para Nanbeige4.2-3B shared-KV: el drafter se integra en el repositorio 2DSD (`--model nanbeige4.2-3b --drafter-type dflash`) y permite multiplicar por ~2.48x el throughput de decodificacion manteniendo la distribucion del modelo objetivo, lo que reduce coste y latencia en despliegues de generacion de texto.
- Servicio de razonamiento matematico: en tareas como GSM8K o MATH-500 el sistema 2DSD alcanza 389.3 y 435.3 tok/s respectivamente (2.46x y 2.78x sobre autorregresivo), adecuado para asistentes que resuelven problemas paso a paso.
- Generacion de codigo en pipelines de desarrollo: con HumanEval+ a 437.4 tok/s (2.74x) y MBPP+ a 374.6 tok/s (2.35x), el drafter acelera la generacion de codigo en herramientas de autocompletado o revision.
- Evaluacion de modelos con bucles en investigacion: el drafter permite estudiar el comportamiento de modelos con bucles (looped language models) con menor coste computacional, ya que conserva las salidas greedy del objetivo.
- Inferencia de baja latencia en GPU H100 NVL: la model card reporta throughput en concurrency 1 y decodificacion greedy, lo que lo hace adecuado para entornos de servidor con GPU de alta gama.
- Benchmarking y comparacion de tecnicas de decodificacion especulativa: sirve como referencia para comparar DFlash frente a DFlash-2 u otras variantes sobre el mismo modelo objetivo.
- Despliegue experimental de decodificacion especulativa en entornos de investigacion: requiere el repositorio 2DSD y el modelo objetivo shared-KV, por lo que su uso principal es en prototipos y validacion de tecnicas.

## Benchmarks y rendimiento

La model card proporciona datos de throughput de decodificacion (output tok/s) con concurrency 1, decodificacion greedy, R = 2 y GPU H100 NVL, filtrando respuestas repetitivas. La media es la media geometrica sobre las siete tareas.

| Tarea | Autorregresivo | 2DSD | Speedup |
|---|---:|---:|---:|
| GSM8K | 158.1 | 389.3 | 2.46x |
| MATH-500 | 156.3 | 435.3 | 2.78x |
| HumanEval+ | 159.5 | 437.4 | 2.74x |
| MBPP+ | 159.7 | 374.6 | 2.35x |
| AIME24/25 | 146.8 | 379.0 | 2.58x |
| GPQA-Diamond | 148.6 | 298.8 | 2.01x |
| OlympiadBench | 145.4 | 365.7 | 2.51x |
| Media | 153.4 | 380.3 | 2.48x |

Nota: el autorregresivo corresponde al modelo base (Nanbeige4.2-3B, per-loop KV) en vLLM; 2DSD ejecuta el objetivo shared-KV con r1 = 1. No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, GSM8K en porcentaje de acierto) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 2.5 GB en safetensors, y el drafter debe cargarse junto con el modelo objetivo Nanbeige4.2-3B shared-KV, por lo que el requisito real depende del objetivo.
- GPU recomendadas: la model card reporta mediciones en H100 NVL; no se documentan otras GPU.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: repositorio 2DSD (SqueezeAILab/2DSD) mediante `scripts/generate.py`; el modelo autorregresivo de referencia se ejecuta en vLLM. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 380.3 tok/s de media en H100 NVL con concurrency 1 y decodificacion greedy (2.48x sobre autorregresivo, 153.4 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2dsd-nanbeige4.2-3b-shared-kv-dflash-drafter (este modelo) | ~1.27B | no disponible | 380.3 tok/s medio (2.48x) en H100 NVL | Apache 2.0 | Hugging Face |
| 2dsd-nanbeige4.2-3b-shared-kv-dflash2-drafter | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado en la model card como drafter mas nuevo del mismo objetivo) |
| Nanbeige4.2-3B (modelo objetivo base) | 3B (segun nombre) | no disponible | 153.4 tok/s autorregresivo en vLLM (referencia) | Apache 2.0 | Hugging Face (Nanbeige/Nanbeige4.2-3B) |

No se dispone de datos de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El drafter no es un modelo autonomo: requiere el modelo objetivo `minseo25/2dsd-nanbeige4.2-3b-shared-kv` y el repositorio 2DSD para funcionar.
- Los datos de throughput se midieron en una unica configuracion (H100 NVL, concurrency 1, greedy, R = 2); el rendimiento en otras GPU o con sampling puede diferir.
- La decodificacion con sampling requiere anadir `--temperature 0.6 --top-p 0.95`; por defecto es greedy.
- No se documentan idiomas soportados, sesgos conocidos ni riesgos de alucinacion especificos del drafter; al heredar embeddings y LM head del objetivo, los sesgos del objetivo pueden propagarse.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Nanbeige4.2-3B y se entreno sobre sus salidas, por lo que conviene revisar las condiciones del modelo base.
- No se documenta soporte para cuantizacion, tool calling, agentes ni capacidades multimodales.
- El modelo fue creado en noviembre de 2026 y actualizado en diciembre de 2026; con 174 descargas y 1 like, su adopcion es limitada y la validacion en produccion es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-nanbeige4.2-3b-shared-kv-dflash-drafter
- Modelo objetivo shared-KV: https://huggingface.co/minseo25/2dsd-nanbeige4.2-3b-shared-kv
- Drafter DFlash-2 del mismo objetivo: https://huggingface.co/minseo25/2dsd-nanbeige4.2-3b-shared-kv-dflash2-drafter
- Repositorio 2DSD: https://github.com/SqueezeAILab/2DSD
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Modelo base Nanbeige4.2-3B: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
