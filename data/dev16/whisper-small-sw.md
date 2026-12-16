# dev16/whisper-small-sw

## Resumen

Phōnē Whisper Small Swahili es un ajuste fino (fine-tuning) de openai/whisper-small para reconocimiento automático del habla (ASR) en suajili (código de idioma `sw`). Lo publica el usuario dev16 bajo el nombre de proyecto "Phōnē" y se entrena sobre el conjunto de datos google/fleurs, en concreto la configuración `sw_ke` (suajili de Kenia) y la partición de test para la evaluación. El modelo tiene 241.734.912 parámetros y se distribuye en formato safetensors compatible con la librería transformers.

El modelo resuelve la transcripción de audio a texto en suajili, un idioma de bajos recursos para el que los modelos ASR multilingües genéricos suelen obtener tasas de error elevadas. Al partir de Whisper Small (arquitectura encoder-decoder transformer de OpenAI) y ajustarlo con datos específicos de FLEURS, el autor declara un WER de 15,42 % en el conjunto de test de FLEURS `sw_ke`.

Es relevante porque demuestra el flujo habitual de adaptación de un modelo ASR multilingüe a un idioma concreto con recursos limitados, y porque ofrece una alternativa ligera (241 M de parámetros) frente a modelos ASR de mayor tamaño para despliegues en producción con restricciones de cómputo. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas por el autor) |
| Idiomas soportados | suajili (`sw`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-small, un transformer encoder-decoder diseñado para ASR que procesa audio en ventanas de 30 segundos y genera tokens de texto de forma autorregresiva. El ajuste fino se realizó con el Trainer de transformers sobre el dataset google/fleurs (configuración `sw_ke`), con los siguientes hiperparámetros declarados: learning rate 1e-05, batch de entrenamiento 16, batch de evaluación 8, semilla 42, optimizador AdamW fused (betas 0.9 y 0.999, epsilon 1e-08), scheduler lineal con 500 pasos de warmup, 5000 pasos de entrenamiento y precisión mixta Native AMP.

La evolución del entrenamiento muestra una pérdida de entrenamiento que cae de 0,0207 en el paso 1000 a 0,0003 en el paso 5000, mientras la pérdida de validación aumenta ligeramente (de 0,3270 a 0,3716), lo que sugiere cierto sobreajuste. El WER de validación mejora de 19,24 % en el paso 1000 a 15,42 % en el paso 5000. El autor no documenta técnicas adicionales como RLHF, DPO, decodificación especulativa ni atención lineal; la model card indica explícitamente "More information needed" en las secciones de descripción, usos previstos y datos de entrenamiento.

## Capacidades

- Reconocimiento automático del habla (ASR) en suajili: transcripción de audio a texto.
- Generación de texto derivada del decodificador de Whisper (transcripción, no generación libre conversacional).
- Procesamiento de audio en ventanas de 30 segundos, herencia de la arquitectura Whisper.
- Compatibilidad con la pipeline `automatic-speech-recognition` de transformers y con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de salida ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al suajili (`sw`) según los metadatos del modelo.

## Casos de uso

- Transcripción de reuniones y llamadas en suajili: el modelo convierte grabaciones de audio en texto para actas o búsqueda posterior, con una ventana de 30 segundos por segmento que permite procesar audio largo por fragmentos.
- Subtitulado automático de vídeo en suajili: generación de subtítulos para contenido audiovisual dirigido a audiencias de Kenia y Tanzania, con un modelo de 241 M de parámetros que puede ejecutarse en hardware modesto.
- Atención al cliente por voz en suajili: integración en sistemas IVR o de call center para transcribir consultas de usuarios y alimentar un pipeline posterior de clasificación o respuesta.
- Accesibilidad para personas con discapacidad auditiva: transcripción en tiempo casi real de conversaciones o charlas en suajili para generar texto en pantalla.
- Archivado y digitalización de contenido oral: conversión de entrevistas, testimonios o archivos radiofónicos en suajili a texto indexable para bibliotecas y archivos históricos.
- Evaluación y benchmarking de ASR de bajos recursos: el modelo sirve como referencia reproducible (WER 15,42 % en FLEURS `sw_ke`) para comparar futuros ajustes finos en suajili.
- Preprocesamiento para pipelines de NLP en suajili: transcripción previa a tareas de análisis de sentimiento, resumen o traducción automática sobre contenido hablado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Automatic Speech Recognition | FLEURS (`google/fleurs`, config `sw_ke`, split test) | WER | 15,4201 % |

Evolución durante el entrenamiento (datos de la model card):

| Paso | Epoca | Training loss | Validation loss | WER validacion |
|---|---|---|---|---|
| 1000 | 6,49 | 0,0207 | 0,3270 | 19,2393 % |
| 2000 | 12,99 | 0,0012 | 0,3416 | 16,2158 % |
| 3000 | 19,48 | 0,0005 | 0,3588 | 16,6454 % |
| 4000 | 25,97 | 0,0003 | 0,3672 | 16,1362 % |
| 5000 | 32,47 | 0,0003 | 0,3716 | 15,4201 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es exclusivamente de ASR.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los 241 M de parámetros, más overhead de activaciones y del procesador de audio.
- VRAM estimada en fp16/bf16: alrededor de 500 MB de pesos, más overhead; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100); también funciona en CPU para volúmenes bajos.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), endpoints de Hugging Face; no se documentan conversiones a GGUF, ONNX ni despliegues con vLLM, llama.cpp u Ollama (Whisper no es un modelo de texto estándar para esos runtimes).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER FLEURS sw_ke | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dev16/whisper-small-sw | 241,7 M | Ventana de 30 s | 15,42 % (declarado, no verificado) | Apache 2.0 | Hugging Face |
| openai/whisper-small (base) | 244 M | Ventana de 30 s | no disponible en la informacion | MIT | Hugging Face / OpenAI |
| openai/whisper-large-v3 | 1.550 M | Ventana de 30 s | no disponible en la informacion | MIT | Hugging Face / OpenAI |

No se dispone de datos de WER de los modelos base o de otros ajustes finos en suajili en la información proporcionada, por lo que la comparación cuantitativa se limita al resultado declarado por el autor. La ventaja principal de este modelo frente a Whisper Small base es la especialización en suajili; frente a Whisper Large-v3, su menor tamaño (241 M frente a 1.550 M) reduce los requisitos de cómputo a costa de capacidad general.

## Limitaciones y advertencias

- El WER de 15,42 % está declarado por el autor y marcado como no verificado (`verified: false`); conviene reproducirlo antes de usarlo como referencia en producción.
- El ajuste se realizó sobre la configuración `sw_ke` de FLEURS (suajili de Kenia); el rendimiento en otras variantes dialectales del suajili (por ejemplo, Tanzania) no está documentado.
- La pérdida de validación aumenta entre el paso 1000 y el 5000 mientras la de entrenamiento cae a 0,0003, lo que indica sobreajuste al conjunto de entrenamiento; el modelo puede generalizar peor fuera de la distribución de FLEURS.
- La model card está generada automáticamente y contiene secciones sin completar ("More information needed"), por lo que faltan detalles sobre composición del dataset, sesgos y usos previstos.
- Riesgo de alucinación en transcripciones: como todo modelo Whisper, puede inventar texto en segmentos de silencio o audio ruidoso; se recomienda validación posterior en aplicaciones críticas.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el modelo base Whisper de OpenAI se distribuye bajo licencia MIT, compatible con este uso.
- El repositorio ocupa 4,8 GB pese a los 241 M de parámetros, probablemente por artefactos de entrenamiento (checkpoints, tensorboard); conviene revisar qué ficheros se descargan.
- No se documentan cuantizaciones oficiales ni soporte para runtimes de inferencia distintos de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dev16/whisper-small-sw
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
