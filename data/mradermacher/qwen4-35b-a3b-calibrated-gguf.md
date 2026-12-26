# mradermacher/Qwen4-35B-A3B-calibrated-GGUF

## Resumen

Qwen4-35B-A3B-calibrated-GGUF es la coleccion de cuantizaciones estaticas en formato GGUF del modelo abacusai/Qwen4-35B-A3B-calibrated, publicada por mradermacher el 23 de diciembre de 2026. El modelo base es un transformer de tipo mixture-of-experts (MoE) de la familia Qwen4, con 35B de parametros totales y aproximadamente 3B activos por token, segun indica el nombre del checkpoint. El repositorio de metadatos del Hub declara 56.376.690.560 parametros en los pesos completos, lo que sugiere que el checkpoint base incluye componentes adicionales (posiblemente vision, dado que se distribuyen ficheros mmproj).

El motivo de esta publicacion es ofrecer versiones ligeras y ejecutables en llama.cpp y derivados, desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB), incluyendo ficheros multimodales mmproj en f16 y Q8_0. El modelo calibrado apunta explicitamente a reducir alucinaciones mediante tecnicas de calibracion, como indican las etiquetas "hallucination" y "calibration" de la model card.

Es relevante para desarrolladores que necesitan desplegar un MoE de gran tamano en hardware modesto aprovechando la activacion dispersa, y para equipos interesados en evaluar el efecto de la calibracion sobre la tasa de alucinacion. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture-of-experts (MoE), segun etiquetas del repositorio |
| Parametros totales | 35B (denominacion del checkpoint); 56.376.690.560 en metadatos del Hub |
| Parametros activos | Aproximadamente 3B (denominacion "A3B") |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; variantes ponderadas/imatrix en repositorio i1-GGUF; mmproj f16 y Q8_0 |
| Idiomas soportados | Ingles (segun metadatos; no disponible en detalle) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura mixture-of-experts de la familia Qwen4, con 35B de parametros totales y aproximadamente 3B activos, lo que reduce el coste de inferencia respecto a un modelo denso equivalente. La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

La particularidad del checkpoint es la calibracion orientada a reducir alucinaciones (etiquetas "calibration" y "dial"), aplicada por el equipo de abacusai antes de la cuantizacion. La publicacion de mradermacher se limita a generar cuantizaciones estaticas GGUF del checkpoint base, con una variante adicional de cuantizaciones ponderadas mediante imatrix. No se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y generacion de codigo presuntos por la naturaleza del modelo base Qwen4, aunque no se detallan en la model card.
- Capacidades multimodales: el repositorio incluye ficheros mmproj (f16 y Q8_0) como complemento multimodal, lo que indica soporte de entrada de imagenes en llama.cpp.
- Modo conversacional, segun la etiqueta "conversational".
- Reduccion de alucinaciones mediante calibracion, segun la denominacion y etiquetas del modelo.

## Casos de uso

- Despliegue en servidores de gama media: con una cuantizacion Q4_K_M de 36,7 GB y solo aproximadamente 3B de parametros activos, el modelo puede ejecutarse en una GPU de 48 GB o en dos GPUs consumer con intercambio de capas, manteniendo un throughput alto gracias a la activacion dispersa.
- Asistentes conversacionales en ingles con requisitos de fiabilidad: la calibracion orientada a reducir alucinaciones es adecuada para dominios donde las respuestas inventadas tienen coste alto, como documentacion tecnica interna.
- Inferencia multimodal local: los ficheros mmproj permiten procesar imagenes junto con texto en llama.cpp, por ejemplo para descripcion de capturas o extraccion de informacion de documentos escaneados.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 niveles de cuantizacion estaticos, mas variantes imatrix, lo que facilita medir el impacto de la cuantizacion en tareas de razonamiento y alucinacion.
- Prototipado offline en portatiles: Q2_K (25,7 GB) o IQ4_XS (31,8 GB) pueden cargarse en equipos con 32-40 GB de memoria unificada (por ejemplo, Apple Silicon de gama alta) para pruebas sin conexion.
- Integracion en pipelines con endpoints compatibles: la etiqueta "endpoints_compatible" sugiere que las cuantizaciones pueden servirse mediante endpoints de inferencia tipo servidor compatible con OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K 25,7 GB; Q3_K_S 27,9 GB; Q3_K_M 29,6 GB; Q3_K_L 31,0 GB; IQ4_XS 31,8 GB; Q4_K_S 35,3 GB; Q4_K_M 36,7 GB; Q5_K_S 40,8 GB; Q5_K_M 41,6 GB; Q6_K 51,8 GB; Q8_0 60,4 GB. Anadir 0,7-1,0 GB si se usa el mmproj multimodal y margen para el contexto KV.
- GPU recomendadas: A100 40 GB o 80 GB, H100, L40S para Q4_K_M o superiores con contexto largo; para Q2_K o IQ4_XS puede bastar una RTX 6000 Ada (48 GB) o una RTX 4090 (24 GB) solo si se descargan capas parcialmente a CPU.
- Cabe en consumer GPU: no en una unica RTX 4090 de 24 GB de forma completa; si en configuraciones con memoria unificada de 32-64 GB (Apple Silicon de gama alta) para cuantizaciones bajas o medias, o en dos GPUs consumer combinadas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput: no disponible. La activacion de aproximadamente 3B parametros por token sugiere un throughput sustancialmente mayor que un denso de 35B, pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-calibrated-GGUF | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas de mradermacher |
| abacusai/Qwen4-35B-A3B-calibrated | 35B totales / ~3B activos | No disponible | Apache 2.0 | safetensors | Checkpoint base calibrado |
| mradermacher/Qwen4-35B-A3B-calibrated-i1-GGUF | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF (imatrix) | Cuantizaciones ponderadas |

No se dispone en la informacion proporcionada de datos de rendimiento ni de modelos comparables de otras familias con los que contrastar parametros y contexto.

## Limitaciones y advertencias

- El idioma principal declarado es el ingles; el rendimiento en castellano no esta documentado y puede ser deficiente.
- Aunque la calibracion busca reducir alucinaciones, no las elimina: cualquier uso en produccion debe incluir validacion de respuestas.
- No se publican datos de benchmarks ni de evaluacion de sesgos, por lo que el rendimiento real y los sesgos conocidos son no disponibles.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S, Q3_K_M, Q3_K_L) degradan la calidad; la propia model card marca Q3_K_M como "lower quality".
- Las cuantizaciones Q4_K_S y Q4_K_M son las recomendadas por el autor por velocidad y calidad.
- Robustez al prompt: al tratarse de un modelo calibrado, no se documenta su comportamiento ante instrucciones adversarias o injection.
- La licencia Apache 2.0 del repositorio de cuantizacion cubre esta publicacion, pero deben verificarse las condiciones del modelo base de abacusai antes de uso comercial.
- Los ficheros mmproj añaden complejidad de despliegue: en llama.cpp deben cargarse junto con el modelo principal y requieren soporte multimodal de la version de llama.cpp utilizada.
- El tamano del repositorio (413 GB) implica descargas parciales; los ficheros GGUF de varias decenas de GB pueden requerir particionado o descarga de ficheros individuales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-calibrated-GGUF
- Modelo base: https://huggingface.co/abacusai/Qwen4-35B-A3B-calibrated
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-calibrated-i1-GGUF
- Pagina de resumen del modelo en hf.tst.eu: https://hf.tst.eu/model#Qwen4-35B-A3B-calibrated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Pagina de peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
