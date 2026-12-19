# kurdvision1/whisper-small-kurdish-lora

## Resumen

`kurdvision1/whisper-small-kurdish-lora` es un adaptador LoRA sobre el modelo base `openai/whisper-small` de OpenAI, especializado en reconocimiento automático del habla (ASR) para kurdo en sus variantes sorani (`ckb`) y kurmanji (`kmr`). Lo publica el usuario `kurdvision1` en Hugging Face bajo licencia MIT y con acceso restringido (gated), lo que exige aceptar condiciones antes de la descarga.

El modelo resuelve un problema concreto: el escaso soporte de ASR de calidad para lenguas kurdas en modelos multilingües generalistas. Al tratarse de un adaptador LoRA sobre Whisper Small, hereda la arquitectura encoder-decoder transformer de ~244 millones de parámetros del modelo base, pero solo entrena y distribuye un conjunto reducido de pesos adicionales, lo que reduce el coste de almacenamiento y de ajuste. El repositorio ocupa 0,2 GB, coherente con un adaptador más los ficheros de configuración y tokenizer.

Es relevante porque los modelos Whisper originales no incluyen el kurdo entre sus idiomas oficialmente soportados, y este tipo de adaptadores comunitarios cubre ese hueco con un coste de entrenamiento bajo. No obstante, la ficha del repositorio no aporta métricas de evaluación, datos de entrenamiento ni detalles del corpus utilizado, por lo que su calidad real debe validarse empíricamente antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper Small) con adaptadores LoRA |
| Parametros totales | ~244 M en el modelo base; parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper Small trabaja con ventanas de audio de 30 s) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | Kurdo sorani (`ckb`) y kurdo kurmanji (`kmr`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) aplicado sobre `openai/whisper-small`, un encoder-decoder transformer de OpenAI diseñado para transcripción de voz. Whisper Small tiene aproximadamente 244 millones de parámetros y procesa audio en ventanas de 30 segundos, convirtiendo espectrogramas en tokens de texto mediante un decoder autorregresivo. Los adaptadores LoRA congelan los pesos originales e insertan matrices de bajo rango en determinadas capas, de modo que solo se actualiza una fracción pequeña de parámetros durante el ajuste.

No se dispone de información sobre el corpus de entrenamiento: no se indica el número de horas de audio, la procedencia de los datos, si hubo aumento de datos, ni si se aplicó algún tipo de validación o filtrado. Tampoco se documenta si el adaptador se entrenó conjuntamente para `ckb` y `kmr` o en fases separadas, ni qué hiperparámetros LoRA (rango, alpha, capas objetivo) se emplearon. Los tags del repositorio indican seguimiento con TensorBoard, pero los registros no están descritos en la información disponible.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en kurdo sorani (`ckb`) y kurdo kurmanji (`kmr`).
- Hereda del modelo base Whisper Small la capacidad de procesar audio de hasta 30 segundos por ventana, con segmentación para audios más largos.
- Pipeline de Hugging Face: `automatic-speech-recognition`.
- No se documenta soporte de traducción, detección de idioma, marcas de tiempo a nivel de palabra ni otras tareas multitarea de Whisper.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del audio de entrada.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Transcripción de entrevistas y grabaciones de campo en kurdo: el adaptador permite convertir audio en texto para investigación lingüística o periodística en sorani y kurmanji, aprovechando la ventana de 30 segundos de Whisper Small y la segmentación automática para audios largos.
- Subtitulado de vídeo en kurdo: integrado en un pipeline de ASR con segmentación temporal, puede generar subtítulos para contenido audiovisual en ambas variantes, aunque la precisión de las marcas de tiempo no está documentada.
- Archivado y búsqueda de contenido oral: transcripción de archivos de radio o televisión en kurdo para indexación y búsqueda textual posterior.
- Atención al cliente en kurdo: transcripción de llamadas o mensajes de voz para su posterior clasificación o respuesta, siempre que se valide la tasa de error en el dominio concreto.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenido hablado en kurdo.
- Investigación en ASR de bajos recursos: punto de partida para experimentos de ajuste fino adicional o comparación de adaptadores LoRA en lenguas minoritarias.
- Evaluación comparativa de variantes dialectales: al cubrir `ckb` y `kmr`, puede emplearse para estudiar diferencias de rendimiento entre ambas variantes, aunque no hay métricas publicadas que lo respalden.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Whisper Small (~244 M de parámetros) requiere aproximadamente 1-2 GB en fp16, más el adaptador LoRA (tamaño exacto no disponible). En fp32 serían ~1 GB solo de pesos del base, con overhead adicional de activaciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. Para despliegue en servidor, A100 o H100 son innecesarias por el tamaño del modelo, pero válidas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM, e incluso en CPU para uso no intensivo.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador LoRA, o fusión del adaptador con el modelo base para exportar a otros formatos. No se documenta compatibilidad con llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-kurdish-lora | ~244 M (base) + LoRA | Ventanas de 30 s | ckb, kmr | MIT | Gated en Hugging Face |
| openai/whisper-small | ~244 M | Ventanas de 30 s | Multilingüe (sin kurdo oficial) | MIT | Abierto |
| openai/whisper-medium | ~769 M | Ventanas de 30 s | Multilingüe (sin kurdo oficial) | MIT | Abierto |
| Adaptadores comunitarios para kurdo | No disponible | No disponible | ckb, kmr | Variable | Variable |

La comparación directa con otros adaptadores kurdos no está disponible en la información proporcionada. Frente a Whisper Small original, la ventaja es el soporte específico de kurdo; la desventaja es la ausencia de métricas publicadas y el acceso restringido.

## Limitaciones y advertencias

- No hay métricas de evaluación publicadas (WER, CER) para ninguna de las dos variantes, por lo que la calidad real es desconocida.
- No se documenta el corpus de entrenamiento, lo que impide evaluar sesgos de dominio, acento o género.
- El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que puede complicar la automatización en CI/CD.
- Al ser un adaptador LoRA, requiere cargar el modelo base `openai/whisper-small` y aplicar el adaptador con PEFT; no es un checkpoint autónomo.
- Whisper Small tiene una ventana de 30 segundos por segmento; audios más largos requieren segmentación externa y pueden acumular errores en los límites.
- Riesgo de alucinación inherente a Whisper en segmentos con silencio o ruido, especialmente en lenguas de bajos recursos.
- Licencia MIT, pero el acceso gated puede imponer condiciones adicionales definidas por el autor que no se detallan en la información disponible.
- No se documenta soporte de cuantización ni de formatos de despliegue optimizados (GGUF, ONNX), lo que limita opciones de producción.

## Enlaces

- Hugging Face: https://huggingface.co/kurdvision1/whisper-small-kurdish-lora
- Modelo base: https://huggingface.co/openai/whisper-small
