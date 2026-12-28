# Manik55/chatterbox-bangla

## Resumen

ChatterBox Bangla es un ajuste fino (fine-tuning) del modelo de síntesis de voz ResembleAI/chatterbox, especializado en texto a voz (TTS) en bengalí (bangla, código `bn`). Lo publica el usuario Manik55 en Hugging Face bajo licencia MIT, partiendo del modelo base multilingüe de Resemble AI, que cubre 23 idiomas. El modelo resuelve la generación de voz sintética en bengalí de forma naturalista, incluyendo clonación de voz zero-shot a partir de un audio de referencia.

El ajuste se ha realizado sobre unos 99 horas de corpus de voz en bengalí (58.820 muestras) procedentes de tres conjuntos de datos: ai4bharat/Shrutilipi, ai4bharat/Rasa y SPRINGLab/IndicTTS_Bengali. La arquitectura combina un transformador T3 (Text-to-Token Transformer) con un vocoder HiFT-GAN, y el vocabulario del tokenizador de texto se ha ampliado de 704 a 2.530 tokens para cubrir los caracteres bengalíes. Es relevante porque permite TTS de calidad en un idioma con pocos recursos, con clonación de voz y en un formato de pesos safetensors de 3,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T3 (Text-to-Token Transformer) + vocoder HiFT-GAN |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bengalí (bn) |
| Licencia | MIT |
| Formato de pesos | safetensors (incluye `t3_cfg.safetensors`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura de ChatterBox: un módulo T3 (Text-to-Token Transformer) que convierte texto en tokens acústicos y un vocoder HiFT-GAN que sintetiza el audio final a partir de esos tokens. El vocabulario de texto del T3 se amplió de 704 a 2.530 tokens para representar correctamente los caracteres y tokens bengalíes. El ajuste fino requirió un parche en el repositorio de entrenamiento `chatterbox-finetuning` (de gokhaneraslan) para inicializar el T3 con el tamaño de vocabulario correcto (2.530 en lugar del 704 codificado por defecto en `src/chatterbox_/tts.py`).

El entrenamiento se llevó a cabo durante 20.000 pasos, equivalentes a unas 10,6 épocas, sobre 58.820 muestras (aproximadamente 99 horas) de tres conjuntos de datos en bengalí: ai4bharat/Shrutilipi (17.882 muestras, ~28 h), ai4bharat/Rasa (28.088 muestras, ~51 h) y SPRINGLab/IndicTTS_Bengali (12.852 muestras, ~20 h). El modelo base es ResembleAI/chatterbox, un TTS multilingüe con soporte para 23 idiomas. No se indica en la información disponible si se aplicó RLHF, DPO u otra técnica de alineación durante el ajuste.

## Capacidades

- Síntesis de voz (text-to-speech) en bengalí (bangla) a partir de texto escrito.
- Clonación de voz zero-shot: permite generar audio imitando el timbre de un altavoz de referencia mediante `audio_prompt_path`.
- Generación de audio en múltiples estilos y expresividades, como se muestra en los ejemplos de la model card (diálogo, narración, prosa y lectura deportiva).
- Salida en formato de onda (wav) con frecuencia de muestreo gestionada por el modelo (`model.sr`).
- Soporte de inferencia local con PyTorch en GPU (`device="cuda"`).

## Casos de uso

- Audiolibros y narración de textos en bengalí: el modelo convierte pasajes literarios o artículos en voz natural, y la clonación zero-shot permite mantener un timbre consistente del narrador en todos los capítulos.
- Atención al cliente automatizada por voz: se puede integrar en un sistema IVR en bengalí, usando voces de referencia corporativas para mantener la identidad de marca en respuestas sintetizadas.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de correos, noticias o documentos en bengalí, con voz personalizada del usuario mediante una muestra de referencia.
- Locución para contenido multimedia y vídeo: generación de voces en off y doblaje en bengalí para vídeos cortos, publicidad o material educativo, sin necesidad de contratar locutores nativos.
- Sistemas de asistencia y navegación por voz en bengalí: avisos y respuestas habladas en aplicaciones móviles o dispositivos IoT, con la ventaja de que el modelo cabe en un repositorio de 3,2 GB y puede ejecutarse en GPU local.
- Investigación en TTS de bajos recursos: base útil para experimentos de adaptación al bengalí, análisis de clonación zero-shot o evaluación de naturalidad en idiomas con pocos datos.
- Generación de material didáctico y podcasts en bengalí: síntesis de guiones largos con distintas voces de referencia para simular conversaciones o escenas docentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 3,2 GB en safetensors, lo que da una orientación del orden de magnitud, pero no se especifica cuantización ni huella exacta en memoria.
- GPU recomendadas: no disponible en la información disponible.
- ¿Cabe en GPU de consumo? No disponible; no se confirma un requisito explícito, aunque el tamaño del repo es compatible con GPU de consumo con memoria moderada.
- Opciones de despliegue: inferencia mediante el repositorio `chatterbox-finetuning` (PyTorch, `ChatterboxTTS.from_local(..., device="cuda")`); no se indica soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ChatterBox Bangla (Manik55) | TTS, fine-tune de Chatterbox | no disponible | no disponible | bn | MIT | Hugging Face (3,2 GB) |
| ResembleAI/chatterbox (base) | TTS multilingüe | no disponible | no disponible | 23 idiomas | no disponible en esta ficha | Hugging Face |
| Meta MMS-TTS (sugerencia de comparación, datos no verificados) | TTS multilingüe | no disponible | no disponible | más de 1.000 idiomas (incluye bn) | CC-BY-NC (no verificada aquí) | Hugging Face |

No se dispone de datos de benchmark ni de especificaciones numéricas de modelos competidores en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- El modelo está ajustado exclusivamente para bengalí; el texto en otros idiomas (incluido el castellano) no está soportado de forma fiable, pese a que el modelo base cubre 23 idiomas.
- Riesgo de alucinación fonética y de errores de pronunciación en palabras fuera del vocabulario o en bengalí estándar/formales; conviene revisión humana del audio en producción.
- La clonación de voz zero-shot plantea riesgos de suplantación y uso fraudulento; debe usarse con consentimiento del locutor y con mecanismos de verificación.
- La licencia MIT del ajuste permite uso comercial, pero el usuario debe verificar la licencia del modelo base ResembleAI/chatterbox y de los datasets (ai4bharat/Shrutilipi, ai4bharat/Rasa, SPRINGLab/IndicTTS_Bengali) antes de desplegar comercialmente.
- Requiere aplicar un parche manual en `src/chatterbox_/tts.py` del repositorio de entrenamiento para que el vocabulario de 2.530 tokens coincida; sin él, la carga del modelo falla por desajuste de tamaño.
- No se han publicado benchmarks objetivos de naturalidad (MOS, WER) ni mediciones de latencia que permitan cuantificar su calidad real en producción.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto reciente y sin validación comunitaria extensa.
- No se documentan sesgos específicos de género, edad o acento en los datos de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Manik55/chatterbox-bangla
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
- Repositorio de entrenamiento (chatterbox-finetuning): https://github.com/gokhaneraslan/chatterbox-finetuning
- Audios de ejemplo (referencias y salidas): https://huggingface.co/BosonLab/chatterbox-bangla/tree/main/audios
- Datasets usados: https://huggingface.co/datasets/ai4bharat/Shrutilipi, https://huggingface.co/datasets/ai4bharat/Rasa, https://huggingface.co/datasets/SPRINGLab/IndicTTS_Bengali
