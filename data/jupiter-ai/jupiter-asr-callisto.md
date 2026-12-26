# Jupiter-AI/Jupiter-ASR-Callisto

## Resumen

Jupiter-ASR-Callisto es un adaptador LoRA de reconocimiento automático del habla (ASR) en neerlandés, desarrollado por Jupiter-AI y publicado en Hugging Face. Se construye sobre el modelo base CohereLabs/cohere-transcribe-2.0 mediante la librería PEFT, lo que hace que el repositorio ocupe apenas 0,1 GB: no se distribuyen pesos completos, sino los pesos delta del adaptador en formato safetensors.

El modelo está orientado al dominio médico y al idioma neerlandés (`nl`), dos restricciones que lo especializan frente a modelos ASR multilingües genéricos. Su caso de uso natural es la transcripción de audio clínico en neerlandés, donde la terminología específica y el acento local degradan con frecuencia el rendimiento de modelos generalistas.

Es relevante ahora porque el acceso está restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, y la licencia `jupiter-asr-research-license-1.1` impone condiciones específicas que hay que revisar antes de cualquier despliegue. En el momento de redactar esta ficha el repositorio registra 7 descargas y 0 likes, y se actualizó por última vez el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre CohereLabs/cohere-transcribe-2.0; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (solo se distribuyen los pesos del adaptador; tamaño del repo 0,1 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Neerlandes (`nl`) |
| Licencia | jupiter-asr-research-license-1.1 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0 ni sobre la del adaptador más allá de que se trata de un LoRA gestionado con la librería PEFT. El repositorio contiene únicamente los pesos del adaptador en safetensors (0,1 GB), por lo que para la inferencia es imprescindible cargar también el modelo base desde CohereLabs.

Tampoco hay datos públicos en la información disponible sobre el volumen de datos de entrenamiento, la composición del corpus médico neerlandés utilizado, la duración total de audio, ni si se aplicó algún tipo de ajuste posterior (RLHF, DPO u otros). Cualquier afirmación sobre estos puntos sería especulativa.

## Capacidades

- Reconocimiento automático del habla (ASR) en neerlandés.
- Especialización declarada en el dominio médico (etiqueta `medical`), lo que sugiere mayor robustez ante terminología clínica en neerlandés.
- Integración mediante PEFT: el adaptador se carga sobre el modelo base, permitiendo combinarlo con el pipeline `automatic-speech-recognition` de Hugging Face.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible (el modelo es de transcripción, no de generación de texto libre).
- Capacidades multilingües: limitadas al neerlandés según la etiqueta de idioma declarada.
- Capacidades especiales (modo thinking, visión, audio): no disponible más allá de la transcripción de audio inherente a la tarea ASR.

## Casos de uso

- Transcripción de dictados clínicos en neerlandés: el adaptador está etiquetado como `medical`, por lo que es adecuado para convertir notas de voz de profesionales sanitarios en texto, con la ventaja de que el ajuste LoRA se aplica sobre un modelo base ya entrenado para ASR.
- Historiales clínicos de audio en sistemas hospitalarios neerlandeses: se puede integrar en el pipeline `automatic-speech-recognition` y encadenar la salida a un sistema de historia clínica electrónica, con la salvedad de revisar la licencia antes de uso en producción.
- Accesibilidad y documentación médica: transcripción de consultas o sesiones informativas para generar actas, aprovechando la restricción de idioma `nl` que evita confusiones con otros idiomas.
- Evaluación comparativa de ASR en neerlandés: dado el tamaño reducido del adaptador (0,1 GB), es barato cargar y descartar el LoRA sobre el modelo base para comparar configuraciones en experimentos de investigación.
- Prototipado de asistentes de voz en neerlandés: al ser un adaptador PEFT, se puede combinar con cuantización del modelo base para desplegarlo en entornos con recursos limitados.
- Investigación en adaptación de ASR a dominios especializados: el repositorio sirve como ejemplo reproducible de cómo especializar un modelo de transcripción Cohere con LoRA en un dominio y un idioma concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador es de 0,1 GB, pero los requisitos reales dependen del modelo base CohereLabs/cohere-transcribe-2.0, cuyas dimensiones no están disponibles en la información proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (depende del modelo base y de la cuantización aplicada).
- Opciones de despliegue: el pipeline `automatic-speech-recognition` de Hugging Face es la vía declarada (librería PEFT); no hay datos sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jupiter-ASR-Callisto | Adaptador LoRA de 0,1 GB sobre CohereLabs/cohere-transcribe-2.0 | No disponible | jupiter-asr-research-license-1.1 | Gated en Hugging Face |
| CohereLabs/cohere-transcribe-2.0 (modelo base) | No disponible | No disponible | No disponible | Referenciado como base_model |
| Alternativas ASR en neerlandes | No disponible | No disponible | No disponible | No disponible |

No hay datos suficientes en la información proporcionada para comparar este modelo con alternativas concretas de la misma categoría; la única referencia fiable es su propio modelo base.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Licencia `jupiter-asr-research-license-1.1`: el nombre indica uso orientado a investigación; hay que leer el texto completo de la licencia para determinar si se permite uso comercial en producción.
- Es un adaptador LoRA, no un modelo independiente: no puede ejecutarse sin cargar CohereLabs/cohere-transcribe-2.0.
- Idioma cubierto limitado al neerlandés (`nl`); no hay evidencia de rendimiento en otros idiomas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación y errores de transcripción: no cuantificado en la información proporcionada; en ASR, el riesgo se manifiesta como sustituciones, omisiones e inserciones de texto, especialmente con terminología clínica y audio ruidoso.
- Limitaciones de contexto: no disponibles.
- Ausencia de benchmarks publicados: no es posible estimar su calidad frente a alternativas sin evaluar por cuenta propia.
- Advertencia para producción: el bajo número de descargas (7) y la nula actividad (0 likes) sugieren un modelo poco validado por la comunidad; conviene realizar una evaluación propia en el corpus objetivo antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jupiter-AI/Jupiter-ASR-Callisto
- Paper, blogs, repositorios o demos: no disponible en la información proporcionada.
