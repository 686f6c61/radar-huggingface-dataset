# istupakov/gigaam-v2-onnx

## Resumen

GigaAM v2 ONNX es una exportación al formato ONNX del modelo de reconocimiento automático del habla GigaAM v2, desarrollado originalmente por el equipo de Sber (salute-developers) para el idioma ruso. Esta versión, publicada por el usuario istupakov, empaqueta los grafos ONNX oficiales para su uso directo con la librería `onnx-asr`, lo que simplifica la integración en aplicaciones de transcripción sin necesidad de gestionar el stack original de PyTorch.

El modelo ofrece dos variantes de decodificación: CTC (Connectionist Temporal Classification) y RNN-T (Recurrent Neural Network Transducer), identificadas como `gigaam-v2-ctc` y `gigaam-v2-rnnt`. Ambas se distribuyen en FP32 por defecto y con una exportación INT8 pre-cuantizada opcional, lo que permite elegir entre precisión y eficiencia según el hardware disponible.

Su relevancia radica en que cubre un nicho poco atendido por los modelos ASR multilingües dominantes: el reconocimiento de alta calidad específico para ruso, con un formato de despliegue ligero (ONNX) que funciona en CPU, CUDA, TensorRT, WebGPU o MLX. La licencia MIT facilita su adopción tanto en proyectos comerciales como de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para ASR (arquitectura base de GigaAM v2; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio; soporta grabaciones largas mediante VAD) |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 pre-cuantizado |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX de GigaAM v2, generada con el exportador oficial de GigaAM y empaquetada para `onnx-asr`. GigaAM v2 es un sistema de reconocimiento de voz para ruso que soporta dos cabeceras de decodificación: CTC, que emite predicciones por fotograma y las colapsa, y RNN-T, que incorpora un predictor autorregresivo y un joint network para modelar dependencias entre tokens. La variante RNN-T suele ofrecer mejor calidad a costa de mayor coste computacional, mientras que CTC es más rápida y sencilla.

No se dispone en la información proporcionada de detalles sobre el número de parámetros, el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste fino como RLHF (no aplicable a ASR) o especulación. La exportación FP32 se realizó con el exportador oficial del repositorio GigaAM, y la versión INT8 se ofrece como alternativa pre-cuantizada. El paquete incorpora integración con VAD (detección de actividad de voz) mediante Silero VAD para segmentar grabaciones largas y devolver marcas temporales de inicio y fin de cada segmento.

## Capacidades

- Reconocimiento automático del habla en ruso, con transcripción de audio a texto.
- Dos modos de decodificación seleccionables: CTC (`gigaam-v2-ctc`) y RNN-T (`gigaam-v2-rnnt`).
- Cuantización INT8 opcional para reducir requisitos de memoria y acelerar la inferencia.
- Segmentación de grabaciones largas mediante VAD (Silero VAD), con marcas temporales de inicio y fin por segmento.
- Ejecución en múltiples backends: CPU, CUDA, TensorRT, WebGPU y MLX (la disponibilidad depende del modelo y la variante de exportación).
- Integración sencilla vía la librería `onnx-asr` con una API de alto nivel (`load_model`, `recognize`, `with_vad`).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y entrevistas en ruso: el modelo convierte audio multi-hablante en texto; con VAD se obtienen segmentos con marcas temporales para alinear la transcripción con el audio.
- Subtitulado automático de vídeo: la salida con tiempos de inicio y fin por segmento permite generar ficheros de subtítulos sincronizados para contenido en ruso.
- Atención al cliente y centros de contacto: transcripción de llamadas grabadas para análisis de calidad, búsqueda de texto completo y generación de actas, ejecutable en CPU con la variante INT8.
- Archivado y búsqueda de audio: indexación de grandes volúmenes de grabaciones históricas en ruso para hacerlas consultables por texto.
- Aplicaciones de dictado y notas de voz: integración en apps de escritorio o móviles mediante ONNX Runtime, con despliegue local sin dependencia de la nube.
- Investigación en ASR para ruso: base reproducible y ligera (licencia MIT) para comparativas, ajuste fino o experimentos con distintas cabeceras de decodificación.
- Pipelines de accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos de habla rusa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño del repositorio es de 2,3 GB, lo que da una orientación del orden de magnitud del conjunto de pesos (FP32 + INT8 + variantes).
- La variante INT8 reduce el consumo de memoria respecto a FP32, lo que facilita su ejecución en equipos modestos.
- GPU recomendadas: no especificadas en la información proporcionada. El modelo puede ejecutarse en CPU (opción por defecto del quick start) y en CUDA, TensorRT, WebGPU o MLX según la variante de exportación.
- Cabe en GPU de consumo: previsiblemente sí, dada la naturaleza de un modelo ASR y el tamaño del repositorio, aunque no se confirma con cifras oficiales.
- Opciones de despliegue: `onnx-asr` (con `onnxruntime`), con soporte para CPU, CUDA, TensorRT, WebGPU y MLX. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a ASR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Decodificadores | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM v2 ONNX (este) | Ruso | CTC, RNN-T | FP32, INT8 | MIT | ONNX |
| Whisper (OpenAI) | Multilingue (incl. ruso) | Seq2seq | FP16, INT8 (segun runtime) | MIT | PyTorch, ONNX, GGML |
| Vosk (modelos rusos) | Ruso | CTC/Kaldi | Diversas | Apache 2.0 (varia) | Kaldi/ONNX |
| Silero STT | Ruso y otros | CTC | Diversas | MIT/CC | PyTorch, ONNX |

No se dispone de datos de benchmarks comparativos en la información proporcionada para cuantificar diferencias de precisión entre estas alternativas.

## Limitaciones y advertencias

- Solo soporta ruso; no es un modelo multilingüe.
- No se han publicado métricas de precisión (WER) en la información disponible, por lo que la calidad real en dominios concretos (acentos, ruido, jerga) debe validarse empíricamente.
- Riesgo de errores de transcripción en audio con ruido de fondo, solapamiento de hablantes o vocabulario técnico especializado.
- La segmentación de grabaciones largas depende de un VAD externo (Silero VAD); una detección de voz deficiente puede provocar cortes o pérdida de contenido.
- La variante INT8 puede degradar ligeramente la precisión respecto a FP32; conviene evaluar ambas en el caso de uso concreto.
- No se documentan sesgos específicos, pero al estar entrenado principalmente con datos en ruso, puede reflejar sesgos dialectales o demográficos del corpus de entrenamiento.
- Aunque la licencia es MIT (permisiva para uso comercial), conviene revisar las condiciones del modelo base GigaAM y de las dependencias (onnx-asr, onnxruntime, Silero VAD) antes de desplegar en producción.
- No incluye diarización de hablantes ni puntuación avanzada documentada; para esas funciones se requieren componentes adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/istupakov/gigaam-v2-onnx
- Repositorio GigaAM (salute-developers): https://github.com/salute-developers/GigaAM
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Exportación ONNX oficial de GigaAM: https://github.com/salute-developers/GigaAM#onnx-export-and-inference
