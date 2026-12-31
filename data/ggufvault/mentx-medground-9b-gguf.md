# ggufvault/MentX-MedGround-9B-GGUF

## Resumen

MentX-MedGround-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal MentX-MedGround-9B, desarrollado por MentX-MedAI y convertida por ggufvault mediante llama.cpp. Se trata de un modelo de imagen-a-texto especializado en el ambito medico, con enfasis en localizacion visual de lesiones (visual grounding), seguimiento longitudinal de pacientes, OCR de documentos clinicos y radiologia. La arquitectura subyacente es Qwen3_5ForConditionalGeneration, derivada de Qwen/Qwen3.5-9B, con 9.197.093.888 parametros (9,65B segun la model card).

El modelo resuelve un problema concreto: los modelos generalistas rinden mal cuando se les pide localizar y describir hallazgos medicos en imagenes (grounding de lesiones), mientras que este ajuste mejora esa dimension de forma sustancial respecto a su base (MedDetect pasa de 8,1 a 38,9 en la autoevaluacion del autor). Es relevante ahora porque permite desplegar esa capacidad en local con llama.cpp, Ollama, LM Studio o Jan, sin depender de APIs externas, algo critico para datos clinicos sujetos a confidencialidad.

Esta ficha cubre la edicion GGUF de quantizacion estatica K-Quants (Q6_K, Q5_K_M, Q4_K_M), orientada a inferencia CPU/GPU de consumo, con licencia Apache 2.0. El repo ocupa 22,6 GB e incluye ficheros mmproj para el proyector de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision) |
| Parametros totales | 9.197.093.888 (9,65B segun model card) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (edicion estatica K-Quants); Q8_0 mencionado como base de conversion; variantes IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con ficheros mmproj para vision) |
| Modelo base | MentX-MedAI/MentX-MedGround-9B (linaje: Qwen/Qwen3.5-9B) |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.756 caracteres, compatible con --jinja |
| Pipeline | image-text-to-text |
| Temperatura por defecto | temperature=0.0 (generation_config.json) |
| Tamano del repositorio | 22,6 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que combina un codificador de vision con un LLM de ~9B parametros y un proyector multimodal (mmproj en los ficheros GGUF). El modelo base fue ajustado por MentX-MedAI sobre Qwen/Qwen3.5-9B con datos orientados a tareas medicas: localizacion de lesiones, OCR clinico, clasificacion de enfermedades, razonamiento cross-modal y soporte a decisiones clinicas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion la realiza ggufvault mediante conversion estatica K-Quants con llama.cpp. El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid), con mezcla de chat multi-turno, tool calling, chain-of-thought matematico y codigo, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La plantilla de chat es ChatML con soporte de etiquetas think (modo thinking), tool calling con etiquetas tool_call y manejo de imagenes via content items tipo image o image_url. Los tokens EOS/stop son `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto con condicionamiento visual (image-text-to-text): el modelo procesa imagenes medicas junto con instrucciones textuales.
- Localizacion visual de lesiones (visual grounding / lesion localization), su capacidad diferenciada respecto al base.
- OCR de documentos medicos y extraccion de informacion de informes.
- Clasificacion de enfermedades y razonamiento cross-modal sobre 5 tareas segun la evaluacion del autor.
- Soporte a decisiones clinicas en 4 tareas evaluadas por el autor.
- Seguimiento longitudinal de pacientes (longitudinal followup), segun los tags del modelo.
- Soporte de tool calling / function calling con formato JSON en etiquetas tool_call.
- Modo thinking (etiquetas think) para razonamiento en cadena, con plantilla ChatML Thinking-Ready.
- Capacidades conversacionales multi-turno.
- Multilingue limitado a chino (zh) e ingles (en).
- Despliegue local via llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Localizacion de lesiones en radiologia: el modelo recibe una imagen y devuelve la descripcion y ubicacion del hallazgo. Es el uso para el que fue disenado (MedDetect sube de 8,1 a 38,9 en la autoevaluacion), y puede desplegarse en local para no exponer imagenes clinicas.
- OCR de informes medicos y digitalizacion: con MedOCR autoevaluado en 91,6, el modelo puede extraer texto estructurado de documentos escaneados en un pipeline de digitalizacion de historiales, con ficheros GGUF ejecutables en CPU o GPU modesta.
- Asistente clinico de apoyo con tool calling: mediante la plantilla ChatML y el formato de llamadas a herramientas, puede orquestar consultas a bases de datos de pacientes o sistemas de historia clinica, encadenando varios pasos con el modo thinking.
- Seguimiento longitudinal de pacientes: comparando imagenes o informes de distintos momentos, el modelo puede ayudar a redactar notas de evolucion; requiere contexto suficiente y verificado por un clinico.
- Clasificacion preliminar de patologias en triaje: pese a la ligera caida en MedClass (72,4 frente a 75,9 del base), puede usarse como segunda opinion automatica en entornos donde el volumen impide revision humana exhaustiva.
- Formacion e investigacion medica: ejecutable en LM Studio o Ollama sobre hardware de consumo, permite experimentar con grounding medico y evaluar prompts sin coste de API.
- Integracion en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutable offline con llama.cpp, encaja en hospitales o laboratorios que no pueden enviar datos a servicios externos.

## Benchmarks y rendimiento

Los datos disponibles son autoevaluacion del autor del modelo base (pre-cuantizacion) sobre 12 tareas / 441 preguntas, en modo thinking con vLLM 0.30.0, temperature=0.0, max_tokens=16384.

| Dimension / Subtarea | Qwen3.5-9B (base, auto-test) | MentX-MedGround-9B (auto-test) | Delta |
|---|---:|---:|---:|
| MedDetect (lesion grounding) | 8,1 | 38,9 | +30,8 (4,80x) |
| MedOCR (OCR de documentos medicos) | 61,2 | 91,6 | +30,4 |
| MedClass (clasificacion de enfermedades) | 75,9 | 72,4 | -3,5 |
| Percepcion visual (media) | 48,4 | 67,6 | +19,2 |
| Razonamiento cross-modal (5 tareas) | 29,8 | 30,8 | +1,0 |
| Soporte a decisiones clinicas (4 tareas) | 66,6 | 61,4 | -5,2 |
| Global (12 tareas / 441q) | 48,3 | 53,3 | +5,0 |

La model card tambien enumera la configuracion de comparacion usada: MentX-MedGround-9B con vLLM 0.30.0 en modo thinking; Kimi-K3.1-Pro con SGLang (dev); LingSante-3.1-air-VL, Sage-Med-Preview y Qwen3.5-9B con vLLM 0.30.0 en modo thinking; Qwen3.5-35B-A3B en modo non-thinking (max_tokens 2048/4096) y Qwen3.5-397B-A17B en modo thinking. No se muestran en la informacion disponible los resultados numericos de esos modelos comparados.

No hay benchmarks especificos de la version GGUF cuantizada (rendimiento tras Q6_K/Q5_K_M/Q4_K_M), solo las cifras del base sin cuantizar.

## Requisitos de hardware

- VRAM estimada: con ~9,2-9,65B parametros, las cuantizaciones rondan aproximadamente 10 GB (Q6_K), 8 GB (Q5_K_M) y 6-7 GB (Q4_K_M) para los pesos, mas el proyector mmproj (varios cientos de MB) y el margen para KV cache. El repo completo ocupa 22,6 GB, asi que solo se descarga el fichero de la cuantizacion elegida.
- GPU recomendadas: A100 40/80 GB, H100 para vectorizacion de lotes o contexto amplio; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia comoda.
- GPU de consumo: cabe en RTX 4080/4070 Ti (16 GB) con Q5_K_M o Q6_K; Q4_K_M cabe en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB). En 8 GB estrictos, Q4_K_M con contexto reducido. Tambien es viable en CPU con llama.cpp, aunque la vision penaliza la latencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El modelo base usa vLLM 0.30.0, pero esta edicion GGUF no es directamente compatible con vLLM sin conversion.
- Latencia y throughput: no disponible. No se publican mediciones de tokens/segundo ni latencia especificas para las cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MentX-MedGround-9B-GGUF | 9,65B | no disponible | Multimodal medico, grounding, GGUF | apache-2.0 | Este repo (GGUF) |
| MentX-MedGround-9B (base) | 9,65B | no disponible | Multimodal medico | apache-2.0 | Hugging Face (pesos completos) |
| Qwen3.5-9B | ~9B | no disponible | Multimodal generalista | no disponible en la informacion | Hugging Face |
| Qwen3.5-35B-A3B | MoE, 3B activos | no disponible | Multimodal generalista | no disponible en la informacion | Hugging Face |
| Qwen3.5-397B-A17B | MoE, 17B activos | no disponible | Multimodal generalista | no disponible en la informacion | Hugging Face |
| Kimi-K3.1-Pro | no disponible | no disponible | Multimodal/medico | no disponible en la informacion | no disponible |
| Sage-Med-Preview | no disponible | no disponible | Medico | no disponible en la informacion | no disponible |
| LingSante-3.1-air-VL | no disponible | no disponible | Medico/VL | no disponible en la informacion | no disponible |

La info de la model card no aporta cifras de contexto ni licencias de los modelos comparados; los resultados numericos comparativos de esos modelos tampoco aparecen.

## Limitaciones y advertencias

- Los benchmarks son autoevaluacion del autor (12 tareas, 441 preguntas); no hay evaluacion independiente. El modelo empeora respecto al base en clasificacion de enfermedades (-3,5) y en soporte a decisiones clinicas (-5,2): no esta pensado para esas tareas.
- Riesgo de alucinacion en imagenes medicas: no hay evaluacion publicada de tasas de falsos positivos en grounding, y los numeros absolutos de MedDetect (38,9) siguen siendo bajos.
- Idioma: solo chino e ingles. El castellano no aparece como idioma soportado, por lo que el rendimiento en espanol es impredecible.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantias ni validacion regulatoria para uso clinico; no debe usarse como diagnostico sin supervision medica.
- Las cuantizaciones K-Quants introducen perdida de precision; no hay comparativa de calidad entre Q6_K/Q5_K_M/Q4_K_M publicada para este modelo, y la evaluacion de vision puede degradarse mas que el texto.
- La implementacion de calibracion incluye chain-of-thought y codigo, no datos medicos, lo que podria sesgar ligeramente la distribucion de calibracion hacia dominios no clinicos.
- Requiere ficheros mmproj para procesar imagenes; el repo pesa 22,6 GB, sobre todo por la cantidad de quantizaciones, no por un unico fichero ejecutable.
- No se informa de los datos de entrenamiento del base (ni composicion, ni origen etico de imagenes medicas, ni deidentificacion), lo que complica evaluar sesgos.
- Modo thinking: consume mas tokens por defecto (max_tokens de referencia 16384); en hardware de consumo hay que limitarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/MentX-MedGround-9B-GGUF
- Autor ggufvault: https://huggingface.co/ggufvault
- Modelo base MentX-MedGround-9B: https://huggingface.co/MentX-MedAI/MentX-MedGround-9B
- Linaje Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de iQuants GGUF: https://huggingface.co/ggufvault/MentX-MedGround-9B-i1-GGUF
- Imagen de evaluacion del base: https://huggingface.co/MentX-MedAI/MentX-MedGround-9B/resolve/main/assets/eval_overview.png
- Assets de marca: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
- llama.cpp: https://github.com/ggml-org/llama.cpp
