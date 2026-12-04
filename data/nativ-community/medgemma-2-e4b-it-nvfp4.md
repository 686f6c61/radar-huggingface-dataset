# nativ-community/medgemma-2-E4B-it-nvfp4

## Resumen

MedGemma 2 E4B es un modelo multimodal de Google especializado en dominios sanitarios, construido sobre la arquitectura Gemma 4. Combina comprensión de texto e imagen con razonamiento y tool calling nativo, y esta disenado para aplicaciones de IA en salud. Este checkpoint concreto, publicado por nativ-community, es una cuantizacion NVFP4 de 4 bits del modelo original, empaquetada en formato MLX para ejecucion local en Apple Silicon.

El modelo resuelve tareas como resumir historiales clinicos, extraer campos estructurados de imagenes de informes y recetas, responder preguntas fundamentadas en referencias proporcionadas por el usuario y transcribir audio medico. Segun Google, cuenta con aproximadamente 8.000 millones de parametros totales (incluyendo embeddings por capa) y 4.500 millones de parametros efectivos en la variante densa E4B.

La relevancia de esta exportacion radica en que reduce el almacenamiento de pesos a 6,90 GB mediante cuantizacion NVFP4 con grupo de tamano 16, manteniendo los codificadores de vision y audio, las proyecciones multimodales y los parametros no cuantizables en coma flotante original. La configuracion de contexto alcanza 131.072 tokens compartidos entre entrada y salida, con validacion de contexto largo reportada por Google a 128K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con codificadores de vision y audio |
| Parametros totales | 7.941.100.874 (aprox. 8B incluyendo embeddings por capa) |
| Parametros activos | 4.500 millones efectivos (modelo denso E4B) |
| Longitud de contexto | 131.072 tokens (compartidos entre entrada y salida); validacion a 128K tokens |
| Tipos de cuantizacion | NVFP4 4 bits con grupo de tamano 16; escalas globales FP32; embeddings con cuantizacion afina de 8 bits por grupo de 64 |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations terms) |
| Formato de pesos | safetensors (MLX) |
| Entradas | Texto, imagenes, video y audio |
| Salida | Texto |
| Tamano del repo | 6,9 GB |

## Arquitectura y entrenamiento

El modelo se basa en Gemma 4, una arquitectura transformer multimodal que incorpora codificadores especializados para vision y audio, junto con proyecciones que alinean las modalidades con el espacio de representacion del modelo de lenguaje. La variante E4B es densa, con 4.500 millones de parametros efectivos y aproximadamente 8.000 millones totales al contabilizar los embeddings por capa. El checkpoint emplea cuantizacion NVFP4 de 4 bits con grupo de 16, escalas globales en FP32 y embeddings cuantizados de forma afina a 8 bits por grupo de 64, mientras que los codificadores y las proyecciones multimodales conservan sus valores originales en coma flotante.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card remite a la model card original de Google para obtener informacion sobre preparacion multimodal, guia de uso de herramientas y evaluaciones upstream. El modelo soporta modo de razonamiento mediante etiquetas think, activable con el flag `--enable-thinking` en MLX-VLM.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento opcional (etiquetas think).
- Comprension de imagenes: extraccion de campos de informes de laboratorio, recetas y documentos clinicos.
- Comprension de video como entrada multimodal.
- Transcripcion de audio medico proporcionado por el usuario.
- Tool calling y function calling nativo, con conexion a herramientas externas como consultas FHIR, recuperacion SQL y flujos de Python.
- Razonamiento multi-paso para tareas agenticas.
- Resumen de historiales clinicos y respuesta a preguntas fundamentadas en referencias aportadas por el usuario.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion estructurada de informes de laboratorio: el modelo procesa la imagen de un informe y devuelve JSON con nombres de pruebas, resultados, unidades y rangos de referencia, dejando en null los campos ausentes. Es adecuado por su comprension de imagen y su capacidad de generar salida estructurada.
- Resumen de historiales clinicos: con 131.072 tokens de contexto, puede ingerir documentos extensos de un paciente y producir resumenes coherentes en una sola pasada.
- Dictado medico: la entrada de audio permite transcribir notas de voz de profesionales sanitarios directamente en local sobre Apple Silicon.
- Asistente de consulta fundamentado en referencias: el usuario aporta guias clinicas o articulos y el modelo responde preguntas apoyandose en ese contexto, reduciendo respuestas no fundamentadas.
- Integracion con sistemas FHIR: mediante tool calling, el modelo puede consultar recursos FHIR y combinar los resultados con razonamiento clinico en un flujo agentico.
- Recuperacion sobre bases de datos SQL: el modelo puede generar y ejecutar consultas SQL contra repositorios de datos sanitarios como parte de un pipeline de analisis.
- Prototipado local de aplicaciones de salud: al ejecutarse en Apple Silicon con MLX, permite desarrollar y validar flujos multimodales sin depender de infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la exportacion fue verificada para carga e inferencia basica, pero esas comprobaciones no miden precision clinica. Se remite a la model card original de Google para las evaluaciones upstream.

## Requisitos de hardware

- VRAM/almacenamiento de pesos: 6,90 GB en formato NVFP4; la memoria en tiempo de ejecucion incluye ademas la cache de conversacion y los buffers de trabajo.
- Plataforma objetivo: Apple Silicon mediante MLX y MLX-VLM.
- GPU recomendadas: no disponible; el checkpoint esta orientado a hardware Apple, no a GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para alojar los pesos mas la cache de contexto.
- Opciones de despliegue: MLX-VLM (`python -m mlx_vlm.generate`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| medgemma-2-E4B-it-nvfp4 (este) | 7,94B totales / 4,5B efectivos | 131.072 tokens | NVFP4 4 bits, MLX | health-ai-developer-foundations | Apple Silicon |
| google/medgemma-2-E4B-it | 7,94B totales / 4,5B efectivos | 131.072 tokens | BF16/FP original | health-ai-developer-foundations | GPU generica |
| Otros modelos medicos multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con alternativas de la misma categoria no esta disponible en la informacion proporcionada mas alla del modelo base original.

## Limitaciones y advertencias

- Los resultados requieren verificacion independiente y no estan destinados a guiar directamente diagnostico, tratamiento o manejo de pacientes.
- La cuantizacion puede afectar a las salidas; las comprobaciones realizadas no miden precision clinica.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente critico en contexto sanitario.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de idioma: no disponible; los idiomas soportados no se especifican.
- Restricciones de licencia: sujeto a los terminos de Health AI Developer Foundations de Google y a su politica de usos prohibidos; es necesario revisar LICENSE, NOTICE, MODIFICATIONS.txt y PROHIBITED_USE_POLICY.txt antes de uso comercial.
- La memoria en tiempo de ejecucion excede el tamano de los pesos debido a la cache de conversacion y los buffers, lo que debe tenerse en cuenta al planificar el despliegue.
- El checkpoint esta orientado exclusivamente a MLX sobre Apple Silicon; no es portable directamente a otros runtimes sin conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/medgemma-2-E4B-it-nvfp4
- Modelo base original: https://huggingface.co/google/medgemma-2-E4B-it
- Coleccion de variantes MLX de MedGemma 2: https://huggingface.co/collections/nativ-community/medgemma-2-6b109993dd8c23dab2f42774
- Repositorio MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Terminos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Aplicacion Nativ: https://runnativ.ai/
