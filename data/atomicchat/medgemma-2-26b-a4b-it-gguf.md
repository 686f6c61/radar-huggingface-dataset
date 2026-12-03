# AtomicChat/medgemma-2-26B-A4B-it-GGUF

## Resumen

MedGemma 2 26B-A4B-it es un modelo multimodal de Google especializado en dominios sanitarios, capaz de procesar texto e imagenes medicas (radiologia, histologia, informes clinicos) y generar respuestas conversacionales. La variante aqui documentada es una cuantizacion GGUF publicada por AtomicChat, derivada del modelo original google/medgemma-2-26B-A4B-it, con 25.233.142.046 parametros totales y una arquitectura Mixture-of-Experts (MoE) con aproximadamente 4B parametros activos por token, tal como indica el sufijo A4B.

El modelo resuelve el problema de desplegar un asistente medico multimodal de gran tamano en hardware local o de gama alta sin GPU de centro de datos: la cuantizacion AD-Q4_K_M reduce el peso en disco a 14,21 GiB y el pico de VRAM a 16,33 GiB con todas las capas en GPU y el proyector de vision cargado, manteniendo una fidelidad razonable frente a BF16 (80,1% de acuerdo en PubMedQA). Es relevante ahora porque permite ejecutar inferencia imagen-texto medica en una unica GPU consumer de gama alta o profesional, con velocidades de generacion cercanas a 118 tokens/s en una RTX A6000.

La licencia no es abierta en sentido estricto: se rige por los Health AI Developer Foundations Terms de Google, que incluyen restricciones de uso en la seccion 3.2. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 3 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal texto-imagen |
| Parametros totales | 25.233.142.046 |
| Parametros activos | aproximadamente 4B (sufijo A4B) |
| Longitud de contexto | no disponible en la informacion proporcionada; los benchmarks usan ventanas de 4.096 tokens |
| Tipos de cuantizacion | GGUF AD-Q4_K_M (mixed-precision); atencion y proyecciones shared FFN en Q8, embedding tied en Q6_K, expert gate/up en Q4_K y expert down en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations Terms, Google) |
| Formato de pesos | GGUF + proyector de vision BF16 (mmproj) |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts con 27 capas de transformer (segun la configuracion de inferencia descrita: `-ngl 27`) y un proyector de vision separado que se carga como fichero mmproj BF16 de 1,11 GiB. El modelo base es la version instruction-tuned de MedGemma 2 de Google; no se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO, aunque por el sufijo `-it` se trata de un modelo ajustado para seguir instrucciones.

La innovacion tecnica relevante en esta ficha es la cuantizacion AD-Q4_K_M de AtomicChat: calibrada con 592 ventanas de 512 tokens procedentes de PubMedQA, un corpus mixto y prompts de vocabulario especifico, excluyendo el material etiquetado de PubMedQA del split de calibracion medica. La calibracion observo 3.836 de las 3.840 combinaciones capa/experto; las cuatro restantes usaron pesos de importancia uniformes. Los pesos se cuantizaron desde el GGUF BF16 de ggml-org, y el proyector de vision es el fichero BF16 sin modificar de la misma revision. La decodificacion se realizo con llama.cpp (build 2d4f84836c8c1d1722496b9eb3d5d99dd1ed1ba5), con flash attention activada.

## Capacidades

- Generacion de texto conversacional en dominios medicos y sanitarios.
- Comprension de imagenes medicas (image-text-to-text): el modelo acepta imagenes junto con texto, segun el pipeline declarado.
- Transcripcion estructurada de informes: en la prueba sintetica de ocho campos de un informe de laboratorio, reprodujo todos los nombres y valores de campo tanto desde texto como desde imagen.
- Razonamiento clinico asistido y respuesta a preguntas medicas (evaluado con PubMedQA).
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia a la lectura de informes de laboratorio: el modelo puede recibir una imagen de un informe y extraer los campos estructurados (nombre y valor) para su volcado a un sistema de historia clinica, como demuestra la prueba sintetica de ocho campos.
- Soporte a radiologia en entornos con recursos limitados: al caber en una unica GPU de 16 GiB con el proyector de vision cargado, permite desplegar un asistente imagen-texto en estaciones de trabajo locales sin depender de la nube.
- Investigacion clinica y revision de literatura: con contexto de 4.096 tokens y buen rendimiento en PubMedQA (80,1% de acuerdo con BF16), sirve para resumir y responder preguntas sobre articulos biomedicos.
- Formacion medica y simulacion de casos: el modelo puede mantener conversaciones multi-turno sobre casos clinicos y explicar hallazgos a partir de imagenes, como apoyo docente.
- Preprocesamiento de documentacion sanitaria: extraccion y normalizacion de datos de informes escaneados en pipelines internos, con la advertencia de que la salida puede venir envuelta en bloques Markdown y requerir post-procesado.
- Prototipado de aplicaciones de salud con IA: el tag `endpoints_compatible` y el formato GGUF facilitan integrar el modelo en servidores locales (llama-server) para pruebas de concepto antes de pasar a un modelo con licencia y validacion regulatoria.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantizacion frente a BF16 y de rendimiento en una RTX A6000 (48 GiB), con todas las capas en GPU, flash attention y 4.096 tokens de contexto:

| Metrica | AtomicChat AD-Q4_K_M | Unsloth UD-Q4_K_XL |
|---|---:|---:|
| Modelo en disco (GiB) | 14,21 | 15,84 |
| Pico de VRAM con vision (GiB) | 16,33 | 17,96 |
| Prompt (tokens/s) | 4.561 | 4.310 |
| Generacion (tokens/s) | 117,9 | 111,6 |
| PubMedQA KL (menor es mejor) | 0,465 | 0,381 |
| PubMedQA acuerdo (mayor es mejor) | 80,1% | 82,8% |
| Neutral KL (menor es mejor) | 0,342 | 0,304 |
| Neutral acuerdo (mayor es mejor) | 81,2% | 83,0% |

Con 27 capas en GPU y el proyector BF16 cargado, el consumo fue de 14,66 GiB a 4.096 tokens de contexto. No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,66 GiB con 27 capas en GPU y proyector cargado; 16,33 GiB con todas las capas en GPU (`-ngl 99`).
- GPU recomendadas: RTX A6000 (48 GiB, medida en la model card), A100/H100 para despliegues con mayor concurrencia; en consumer, GPUs con al menos 16-24 GiB de VRAM para dejar margen al display y otros procesos.
- Cabe en GPU consumer de gama alta (por ejemplo, RTX 4090 de 24 GiB) con el modelo completo y el proyector; en GPUs de 16 GiB el margen es muy ajustado.
- Opciones de despliegue: llama.cpp (`llama-server`) con `--mmproj` para vision y `--jinja` para plantillas de chat. Otros motores (vLLM, TGI, Ollama) no se mencionan en la informacion disponible.
- Rendimiento medido: 4.561 tokens/s de prompt y 117,9 tokens/s de generacion en RTX A6000 con 4.096 tokens de contexto, 512 tokens de prompt y 128 de generacion.
- El proyector de vision ocupa 1,11 GiB en disco y es obligatorio para procesar imagenes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AtomicChat medgemma-2-26B-A4B-it AD-Q4_K_M | 25,2B totales, ~4B activos | no disponible (benchmarks a 4.096) | health-ai-developer-foundations | GGUF en HF |
| Unsloth medgemma-2-26B-A4B-it UD-Q4_K_XL | 25,2B totales, ~4B activos | no disponible | health-ai-developer-foundations | GGUF en HF |
| google/medgemma-2-26B-A4B-it (BF16) | 25,2B totales, ~4B activos | no disponible | health-ai-developer-foundations | safetensors en HF |

Frente a la cuantizacion de Unsloth, la de AtomicChat ocupa menos disco y VRAM y ofrece mayor throughput, pero peor fidelidad a BF16 (KL mas alto y menor acuerdo). El modelo BF16 de referencia es la opcion de maxima calidad, a costa de mayor huella de memoria.

## Limitaciones y advertencias

- Licencia restrictiva: el uso y la distribucion se rigen por los Health AI Developer Foundations Terms, incluida la seccion 3.2 de restricciones de uso; no es una licencia de codigo abierto y requiere revisar la politica de usos prohibidos de HAI-DEF antes de cualquier despliegue comercial.
- La cuantizacion pierde fidelidad frente a BF16: 0,465 de KL y 80,1% de acuerdo en PubMedQA, inferiores a la cuantizacion de Unsloth; en aplicaciones sensibles conviene validar contra BF16.
- La prueba de transcripcion de informe es un unico ejemplo sintetico y no proporciona ninguna estimacion de precision diagnostica.
- Las respuestas pueden envolver objetos en bloques de codigo Markdown, lo que rompe el parseo directo de JSON y exige post-procesado.
- Riesgo de alucinacion en contexto clinico: no se documentan tasas de error ni validacion regulatoria; el modelo no debe usarse como dispositivo medico sin las evaluaciones pertinentes.
- Idiomas soportados y sesgos conocidos: no disponible en la informacion proporcionada.
- Longitud de contexto oficial no disponible; los benchmarks se realizaron a 4.096 tokens.
- Repositorio sin descargas ni likes en el momento de la consulta; trazabilidad y soporte limitados.
- VRAM ajustada en GPUs de 16 GiB: hay que reservar margen para el display y otros procesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/medgemma-2-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- GGUF BF16 de origen y proyector: https://huggingface.co/ggml-org/medgemma-2-26B-A4B-it-GGUF/tree/45b0d6b03715c0b5616e54c66ea91f3aa46830ee
- Cuantizaciones de comparacion (Unsloth): https://huggingface.co/unsloth/medgemma-2-26B-A4B-it-GGUF/tree/355d36e82e0e1758b3c956f283d9352ea75d6d15
- Corpus de evaluacion neutral: https://huggingface.co/datasets/AtomicChat/calib-corpora/blob/7c6e80da63170ebabb3110800b377309240f79de/eval/neutral/eval_neutral.txt
- Build de llama.cpp probado: https://github.com/ggml-org/llama.cpp/commit/2d4f84836c8c1d1722496b9eb3d5d99dd1ed1ba5
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Politica de usos prohibidos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
