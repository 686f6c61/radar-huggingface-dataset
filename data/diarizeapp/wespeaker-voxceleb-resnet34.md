# diarizeapp/wespeaker-voxceleb-resnet34

## Resumen

WeSpeaker VoxCeleb ResNet-34 es un modelo de extracción de embeddings de locutor (speaker embedding) basado en una red residual ResNet-34, entrenado sobre VoxCeleb1+2 y exportado a formato ONNX. Lo mantiene el ecosistema diarizeapp como repositorio canónico para evitar rupturas de dependencias (errores 404) en pipelines de diarización. Genera vectores de 256 dimensiones que se emplean como entrada para clustering HAC bayesiano y scoring PLDA en tareas de diarización de hablantes y verificación de locutor.

No es un modelo generativo ni un LLM: es un extractor de características acústicas de tamaño reducido (el repositorio completo ocupa unos 0,1 GB) cuyo propósito es transformar segmentos de audio en representaciones vectoriales compactas que permitan agrupar o comparar voces. Su relevancia práctica radica en que ofrece artefactos ONNX cuantizados (fp16 e int8) con aceleración sobre CPU, CUDA, DirectML y NPU Hexagon HTP, lo que facilita el despliegue en entornos heterogéneos, desde servidores con GPU hasta dispositivos con Snapdragon X Elite.

La licencia Apache 2.0 y la disponibilidad de un manifiesto de cuantización con hashes SHA-256 y métricas de fidelidad (similitud coseno frente a FP32 y SNR) lo convierten en una pieza adecuada para integrarse en sistemas de producción de diarización, aunque la información publicada sobre datos de entrenamiento, benchmarks y composición del dataset es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-34 (red neuronal convolucional residual) para speaker embedding |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; procesa segmentos, no secuencias de texto) |
| Tipos de cuantizacion | fp16, int8 (artefactos ONNX publicados); la política de auto-selección menciona fp8_e4m3fn, int4_w4a16_nbits, int8_qdq y variantes QNN w4a16/w8a16 |
| Idiomas soportados | no disponible (independiente del idioma; opera sobre características acústicas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp16 e int8); los pesos FP32 legacy han sido eliminados |
| Dimension del embedding | 256 |
| Tamano del repositorio | 0,1 GB |
| Artefactos publicados | `wespeaker_voxceleb_resnet34.fp16.onnx` (12,7 MiB), `wespeaker_voxceleb_resnet34.int8.onnx` (21,6 MiB) |
| Pipeline | audio-to-audio |
| Ejecución soportada | CPU (x86_64 / ARM NEON), CUDA, DirectML, TensorRT, Hexagon HTP NPU (QNN) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura ResNet-34 adaptada a la extracción de embeddings de locutor, una elección habitual en el ecosistema WeSpeaker para verificación de hablante. La red procesa espectrogramas o características acústicas del audio y produce un vector de 256 dimensiones que representa la identidad vocal. Según la model card, el entrenamiento se realizó sobre VoxCeleb1+2, el corpus de referencia para verificación de locutor, aunque no se detalla el número de horas, la composición exacta del dataset, ni si se aplicaron técnicas de aumento de datos, funciones de pérdida específicas (como AAM-softmax o triplet loss) o etapas de refinamiento.

La innovación destacable no está en la arquitectura en sí, sino en la ingeniería de despliegue: el repositorio distribuye artefactos ONNX cuantizados con métricas de fidelidad verificables. El artefacto fp16 alcanza una similitud coseno de 0,999973 frente a FP32 y una SNR de 42,00 dB, mientras que el int8 logra 0,999901 y 37,05 dB. Se incluye un manifiesto `quant_manifest.json` (schema v1) con hashes SHA-256 para integridad, y una política de auto-selección de hardware que elige el artefacto y execution provider óptimos según la GPU (por ejemplo, fp8 o int8_qdq en Ada/Blackwell, int4_w4a16 en VRAM ajustada, y binarios EPContext precompilados para la NPU Hexagon HTP).

## Capacidades

- Extracción de embeddings de locutor de 256 dimensiones a partir de audio.
- Verificación de locutor (speaker verification): comparación de embeddings mediante similitud coseno para determinar si dos segmentos pertenecen al mismo hablante.
- Diarización de hablantes: los embeddings sirven como entrada para clustering HAC bayesiano y scoring PLDA, permitiendo segmentar una conversación por interlocutor.
- Ejecución acelerada por hardware: soporte de CPU con SIMD (x86_64 / ARM NEON), CUDA, DirectML, TensorRT y NPU Hexagon HTP (QNN) mediante compilación de contexto QDQ estático.
- Cuantización con auto-routing: selección automática del artefacto (fp16, int8, fp8, int4, QNN) según el execution provider y las capacidades del hardware.
- Integridad verificable: hashes SHA-256 por artefacto y manifiesto de cuantización.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje.

## Casos de uso

- Diarización de reuniones y transcripciones: el modelo extrae embeddings por segmento que, combinados con clustering HAC bayesiano, permiten etiquetar quién habla en cada momento de una reunión grabada, facilitando actas y búsqueda por interlocutor.
- Verificación biométrica de locutor: en sistemas de autenticación por voz, se comparan los embeddings de una muestra con los enrolados para confirmar la identidad del usuario, usando el artefacto int8 en CPU para despliegues de bajo coste.
- Análisis de llamadas de atención al cliente: permite separar las voces del agente y del cliente en grabaciones de call center, habilitando métricas de tiempo de habla, solapamientos y calidad de la interacción.
- Subtitulado y transcripción con etiquetas de hablante: integrado en pipelines ASR, asigna etiquetas de locutor a cada fragmento transcrito, útil en podcasts, entrevistas y contenido multimedia.
- Procesamiento en el borde (edge): gracias a los artefactos ONNX ligeros (12,7 MiB en fp16) y al soporte de NPU Hexagon HTP, puede ejecutarse en portátiles con Snapdragon X Elite o dispositivos ARM sin conexión a la nube, preservando la privacidad del audio.
- Investigación en biometría de voz: como extractor de referencia reproducible con licencia Apache 2.0, sirve para experimentar con clustering, PLDA y métricas EER/DCF sobre VoxCeleb y otros corpus.
- Indexación y búsqueda por voz en archivos audiovisuales: genera embeddings para cada segmento y permite búsquedas de "quién dijo qué" mediante similitud vectorial en grandes archivos de medios.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de verificación de locutor (EER, minDCF) sobre VoxCeleb. Sin embargo, sí incluye métricas de fidelidad de la cuantización frente a FP32:

| Artefacto | Precision | Similitud coseno vs FP32 | SNR (dB) | Tamano | Execution providers |
|---|---|---|---|---|---|
| `wespeaker_voxceleb_resnet34.fp16.onnx` | fp16 | 0,999973 | 42,00 | 12,7 MiB | CUDA, DirectML, TensorRT |
| `wespeaker_voxceleb_resnet34.int8.onnx` | int8 | 0,999901 | 37,05 | 21,6 MiB | CPU, CUDA |

No se han publicado resultados de benchmarks de precisión (EER, DCF) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los artefactos pesan 12,7 MiB (fp16) y 21,6 MiB (int8), por lo que la huella de memoria es mínima incluso con overhead de runtime.
- GPU recomendadas: cualquier GPU NVIDIA con SM >= 7.5 para el artefacto fp16 (Turing, Ampere, Ada, Blackwell); en Ada/Blackwell la política de auto-selección prefiere fp8 o int8_qdq. También funciona con DirectML en GPUs compatibles y con TensorRT.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo moderna (RTX 20xx en adelante) e incluso en iGPU mediante DirectML.
- CPU: ejecución universal con SIMD x86_64 o ARM NEON; el artefacto int8 está pensado para CPUExecutionProvider.
- NPU: soporte de Qualcomm Hexagon HTP (Snapdragon X Elite) mediante binarios EPContext precompilados (w4a16_qnn_ctx / w8a16_qnn_ctx).
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, TensorRT, QNN), con auto-routing mediante `quant_manifest.json`; no se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Embedding | Entrenamiento | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| diarizeapp/wespeaker-voxceleb-resnet34 | ResNet-34 | 256 dim | VoxCeleb1+2 | Apache 2.0 | ONNX (fp16, int8) | Artefactos cuantizados con manifiesto e integridad SHA-256 |
| WeSpeaker ResNet-34 original (pyannote/wespeaker) | ResNet-34 | 256 dim | VoxCeleb1+2 | no disponible | PyTorch / ONNX | Referencia upstream del ecosistema WeSpeaker; sin auto-routing de cuantización |
| SpeechBrain ECAPA-TDNN | ECAPA-TDNN | 192 dim | VoxCeleb | Apache 2.0 | PyTorch | Alternativa popular en verificación de locutor; mayor tamaño típico |
| NVIDIA TitaNet | TitaNet (1D conv) | 192/256 dim | Varios corpus | no disponible | NeMo (.nemo) | Orientado a ecosistema NeMo, no ONNX ligero |

La comparación cuantitativa de rendimiento (EER) no está disponible en la información proporcionada; los modelos alternativos se incluyen por categoría y ecosistema, no por resultados verificados en esta ficha.

## Limitaciones y advertencias

- No se han publicado métricas de precisión (EER, minDCF) en la información disponible, por lo que el rendimiento real en verificación y diarización no puede validarse a partir de la model card.
- Los sesgos del modelo dependen del corpus VoxCeleb1+2, que está sesgado hacia celebridades, ciertos acentos, idiomas y condiciones de grabación; el rendimiento puede degradarse en audio de dominio muy distinto (llamadas telefónicas, ruido, micrófonos lejanos).
- El modelo no es generativo: no produce texto ni respuestas; cualquier expectativa de "LLM de audio" es incorrecta.
- La diarización requiere componentes adicionales (clustering, PLDA, segmentación VAD) que no se incluyen en este repositorio.
- Aunque la licencia es Apache 2.0, el uso biométrico de verificación de locutor está sujeto a normativa de protección de datos (RGPD); es responsabilidad del integrador obtener consentimiento y evaluar el impacto.
- Los pesos FP32 legacy han sido eliminados del repositorio; quien necesite FP32 deberá recurrir a la fuente upstream de WeSpeaker.
- La información sobre idiomas, parámetros totales y datos exactos de entrenamiento no está disponible, lo que limita la reproducibilidad documental.
- El soporte de NPU Hexagon HTP requiere binarios EPContext precompilados específicos; no es un fallback genérico.

## Enlaces

- Hugging Face: https://huggingface.co/diarizeapp/wespeaker-voxceleb-resnet34
- Repositorio diarizeapp (mantenedor): https://github.com/benzy/diarize
- WeSpeaker (proyecto upstream): https://github.com/wenet-e2e/wespeaker
- VoxCeleb (dataset de entrenamiento): https://www.robots.ox.ac.uk/~vgg/data/voxceleb/
- ONNX Runtime (ejecución): https://onnxruntime.ai/
