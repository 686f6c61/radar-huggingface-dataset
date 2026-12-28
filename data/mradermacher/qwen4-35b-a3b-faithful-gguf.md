# mradermacher/Qwen4-35B-A3B-Faithful-GGUF

## Resumen
Qwen4-35B-A3B-Faithful-GGUF es una coleccion de cuantizaciones GGUF del modelo base abacusai/Qwen4-35B-A3B-Faithful, publicada por mradermacher (nethype GmbH) el 25 de diciembre de 2026. El modelo original sigue una arquitectura MoE (mixture of experts) con una nomenclatura que sugiere aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, aunque los metadatos del Hub informan de 56.376.690.560 parametros en los pesos completos.

El modelo esta orientado a tareas de resumen con enfasis en fidelidad y reduccion de alucinaciones, segun los tags de la model card (summarization, faithfulness, hallucination). Se distribuye bajo licencia Apache 2.0 y el repositorio stir-de cuantizaciones estaticas de solo texto y multimodales (ficheros mmproj) en una amplia gama de precisiones, desde Q2_K hasta Q8_0.

La relevancia de esta ficha radica en que permite ejecutar en local y con hardware moderado un modelo MoE de gran tamano disenado especificamente para evaluacion y produccion de resumenes fieles, un nicho donde las alucinaciones son criticas. El repositorio ocupa 413 GB en total por incluir todas las variantes de cuantizacion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer inferido por nomenclatura y tag moe |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (nombre del modelo indica ~35B) |
| Parametros activos | ~3B inferidos por nomenclatura A3B; no confirmado en metadatos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ingles (tag language: en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (derivado del original en formato HF/transformers) |

## Arquitectura y entrenamiento
El modelo base abacusai/Qwen4-35B-A3B-Faithful emplea una arquitectura MoE, como indican los tags qwen4 y moe, con una nomenclatura que apunta a ~35B parametros totales y ~3B activos por token. Esta configuracion reduce el coste computacional por token frente a un modelo denso del mismo tamano y permite que las cuantizaciones GGUF resulten razonablemente ejecutables en GPUs de consumo, a pesar del gran numero total de parametros.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni sobreinnovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). Los tags faithfulness y hallucination sugieren que el modelo fue afinado para priorizar la fidelidad del resumen respecto a la fuente, pero no se aportan detalles del metodo de ajuste. El repositorio incluye ademas ficheros mmproj, lo que indica capacidades multimodales (vision) en el modelo base.

## Capacidades
- Generacion de texto conversacional en ingles, pipeline declarado como summarization.
- Resumen de documentos con enfasis en fidelidad a la fuente y mitigacion de alucinaciones.
- Capacidad multimodal (vision) inferida por la presencia de ficheros mmproj-Q8_0 y mmproj-f16.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multiples niveles de cuantizacion para equilibrar calidad y recursos.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso
- Resumen de informes tecnicos y legales: el modelo prioriza la fidelidad, por lo que se puede usar para condensar contratos o documentacion donde cada afirmacion debe estar respaldada por el texto fuente.
- Verificacion de resumenes en pipelines de cumplimiento: integrar el modelo para generar resumenes auditables de comunicaciones internas, reduciendo el riesgo de alucinaciones en entornos regulados.
- Despliegue local en estaciones de trabajo: usar Q4_K_M (36,7 GB) o Q5_K_M (41,6 GB) en una GPU de 48 GB o en CPU con llama.cpp para procesar documentacion sensible sin salir de la infraestructura.
- Analisis de documentos con imagenes: aprovechando los ficheros mmproj, resumir capturas, escaneos o diagramas junto a texto en procesos de revision documental.
- Preliminar de investigacion: generar resumenes de articulos tecnicos en ingles para consumo interno en equipos de desarrollo.
- Servicio de resumen via API: desplegar el modelo original (no GGUF) con vLLM o TGI y exponer endpoints compatibles con OpenAI si se necesita throughput y concurrencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada segun cuantizacion: Q2_K ~25,7 GB; Q3_K_M ~29,6 GB; IQ4_XS ~31,8 GB; Q4_K_M ~36,7 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. Anadir ~0,7-1,0 GB si se usa el suplemento multimodal mmproj.
- GPU recomendadas: A100 80GB, H100 80GB o L40S 48GB para las cuantizaciones mas altas; RTX 4090 (24 GB) solo cubre parcialmente con Q2_K o descarga a memoria del sistema.
- Cabe en GPU de consumo: tecnicamente con Q2_K en GPUs de 24 GB si se permite offload parcial, pero con merma de calidad.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para el modelo original en formato HF/transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| Qwen4-35B-A3B-Faithful (este) | ~35B totales / ~3B activos (segun nomenclatura) | no disponible | Apache 2.0 | HF + GGUF (multiples cuantizaciones) |
| abacusai/Qwen4-35B-A3B-Faithful (base) | mismo modelo original | no disponible | Apache 2.0 | HF |
| Otros modelos de resumen fiel de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes sobre alternativas comparables para realizar una comparativa cuantitativa.

## Limitaciones y advertencias
- El modelo esta declarado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Existe riesgo de alucinacion residual, especialmente con cuantizaciones agresivas (Q2_K, Q3_K_S), que degradan la calidad.
- No se han publicado benchmarks que confirmen el nivel de fidelidad cuantificado; la afirmacion "faithful" proviene del nombre y los tags del autor.
- La arquitectura MoE y el elevado numero total de parametros implican una huella de memoria considerable incluso en formatos GGUF (minimo ~25,7 GB).
- Los ficheros multimodales mmproj deben usarse junto a la cuantizacion adecuada; no se detalla compatibilidad con todos los frontales.
- Licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribucion deben respetarse.
- Falta de informacion sobre contexto maximo, implicaciones de seguridad y comportamiento en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Faithful-GGUF
- Modelo base: https://huggingface.co/abacusai/Qwen4-35B-A3B-Faithful
- Cuantizaciones con imatrix (i1): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Faithful-i1-GGUF
- Pagina de resumen de descargas: https://hf.tst.eu/model#Qwen4-35B-A3B-Faithful-GGUF
- Guia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
