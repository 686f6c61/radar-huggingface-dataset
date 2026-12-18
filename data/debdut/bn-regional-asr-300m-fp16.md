# debdut/bn-regional-asr-300m-fp16

## Resumen

bn-regional-asr-300m-fp16 es una conversión a MLX en FP16 sin cuantizar del modelo cykyy/bn-regional-asr-300m, un sistema de reconocimiento automático del habla (ASR) basado en la arquitectura Wav2Vec2 CTC (omniASR_CTC_300M_v2) y afinado sobre el corpus RegSpeech12. Está diseñado para transcribir bengalí (script bengalí) cubriendo 12 dialectos regionales, un caso de uso poco habitual porque la mayoría de los modelos ASR multilingües tienen un rendimiento muy desigual en variantes dialectales del bengalí.

El modelo tiene 325.982.768 parámetros (aproximadamente 326 millones), 24 capas, dimensión de modelo d_model=1024 y un vocabulario de 10.288 tokens. Su tamaño de repositorio es de 0,7 GB, con pesos en formato safetensors y una huella en disco de 652,0 MB en FP16. La conversión a MLX está orientada a ejecución local en hardware Apple Silicon, con un script de inferencia (infer_mlx.py) que soporta transcripción de audio único, inferencia por fragmentos para audio largo, marcas de tiempo a nivel de token y modo de benchmark por lotes mediante manifiesto JSON.

Es relevante ahora porque ofrece una alternativa ligera y ejecutable en portátiles con chip Apple para ASR dialectal en bengalí, con un rendimiento medido de RTFx 89,92x y un pico de memoria Metal de 1.219,7 MB, lo que permite desplegarlo sin GPU dedicada ni infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 CTC (omniASR_CTC_300M_v2), 24 capas, d_model=1024, vocabulario de 10.288 tokens |
| Parametros totales | 325.982.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio por fragmento de 30,0 s por defecto en infer_mlx.py) |
| Tipos de cuantizacion | FP16 sin cuantizar (16,00 bits medios) |
| Idiomas soportados | Bengalí (bn), script bengalí, 12 dialectos regionales |
| Licencia | no disponible |
| Formato de pesos | safetensors (conversión MLX) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Wav2Vec2 con cabeza CTC (omniASR_CTC_300M_v2): 24 capas de transformer, dimensión de modelo d_model=1024 y un vocabulario de salida de 10.288 tokens. La cabeza CTC permite transcripción sin alineamiento explícito y marcas de tiempo a nivel de token, lo que explica que el script de inferencia exponga la opción --timestamps. El tamaño de 326 millones de parámetros lo sitúa en la gama media de los modelos ASR basados en Wav2Vec2, con un equilibrio entre precisión y huella de memoria.

El modelo original (cykyy/bn-regional-asr-300m) fue afinado sobre RegSpeech12, un corpus de habla bengalí con 12 dialectos regionales. Esta ficha corresponde a la conversión a MLX en FP16 sin cuantizar, realizada por el autor debdut; no se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de optimización como RLHF o DPO, que en un modelo ASR CTC no resultan aplicables en el sentido habitual. La innovación destacable de esta versión es la conversión a MLX con inferencia por fragmentos (chunk-sec, 30,0 s por defecto) para audio largo, lo que permite procesar grabaciones extensas sin cargar todo el audio en memoria.

## Capacidades

- Reconocimiento automático del habla en bengalí (script bengalí) con cobertura de 12 dialectos regionales.
- Transcripción de audio de un solo archivo mediante la opción --audio.
- Inferencia por fragmentos para audio largo (--chunk-sec, valor por defecto 30,0 s; 0 para audio completo).
- Marcas de tiempo a nivel de token (--timestamps).
- Modo de benchmark por lotes mediante manifiesto JSON (--manifest, --lang bn, --out).
- Ejecución local en hardware Apple Silicon mediante MLX, con pico de memoria Metal de 1.219,7 MB.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada distinto de la transcripción o modo de razonamiento extendido.

## Casos de uso

- Transcripción de entrevistas y grabaciones de campo en bengalí dialectal: el modelo cubre 12 variantes regionales, por lo que es adecuado para proyectos de documentación lingüística o investigación sociolingüística donde los modelos ASR genéricos fallan en dialectos no estándar. La inferencia por fragmentos de 30,0 s permite procesar grabaciones largas sin agotar la memoria.
- Subtitulado y transcripción con marcas de tiempo: la opción --timestamps genera marcas de tiempo a nivel de token, útil para alinear subtítulos o para anotación temporal en corpus de audio.
- Procesamiento por lotes de archivos de audio: el modo --manifest con --lang bn permite evaluar o transcribir conjuntos de clips en una sola pasada, adecuado para pipelines de evaluación o para procesar archivos de un archivo histórico.
- Aplicaciones de accesibilidad en dispositivos Apple: al ejecutarse en MLX con 652,0 MB en disco y 1.219,7 MB de pico de memoria Metal, puede integrarse en aplicaciones de escritorio para macOS que transcriban voz en bengalí sin conexión a la nube.
- Evaluación comparativa de ASR dialectal: el script incluye un modo de benchmark que reporta WER y CER por idioma, útil para comparar variantes del modelo o corpus de evaluación en un entorno reproducible.
- Transcripción offline en entornos con requisitos de privacidad: al ejecutarse localmente en Apple Silicon, los datos de audio no salen del dispositivo, lo que encaja en escenarios sanitarios, legales o periodísticos con datos sensibles.
- Preprocesado para pipelines de NLP en bengalí: la salida de transcripción con marcas de tiempo puede alimentar sistemas posteriores de búsqueda, resumen o indexación de audio.

## Benchmarks y rendimiento

Datos publicados en la model card sobre eval_data/manifest.json (bengalí, 8 clips, 101,94 s):

| Metrica | Valor |
|---|---|
| Avg Bits | 16,00 |
| Disk Size | 652,0 MB |
| Peak Metal Memory | 1.219,7 MB |
| Load Time | 0,11 s |
| RTFx | 89,92x |
| WER global | 39,47 % |
| CER global | 10,68 % |

| Idioma | WER % | CER % |
|---|---:|---:|
| bn | 39,47 | 10,68 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1.219,7 MB de pico de memoria Metal en FP16, según la medición del autor; en disco, 652,0 MB.
- GPU recomendadas: hardware Apple Silicon con soporte Metal (MLX); no se especifican modelos concretos de chip en la información disponible.
- Cabe en GPU de consumo: sí, en chips Apple Silicon de gama media y alta; no se dispone de datos para GPUs NVIDIA/AMD porque la conversión es específica de MLX.
- Opciones de despliegue: MLX mediante infer_mlx.py (script incluido en el repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 89,92x y tiempo de carga de 0,11 s según la model card; no se dispone de latencia por clip individual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bn-regional-asr-300m-fp16 (este) | 325.982.768 | Fragmentos de 30,0 s por defecto | WER 39,47 %, CER 10,68 %, RTFx 89,92x (bn, 8 clips) | no disponible | Hugging Face, MLX |
| cykyy/bn-regional-asr-300m (original) | no disponible (mismo origen, 300M) | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos ASR en bengalí | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- El WER de 39,47 % es alto en términos absolutos; el CER de 10,68 % es más bajo, lo que sugiere errores a nivel de palabra más que de carácter, pero el rendimiento puede ser insuficiente para producción sin revisión humana.
- La evaluación se realizó sobre solo 8 clips y 101,94 s de audio, una muestra muy pequeña que limita la fiabilidad de las métricas.
- La licencia no está disponible; no se puede confirmar el uso comercial sin consultar el modelo original (cykyy/bn-regional-asr-300m).
- La conversión es específica de MLX y está orientada a Apple Silicon; no se proporcionan pesos GGUF, ONNX ni safetensors estándar listos para otros runtimes.
- El modelo cubre únicamente bengalí con 12 dialectos regionales; no se dispone de información sobre otros idiomas.
- No se dispone de información sobre sesgos, riesgo de alucinación en transcripción (por ejemplo, inserciones en audio con ruido) ni sobre el comportamiento en audio fuera de dominio.
- La ventana de fragmento por defecto es de 30,0 s; audio más largo requiere usar --chunk-sec o el modo de audio completo, con el coste de memoria asociado.
- No se dispone de información sobre el proceso de entrenamiento, la composición del corpus RegSpeech12 ni posibles limitaciones de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/bn-regional-asr-300m-fp16
- Modelo original: https://huggingface.co/cykyy/bn-regional-asr-300m
- Corpus RegSpeech12: no disponible (no se proporciona enlace en la información disponible)
- Paper de Wav2Vec2 / omniASR_CTC_300M_v2: no disponible
- Repositorio de código: no disponible (el script infer_mlx.py se menciona dentro del repositorio de Hugging Face)
