# EXAiStudio/EX-AI-STT-English

## Resumen

EX-AI-STT-English es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por EXAiStudio, entrenado desde cero con una arquitectura Wav2Vec2 combinada con CTC. Con aproximadamente 9,6 millones de parámetros, es un modelo deliberadamente pequeño orientado a investigación y experimentación, no a producción.

El modelo se ha entrenado exclusivamente sobre el subconjunto "clean" de LibriSpeech (train.100 + train.360) durante 22 épocas, sin preentrenamiento sobre modelos mayores ni transferencia desde otros idiomas. Su interés radica en servir como referencia didáctica de un pipeline ASR completo y reproducible, con un coste computacional muy bajo y una licencia MIT permisiva.

Aunque la model card declara licencia MIT y etiquetas de investigación, la propia documentación indica que está pensado para uso investigador y educativo, y reconoce debilidades claras en acentos marcados, ruido de fondo y frases muy largas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 + CTC |
| Parámetros totales | 9.605.024 (~9,6 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors y ONNX) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |
| Pipeline | automatic-speech-recognition |
| Tamaño del repositorio | 0,1 GB |
| Dataset de entrenamiento | openslr/librispeech_asr (train.100 + train.360) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Wav2Vec2 con cabeza CTC (Connectionist Temporal Classification), el esquema clásico de ASR que permite alinear secuencias de audio y transcripciones sin necesidad de alineamientos forzados. Con ~9,6 M de parámetros, se trata de una variante muy reducida del Wav2Vec2 original, diseñada para entrenarse desde cero en un entorno de recursos limitados.

El entrenamiento se realizó sobre LibriSpeech Clean (train.100 y train.360), es decir, alrededor de 460 horas de audio en inglés, durante 22 épocas en fases sucesivas con datos nuevos y evaluación continua sobre muestras no vistas. El coste total reportado fue de aproximadamente 8 horas y 33 minutos (unos 70 minutos por cada 3 épocas). No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa; tampoco se detalla el tokenizador ni el preprocesado acústico más allá del uso estándar de `Wav2Vec2Processor`.

## Capacidades

- Transcripción de voz a texto en inglés sobre audio limpio.
- Reconocimiento de estructura de frase y de la mayoría de palabras en enunciados de longitud media.
- Funcionamiento en modo offline con pesos ligeros (repo de 0,1 GB).
- Compatibilidad con el ecosistema `transformers` mediante `Wav2Vec2ForCTC` y `Wav2Vec2Processor`.
- Exportación a ONNX para inferencia en entornos sin PyTorch.
- No dispone de soporte de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento.
- No es multilingüe: solo inglés.

## Casos de uso

- Prototipado académico de pipelines ASR: sirve como línea base reproducible para comparar técnicas de preprocesado, aumentado de datos o decodificación sobre LibriSpeech Clean sin incurrir en costes de GPU elevados.
- Docencia y formación: su tamaño (~9,6 M de parámetros) y su entrenamiento desde cero lo convierten en un ejemplo práctico para explicar cómo funciona Wav2Vec2 + CTC y cómo se evalúa un sistema ASR.
- Transcripción de audios de dominio controlado: grabaciones de voz clara en inglés americano, como notas de voz o entrevistas con micrófono cercano y sin ruido, donde la calidad acústica es alta.
- Verificación de hipótesis de investigación: permite validar rápidamente si una mejora en el dataset o en el esquema de entrenamiento produce ganancias medibles antes de escalar a modelos mayores.
- Integración en aplicaciones de bajo consumo: al caber en CPU y exportarse a ONNX, puede embeberse en demos locales o entornos con recursos muy limitados para tareas de transcripción puntual.
- Generación de datasets sintéticos de texto a partir de audio: útil para crear transcripciones preliminares que luego se revisan manualmente en proyectos de anotación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye dos ejemplos cualitativos sobre muestras no vistas:

| Ejemplo | Referencia | Predicción |
|---|---|---|
| 1 | THUS SHE CHANCED TO DISCOVER THAT SHE HAD NOTHING TO DO | THUS SHE CHANST TO DISCOVER THAT SHE HAD MTING TO DO |
| 2 | I TELL YOU ALL I WANT TO KNOW IS THE ROAD I MUST TRAVEL I WILL PAY THE FELLOW TO HIS SATISFACTION I WILL GIVE HIM ANYTHING IN REASON | I TEL YU OEL T NO IS THE ROD IN MUS TEL IWIL PATE THELETO HE SEASTETION I WIL GIFU INYTHING IV RESON |

Los ejemplos muestran que el modelo captura la estructura general de la frase, pero comete errores frecuentes de ortografía y segmentación, especialmente en enunciados largos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (el modelo pesa ~38 MB en parámetros); el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Funciona en CPU sin problemas.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) y en Raspberry Pi o portátiles modestos.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime (hay pesos ONNX en el repo), y potencialmente `optimum` para exportación y ejecución optimizada. No se menciona soporte nativo en vLLM, llama.cpp, Ollama ni TGI, que no están orientados a ASR.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera inferencia en tiempo real o más rápida en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EX-AI-STT-English | ~9,6 M | no disponible | cualitativo, sin WER publicado | MIT | Hugging Face |
| wav2vec2-base-960h (Facebook) | ~95 M | ~10 s de audio por chunk | WER ~3,4 % en LibriSpeech test-clean | Apache 2.0 / MIT según variante | Hugging Face |
| Whisper tiny (OpenAI) | ~39 M | 30 s por ventana | WER ~7,6 % en LibriSpeech test-clean | MIT | Hugging Face |
| Wav2Vec2 XLS-R pequeño | cientos de M | variable | multilingüe, WER menor | MIT / CC-BY | Hugging Face |

Nota: los valores de WER de los modelos comparativos son referencias ampliamente conocidas de sus respectivas model cards; no provienen de la información proporcionada para EX-AI-STT-English. El modelo de EXAiStudio es entre 4 y 10 veces más pequeño que las alternativas, lo que explica su menor precisión y su carácter experimental.

## Limitaciones y advertencias

- Modelo de investigación: la propia model card indica explícitamente que no está listo para producción.
- Precisión limitada: errores frecuentes de ortografía y segmentación, visibles incluso en los ejemplos publicados.
- Sensibilidad a acentos y dialectos: funciona mejor con inglés americano claro y empeora con acentos fuertes, dialecto escocés y otras variantes.
- Ruido de fondo: el entrenamiento solo con LibriSpeech Clean implica un rendimiento pobre en audio ruidoso o con reverberación.
- Frases muy largas: la calidad cae en enunciados extensos.
- Monolingüe: solo inglés; no soporta castellano ni otros idiomas.
- Sin métricas publicadas: no hay WER ni otros benchmarks oficiales, lo que dificulta la comparación objetiva.
- Licencia: MIT según los metadatos, pero la model card restringe el uso a fines de investigación y educativos; conviene revisar la compatibilidad antes de un uso comercial.
- Sin soporte de herramientas ni agentes: no es un modelo de propósito general, solo ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EXAiStudio/EX-AI-STT-English
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- Documentación de Wav2Vec2 en transformers: https://huggingface.co/docs/transformers/model_doc/wav2vec2
- Perfil del autor: https://huggingface.co/EXAiStudio
