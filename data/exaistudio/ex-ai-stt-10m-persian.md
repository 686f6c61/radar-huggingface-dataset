# EXAiStudio/EX-AI-STT-10M-Persian

## Resumen

EX-AI-STT-10M-Persian es un modelo de reconocimiento automático del habla (ASR) para persa desarrollado por EXAiStudio, entrenado desde cero sin partir de pesos preentrenados de ningún modelo de voz. Convierte audio de habla persa en texto persa mediante una arquitectura Wav2Vec2 con decodificador CTC. El modelo tiene aproximadamente 9 millones de parámetros reales (el nombre "10M" es un redondeo) y un tamaño de archivo de unos 36 MB en `model.safetensors`.

Se trata de un modelo de investigación, no de producción: fue entrenado sobre los primeros 8000 ejemplos del dataset `pymmdrza/Common-Voice-Speech-26.0-Persian-Clean` (que contiene 33 452 ejemplos en total), en 6 etapas (V1 a V6) con un total de 26 épocas sobre los mismos 8000 ejemplos, empleando una NVIDIA Tesla T4 de 16 GB durante aproximadamente 7 horas. Su relevancia radica en ser un modelo muy ligero (36 MB) y de licencia MIT, útil para prototipado y experimentación en ASR persa con recursos mínimos.

La entrada debe ser audio mono a 16 kHz y la salida es texto persa mediante decodificación CTC. Soporta exclusivamente persa (`fa`); no está entrenado para inglés ni otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 con decodificador CTC (Wav2Vec2ForCTC) |
| Parametros totales | 9 606 309 (aproximadamente 9 M; "10M" es un redondeo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; la ventana depende de la longitud del audio de entrada, no se especifica) |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors y ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | Persa (`fa`) únicamente |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, ~36 MB) y ONNX |

## Arquitectura y entrenamiento

El modelo es un Wav2Vec2ForCTC entrenado desde cero, sin utilizar pesos preentrenados de ningún modelo de voz. La arquitectura combina un extractor de características convolucional con un transformer codificador y una cabeza de clasificación CTC para la transcripción directa de secuencias de audio a texto. La frecuencia de muestreo esperada es de 16 kHz, con entrada mono en WAV.

El entrenamiento se realizó en 6 etapas consecutivas (V1 a V6), donde cada etapa continuaba el entrenamiento desde el modelo final de la anterior. V1 fue de 1 época y V2 a V6 de 5 épocas cada una, sumando 26 épocas totales sobre los mismos 8000 ejemplos del split de entrenamiento de `pymmdrza/Common-Voice-Speech-26.0-Persian-Clean`. El hardware empleado fue una NVIDIA Tesla T4 de 16 GB, con un tiempo total de entrenamiento de aproximadamente 7 horas para todas las etapas. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Reconocimiento automático del habla (ASR) para persa: transcripción de audio persa a texto persa mediante CTC.
- Entrada de audio mono a 16 kHz en formato WAV.
- Decodificación CTC directa (sin modelo de lenguaje externo mencionado).
- Salida en texto persa.
- No soporta otros idiomas distintos del persa.
- No se menciona soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada más allá del ASR ni modo de razonamiento (thinking mode).
- Capacidad multilingüe: no disponible (solo persa).

## Casos de uso

- Prototipado de ASR persa: el modelo permite construir rápidamente una demo de transcripción de voz a texto en persa con solo 36 MB de pesos, adecuado para validar pipelines de audio antes de invertir en modelos mayores.
- Investigación académica sobre entrenamiento desde cero: sirve como referencia reproducible para estudiar cómo se comporta un Wav2Vec2 pequeño entrenado con 8000 ejemplos y 26 épocas en un idioma concreto.
- Transcripción de notas de voz cortas y limpias: para audios breves de habla persa clara, el modelo puede generar transcripciones utilizables con revisión manual posterior.
- Aplicaciones educativas de aprendizaje de persa: integración en herramientas que conviertan ejercicios de pronunciación en texto para comparar con la referencia.
- Evaluación de calidad de datasets de voz persa: usar el modelo para transcribir muestras y detectar discrepancias con las etiquetas del dataset como control de calidad aproximado.
- Experimentación con despliegue ligero: al caber en CPU y en GPUs de gama baja, permite probar pipelines de inferencia (transformers, ONNX) en entornos con recursos limitados.
- Base para fine-tuning posterior: al estar entrenado desde cero y con licencia MIT, puede servir como punto de partida para ajustes con datos propios de habla persa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente muestra 5 ejemplos de transcripción donde la salida coincide total o parcialmente con la referencia (por ejemplo, "خب تو چیکار می کنی" transcrito exactamente, y casos con errores como "زاهر" en lugar de "ظاهر" o "تفقیقات" en lugar de "تحقیقات"), sin métricas agregadas como WER o CER.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~9 M de parámetros y pesos de ~36 MB, la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; el propio entrenamiento se realizó en una NVIDIA Tesla T4 de 16 GB, muy por encima de lo necesario para inferencia.
- Cabe en GPU consumer: sí, en cualquier GPU consumer (incluso integradas) y en CPU.
- Opciones de despliegue: transformers (pipeline o processor + model), ONNX (el repo incluye formato ONNX), y cualquier runtime compatible con safetensors/ONNX; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a este tipo de modelo ASR).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera baja latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas con otros modelos en la información disponible. Como referencia estructural, este modelo (~9 M de parámetros, Wav2Vec2 CTC, solo persa, MIT) es de escala mucho menor que los modelos ASR multilingües habituales tipo Whisper (que parten de cientos de millones de parámetros y soportan muchos idiomas), pero no se dispone de cifras comparativas de rendimiento en la información proporcionada.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EX-AI-STT-10M-Persian | ~9 M | No disponible | Persa | MIT | Hugging Face (EXAiStudio) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de investigación, no de producción: el autor indica explícitamente que no debe usarse para decisiones médicas, legales, de seguridad o de alto riesgo.
- Entrenado con solo 8000 ejemplos y 26 épocas: la cobertura de vocabulario, acentos y condiciones acústicas es limitada.
- Funciona mejor con habla persa clara, corta y limpia; puede fallar con audio ruidoso, habla rápida, acentos marcados, audio largo, solapamiento de hablantes, música, números, nombres propios y palabras poco frecuentes.
- Puede omitir o repetir caracteres en la transcripción.
- Solo persa: el audio en otros idiomas produce salidas no fiables.
- La calidad de salida depende fuertemente de la calidad del audio de entrada.
- Licencia MIT: permite uso comercial, pero el propio autor desaconseja su uso en entornos de producción o de alto riesgo sin revisión manual.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/EXAiStudio/EX-AI-STT-10M-Persian
- Dataset de entrenamiento: https://huggingface.co/datasets/pymmdrza/Common-Voice-Speech-26.0-Persian-Clean
