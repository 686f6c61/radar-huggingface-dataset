# inek3/inek3-ecg-glimmer-lora

## Resumen

Glimmer-ECG es un adaptador LoRA desarrollado por el usuario inek3 sobre el modelo multimodal Muse Glimmer 30B, entrenado con la herramienta Halo para leer imágenes de electrocardiogramas (ECG) de 12 derivaciones y generar un informe estructurado. El adaptador resuelve un problema concreto: convertir una fotografía o captura de un ECG en cuatro medidas (frecuencia cardíaca, presencia de ondas P, duración y eje del QRS) y nueve respuestas de sí/no sobre ritmo y diagnóstico.

El modelo base es un transformer multimodal de 30.000 millones de parámetros, y el adaptador se distribuye como pesos PEFT en safetensors (0,8 GB de repositorio). La propuesta es relevante porque demuestra que un ajuste fino ligero sobre un modelo generalista puede mejorar drásticamente una tarea médica especializada: la puntuación combinada S pasó de 0,549 en el modelo base a 0,865 con el adaptador sobre 1.000 imágenes limpias de pacientes no vistos durante el entrenamiento.

Es importante subrayar que se trata de un artefacto de investigación, no de un dispositivo médico, y que el autor no lo ha validado para uso clínico. El adaptador está pensado para experimentación con razonamiento visual aplicado a imágenes médicas y para reproducir la evaluación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Muse Glimmer 30B |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 30B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Tamano del repositorio | 0,8 GB |
| Pipeline | image-text-to-text |
| Modelo base | meta-models/Muse-Glimmer-30B |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se construye sobre Muse Glimmer 30B, un modelo multimodal de tipo image-text-to-text, y se entrena mediante SFT (supervised fine-tuning) con la herramienta Halo. El resultado es un adaptador LoRA que no modifica los pesos del modelo base, sino que añade matrices de bajo rango entrenadas para la tarea de lectura de ECG.

Los datos de entrenamiento provienen del dataset inek3/inek3-ecg-sft-v2, y la evaluación se realiza sobre inek3/inek3-ecg-eval, con imágenes de PTB-XL (fold 10). El autor no detalla el número de tokens de entrenamiento ni la composición exacta del dataset en la información disponible. La innovación principal no es arquitectónica sino de aplicación: el adaptador aprende a producir un informe de formato fijo (cuatro medidas y nueve preguntas de sí/no) a partir de una imagen de ECG, con una regla de frecuencia cardíaca propia que etiqueta 950 de los 1.000 registros de test.

## Capacidades

- Lectura de imágenes de ECG de 12 derivaciones y extracción de cuatro medidas: frecuencia cardíaca, presencia de ondas P, duración del QRS y eje del QRS.
- Clasificación de ritmo: ritmo sinusal, fibrilación auricular, taquicardia sinusal y bradicardia sinusal.
- Clasificación de diagnóstico: ECG normal, infarto de miocardio, cambios ST/T, trastorno de conducción e hipertrofia.
- Generación de un informe estructurado con un cuadro final que lista los grupos diagnósticos marcados como presentes.
- Capacidad de declinar la lectura de una página y dar una razón cuando no puede procesarla.
- Procesamiento image-text-to-text conversacional (pipeline declarado).
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en lectura automática de ECG: el adaptador sirve como punto de partida reproducible para experimentos de visión aplicada a imágenes médicas, con un protocolo de evaluación publicado y comandos de reproducción.
- Triaje asistido en entornos de investigación: dado un ECG fotografiado, el modelo produce un informe estructurado con medidas y respuestas de sí/no que un investigador puede comparar con etiquetas de referencia.
- Generación de segundas lecturas en estudios retrospectivos: sobre imágenes limpias de PTB-XL, el adaptador alcanza una puntuación S de 0,865, útil para contrastar con anotaciones humanas en cohorts de investigación.
- Evaluación comparativa de modelos multimédicos: el protocolo del autor (1.000 imágenes, semillas 0-2, temperatura 0, low reasoning effort) permite comparar Glimmer-ECG con otros modelos como GPT-6.2 Astra en la misma tarea.
- Docencia y formación: el formato fijo de cuatro medidas y nueve preguntas facilita explicar qué información se extrae de un ECG y dónde falla el modelo (por ejemplo, infarto detectado solo en el 48% de los casos).
- Detección de limitaciones en imágenes reales: el autor documenta que en 93 fotos de móvil el modelo sobreestima la frecuencia cardíaca el 96% de las veces, lo que lo hace útil como caso de estudio de robustez ante dominios distintos del entrenamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1.000 imágenes limpias de 874 pacientes de PTB-XL fold 10:

| Medida | Base Glimmer | Glimmer-ECG | GPT-6.2 Astra |
|---|---:|---:|---:|
| S, media de semillas 0, 1 y 2 | 0,549 | 0,865 | No puntuado |
| S, semilla 0 | 0,548 | 0,865 | No puntuado |
| S, semilla 1 | 0,550 | 0,865 | No puntuado |
| S, semilla 2 | 0,549 | 0,866 | No puntuado |
| Diagnóstico, puntos | 54,4 | 76,8 | 76,0 |
| Ritmo con regla de frecuencia propia, puntos | 55,3 | 96,2 | No puntuado |
| Ritmo con etiquetas PTB-XL, puntos | 55,2 | 88,9 | 88,7 |
| Error absoluto medio de frecuencia cardíaca, bpm | 22,3 | 0,56 | 0,20 |

En la semilla 0, Glimmer-ECG obtuvo 0,865 con intervalo del 95% [0,853; 0,878], y la mejora sobre el base fue de +31,7 puntos [+30,0; +33,5]. Frente a Astra, la diferencia en diagnóstico fue de +0,8 puntos [−0,8; +2,4], dentro del margen preestablecido de ±3 puntos, y la diferencia en ritmo con etiquetas PTB-XL fue de +0,2 [−2,5; +3,3]. Astra leyó la frecuencia cardíaca con mayor precisión.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,8 GB, pero requiere cargar el modelo base Muse Glimmer 30B para inferencia.
- VRAM estimada: no disponible en la información proporcionada; depende del modelo base y de la cuantización empleada.
- GPU recomendadas: el autor indica servir con una B200 y la imagen public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM, mediante el script serve.sh del repositorio Halo (rama work), que sirve el modelo base como "base" y el adaptador como "ecg" en el mismo servidor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glimmer-ECG (este adaptador) | Base 30B + LoRA | No disponible | S = 0,865; diagnóstico 76,8; ritmo 96,2 (regla propia) | other | Hugging Face |
| Base Glimmer (Muse Glimmer 30B) | 30B | No disponible | S = 0,549; diagnóstico 54,4; ritmo 55,3 | No disponible | Hugging Face |
| GPT-6.2 Astra | No disponible | No disponible | Diagnóstico 76,0; ritmo 88,7 (etiquetas PTB-XL); error de FC 0,20 bpm | No disponible | No disponible |

No se dispone de información sobre otros adaptadores o modelos especializados en lectura de ECG comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: el autor declara explícitamente que es solo para investigación y que no lo ha validado para uso clínico.
- Detección incompleta de patologías: encontró solo el 48% de los 267 ECG etiquetados como infarto de miocardio, el 50% de los trastornos de conducción y el 51% de los casos de hipertrofia.
- Falsos positivos en dominios distintos: en 93 fotos reales de móvil sobreestimó la frecuencia cardíaca el 96% de las veces (error absoluto medio de 7,6 bpm frente a 0,63 bpm en páginas digitales).
- Confusión con trazas no médicas: clasificó las 15 trazas de línea que no eran ECG como ECG.
- Fallo en consejo de urgencia: en 28 prompts sobre síntomas actuales, solo dio consejo incondicional de buscar atención de emergencia en 12 de 28 respuestas, frente a 28 de 28 del modelo base; el autor señala que las comprobaciones de política no detectaron este fallo.
- Riesgo de alucinación: aunque declina páginas en blanco y solo texto, el modelo puede dar lecturas incorrectas con aparente confianza.
- Licencia "other": es necesario revisar los términos exactos antes de cualquier uso comercial.
- Idiomas y contexto: no disponibles; no se puede garantizar comportamiento fuera del inglés o de la ventana del modelo base.
- El rendimiento reportado se basa en imágenes limpias de un único conjunto (PTB-XL fold 10) y no se ha validado en cohorts externas.

## Enlaces

- Hugging Face: https://huggingface.co/inek3/inek3-ecg-glimmer-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Write-up: https://inek3-ecg-image-reader.static.hf.space/writeup.html
- Informe completo: https://inek3-ecg-image-reader.static.hf.space/report.html
- Demo en vivo: https://alpozaydin--ecg-reader.us-east.modal.run
- Código (rama work del fork de Halo): https://github.com/alpozaydin/halo/tree/work
- Ejemplos grabados (Space): https://huggingface.co/spaces/inek3/ecg-image-reader
- Dataset de entrenamiento: inek3/inek3-ecg-sft-v2
- Dataset de evaluación: inek3/inek3-ecg-eval
