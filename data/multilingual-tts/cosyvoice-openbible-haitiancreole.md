# multilingual-tts/CosyVoice-OpenBible-HaitianCreole

## Resumen

CosyVoice-OpenBible-HaitianCreole es un modelo de síntesis de voz (text-to-speech) obtenido mediante fine-tuning de Fun-CosyVoice3-0.5B-2512 sobre el subconjunto de criollo haitiano del dataset OpenBibleTTS. Lo publica la organización multilingual-tts en Hugging Face con licencia Apache 2.0 y está orientado a la generación de audio en una lengua de bajos recursos (código ISO `ht`). El modelo base es un sistema TTS de 0,5 B de parámetros basado en un LLM y desarrollado por FunAudioLLM (equipo de Alibaba/ModelScope).

El fine-tuning se realizó con una única GPU L40S, con tasa de aprendizaje 1e-5, weight decay 0,01, 2500 pasos de warmup, 3 épocas y 8192 tokens por lote. El autor reporta un WER medio del 49,6 % y un UTMOSv2 de 3,20. Estos valores indican un modelo experimental con calidad limitada, más adecuado para investigación o como punto de partida para ajustes adicionales que para despliegue en producción sin validación previa.

Su relevancia es doble: por un lado, demuestra la viabilidad de adaptar un TTS basado en LLM de 0,5 B a una lengua con pocos hablantes y escasos datos; por otro, proporciona un artefacto reproducible (instrucciones en el repositorio adapting-llm-based-tts) para otros equipos que quieran replicar el proceso con otros idiomas de OpenBibleTTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM-based TTS (arquitectura no detallada en la model card; heredada de Fun-CosyVoice3-0.5B-2512) |
| Parametros totales | 0,5 B (indicados en el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors y ONNX) |
| Idiomas soportados | `ht` (criollo haitiano) es el idioma de fine-tuning; la model card lista además `zh, en, fr, es, ja, ko, it, ru, de` entre los idiomas del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX; también contiene artefactos de TensorBoard |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la model card. El modelo se presenta como un fine-tuning de Fun-CosyVoice3-0.5B-2512, que en su nomenclatura indica un TTS basado en LLM (familia CosyVoice v3) con 0,5 B de parámetros. No se especifican detalles de atención, capas, tokenizador de audio ni vocoder. El repositorio ocupa 13,0 GB e incluye archivos en safetensors y ONNX, además de registros de TensorBoard.

El entrenamiento se realizó sobre el subconjunto de criollo haitiano del dataset OpenBibleTTS (listado en Hugging Face como `davidguzmanr/open-bible-resources`), con una única GPU L40S, tasa de aprendizaje 1e-5, weight decay 0,01, 2500 pasos de warmup, 3 épocas y 8192 tokens por lote. No se menciona RLHF, DPO ni innovaciones técnicas adicionales. El autor enlaza a su repositorio `McGill-NLP/adapting-llm-based-tts` como referencia del procedimiento de adaptación.

## Capacidades

- Síntesis de voz (text-to-speech) en criollo haitiano, especializada en el dominio del texto bíblico de OpenBibleTTS.
- Pipeline declarado en Hugging Face: `text-to-speech`.
- Exportación en ONNX, lo que facilita el despliegue en entornos sin necesidad de PyTorch.
- Compatibilidad estructural heredada del modelo base Fun-CosyVoice3-0.5B-2512, cuyas capacidades específicas (clonación de voz, control de estilo, streaming) no se detallan en esta model card.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Síntesis de lectura de pasajes bíblicos en criollo haitiano: es el dominio más cercano al conjunto de datos de entrenamiento y el que previsiblemente ofrece mejor cobertura fonética.
- Generación de audiolibros y contenidos religiosos cortos: permite convertir texto en audio para comunidades haitianas con acceso limitado a locutores profesionales.
- Accesibilidad para personas con discapacidad visual que hablen criollo haitiano, integrándolo en lectores de pantalla o aplicaciones móviles mediante el export ONNX.
- Evaluación académica de TTS en lenguas de bajos recursos: el modelo y los hiperparámetros están documentados y sirven como línea base para comparar técnicas de adaptación.
- Prototipos de asistencia educativa bilingüe criollo-francés: en combinación con un traductor, podría locutar materiales escolares para estudiantes haitianos.
- Investigación sobre alineación de texto-a-voz en dominios con texto limitado (dominios religiosos), gracias a la disponibilidad del dataset y del repositorio de adaptación.

## Benchmarks y rendimiento

| Modelo | WER medio | UTMOSv2 |
|---|---|---|
| CosyVoice-OpenBible-HaitianCreole | 49,6 % | 3,20 |
| Modelo base Fun-CosyVoice3-0.5B-2512 en `ht` | no disponible | no disponible |

No se han publicado otros resultados de benchmarks en la información disponible. El UTMOSv2 de 3,20 se encuentra en la zona media-baja de la escala habitual (1-5), lo que refleja una calidad de audio natural limitada. El WER del 49,6 % es muy alto y sugiere que el modelo comete errores en aproximadamente la mitad de las palabras evaluadas, probablemente por escasez de datos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 0,5 B de parámetros en FP16 se situaría en el orden de 1,0-1,5 GB de pesos, más el coste del vocoder y del procesamiento de audio; las cifras concretas no están publicadas.
- GPU recomendadas: el autor usó una L40S (48 GB) solo para el fine-tuning, no para inferencia.
- Compatibilidad con GPU de consumo: previsiblemente cabe en GPU de consumo de gama media (por ejemplo, RTX 3060 de 12 GB o superiores) por el tamaño reducido del modelo, aunque no hay mediciones publicadas.
- Opciones de despliegue: no se listan en la model card. La presencia de ONNX sugiere soporte vía ONNX Runtime; la integración con vLLM, llama.cpp, Ollama o TGI no está documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma principal | Licencia | Rendimiento documentado |
|---|---|---|---|---|
| CosyVoice-OpenBible-HaitianCreole | 0,5 B | criollo haitiano (`ht`) | Apache 2.0 | WER 49,6 %, UTMOSv2 3,20 |
| FunAudioLLM/Fun-CosyVoice3-0.5B-2512 | 0,5 B | multilingüe (zh, en, etc.) | no disponible en esta ficha | no disponible |
| Otros TTS para lenguas de bajos recursos | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas publicadas con modelos equivalentes específicos para criollo haitiano.

## Limitaciones y advertencias

- Calidad limitada: el WER medio del 49,6 % y el UTMOSv2 de 3,20 indican que una fracción muy alta de las palabras se sintetiza incorrectamente. No es un modelo listo para producción sin revisión.
- Sesgo de dominio: entrenado únicamente con texto bíblico de OpenBibleTTS; el rendimiento en textos fuera de ese dominio (conversación, noticias, cifras, nombres) probablemente se degrada y no ha sido medido.
- Sesgos de voz: no se documentan características del hablante ni demografía del dataset, lo que impide evaluar sesgos de género, edad o acento.
- Riesgo de alucinación de audio: como en todo TTS generativo, pueden aparecer artefactos, omisiones o repeticiones de texto; no se ha publicado análisis de modos de fallo.
- Licencia: Apache 2.0, que permite uso comercial y modificación, con atribución y avisos de licencia.
- Idiomas: aunque la model card lista varios idiomas del modelo base, este fine-tuning está orientado a `ht`; el rendimiento multilingüe tras el ajuste no se ha evaluado.
- Datos de entrenamiento: la información del dataset (tamaño exacto, número de hablantes, duración total) no se detalla en la ficha del modelo.
- Reproducibilidad: el procedimiento referencia el repositorio `McGill-NLP/adapting-llm-based-tts`, pero no se especifica versión de código ni semilla.

## Enlaces

- Hugging Face: https://huggingface.co/multilingual-tts/CosyVoice-OpenBible-HaitianCreole
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Dataset: https://huggingface.co/datasets/davidguzmanr/open-bible-resources
- Repositorio de procedimiento: https://github.com/McGill-NLP/adapting-llm-based-tts
