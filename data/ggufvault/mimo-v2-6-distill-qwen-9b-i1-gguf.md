# ggufvault/MiMo-V2.6-Distill-Qwen-9B-i1-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, un modelo multimodal de ~9.400 millones de parametros (8.953.803.264 en los metadatos del Hub) desarrollado por Xiaomi MiMo Team mediante destilacion del modelo base Qwen. La cuantizacion la firma el usuario ggufvault y emplea la tecnica iMatrix (i1-GGUF) para preservar la precision tensor a tensor.

El modelo pertenece a la familia Qwen 3.5 y su arquitectura es `Qwen3_5ForConditionalGeneration`, orientada a tareas de vision-lenguaje (image-text-to-text). Incorpora soporte de razonamiento con etiquetas think, tool calling y agentes multi-paso, segun los tags publicados. Es relevante porque permite ejecutar un modelo multimodal de casi 10.000 millones de parametros en GPU de consumo mediante cuantizacion IQ4_NL e IQ4_XS, con pesos de alrededor de 12,3 GB en total en el repositorio.

El repo suma 2.258 descargas en una semana desde su publicacion (15 de diciembre de 2026) y se publica bajo licencia MIT, lo que permite uso comercial sin restricciones relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal vision-lenguaje, familia Qwen 3.5) |
| Parametros totales | 8.953.803.264 (~8,95B; la model card indica 9,41B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (i1-GGUF / iMatrix); K-quants Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repo hermano MiMo-V2.6-Distill-Qwen-9B-GGUF |
| Idiomas soportados | no disponibles (chat template ChatML/Thinking-Ready; sin listado explicito) |
| Licencia | MIT |
| Formato de pesos | GGUF (con fichero mmproj para la torre de vision) |
| Pipeline | image-text-to-text |
| Template de chat | ChatML (Qwen / Thinking-Ready), 3.915 caracteres, compatible con `--jinja` |
| Tokens EOS | `<|im_end|>` y `<|im_start|>` (segun model card) |
| Defaults de muestreo | temperature=0.6, top_p=0.95, top_k=20 |
| Tamano del repo | 12,3 GB |
| Modelo base | XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B |

## Arquitectura y entrenamiento

El modelo es una instancia de la arquitectura `Qwen3_5ForConditionalGeneration`, propia de la familia Qwen 3.5, lo que indica una arquitectura transformer multimodal con proyeccion de embeddings de imagen hacia el decoder de lenguajes. Incluye fichero `mmproj` (proyeccion multimodal) que permite al decoder procesar imagenes; el chat template tambien define tokens de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`), video (`<|video_pad|>`) y audio (`<|mimo_audio_start|>`, `<|audio_pad|>`, `<|mimo_audio_end|>`). No obstante, la model card no detalla los modulos concretos ni el numero de capas, dimensiones o cabezas de atencion.

El entrenamiento del modelo fuente (XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B) segun los tags fue mediante destilacion (distillation) y fine-tuning supervisado (SFT) sobre el modelo Qwen 3.5 de 9B. Los datos concretos de entrenamiento (volumen de tokens, composicion, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La cuantizacion se realizo con llama.cpp + mmproj usando iMatrix con corpus de calibracion `bartowski_v6` (mezcla de chat multiturno, tool calling, matemáticas CoT y codigo, formado por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`), con `--chunks 40`, `--chunk 512` (~20.480 tokens de calibracion). Se aplico proteccion tensorial `sota_protect`.

## Capacidades

- Generacion de texto conversacional en multiples turnos.
- Razonamiento multimodal vision-lenguaje (image-text-to-text) con tokens de imagen y video en el chat template.
- Posible soporte de audio en el template (etiquetas `mimo_audio`), si bien no se confirma el modulo de audio en la informacion disponible.
- Modo de razonamiento ("thinking-really"), con etiquetas think gestionadas por el template.
- Tool calling y function calling segun el protocolo `<tools>` / `<tool_call><function=...>` definido en la model card.
- Agentes y razonamiento multi-paso (tag `agentic`).
- Generacion de codigo y resolucion de problemas matematicos (tags `code`, y datos de calibracion con GSM8K y codigo Python).
- Capacidades multilingues: no disponibles explicitamente, aunque el ChatML y la familia Qwen 3.5 suelen basarse en entrenamiento lingueistico amplio.

## Casos de uso

- Atencion al cliente automatizada multimodal: permite conversaciones multiturno con historial extenso y adjuntar capturas o fotos para resolver incidencias (por ejemplo, errores en una pantalla), gracias al soporte image-text-to-text y ChatML.
- Agentes de automatizacion con tool calling: integracion del modelo en pipelines que llaman a APIs e itinerarios multi-paso, usando el formato `<tools>` y `<tool_call>` definido en el chat template.
- Generacion de codigo en produccion asistida: redaccion de funciones, tests y scripts apoyandose en los datos de calibracion con `python_code_instructions_18k_alpaca`; puede integrarse en pipelines de CI/CD como generador de parches o de sus pruebas.
- Analisis de imagenes para documentacion tecnica: extraccion de texto y descripcion de capturas o diagramas para generar manuales o notas de version.
- Razonamiento matematico con cadena de pensamiento: resolucion de problemas de matemáticas con etiquetas think para trazabilidad, util en portales educativos o asistentes de formacion.
- Despliegue local en portatiles o estaciones de trabajo: al estar en GGUF y pesar ~12,3 GB en IQ4_NL/IQ4_XS, es adecuado para herramientas de escritorio tipo LM Studio, Jan o Ollama en ordenadores sin GPU dedicada o con una GPU de consumo.
- Asistente de busqueda semantica sobre documentos tecnicos: el modo conversacional y el chat template Jinja permiten incrustarlo en Open WebUI con herramientas externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repo cuantizado no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6 GB en IQ4_XS y 6-7 GB en IQ4_NL para los pesos del LLM; a ello hay que sumar la torre de vision mmproj (tamanos no disponibles) y el budget de contexto activo del runtime.
- GPU recomendadas: RTX 4090/RTX 4080 para BF16/FP16 (si se dispone del modelo fuente no cuantizado, ~18-20 GB); RTX 3060 12 GB, RTX 4070, RTX 5070 o GPUs con 8-12 GB para las cuantizaciones IQ4_NL/IQ4_XS.
- Cabe en consumer GPU: si, en GPUs con 8 GB o mas en cuantizacion IQ4_XS, con margen; en 6 GB muy justo requiriendo offloading.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; soporte de Jinja en llama.cpp (`--jinja`) para aplicar el chat template. No se declara compatibilidad con vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-i1-GGUF | ~8,95B (model card 9,41B) | no disponible | si (mmproj) | MIT | GGUF en HF (llama.cpp/Ollama/LM Studio) |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (fuente) | ~8,95B | no disponible | si | MIT | Pesos originales en HF (transformers) |
| Qwen/Qwen3.5-9B (upstream) | ~9B | no disponible | no disponible en la informacion | no disponible en la informacion | Pesos en HF |
| ggufvault/MiMo-V2.6-Distill-Qwen-9B-GGUF | ~8,95B | no disponible | si | MIT | K-quants Q8_0, Q6_K, Q5_K_M, Q4_K_M |

## Limitaciones y advertencias

- Riesgo de alucinacion en tareas abiertas: no hay evaluaciones publicadas de fiabilidad, por lo que en produccion conviene envolver la salida con validacion.
- La model card no declara idiomas soportados explicitamente, por lo que la cobertura multilingue debe verificarse empiricamente antes de usar el modelo en productos para idiomas distintos del ingles o el chino.
- No se confirma soporte de audio pese a las etiquetas `mimo_audio` del chat template; conviene probar antes de asumirlo.
- Las cuantizaciones IQ4_NL/IQ4_XS degradan ligeramente calidad respecto a BF16; para aplicaciones sensibles a precision conviene usar Q6_K/Q8_0 (repo hermano) o el modelo fuente.
- Riesgo de sesgos derivados de los datos de entrenamiento del modelo original (no documentados en la informacion disponible) y de la calibracion con `OpenHermes-2.5` y codigo Python, que puede sesgar la distribucion a idioma ingles y codigo.
- Licencia MIT: uso comercial permitido sin restricciones explicitas, pero conviene revisar igualmente la licencia del modelo base y del upstream Qwen 3.5.
- En despliegues con vision, recordar que el contexto consume tokens extra por cada imagen (`<|image_pad|>`), reduciendo el espacio disponible para texto.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/ggufvault/MiMo-V2.6-Distill-Qwen-9B-i1-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Repo hermano de K-quants: https://huggingface.co/ggufvault/MiMo-V2.6-Distill-Qwen-9B-GGUF
- Upstream Qwen 3.5: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
