# matreek/mat-tts-v2

## Resumen

Mat-TTS v2 es un modelo de síntesis de voz (text-to-speech) en ruso desarrollado por el usuario matreek, sucesor de Mat-TTS v1. Se trata de un sistema paralelo de generación de voz que combina conceptos discretos multiescala con Conditional Flow Matching (CFM), bajo una arquitectura denominada NCM-CFM. El modelo opera a 24 kHz con vocoder Vocos y fue entrenado desde cero sobre 1.110,7 horas de audiolibros de estudio, habla moderna limpia y diálogos emocionales.

El modelo resuelve el problema de la síntesis de voz en ruso de alta calidad con clonación zero-shot y control de estrés silábico, un aspecto crítico en ruso donde la posición del acento cambia el significado de las palabras. Su innovación principal es la generación paralela next-scale: predice 894 tokens acústicos discretos en 9 escalas de grueso a fino, lo que le permite alcanzar velocidades de aproximadamente 9-10 veces tiempo real en una RTX 4070 (RTF 0,096-0,110) y funcionar más rápido que tiempo real en CPU con cuantización INT8 (RTF 0,77).

Con 353,9 millones de parámetros y un repositorio de 3,1 GB, el modelo se distribuye en cuatro formatos listos para producción (FP32, BF16, INT8 PyTorch y ONNX INT8-híbrido), todos en formato safetensors sin pickle. Es relevante ahora porque ofrece clonación de voz sin transcripción de referencia, 168 voces de estudio deterministas por semilla y despliegue sin PyTorch mediante ONNX, lo que reduce significativamente la barrera de integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NCM-CFM (conceptos discretos multiescala + Conditional Flow Matching), generación paralela next-scale |
| Parametros totales | 353.945.538 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | FP32, BF16, INT8 (PyTorch), ONNX INT8-híbrido |
| Idiomas soportados | ruso (ru) |
| Licencia | openrail |
| Formato de pesos | safetensors (FP32, BF16, INT8), ONNX (INT8-híbrido) |
| Frecuencia de muestreo | 24 kHz |
| Vocoder | Vocos |
| Tokens acústicos por generación | 894 tokens en 9 escalas [2, 4, 8, 16, 32, 64, 128, 256, 384] |
| Fonemas | 60 (G2P Avanesov determinista) |
| Acento ruso | RUAccent (turbo3.1) con overrides manuales con `+` |
| Voces de estudio | 168 narradores (prior GMM) |
| Vector de identidad de voz | 512-dim WeSpeaker CAM++ LM |
| Prompt acústico de clonación | 32 tokens (Perceiver) |

## Arquitectura y entrenamiento

Mat-TTS v2 emplea una arquitectura NCM-CFM que combina un esquema de conceptos discretos multiescala con Conditional Flow Matching. El modelo predice 894 tokens acústicos discretos organizados en 9 escalas de resolución creciente ([2, 4, 8, 16, 32, 64, 128, 256, 384]), generándolos de forma paralela en lugar de autorregresiva secuencial. Incorpora un mecanismo de doble auto-reranking CTC auxiliar controlado por el parámetro `n_candidates`, que permite generar múltiples candidatos y seleccionar el mejor. La síntesis final se realiza con el vocoder Vocos a 24 kHz.

El entrenamiento se realizó desde cero sobre 1.110,7 horas de audio, combinando cuatro datasets: Vikhrmodels/ToneBooksPlus (audiolibros), lab260/biggest_ru_book_balalaika (audiolibros rusos), lab260/espeech_balalaika y langswap/dialogs-ru-emotional-conversations (diálogos emocionales). El sistema de texto utiliza RUAccent (turbo3.1) para la predicción de acento y un G2P determinista Avanesov con 60 fonemas, permitiendo overrides manuales de estrés mediante el carácter `+`. La clonación de voz extrae un vector de identidad de 512 dimensiones mediante WeSpeaker CAM++ LM y un prompt acústico de 32 tokens vía Perceiver, integrado directamente en el checkpoint CFM (stage1_encoder incluido). No se especifica en la información disponible si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Síntesis de voz en ruso a 24 kHz con calidad de estudio.
- Generación paralela next-scale: 894 tokens acústicos en 9 escalas con doble auto-reranking CTC (`n_candidates`).
- Clonación de voz zero-shot sin transcripción de referencia, a partir de clips limpios de 3-10 s en `.wav`, `.flac` o `.mp3`.
- Voces de estudio deterministas: 168 narradores (masculinos y femeninos) seleccionables por `--voice-seed` y `--gender` sin audio de referencia.
- Control de acento ruso con RUAccent (turbo3.1) y overrides manuales de estrés con `+` (por ejemplo, `з+амок` frente a `зам+ок`).
- Fonemización determinista con G2P Avanesov de 60 fonemas.
- Control de velocidad de habla mediante el parámetro `speed`.
- Despliegue sin PyTorch mediante ONNX INT8-híbrido para inferencia en CPU.
- No se mencionan en la información disponible capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de clonación.

## Casos de uso

- Audiolibros y narración profesional: el modelo ofrece 168 voces de estudio deterministas por semilla, ideales para narración consistente de capítulos largos sin necesidad de audio de referencia, con calidad de 24 kHz y vocoder Vocos.
- Clonación de voz para doblaje y localización: con clips de referencia de 3-10 s y sin transcripción, se puede replicar la identidad vocal de un actor para doblar contenido al ruso manteniendo coherencia de personaje.
- Asistentes de voz y atención al cliente en ruso: la velocidad de inferencia (RTF 0,096-0,110 en RTX 4070, RTF 0,77 en CPU INT8) permite respuestas en tiempo real en sistemas conversacionales con despliegue ONNX sin PyTorch.
- Síntesis para accesibilidad y lectura de contenido: conversión de texto a voz de alta calidad para lectores de pantalla, con control de acento que garantiza pronunciación correcta de palabras ambiguas en ruso.
- Generación de contenido educativo y científico: el modelo maneja vocabulario técnico (muestras de ciencia y noticias) con pronunciación controlada, adecuado para cursos, podcasts y divulgación.
- Producción de diálogos emocionales: entrenado con diálogos emocionales, puede generar conversaciones multi-voz para videojuegos, audiodramas o contenido de entretenimiento.
- Integración en pipelines de CI/CD para generación de audio por lotes: los formatos INT8 (383 MB) y ONNX (584 MB) permiten despliegue en contenedores ligeros y procesamiento por lotes en CPU sin GPU.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| RTF en RTX 4070 | 0,096-0,110 | FP32/BF16, `n_candidates` por defecto |
| RTF en CPU | 0,77 | INT8, `n_candidates=1` |
| RTF en CPU (ONNX) | 0,51-0,66 | ONNX INT8-híbrido, sin PyTorch |
| VRAM pico en GPU | 3,64 GB | FP32 |
| SNR máximo | 35 (unidad no especificada) | FP32 |

No se han publicado resultados de benchmarks comparativos (MOS, WER, similitud de hablante) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 3,64 GB en FP32 (pico); menor en BF16 e INT8.
- GPU recomendadas: RTX 4070 (RTF 0,096-0,110), cualquier GPU con al menos 4 GB de VRAM para FP32.
- Cabe en GPU de consumo: sí, en RTX 4070 y tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: PyTorch (FP32, BF16, INT8 con safetensors) y ONNX Runtime (INT8-híbrido, sin PyTorch).
- Latencia y throughput: más rápido que tiempo real en RTX 4070 (aproximadamente 9-10x) y en CPU con INT8 (RTF 0,77) y ONNX (RTF 0,51-0,66).
- Tamaños de checkpoint: FP32 1,29 GB (1.291,9 MB), BF16 675 MB, INT8 PyTorch 383 MB, ONNX INT8-híbrido 584 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mat-TTS v2 | 353,9 M | ruso, 24 kHz | openrail | Hugging Face, 4 formatos |
| Mat-TTS v1 | no disponible | ruso | openrail | Hugging Face (predecesor) |
| Alternativas TTS ruso zero-shot | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks ni especificaciones de modelos alternativos comparables de la misma categoría (TTS ruso zero-shot). La comparación cuantitativa con otros sistemas queda como no disponible.

## Limitaciones y advertencias

- El modelo solo soporta ruso; no se ha entrenado ni validado para otros idiomas.
- La clonación de voz requiere clips limpios de 3-10 s; audio ruidoso o con solapamiento puede degradar la calidad de la identidad capturada.
- Riesgo de alucinación acústica y artefactos en textos fuera de dominio o con puntuación atípica; no se han publicado métricas de WER ni MOS en la información disponible.
- Sesgos potenciales derivados del corpus de entrenamiento (audiolibros y diálogos), que puede sobrerrepresentar ciertos registros y estilos de habla.
- La licencia openrail impone restricciones de uso; es responsabilidad del integrador revisar las condiciones para uso comercial y para la clonación de voces de terceros.
- El uso de clonación de voz plantea riesgos éticos y legales (suplantación de identidad); se recomienda consentimiento explícito de la persona cuya voz se clona.
- El control de acento depende de RUAccent y del G2P Avanesov; palabras ambiguas o neologismos pueden requerir overrides manuales con `+`.
- Los datos de benchmarks comparativos y de calidad perceptual no están publicados, lo que limita la evaluación objetiva frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matreek/mat-tts-v2
- Mat-TTS v1 (predecesor): https://huggingface.co/matreek/mat-tts-v1
- Dataset Vikhrmodels/ToneBooksPlus: https://huggingface.co/datasets/Vikhrmodels/ToneBooksPlus
- Dataset lab260/biggest_ru_book_balalaika: https://huggingface.co/datasets/lab260/biggest_ru_book_balalaika
- Dataset lab260/espeech_balalaika: https://huggingface.co/datasets/lab260/espeech_balalaika
- Dataset langswap/dialogs-ru-emotional-conversations: https://huggingface.co/datasets/langswap/dialogs-ru-emotional-conversations
- Muestras de audio FP32, BF16 e INT8: https://huggingface.co/matreek/mat-tts-v2/tree/main/samples
- Pesos ONNX: https://huggingface.co/matreek/mat-tts-v2/tree/main/onnx
