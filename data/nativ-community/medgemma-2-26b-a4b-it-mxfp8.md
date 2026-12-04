# nativ-community/medgemma-2-26B-A4B-it-mxfp8

## Resumen

MedGemma 2 26B-A4B es un modelo multimodal de Google especializado en aplicaciones de salud, construido sobre la arquitectura Gemma 4 y publicado originalmente con el identificador `google/medgemma-2-26B-A4B-it`. Esta ficha describe la version cuantizada a MXFP8 (8 bits, tamano de grupo 32) publicada por la comunidad nativ-community para su ejecucion local en Apple Silicon mediante MLX-VLM. El checkpoint conserva el pipeline image-text-to-text y acepta texto, imagenes y video como entradas, generando texto como salida.

Se trata de un modelo de mezcla de expertos (MoE) con 25.805.936.206 parametros totales (25,2B segun Google) y aproximadamente 3,8B parametros activos por token. Su configuracion de contexto alcanza los 262.144 tokens compartidos entre entrada y salida, aunque Google valida el rendimiento en contexto largo hasta 128K tokens. Incorpora razonamiento explicito (etiquetas think) y tool calling nativo, orientado a tareas como resumen de historiales clinicos, extraccion de campos de informes y prescripciones, o consultas asistidas por herramientas externas (FHIR, SQL, Python).

La relevancia de esta publicacion es practica: permite ejecutar un modelo medico de gran tamano en un Mac con pesos de 27,17 GB, sin depender de infraestructura GPU en la nube. No obstante, se trata de un checkpoint comunitario que solo ha sido verificado para carga e inferencia basica, no para precision clinica, y esta sujeto a la licencia Health AI Developer Foundations de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), basado en Gemma 4; incluye vision encoder y proyecciones multimodales |
| Parametros totales | 25.805.936.206 (25,2B) |
| Parametros activos | Aproximadamente 3,8B por token |
| Longitud de contexto | 262.144 tokens (compartidos entre entrada y salida); validacion de contexto largo reportada por Google hasta 128K tokens |
| Tipos de cuantizacion | MXFP8 8 bits con tamano de grupo 32; routers MoE en affine 8 bits/grupo 64; vision encoder, proyecciones multimodales y parametros no cuantizables en coma flotante original |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (Google), con politica de uso prohibido adicional |
| Formato de pesos | Safetensors en formato MLX (libreria mlx, mlx-vlm) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos sobre la base Gemma 4, con un encoder de vision y proyecciones multimodales que permiten procesar texto, imagenes y video. La variante A4B indica que, de los 25,2B parametros totales, solo aproximadamente 3,8B se activan por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. Esta version concreta es una cuantizacion MXFP8 del checkpoint original de Google: los pesos se almacenan en 8 bits con grupo de 32, los routers MoE usan affine 8 bits con grupo 64, y el encoder de vision, las proyecciones multimodales y el resto de parametros no cuantizables mantienen su coma flotante original.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. Lo que si se indica es que el modelo soporta razonamiento explicito mediante etiquetas think, activable con `--enable-thinking`, y tool calling nativo. La model card advierte que la cuantizacion puede afectar a las salidas y que las comprobaciones realizadas solo cubren carga e inferencia basica, no precision clinica.

## Capacidades

- Generacion de texto con razonamiento explicito activable mediante etiquetas think.
- Comprension de imagenes: extraccion de campos de informes de laboratorio, prescripciones y documentos clinicos escaneados.
- Comprension de video como entrada adicional (segun la tabla de entradas del checkpoint).
- Tool calling / function calling nativo, con conexion a herramientas externas.
- Consultas a FHIR, recuperacion SQL y flujos de trabajo en Python.
- Respuestas fundamentadas en referencias proporcionadas por el usuario (grounding).
- Resumen de historiales clinicos y documentos medicos extensos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Salida exclusivamente textual.

## Casos de uso

- Extraccion estructurada de informes de laboratorio: el modelo recibe la imagen de un informe y devuelve JSON con nombres de pruebas, resultados, unidades y rangos de referencia, dejando en null los campos ausentes. Es adecuado por su comprension de imagen y su capacidad de seguir instrucciones de formato estricto.
- Resumen de historiales clinicos: con una ventana de hasta 262.144 tokens, puede procesar historiales extensos y generar resumenes coherentes en una sola pasada, sin trocear el documento.
- Asistencia a codificacion clinica: a partir de notas y documentos, el modelo puede proponer codigos y campos estructurados que luego se validan contra un sistema externo mediante tool calling.
- Integracion con FHIR: el modelo puede emitir llamadas a herramientas que consulten un servidor FHIR y redactar respuestas en lenguaje natural a partir de los recursos recuperados.
- Recuperacion SQL sobre bases de datos clinicas: mediante function calling, traduce preguntas en lenguaje natural a consultas SQL y presenta los resultados con contexto.
- Analisis de prescripciones: extrae medicacion, dosis y pautas de imagenes de recetas para su volcado en sistemas de gestion, con verificacion humana posterior.
- Prototipado local en Apple Silicon: investigadores que necesiten iterar sobre un modelo medico multimodal sin enviar datos a la nube pueden ejecutarlo en un Mac con MLX-VLM, dado el tamano de 27,17 GB de pesos.
- Automatizacion de flujos en Python: el modelo puede orquestar scripts y pipelines de procesamiento de datos medicos como parte de un agente multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card original de Google para las evaluaciones upstream, pero no incluye cifras en este checkpoint.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: los pesos ocupan 27,17 GB; el runtime anade la cache de conversacion y buffers de trabajo, por lo que se recomienda disponer de al menos 36-48 GB de memoria unificada para contextos moderados.
- GPU recomendadas: el checkpoint esta disenado para Apple Silicon (MLX). No se documenta soporte para A100, H100 ni RTX 4090 en esta variante concreta.
- Cabe en consumer hardware Apple: si, en equipos con memoria unificada suficiente (por ejemplo, Mac Studio o MacBook Pro de gama alta con 48 GB o mas).
- Opciones de despliegue: MLX-VLM (`python -m mlx_vlm.generate`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nativ-community/medgemma-2-26B-A4B-it-mxfp8 | 25,2B totales / ~3,8B activos | 262.144 tokens (validado 128K) | MLX safetensors MXFP8 | Health AI Developer Foundations | Hugging Face |
| google/medgemma-2-26B-A4B-it | 25,2B totales / ~3,8B activos | 262.144 tokens (validado 128K) | Safetensors (BF16, presumiblemente) | Health AI Developer Foundations | Hugging Face |
| Otras variantes MLX de MedGemma 2 (coleccion nativ-community) | No disponible | No disponible | MLX | Health AI Developer Foundations | Hugging Face |

La comparativa se limita al modelo original y a las demas variantes MLX de la misma coleccion, ya que no se dispone de datos de rendimiento para contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Las salidas requieren verificacion independiente y no estan destinadas a guiar directamente diagnostico, tratamiento ni manejo del paciente.
- La cuantizacion MXFP8 puede degradar la calidad de las respuestas respecto al checkpoint original en BF16.
- El export solo ha sido comprobado para carga e inferencia basica; no se ha medido precision clinica.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente critico en dominio medico.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Licencia restrictiva: Health AI Developer Foundations de Google, con politica de uso prohibido adicional; es necesario revisar los terminos antes de cualquier uso comercial.
- El modelo esta pensado como punto de partida para desarrollo de aplicaciones, no como producto final.
- Formato ligado a MLX: no es directamente portable a ecosistemas CUDA sin reconversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/medgemma-2-26B-A4B-it-mxfp8
- Modelo original de Google: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Coleccion de variantes MLX de MedGemma 2: https://huggingface.co/collections/nativ-community/medgemma-2-6b109993dd8c23dab2f42774
- Repositorio MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Terminos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Plataforma Nativ: https://runnativ.ai/
