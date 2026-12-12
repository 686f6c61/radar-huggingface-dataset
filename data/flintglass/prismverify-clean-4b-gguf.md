# flintglass/PrismVerify-Clean-4B-GGUF

## Resumen

PrismVerify-Clean-4B-GGUF es la distribucion en formato GGUF del modelo PrismVerify-Clean-4B, un verificador de RAG (retrieval-augmented generation) desarrollado por Flintglass Labs. El modelo esta disenado especificamente para detectar alucinaciones y evaluar la fundamentacion (groundedness) de respuestas generadas frente a un contexto de referencia, tarea conocida como verificacion de pares contrafactuales. Se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo parte de una base Qwen3.5-4B (segun la model card) y ha sido afinado sobre el corpus propietario PrismVerify-Clean-Corpus, con un entrenamiento orientado a un modo de razonamiento "Reason-First" que emite JSON estructurado. Con 4.205.751.296 parametros totales, se posiciona en la gama de modelos pequenos desplegables en hardware de consumo, y su interes actual radica en ofrecer una alternativa ligera y de codigo abierto a verificadores propietarios para pipelines de RAG en produccion.

La version GGUF incluye tres cuantizaciones (Q4_K_M, Q5_K_M y Q8_0) para su uso con llama.cpp. Segun los datos del autor, el modelo supera a su base identica en precision por pares (+5,00 puntos) reduciendo a la mitad los tokens generados por respuesta, lo que lo hace especialmente atractivo para verificacion a gran escala con coste computacional contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF); BF16 en el modelo base |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 4.200 millones de parametros, construido sobre Qwen3.5-4B. La model card no detalla la composicion exacta del dataset de entrenamiento ni el numero de tokens utilizados, pero si indica que se entreno sobre el corpus flintglass/PrismVerify-Clean-Corpus, disenado para verificacion de fundamentacion en RAG. El autor declara explicitamente que el corpus excluye datos de RAGTruth, HaluEval, Yelp y MS MARCO, lo que sugiere un esfuerzo por evitar contaminacion con benchmarks publicos de alucinacion.

El checkpoint seleccionado corresponde a la epoca 2, elegido estrictamente sobre validacion (n=800 claims / 400 pares, precision por pares en validacion del 96,25%). La innovacion principal es el modo "Reason-First": el modelo genera un razonamiento estructurado en JSON antes de emitir el veredicto, con decodificacion greedy (temperature=0.0, max_tokens=384) y sin modo thinking habilitado. No se especifica si hubo RLHF o DPO; la model card solo menciona el ajuste supervisado sobre el corpus.

## Capacidades

- Verificacion de fundamentacion (groundedness): evalua si una afirmacion esta respaldada por un contexto dado.
- Deteccion de alucinaciones en respuestas generadas por LLM.
- Clasificacion de tres clases (segun la metrica "3-Class Acc" reportada).
- Comparacion por pares contrafactuales: decide cual de dos afirmaciones esta mejor fundamentada.
- Razonamiento estructurado en formato JSON ("Reason-First"), con salida valida en el 100% de los casos evaluados.
- Manejo de preguntas financieras con contenido numerico (subconjunto financial_numerical_qa).
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Idioma: unicamente ingles.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Verificacion de respuestas en pipelines RAG: tras recuperar documentos y generar una respuesta, el modelo comprueba si cada afirmacion esta respaldada por el contexto recuperado, filtrando alucinaciones antes de mostrar la respuesta al usuario.
- Moderacion de contenido generado: integrado como paso de validacion en un sistema de publicacion automatica, marca respuestas no fundamentadas para revision humana.
- Evaluacion de calidad de datasets sinteticos: dado un par (contexto, afirmacion), el modelo clasifica si la afirmacion es fiel al contexto, util para curar corpus de entrenamiento.
- Auditoria de respuestas financieras: el subconjunto FinQA del benchmark muestra capacidad para verificar afirmaciones numericas, util en asistentes financieros donde un dato erroneo es critico.
- Deteccion de alucinaciones en produccion con llama.cpp: al estar en GGUF y caber en GPU de consumo, puede desplegarse como servicio de verificacion de bajo coste junto al generador principal.
- Comparacion A/B de respuestas: el modo de pares contrafactuales permite elegir entre dos respuestas candidatas la mejor fundamentada, util en sistemas de ranking o evaluacion automatica.
- Filtrado previo en ingesta de datos: verificar que resumenes o extracciones de documentos largos se mantienen fieles al original antes de indexarlos.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el modelo BF16 sin cuantizar (n=1000 claims / 500 pares contrafactuales, decodificacion greedy identica):

| Modelo | Pairwise Acc | Halluc F1 | FPR | 3-Class Acc | FinQA Pairwise | FinQA FPR | JSON valido | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-4B (base) | 92,00% | 95,88% | 1,00% | 93,80% | 90,43% | 1,91% | 100,00% | 96,3 |
| PrismVerify-Clean-4B | 97,00% | 98,49% | 0,80% | 98,20% | 95,69% | 1,44% | 100,00% | 48,9 |

Referencias externas (OpenRouter API, n=1000):

| Modelo | Pairwise Acc | Halluc F1 | FPR | 3-Class Acc |
|---|---:|---:|---:|---:|
| GPT-OSS-120B | 98,40% | 99,20% | 1,20% | 98,90% |
| Qwen3.6-35B-A3B | 97,20% | 98,60% | 1,40% | 98,30% |
| Gemma-4-31B-IT | 97,00% | 98,49% | 1,00% | 97,00% |
| Qwen3.8-27B | 96,40% | 98,20% | 2,00% | 97,70% |
| DeepSeek-V3.2 | 88,20% | 93,74% | 1,80% | 90,90% |

Nota: los resultados de las cuantizaciones GGUF no se han medido; el autor indica que las cifras corresponden al modelo BF16 antes de cuantizar, y que Q4_K_M paso una prueba de humo con llama-cli.

## Requisitos de hardware

- VRAM estimada: Q4_K_M en torno a 2,5-3 GB; Q5_K_M en torno a 3-3,5 GB; Q8_0 en torno a 4,5-5 GB (estimacion segun 4.200 millones de parametros; el autor no publica cifras exactas).
- GPU de consumo: cabe holgadamente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares; tambien en GPUs con 6-8 GB usando Q4_K_M.
- GPU de datacenter: A100, H100 y L40S sin problema; permite alta concurrencia con batching.
- Despliegue: llama.cpp (llama-cli, llama-server), Ollama, y servidores compatibles con la API de endpoints (tag endpoints_compatible). vLLM y TGI requeririan conversion a safetensors o soporte GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo genera una media de 48,9 tokens por respuesta, lo que reduce el coste frente a su base (96,3 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pairwise Acc (reportado) | Licencia | Formato |
|---|---|---:|---:|---|---|
| PrismVerify-Clean-4B | 4,2 B | no disponible | 97,00% | Apache-2.0 | GGUF / safetensors |
| Qwen3.5-4B (base) | ~4 B | no disponible | 92,00% | no disponible | safetensors |
| Qwen3.6-35B-A3B | 35 B (MoE) | no disponible | 97,20% | no disponible | API |
| Gemma-4-31B-IT | 31 B | no disponible | 97,00% | no disponible | API |
| DeepSeek-V3.2 | no disponible | no disponible | 88,20% | no disponible | API |

PrismVerify-Clean-4B iguala o supera en precision por pares a modelos de 27-35 B en la tarea especifica de verificacion, con un orden de magnitud menos de parametros y licencia permisiva.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Entrenado para una tarea muy concreta (verificacion de fundamentacion); su rendimiento como generador general no esta evaluado y probablemente sea limitado.
- Los benchmarks son autodeclarados por el autor y no han sido replicados de forma independiente; el corpus de evaluacion es propietario.
- Las cifras corresponden al modelo BF16; no hay mediciones publicadas de las cuantizaciones GGUF, que pueden degradar ligeramente la precision.
- Riesgo de alucinacion residual: aunque el FPR reportado es bajo (0,80%), el modelo puede clasificar incorrectamente afirmaciones ambiguas o contextos contradictorios.
- No se documentan sesgos especificos, pero al derivar de Qwen3.5-4B puede heredar sesgos de su base.
- No hay informacion sobre longitud de contexto maxima; conviene validar el comportamiento con contextos largos antes de usarlo en produccion.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismVerify-Clean-4B-GGUF
- Modelo base BF16: https://huggingface.co/flintglass/PrismVerify-Clean-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismVerify-Clean-Corpus
- Modelo base original (Qwen3.5-4B): https://huggingface.co/Qwen/Qwen3.5-4B
