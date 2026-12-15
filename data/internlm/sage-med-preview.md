# internlm/Sage-Med-Preview

## Resumen

Sage-Med-Preview es un modelo multimodal especializado en medicina desarrollado por el Shanghai Artificial Intelligence Laboratory (Sage-Med Team), construido como un fine-tuning de Intern-S2-Preview. Emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y solo 3.000 millones activos por token, lo que permite un rendimiento competitivo con un coste computacional de inferencia reducido.

El modelo integra conocimiento médico, comprensión de imágenes clínicas, generación de informes y grounding visual en un único sistema. Su entrenamiento se realizó a escala de cientos de millones de registros, con aproximadamente 164 millones de registros y 226.000 millones de tokens, combinando preentrenamiento continuado, mid-training orientado a tareas, tres etapas de SFT y RL adaptativo por dificultad.

Es relevante porque, con solo 3.000 millones de parámetros activos, promedia 58,26 puntos en 31 benchmarks médicos multimodales públicos, superando a modelos propietarios como GPT-5.4 (52,78) y Claude-Opus-4.6 (49,18), y a Hulu-Med-235B-A22B (50,99). Además, ocupa el primer puesto en 11 puntuaciones de nueve tareas privadas de comprensión evaluadas en 14 hospitales e instituciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), multimodal image-text-to-text, código personalizado (`intern_s2_preview`) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 32.768 tokens (configuración de inferencia documentada) |
| Tipos de cuantizacion | No disponible (inferencia documentada en BF16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 141,0 GB; descarga de ~131 GiB) |
| Modelo base | internlm/Intern-S2-Preview |
| Pipeline | image-text-to-text |
| Modalidades | Imagen y texto (soporte de vídeo desactivado en la configuración de ejemplo) |

## Arquitectura y entrenamiento

Sage-Med-Preview es un transformer multimodal con arquitectura de mezcla de expertos (MoE) de 35B parámetros totales y 3B activos. Se construye sobre Intern-S2-Preview mediante fine-tuning, con código de modelado personalizado (`intern_s2_preview`). El pipeline es image-text-to-text, orientado a comprensión de imágenes médicas y generación de texto asociado.

El entrenamiento se llevó a cabo a escala de cientos de millones de registros, con pools curados que suman aproximadamente 164 millones de registros y 226.000 millones de tokens. El proceso combina preentrenamiento continuado, mid-training orientado a tareas, tres etapas de supervised fine-tuning (SFT) y reinforcement learning (RL) adaptativo por dificultad con recompensas específicas por tarea y reference replay. La evaluación cubre 238 tareas clínicas, 74 benchmarks, más de 40 modalidades y 77 modelos de comparación, incluyendo benchmarks privados de 14 hospitales e instituciones.

## Capacidades

- Comprensión multimodal médica: interpretación de imágenes clínicas (por ejemplo, radiografías de tórax) y respuesta a preguntas visuales médicas (medical-VQA).
- Generación de informes clínicos: producción de informes a partir de imágenes, evaluada en MIMIC-CXR con ROUGE-L.
- Grounding visual: localización de hallazgos en imágenes médicas.
- Razonamiento clínico y transferencia clínica en tareas médicas especializadas.
- Conversación multi-turno (pipeline conversational) con plantilla de chat.
- Modo de razonamiento configurable mediante etiquetas think (`enable_thinking`, desactivado por defecto en la configuración de ejemplo).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Soporte de audio: no disponible.

## Casos de uso

- Atención al cliente en entornos sanitarios: el modelo puede gestionar conversaciones multi-turno sobre resultados de pruebas con un contexto de 32.768 tokens, manteniendo el hilo de la consulta y respondiendo en lenguaje natural.
- Generación de informes radiológicos: a partir de una radiografía de tórax, el modelo produce descripciones de hallazgos visibles y borradores de informe, con un ROUGE-L de 33,37 en MIMIC-CXR.
- Triaje asistido por imagen: integración en flujos de urgencias para clasificar hallazgos visuales y responder preguntas de VQA médica (por ejemplo, OmniMedVQA con 95,54 de accuracy).
- Grounding visual para soporte a especialistas: localización de regiones de interés en imágenes para revisión humana posterior.
- Evaluación clínica a escala: uso del modelo como componente de sistemas de evaluación de calidad de informes o de preguntas de comprensión médica (MedFrameQA, 65,52 de accuracy).
- Despliegue en servidores de hospitales con hardware limitado: gracias a sus 3B parámetros activos, puede servirse con vLLM en una única GPU H200 en BF16, facilitando la transferencia clínica en entornos con recursos restringidos.
- Investigación en multimodalidad médica: base para experimentos de fine-tuning adicional o evaluación comparativa frente a modelos propietarios.

## Benchmarks y rendimiento

Los resultados proceden de la tabla publicada en la model card (escala 0-100; en negrita el mejor de cada fila). Solo se dispone de un subconjunto en texto completo; el resto está en una imagen SVG no transcrita.

| Benchmark | Metrica | Sage-Med 35B-A3B | GPT-6.2 Sol | GPT-5.4 | Claude-Opus 4.6 | Gemini-2.5 Flash | Hulu-Med 235B-A22B |
|---|---|---:|---:|---:|---:|---:|---:|
| OmniMedVQA | Accuracy | **95,54** | 82,56 | 75,90 | 78,02 | 71,33 | 86,46 |
| GMAI-MMBench (val) | Accuracy | 70,07 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Media de 31 benchmarks médicos multimodales públicos | Media | **58,26** | no disponible | 52,78 | 49,18 | no disponible | 50,99 |
| Comprensión multimodal integral | Puntuación | **80,05** | 76,81 | no disponible | no disponible | no disponible | no disponible |
| MIMIC-CXR (generación de informes) | ROUGE-L | **33,37** | 30,31 | no disponible | no disponible | no disponible | no disponible |
| MedFrameQA | Accuracy | **65,52** | 62,78 | no disponible | no disponible | no disponible | no disponible |
| Media de 11 puntuaciones en 9 tareas privadas de comprensión | Media | **57,72** | 51,24 (subcampeón) | no disponible | no disponible | no disponible | no disponible |
| Intern-S2-Preview (referencia) | Media 31 benchmarks | 58,26 (Sage-Med) | — | — | — | — | 52,24 (Intern-S2-Preview) |

Nota: la model card menciona comparaciones adicionales con Hulu-Med-235B-A22B (50,99), Intern-S2-Preview (52,24), GPT-5.4 (52,78) y Claude-Opus-4.6 (49,18) en la media de 31 benchmarks. El resto de filas de la tabla completa no está disponible en formato texto.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, la model card indica una descarga de ~131 GiB de pesos y el ejemplo de vLLM se ejecuta en una única NVIDIA H200 con `--gpu-memory-utilization 0.85` y `--max-model-len 32768`. Con 35B parámetros totales en BF16, se requiere aproximadamente 70-80 GB solo para pesos, más KV cache y buffers; el tamaño real en disco (141,0 GB) incluye otros artefactos.
- GPU recomendadas: NVIDIA H200 (configuración probada), H100 (80 GB) como alternativa razonable para BF16 con contexto reducido; A100 80 GB posible con cuantización o contexto menor.
- ¿Cabe en GPU de consumo? No en BF16 con los 35B totales. Sería necesario cuantizar (por ejemplo, a 4 bits) para acercarse a GPUs de 24-48 GB, aunque no se documentan formatos de cuantización ni pesos GGUF en la información disponible.
- Opciones de despliegue: vLLM (documentado, con `--trust-remote-code`, `--dtype bfloat16`, `--tensor-parallel-size 1`, `--max-num-seqs 8`, `--max-num-batched-tokens 4096`, `--enforce-eager`, `--no-enable-prefix-caching`). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuración de ejemplo sugiere un despliegue de baja concurrencia (8 secuencias máximas) en una sola GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Rendimiento (media 31 benchmarks médicos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sage-Med-Preview | 35B | 3B | 32.768 | 58,26 | No disponible | Hugging Face (internlm/Sage-Med-Preview) |
| Intern-S2-Preview | No disponible | No disponible | No disponible | 52,24 | No disponible | Hugging Face (internlm/Intern-S2-Preview) |
| Hulu-Med-235B-A22B | 235B | 22B | No disponible | 50,99 | No disponible | No disponible |
| GPT-5.4 | No disponible (propietario) | No disponible | No disponible | 52,78 | Propietaria | API propietaria |
| Claude-Opus-4.6 | No disponible (propietario) | No disponible | No disponible | 49,18 | Propietaria | API propietaria |
| GPT-6.2-Sol | No disponible (propietario) | No disponible | No disponible | No disponible (gana en comprensión 76,81 vs 80,05) | Propietaria | API propietaria |

Sage-Med-Preview destaca por ofrecer el mejor promedio con solo 3B parámetros activos, lo que reduce el coste de inferencia frente a Hulu-Med-235B-A22B (22B activos) y frente a los modelos propietarios comparados.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es un riesgo relevante para producción.
- Idiomas soportados no disponibles: no se garantiza el rendimiento fuera del inglés o del chino.
- Sesgos conocidos: no se documentan en la información proporcionada; al ser un modelo médico entrenado con datos clínicos, existe riesgo de sesgo poblacional y de dominio (datasets como MIMIC-CXR tienen sesgos conocidos de procedencia).
- Riesgo de alucinación: como todo modelo generativo médico, puede producir hallazgos o informes plausibles pero incorrectos; no debe usarse como diagnóstico autónomo sin supervisión clínica.
- Limitaciones de contexto: la configuración documentada fija 32.768 tokens; no se especifica si el modelo soporta contextos mayores.
- Modalidades: la configuración de ejemplo limita a una imagen por prompt (`--limit-mm-per-prompt '{"image":1,"video":0}'`); el soporte de vídeo está desactivado.
- Requiere `--trust-remote-code` y código personalizado (`intern_s2_preview`), lo que implica revisar el código antes de desplegarlo en entornos sensibles.
- El recuento de parámetros no está verificado por la plataforma; no debe inferirse VRAM a partir de él sin medir.
- Modo de razonamiento: por defecto `enable_thinking` está desactivado en la configuración de ejemplo; su activación puede cambiar el comportamiento y el coste.
- Despliegue: la configuración probada usa una sola GPU H200; no se documenta escalado multi-GPU ni throughput en producción.

## Enlaces

- Hugging Face: https://huggingface.co/internlm/Sage-Med-Preview
- Modelo base: https://huggingface.co/internlm/Intern-S2-Preview
- Paper: https://arxiv.org/abs/2611.34575
- Web oficial: https://sage-med-preview.github.io/
- Leaderboard: https://sage-med-preview.github.io/leaderboard.html
- GitHub: https://github.com/Sage-Med/Sage-Med-Preview
- Requisitos de entorno (H200): https://huggingface.co/internlm/Sage-Med-Preview/resolve/main/requirements-h200.txt
