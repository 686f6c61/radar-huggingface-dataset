# nativ-community/medgemma-2-E4B-it-4bit

## Resumen

MedGemma 2 E4B es un modelo multimodal de Google especializado en el ambito sanitario, construido sobre la arquitectura Gemma 4 y disenado para combinar comprension de texto medico, imagenes clinicas (informes, recetas, radiografias) y audio de dictado facultativo. Esta ficha describe la version cuantizada a 4 bits publicada por la comunidad nativ-community, empaquetada en formato MLX para su ejecucion local en Apple Silicon. El checkpoint mantiene los codificadores de vision y audio, las proyecciones multimodales y los parametros no cuantizables en coma flotante original, mientras que las capas del transformer se almacenan con cuantizacion afin de 4 bits y tamano de grupo 64.

Google reporta aproximadamente 8.000 millones de parametros totales (incluyendo embeddings por capa) y 4.500 millones de parametros efectivos para la variante densa E4B; el recuento real de tensores en safetensors de este repositorio es de 7.941.100.874 parametros. La configuracion de contexto alcanza los 131.072 tokens compartidos entre entrada y salida, con validacion reportada por Google hasta 128K tokens en ambas variantes. La relevancia actual reside en que permite desplegar un modelo medico multimodal con razonamiento y tool calling nativo en un portatil Mac, sin depender de infraestructura cloud, lo que facilita prototipado y evaluacion local de aplicaciones de salud.

El modelo se distribuye bajo la licencia Health AI Developer Foundations de Google, con terminos especificos y una politica de usos prohibidos, y esta pensado como punto de partida para desarrollo de aplicaciones, no como herramienta de diagnostico o manejo clinico directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Gemma 4 (codificadores de vision y audio + proyecciones multimodales + decoder de texto) |
| Parametros totales | 7.941.100.874 (segun safetensors); Google reporta ~8B incluyendo embeddings por capa |
| Parametros activos | 4.500 millones efectivos (variante densa E4B, no MoE) |
| Longitud de contexto | 131.072 tokens compartidos entre entrada y salida; validacion reportada hasta 128K |
| Tipos de cuantizacion | Afin de 4 bits con tamano de grupo 64; codificadores y parametros no cuantizables en coma flotante original |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (con politica de usos prohibidos) |
| Formato de pesos | safetensors (MLX), tamano del repo 5,2 GB, almacenamiento de pesos 5,16 GB |
| Entradas | Texto, imagenes, video y audio |
| Salida | Texto |
| Libreria | mlx, mlx-vlm |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno de Gemma 4 en configuracion multimodal: un decoder de texto transformer combinado con un codificador de vision y un codificador de audio, conectados mediante proyecciones multimodales. La variante E4B es densa (no Mixture of Experts) con aproximadamente 8.000 millones de parametros totales, de los cuales 4.500 millones se consideran efectivos. La cuantizacion aplicada en este checkpoint es afin de 4 bits con tamano de grupo 64, afectando unicamente a las capas del transformer; los codificadores de vision y audio, las proyecciones multimodales y los parametros no cuantizables conservan su precision original en coma flotante.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card menciona capacidades de razonamiento (activables con la bandera `--enable-thinking`, que emite etiquetas think) y tool calling nativo, lo que sugiere etapas de post-entrenamiento orientadas a instrucciones y uso de herramientas, aunque sin cifras concretas. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento clinico sobre contenido medico, activable mediante etiquetas think.
- Comprension de imagenes: extraccion de campos de informes de laboratorio, recetas y documentos clinicos.
- Comprension de video como entrada multimodal.
- Transcripcion y procesamiento de audio de dictado medico.
- Tool calling / function calling nativo, con conexion a herramientas externas.
- Integracion con flujos FHIR, recuperacion SQL y ejecucion de Python para razonamiento multi-paso.
- Preguntas y respuestas fundamentadas en referencias proporcionadas por el usuario.
- Resumen de historiales clinicos.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion estructurada de informes de laboratorio: el modelo recibe una imagen del informe y devuelve JSON con nombres de pruebas, resultados, unidades y rangos de referencia, dejando campos ausentes como null. Adecuado por su comprension de imagen y salida de texto estructurada.
- Procesamiento de recetas medicas: lectura de imagenes de prescripciones para extraer farmacos, dosis y pautas, con contexto de 131K tokens que permite procesar lotes de documentos en una misma sesion.
- Resumen de historiales clinicos: ingestion de texto largo de historia clinica electronica y generacion de resumenes, aprovechando la ventana de contexto extendida.
- Dictado medico a texto: uso del modo audio para transcribir notas de voz de facultativos en entornos de documentacion clinica local.
- Asistente de preguntas sobre literatura medica: consultas fundamentadas en referencias que el usuario aporta en el prompt, reduciendo dependencia de conocimiento parametrico.
- Agente de consulta a FHIR: conexion de herramientas externas para consultar recursos FHIR y sintetizar respuestas en lenguaje natural.
- Automatizacion de analisis de datos clinicos: uso de tool calling para ejecutar Python o SQL sobre conjuntos de datos y razonar sobre los resultados.
- Prototipado local en Apple Silicon: desarrollo y evaluacion de aplicaciones de salud en un Mac sin infraestructura cloud, gracias al formato MLX de 5,16 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el export fue verificado para carga e inferencia basica, pero que esas comprobaciones no miden precision clinica y que la cuantizacion puede afectar a las salidas. Para evaluaciones upstream se remite a la model card original de Google.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pesos en 5,16 GB; la memoria en tiempo de ejecucion incluye ademas la cache de conversacion y buffers de trabajo, por lo que conviene reservar margen adicional, especialmente con contextos largos.
- Plataforma objetivo: Apple Silicon (MLX); no esta pensado para GPU NVIDIA en este formato.
- GPU recomendadas: no disponible para CUDA; en Apple Silicon se ejecuta sobre memoria unificada de los chips de la familia M.
- Cabe en equipos consumer Apple con memoria unificada suficiente (16 GB o mas recomendable para contextos moderados); no se especifican modelos concretos de chip en la informacion.
- Opciones de despliegue: MLX-VLM (`python -m mlx_vlm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.
- Parametros de muestreo recomendados por Google: temperature 1.0, top-p 0.95, top-k 64; usar `--enable-thinking` para razonamiento y ampliar `--max-tokens` en consecuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| nativ-community/medgemma-2-E4B-it-4bit | 7,94B totales / 4,5B efectivos | 131.072 | Texto, imagen, video, audio | health-ai-developer-foundations | safetensors MLX 4-bit |
| google/medgemma-2-E4B-it (base) | ~8B totales / 4,5B efectivos | 131.072 | Texto, imagen, video, audio | health-ai-developer-foundations | safetensors (precision original) |
| Otras variantes MLX de MedGemma 2 de nativ-community | no disponible | no disponible | no disponible | health-ai-developer-foundations | MLX |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo con modelos de la misma categoria. La comparativa se limita a parametros, contexto, modalidades y licencia.

## Limitaciones y advertencias

- Las salidas requieren verificacion independiente y no estan destinadas a guiar directamente diagnostico, tratamiento o manejo de pacientes.
- La cuantizacion a 4 bits puede degradar la calidad de las salidas respecto al modelo original en precision completa.
- Las comprobaciones realizadas por el autor del export solo cubren carga e inferencia basica, no precision clinica.
- Licencia Health AI Developer Foundations con politica de usos prohibidos; es necesario revisar los terminos y la politica antes de cualquier uso comercial o clinico.
- Riesgo de alucinacion inherente a modelos generativos, especialmente critico en contexto medico.
- Idiomas soportados no documentados en la informacion disponible.
- Limitado al ecosistema MLX/Apple Silicon; no hay soporte documentado para CUDA u otros backends en este checkpoint.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El contexto de 131K tokens se comparte entre entrada y salida, por lo que prompts largos reducen el espacio disponible para la respuesta.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/nativ-community/medgemma-2-E4B-it-4bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Coleccion de variantes MLX: https://huggingface.co/collections/nativ-community/medgemma-2-6b109993dd8c23dab2f42774
- MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Nativ: https://runnativ.ai/
