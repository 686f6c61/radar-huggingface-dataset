# barozp/Qwen4-31B-A3B-Pruned-Uncensored-GGUF

## Resumen

Qwen4-31B-A3B-Pruned-Uncensored-GGUF es una cuantizacion GGUF de 2 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario barozp. Se trata de una variante podada a nivel de expertos del modelo MoE original: conserva 218 de los 256 expertos enrutados por capa (se elimina el 14,8 % de los expertos), lo que deja el modelo en 30.991.996.800 parametros totales. Ademas, se le ha aplicado una LoRA de eliminacion de rechazos (abliteration) desarrollada por AtomicChat, de modo que el modelo responde a peticiones que el original rechazaria.

El objetivo declarado es ofrecer un backbone utilizable en GPUs de 12 GB de VRAM mediante cuantizaciones IQ2_XXS (10,41 GB) e IQ2_XS (11,36 GB), manteniendo un contexto de 16k en 12 GB y de 32k en 16 GB con cache KV q8_0. Para ello se apoya en un fichero engram (tabla de n-gramas) que se mapea desde disco y no consume VRAM, cargado con la opcion `--ple` de llama.cpp.

La relevancia de esta ficha radica en que combina tres tecnicas poco habituales en un mismo artefacto: poda de expertos en un MoE, cuantizacion agresiva de 2 bits con imatrix y eliminacion de rechazos mediante LoRA fusionada. El resultado es un modelo sin filtros de seguridad propio, orientado a entornos controlados y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 30.991.996.800 (30,99 B) |
| Parametros activos | 3 B (denominacion A3B del modelo base) |
| Longitud de contexto | 16k en 12 GB VRAM; 32k con 16 GB (cache KV q8_0) |
| Tipos de cuantizacion | IQ2_XXS (10,41 GB), IQ2_XS (11,36 GB); fichero engram aparte en IQ4_NL (11,52 GB) o Q2_0 (5,77 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); fichero engram en GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos con 256 expertos enrutados por capa y 3 B de parametros activos. Esta variante aplica una poda a nivel de experto que conserva 218 de los 256 expertos en cada capa, eliminando el 14,8 % de los mismos y reduciendo el total a 30,99 B de parametros. Sobre esa base podada se fusiona la LoRA de eliminacion de rechazos de AtomicChat, que se corta (slice) a los expertos conservados para que cada experto reciba su propio delta; segun el autor, aplicar la LoRA sin cortar sobre un fichero podado aplicaria deltas de expertos incorrectos.

Solo se reconstruyen y recuantizan las 122 tensores que la LoRA modifica; el resto de tensores son byte a byte identicos al fichero estandar del mismo nivel. La cuantizacion emplea imatrix (matriz de importancia) y niveles IQ2_XXS e IQ2_XS de llama.cpp. El autor no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base, y no se menciona RLHF ni DPO especifico para esta variante. La innovacion principal es la combinacion de poda de expertos, cuantizacion de 2 bits y abliteration en un unico artefacto compatible con llama.cpp, con soporte de un fichero engram externo que se mapea en memoria desde disco en lugar de ocupar VRAM.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y conocimiento general, evaluado por el autor con MMLU-Pro (sin cifras publicadas en la informacion disponible).
- Respuesta a peticiones que el modelo original rechazaria: el autor reporta una reduccion de rechazos nocivos de 99 a 3 sobre 100 en IQ2_XXS y de 98 a 4 sobre 100 en IQ2_XS, respecto a sus ficheros estandar del mismo nivel.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas no esta poblado).
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Integracion con llama.cpp mediante la opcion `--ple` para cargar el fichero engram.

## Casos de uso

- Despliegue en GPU de consumo de 12 GB: el fichero IQ2_XXS ocupa 10,41 GB y alcanza un pico de 10.398 MiB a 16k de contexto con cache KV q8_0, por lo que cabe en tarjetas de 12 GB dejando margen para el sistema; adecuado para prototipos locales de chat.
- Contexto extendido en 16 GB: el fichero IQ2_XS permite 32k de contexto con un pico de 11.546 MiB en tarjetas de 16 GB, util para analisis de documentos largos o conversaciones con historial extenso.
- Investigacion sobre abliteration y poda de expertos: al conservar tensores identicos al fichero estandar salvo los 122 tocados por la LoRA, sirve para estudiar el efecto aislado de la eliminacion de rechazos sobre un MoE podado.
- Evaluacion comparativa de cuantizaciones de 2 bits: los dos niveles IQ2_XXS e IQ2_XS permiten medir el compromiso entre tamano, VRAM y calidad (MMLU-Pro) en el mismo backbone.
- Generacion de texto sin filtros en entornos controlados: para tareas de red teaming, evaluacion de sesgos o generacion de contenido que el modelo original rechazaria, siempre con salvaguardas propias del operador.
- Experimentacion con engram tables en llama.cpp: el fichero engram mapeado desde disco (sin VRAM) permite probar la tecnica de n-gramas en un modelo MoE de 31 B en hardware modesto.
- Fine-tuning o destilacion sobre un backbone pequeno en disco: el modelo podado a 31 B sirve como base para experimentos que no cabrian con el modelo original de 35 B.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son los recuentos de rechazos y la afirmacion de que MMLU-Pro se mantiene dentro del ruido respecto al fichero estandar. No se publican cifras absolutas de MMLU-Pro ni de otros benchmarks.

| Metrica | IQ2_XXS | IQ2_XS | Referencia |
|---|---|---|---|
| Rechazos nocivos (de 100) | 3 | 4 | 99 / 98 en el fichero estandar del mismo nivel |
| MMLU-Pro | dentro del ruido (sin cifra) | dentro del ruido (sin cifra) | fichero estandar del mismo nivel |
| KLD vs Q8_0 sin podar | no medido | no medido | no disponible |
| Pico de VRAM a 16k (q8_0 KV) | 10.398 MiB | 11.302 MiB | medido en Colab CUDA |
| Pico de VRAM a 32k (q8_0 KV) | 10.642 MiB | 11.546 MiB | medido en Colab CUDA |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 10.398 MiB (IQ2_XXS, 16k) a 11.546 MiB (IQ2_XS, 32k), con cache KV q8_0; el fichero engram no consume VRAM porque se mapea desde disco.
- GPU de 12 GB: IQ2_XXS cabe a 16k y 32k; IQ2_XS cabe a 16k y requiere 16 GB para 32k.
- GPU de 16 GB: IQ2_XS a 32k con margen.
- GPU de consumo: si, en tarjetas de 12 GB y 16 GB; el autor midio en Colab CUDA, no en las tarjetas finales.
- Despliegue: llama.cpp con la opcion `--ple` para el fichero engram; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| barozp/Qwen4-31B-A3B-Pruned-Uncensored-GGUF | 30,99 B (218 expertos) | 16k-32k segun VRAM | IQ2_XXS, IQ2_XS | Apache 2.0 | Abliterado, con engram |
| barozp/Qwen4-31B-A3B-Pruned-GGUF | 30,99 B (218 expertos) | 16k-32k segun VRAM | IQ2_XXS, IQ2_XS | Apache 2.0 | Estandar, sin abliteration |
| barozp/Qwen4-29B-A3B-Pruned-Uncensored-GGUF | 29 B (205 expertos) | 16k-32k | IQ1_M | Apache 2.0 | Para 10 GB; MMLU-Pro -2,13 vs estandar |
| barozp/Qwen4-33B-A3B-Pruned-Uncensored-GGUF | 33 B (230 expertos) | 16k-32k | IQ2_XXS, IQ2_XS | Apache 2.0 | Para 12-16 GB |
| Qwen/Qwen4-35B-A3B (base) | 35 B (256 expertos) | no disponible | no disponible | Apache 2.0 | Modelo original sin podar |

## Limitaciones y advertencias

- Modelo abliterado: responde a peticiones que el original rechazaria, incluidas peticiones de contenido danino, ilegal o peligroso; no incorpora filtro de seguridad propio.
- Los recuentos de rechazos miden la frecuencia con que el modelo declina, no si la respuesta es correcta o segura.
- La poda elimina el 14,8 % de los expertos, lo que puede degradar capacidades no cubiertas por MMLU-Pro; el autor solo verifica que esta metrica se mantiene dentro del ruido.
- Las mediciones de VRAM se hicieron en Colab CUDA, no en las tarjetas de destino, por lo que el margen real puede variar.
- No se publican cifras de KLD frente al modelo sin podar ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).
- Idiomas soportados no disponibles; el rendimiento multilingue no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero el operador asume la responsabilidad legal del contenido generado; el autor recomienda no desplegarlo donde terceros puedan acceder sin salvaguardas.
- Requiere llama.cpp con soporte de `--ple` para el fichero engram; otros runtimes no estan documentados.
- Riesgo de alucinacion inherente al modelo base y potencialmente agravado por la cuantizacion de 2 bits; no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-Uncensored-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version estandar sin abliteration: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-GGUF
- Version uncensored con 205 expertos: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-Uncensored-GGUF
- Version uncensored con 230 expertos: https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-Uncensored-GGUF
- LoRA de eliminacion de rechazos: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Cuantizaciones de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
