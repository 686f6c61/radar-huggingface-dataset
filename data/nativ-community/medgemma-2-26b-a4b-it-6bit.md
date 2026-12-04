# nativ-community/medgemma-2-26B-A4B-it-6bit

## Resumen

MedGemma 2 26B-A4B-it-6bit es una cuantizacion en formato MLX del modelo multimodal medico MedGemma 2 26B-A4B-it de Google, publicada por la comunidad nativ-community. El modelo original esta construido sobre la arquitectura Gemma 4 y combina comprension de texto e imagenes medicas con razonamiento y tool calling nativo. Esta version concreta esta pensada para ejecutar aplicaciones de IA sanitaria de forma local en hardware Apple silicon, empaquetando los pesos en 6 bits afines con grupo de 64.

El checkpoint es una mezcla de expertos (MoE) con 25.805.936.206 parametros totales segun los safetensors y aproximadamente 3.800 millones de parametros activos por token, de acuerdo con Google. La ventana de contexto configurada es de 262.144 tokens compartidos entre entrada y salida, aunque Google valida long-context a 128K tokens. El repositorio ocupa 21,7 GB y los pesos cuantizados en disco son 21,65 GB.

Su relevancia actual radica en que permite desplegar un modelo medico multimodal de gran tamano en un Mac, sin GPU dedicada, manteniendo capacidades de extraccion de campos de informes, resumen de historiales y consulta grounded sobre referencias aportadas. La licencia es la Health AI Developer Foundations de Google, con restricciones especificas para uso sanitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (Gemma 4) con encoder de vision |
| Parametros totales | 25.805.936.206 (25,2B segun Google) |
| Parametros activos | Aproximadamente 3,8B por token |
| Longitud de contexto | 262.144 tokens configurados; validacion long-context reportada a 128K |
| Tipos de cuantizacion | Afin 6 bits, grupo de 64; routers MoE en afin 8 bits grupo 64 |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (other) |
| Formato de pesos | MLX safetensors (libreria mlx, mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos construido sobre Gemma 4, con un encoder de vision que procesa imagenes y video, proyecciones multimodales y una cabeza de lenguaje. En esta cuantizacion, el encoder de vision, las proyecciones multimodales y los parametros no cuantizables conservan sus valores originales en coma flotante, mientras que los pesos del cuerpo del modelo se almacenan en 6 bits afines con grupo de 64. Los routers de la mezcla de expertos se mantienen en 8 bits afin con grupo de 64, lo que preserva la precision del enrutamiento.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF/DPO) empleadas por Google. La model card del export unicamente indica que se realizaron comprobaciones de carga e inferencia basica, sin medir precision clinica, y que la cuantizacion puede afectar a las salidas. El modelo soporta modo de razonamiento mediante etiquetas think, activable con el flag `--enable-thinking` en MLX-VLM.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre contenido medico.
- Comprension de imagenes medicas: informes de laboratorio, recetas, documentos clinicos.
- Entrada de video ademas de texto e imagen, segun la tabla de entradas del checkpoint.
- Tool calling nativo para conectar herramientas externas como consultas FHIR, recuperacion SQL y flujos en Python.
- Razonamiento multi-paso activable mediante etiquetas think.
- Extraccion estructurada de campos (por ejemplo, salida en JSON con campos nulos para datos ausentes).
- Respuestas grounded sobre referencias proporcionadas por el usuario en el prompt.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion de campos de informes de laboratorio: a partir de una imagen de analitica, el modelo devuelve JSON con nombres de pruebas, resultados, unidades y rangos de referencia, dejando nulos los campos ausentes. Es adecuado por su comprension de imagen y su capacidad de salida estructurada.
- Resumen de historiales clinicos: con 262.144 tokens de contexto configurados, puede procesar documentos extensos y generar resumenes de antecedentes, medicacion y evolucion.
- Digitalizacion de recetas medicas: lectura de imagenes de prescripciones para extraer farmaco, dosis y pauta, integrándose en flujos de verificacion humana.
- Asistente de consulta grounded: responder preguntas sobre guias clinicas o protocolos aportados en el prompt, limitando la respuesta al material de referencia.
- Integracion con FHIR y SQL: mediante tool calling, el modelo puede orquestar consultas a registros de salud o bases de datos para recuperar datos de paciente y combinarlos con el razonamiento.
- Prototipado local en Apple silicon: desarrollo y pruebas de aplicaciones de IA sanitaria en un Mac sin GPU dedicada, gracias al formato MLX de 21,65 GB.
- Analisis de video clinico: al aceptar entrada de video, puede emplearse en revision de grabaciones de procedimientos o demostraciones formativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del export indica que las comprobaciones realizadas se limitaron a carga e inferencia basica y no miden precision clinica.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: los pesos ocupan 21,65 GB; el consumo en tiempo de ejecucion incluye ademas la cache de conversacion y buffers de trabajo, por lo que se recomienda al menos 32 GB de memoria unificada y preferiblemente 48-64 GB para contextos largos.
- Hardware objetivo: Apple silicon (chips M-series) mediante MLX; no esta pensado para GPU NVIDIA en este formato.
- Cabe en equipos consumer Apple con memoria suficiente (Mac Studio, MacBook Pro con 32 GB o mas); no es viable en GPUs consumer de 24 GB por el tamano de pesos.
- Despliegue: MLX-VLM (`python -m mlx_vlm.generate`); no aplica vLLM, llama.cpp, Ollama ni TGI para este checkpoint concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Parametros de muestreo recomendados por Google: temperature 1.0, top-p 0.95, top-k 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 26B-A4B-it-6bit (este) | 25,8B totales / ~3,8B activos | 262.144 config.; 128K validado | Health AI Developer Foundations | MLX safetensors 6 bits | Hugging Face |
| google/medgemma-2-26B-A4B-it (original) | 25,2B totales / ~3,8B activos | 262.144 config.; 128K validado | Health AI Developer Foundations | Safetensors BF16 | Hugging Face |
| Otras variantes MLX de MedGemma 2 (coleccion nativ-community) | No disponible | No disponible | Health AI Developer Foundations | MLX | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento comparado con alternativas de la misma categoria.

## Limitaciones y advertencias

- Las salidas requieren verificacion independiente y no estan destinadas a guiar directamente diagnostico, tratamiento o manejo del paciente.
- La cuantizacion a 6 bits puede degradar la calidad de las salidas respecto al modelo original en BF16.
- Las comprobaciones realizadas por el autor del export no miden precision clinica.
- Licencia Health AI Developer Foundations con politica de usos prohibidos especifica; revisar los terminos antes de cualquier uso comercial.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos generativos; especialmente critico en contexto medico.
- Idiomas soportados: no disponibles; verificar el comportamiento en castellano antes de produccion.
- El contexto configurado de 262.144 tokens no equivale a validacion efectiva; Google reporta validacion a 128K.
- Requiere hardware Apple silicon; no es portable a entornos con GPU NVIDIA en este formato.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/nativ-community/medgemma-2-26B-A4B-it-6bit
- Modelo original de Google: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Coleccion de variantes MLX de MedGemma 2: https://huggingface.co/collections/nativ-community/medgemma-2-6b109993dd8c23dab2f42774
- Repositorio MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Terminos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Nativ (plataforma del autor): https://runnativ.ai/
