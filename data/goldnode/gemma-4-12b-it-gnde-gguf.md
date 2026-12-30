# goldnode/gemma-4-12B-it-gnde-GGUF

## Resumen

goldnode/gemma-4-12B-it-gnde-GGUF es una recopilación de cuantizaciones GGUF del modelo google/gemma-4-12B-it, publicada por el usuario goldnode. El modelo base es un transformer de 12.000 millones de parámetros (11.907.350.576 según los metadatos del Hub) desarrollado por Google, orientado a generación de texto conversacional e instrucciones.

La aportación diferencial de esta publicación no es el modelo en sí, sino el método de cuantización: en lugar de aplicar las reglas fijas estándar de llama.cpp, el autor elige el formato de cada tensor mediante medición (con una importance matrix, imatrix), de modo que cada archivo ocupa lo mismo o menos que la cuantización estándar equivalente pero queda más cerca del modelo original en divergencia KL y en coincidencia del siguiente token.

Es relevante ahora porque permite ejecutar un modelo de 12B en GPUs consumer de 8 y 10 GB con contexto de 8k, con archivos de 6,03 GB (Q3_K_M) y 7,38 GB (Q4_K_M), y con métricas publicadas de fidelidad frente al modelo de precisión completa y frente a las cuantizaciones estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-12B-it); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 11.907.350.576 (11,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; las mediciones de VRAM se hacen a 8k de contexto |
| Tipos de cuantizacion | Q3_K_M (6,03 GB) y Q4_K_M (7,38 GB), con mezcla de formatos por tensor decidida por medicion; archivos IQ4_XS, Q4_K, Q5_K, Q6_K y K/V por bloques segun la receta publicada |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (libreria gguf) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-12B-it, un transformer de 12B parámetros de Google, ajustado para seguir instrucciones (sufijo "it") y con etiqueta de pipeline text-generation. La model card de esta publicacion no detalla la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se han proporcionado aqui.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: el autor construye una importance matrix (incluida en el repo como gemma-4-12B-it-gnde.imatrix.gguf) y decide, bloque a bloque y tensor a tensor, que formato GGUF (IQ4_XS por defecto, con Q4_K, Q5_K y Q6_K en proyecciones seleccionadas de q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj) recibe cada matriz. El resultado se mide contra el modelo de precision completa sobre 120 conversaciones propias con ventanas de 512 tokens. Las metricas publicadas son: para gnde Q3_K_M, una divergencia KL media de 0,410 y 83,3% de coincidencia en el siguiente token, frente a 0,533 y 81,6% de la Q3_K_M estandar; para gnde Q4_K_M, 0,224 y 88,8%, frente a 0,283 y 87,8% de la Q4_K_M estandar. Las cuantizaciones estandar se generaron con los mismos pesos y la misma matriz.

## Capacidades

- Generacion de texto conversacional multi-turno en formato instrucciones (etiqueta conversational).
- Razonamiento y resolución de tareas de texto general; no hay benchmarks publicados en la informacion disponible que cuantifiquen estas capacidades.
- Codigo y matematicas: capacidad heredada del modelo base; sin datos especificos en la informacion proporcionada.
- Soporte de integracion con endpoints compatibles, segun la etiqueta endpoints_compatible del Hub.
- Ejecucion en llama.cpp, LM Studio, Ollama y tensrun, con API de servidor (llama-server) y chat CLI.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo de razonamiento): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en un portátil o sobremesa con GPU de 8 GB: el archivo Q3_K_M (6,03 GB) deja unos 6,5 GB de VRAM en uso a contexto de 8k y rinde 62 tokens/s en una RTX 5060 Ti bajo llama.cpp, lo que permite dialogo interactivo fluido sin depender de la nube.
- Despliegue en GPU de 10 GB con mayor fidelidad: el Q4_K_M (7,38 GB) ofrece un 88,8% de coincidencia en el siguiente token frente al modelo original y 52 tokens/s, adecuado para tareas de redaccion asistida donde la calidad de cada token importa mas que la velocidad.
- Servidor de inferencia en red local: mediante llama-server con la opcion -hf o descargando el GGUF, el modelo se expone como endpoint compatible con clientes OpenAI, util para integrar en aplicaciones internas sin salida a internet.
- Prototipado de pipelines de agentes en una sola GPU: con la cabecera de 8k de contexto en memoria, se pueden encadenar conversaciones con historial largo y llamadas a herramientas definidas por el cliente en un entorno controlado.
- Evaluacion comparativa de tecnicas de cuantizacion: el repo incluye la imatrix y la receta de mezcla por bloques, de modo que un equipo puede reproducir la cuantizacion con tenspile y comparar la divergencia KL y la coincidencia del siguiente token frente a Q3_K_M y Q4_K_M estandar.
- Ejecucion en CPU como alternativa sin GPU: la model card indica rendimientos de referencia de la familia (por ejemplo, 14 a 19 tokens/s en un procesador de 8 nucleos para los modelos pequenos E2B/E4B); el 12B en CPU no tiene cifras publicadas, pero el formato GGUF permite cargarlo con llama.cpp sin GPU.
- Generacion de contenido offline en entornos aislados: al ser un archivo local con licencia Apache 2.0, encaja en flujos con requisitos de no exfiltracion de datos donde no se puede llamar a un API externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Si se publican metricas de fidelidad de la cuantizacion frente al modelo de precision completa:

| Archivo | Tamano | Divergencia KL media | Coincidencia siguiente token | Comparado con | Tamano estandar | KL media estandar | Coincidencia estandar |
|---|---|---|---|---|---|---|---|
| gnde Q3_K_M | 6,03 GB | 0,410 | 83,3% | Q3_K_M estandar | 6,09 GB | 0,533 | 81,6% |
| gnde Q4_K_M | 7,38 GB | 0,224 | 88,8% | Q4_K_M estandar | 7,38 GB | 0,283 | 87,8% |

Mediciones de velocidad publicadas (llama.cpp, RTX 5060 Ti 16 GB, Linux):

| Archivo | Tokens/s | VRAM a contexto 8k (llama.cpp / tensrun) |
|---|---|---|
| gnde Q3_K_M | 62 | 6,5 GB (tensrun 6,7 GB) |
| gnde Q4_K_M | 52 | 7,7 GB (tensrun 7,9 GB) |

Las mediciones de fidelidad se hicieron sobre 120 conversaciones propias del modelo, con ventanas de 512 tokens.

## Requisitos de hardware

- VRAM estimada a contexto de 8k: 6,5 GB para Q3_K_M y 7,7 GB para Q4_K_M (7,9 GB con tensrun).
- GPU recomendadas segun la model card: 8 GB para Q3_K_M y 10 GB para Q4_K_M, con aproximadamente 1 GB libre para el escritorio.
- Cabe en GPUs consumer: si, en tarjetas de 8 GB (Q3_K_M) y de 10 GB o superiores (Q4_K_M); las cifras de velocidad se midieron en una RTX 5060 Ti de 16 GB.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama, tensrun; cualquier programa que lea GGUF.
- Comandos indicados por el autor: ollama run hf.co/goldnode/gemma-4-12B-it-gnde-GGUF:Q4_K_M; llama-server -hf goldnode/gemma-4-12B-it-gnde-GGUF:Q4_K_M; tensrun chat -m goldnode/gemma-4-12B-it-gnde-GGUF:Q4_K_M --download.
- Latencia y throughput: 62 tokens/s (Q3_K_M) y 52 tokens/s (Q4_K_M) en RTX 5060 Ti 16 GB con llama.cpp.
- Nota de seleccion: los programas eligen Q4_K_M cuando no se indica etiqueta, por lo que en una GPU de 8 GB hay que pedir explicitamente :Q3_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Rendimiento |
|---|---|---|---|---|---|
| goldnode/gemma-4-12B-it-gnde-GGUF (Q4_K_M) | 11,9B | No disponible (medido a 8k) | GGUF, Q3_K_M y Q4_K_M | Apache 2.0 | KL 0,224; 88,8% siguiente token; 52 tok/s en RTX 5060 Ti |
| google/gemma-4-12B-it (precision completa) | 11,9B | No disponible | Safetensors (modelo base) | Apache 2.0 | Referencia de fidelidad |
| goldnode/gemma-4-26B-A4B-it-gnde-GGUF | 26B (MoE, 4B activos segun el nombre) | No disponible | GGUF, IQ3_XXS a Q4_K_M | Apache 2.0 | Recomendado por el autor para GPU de 12 a 24 GB |
| goldnode/gemma-4-E4B-it-gnde-GGUF | No disponible | No disponible | GGUF, IQ3_XXS y Q4_K_M | Apache 2.0 | Mas rapido que el 12B, menos capaz; para GPU de 4 a 6 GB |

No hay datos de benchmarks de calidad para ninguno de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a tamano, requisitos y metricas de cuantizacion.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; el modelo base de Google puede arrastrar sesgos de su dataset de entrenamiento no descrito aqui.
- Riesgo de alucinacion: no cuantificado; al tratarse de un modelo it de 12B con cuantizacion Q3/Q4, la fidelidad frente al original es del 83,3% y el 88,8% en el siguiente token, no del 100%.
- Limitaciones de contexto o idioma: no se indican los idiomas soportados ni la longitud maxima de contexto del modelo base; las mediciones de VRAM solo cubren 8k.
- Licencia: Apache 2.0 declarada en el repositorio, con enlace a la licencia de Gemma 4 de Google. Antes de uso comercial conviene revisar ese enlace, ya que los terminos de Gemma pueden anadir condiciones adicionales.
- Caveats de produccion: los programas que no especifican etiqueta cargan Q4_K_M, lo que puede desbordar GPUs de 8 GB; el uso de Q3_K_M implica una perdida mayor de fidelidad (KL 0,410, coincidencia 83,3%); no hay datos de rendimiento en vLLM ni TGI, solo llama.cpp y tensrun; el repositorio no publica archivos de alta precision (Q8_0, Q6_K) ni cuantizaciones alternativas.
- El proceso de cuantizacion del autor tarda tiempo por modelo, de modo que no todos los tamanos estan publicados, y solo se suben los que mejoran respecto al estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/gemma-4-12B-it-gnde-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio tensrun: https://github.com/goldnode/tensrun
- Repositorio tenspile: https://github.com/tenslib/tenspile-python
- GGUF E2B: https://huggingface.co/goldnode/gemma-4-E2B-it-gnde-GGUF
- GGUF E4B: https://huggingface.co/goldnode/gemma-4-E4B-it-gnde-GGUF
- GGUF 26B-A4B: https://huggingface.co/goldnode/gemma-4-26B-A4B-it-gnde-GGUF
