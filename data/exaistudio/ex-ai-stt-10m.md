# EXAiStudio/EX-AI-STT-10M

## Resumen

EX-AI-STT-10M es un modelo de reconocimiento automático del habla (ASR) para persa (farsi) desarrollado por EXAiStudio. Convierte audio hablado en persa a texto escrito en persa y se entrenó desde cero, sin partir de pesos preentrenados de ningún otro modelo de voz. La arquitectura es Wav2Vec2 con decodificador CTC (Wav2Vec2ForCTC), con aproximadamente 9,6 millones de parámetros reales (el nombre "10M" es un redondeo) y un fichero de pesos de unos 36 MB en safetensors.

El modelo está pensado como modelo de investigación y prototipado, no como modelo de producción. Se entrenó sobre los primeros 8000 ejemplos del split de entrenamiento del dataset pymmdrza/Common-Voice-Speech-26.0-Persian-Clean (que contiene 33452 ejemplos en total), en 6 etapas (V1 a V6) que suman 26 épocas, con un tiempo total de entrenamiento de unas 7 horas en una NVIDIA Tesla T4 de 16 GB.

Su relevancia radica en ser un modelo muy ligero (36 MB) y de licencia MIT para ASR en persa, un idioma con menos recursos que el inglés, lo que facilita experimentación y despliegue en entornos con recursos muy limitados, aunque con las limitaciones propias de un modelo entrenado con pocos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 con decodificador CTC (Wav2Vec2ForCTC) |
| Parametros totales | 9.606.309 (aproximadamente 9,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; entrada mono a 16 kHz) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors y ONNX; no se documentan cuantizaciones específicas) |
| Idiomas soportados | persa (fa) únicamente |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, ~36 MB) y ONNX |

## Arquitectura y entrenamiento

El modelo es un Wav2Vec2ForCTC: un codificador convolucional y transformer de Wav2Vec2 seguido de una cabeza de clasificación con decodificación CTC para producir texto a partir de audio. Según la model card, se entrenó desde cero, sin usar pesos preentrenados de ningún modelo de voz, lo que lo diferencia de la mayoría de modelos ASR disponibles, que parten de checkpoints preentrenados.

El entrenamiento se realizó en 6 etapas (V1 a V6), donde cada etapa continuaba el entrenamiento desde el modelo final de la etapa anterior. V1 fue de 1 época y V2 a V6 de 5 épocas cada una, sumando 26 épocas sobre los mismos 8000 ejemplos. La entrada es audio mono a 16 kHz y la salida es texto persa mediante decodificación CTC. El entrenamiento completo llevó unas 7 horas en una Tesla T4 de 16 GB. No se documentan técnicas adicionales como RLHF, DPO o decodificación especulativa.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en persa (farsi).
- Entrada de audio mono a 16 kHz (WAV) y salida de texto persa mediante decodificación CTC.
- Modelo ligero (9,6 M de parámetros, ~36 MB) adecuado para inferencia en CPU o GPU de gama baja.
- Disponible en formato transformers y ONNX, lo que facilita su integración en distintos entornos.
- Soporte exclusivo de persa: no reconoce inglés ni otros idiomas de forma fiable.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, visión ni audio más allá de la transcripción ASR.
- Capacidades multilingües: no; solo persa.

## Casos de uso

- Prototipado de transcripción de voz en persa: usar el pipeline de ASR de transformers para convertir grabaciones cortas y limpias en texto y evaluar la viabilidad de un sistema de transcripción antes de invertir en modelos mayores.
- Aplicaciones de aprendizaje de persa: transcribir frases habladas por estudiantes para compararlas con la referencia y ofrecer retroalimentación básica, dado el pequeño tamaño del modelo y su licencia MIT.
- Experimentación académica en ASR desde cero: servir como línea base reproducible para investigar el entrenamiento de Wav2Vec2 sin pesos preentrenados en un idioma con pocos recursos, con un coste de cómputo muy bajo (7 horas en una T4).
- Integración en dispositivos con recursos limitados: al ocupar ~36 MB y soportar ONNX, puede desplegarse en entornos embebidos o en CPU para transcripción offline de audio corto en persa.
- Generación de subtítulos para vídeos o audios cortos en persa con habla clara y sin ruido, revisando manualmente la salida por las limitaciones del modelo.
- Evaluación comparativa de datasets persas: usar el modelo como punto de partida para medir el impacto de ampliar el conjunto de entrenamiento más allá de los 8000 ejemplos utilizados.
- Filtrado o indexación de audio en persa: transcribir clips breves para búsqueda por texto en archivos de audio, siempre con verificación humana en casos importantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo incluye cinco ejemplos cualitativos en los que la salida coincide parcial o totalmente con la referencia; no se reportan métricas como WER, CER ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 9,6 M de parámetros y ~36 MB en safetensors, cabe holgadamente en cualquier GPU consumer y puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento se realizó en una NVIDIA Tesla T4 de 16 GB, y para inferencia basta con GPUs de gama baja o incluso CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: transformers (pipeline de automatic-speech-recognition), ONNX Runtime; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia estructural, el modelo se diferencia de otros ASR persas por su entrenamiento desde cero sin pesos preentrenados, su tamaño reducido (9,6 M de parámetros) y su licencia MIT, pero no se han encontrado en la información disponible métricas ni comparativas con alternativas como Whisper u otros modelos Wav2Vec2 persas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EX-AI-STT-10M | 9,6 M | no disponible | no disponible | MIT | Hugging Face (EXAiStudio/EX-AI-STT-10M) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigación, no de producción: la model card indica explícitamente que no debe usarse para decisiones médicas, legales, de seguridad ni de alto impacto.
- Entrenado con solo 8000 ejemplos, por lo que su cobertura léxica y acústica es limitada.
- Funciona mejor con habla persa clara, corta y limpia; puede fallar con audio ruidoso, habla rápida, acentos marcados, audio largo, hablantes superpuestos, música, números, nombres propios y palabras poco frecuentes.
- Puede omitir o repetir caracteres en la transcripción.
- Solo soporta persa; con audio en otros idiomas la salida no es fiable.
- La calidad de la salida depende directamente de la calidad del audio de entrada.
- Riesgo de alucinación y errores de transcripción: se recomienda revisión manual en cualquier caso de uso importante.
- Licencia MIT: permite uso comercial, pero la propia model card desaconseja su uso en entornos críticos.
- No se documentan sesgos específicos más allá de las limitaciones de dominio y datos indicadas.

## Enlaces

- Hugging Face: https://huggingface.co/EXAiStudio/EX-AI-STT-10M
- Dataset de entrenamiento: https://huggingface.co/datasets/pymmdrza/Common-Voice-Speech-26.0-Persian-Clean
- Repositorio citado en la model card: EXAiStudio/EX-AI-STT-10M-Persian (no se proporciona URL directa en la información disponible)
