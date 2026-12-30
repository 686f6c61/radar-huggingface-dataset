# hym-ai/hym-persian-g2p-0.6b

## Resumen

hym-persian-g2p-0.6b es un modelo alojado en Hugging Face por el usuario hym-ai, orientado a la conversión grafema-fonema (G2P) del persa, según indica su propio identificador. El repositorio se publicó el 23 de diciembre de 2026 y se actualizó el 30 de diciembre del mismo año, con un tamaño total de 1,6 GB y acceso restringido mediante solicitud en el Hub.

Sus metadatos del Hub registran 596.049.920 parámetros de pesos, cuantizables y distribuibles en formato safetensors y GGUF, con etiqueta `endpoints_compatible`, lo que sugiere compatibilidad con los endpoints de inferencia de Hugging Face. El modelo se etiqueta como conversacional y está marcado en la región `us`.

La relevancia actual de un modelo G2P específico para persa radica en que la transcripción fonética es un paso previo habitual para síntesis de voz (TTS), reconocimiento de voz (ASR) y sistemas de pronunciación, y el persa presenta irregularidades en la correspondencia entre escritura árabe-persa y fonemas que justifican un modelo dedicado. No obstante, la información pública disponible es mínima: no hay model card descriptiva, benchmarks ni ficha de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en GGUF y safetensors) |
| Idiomas soportados | no disponible (el identificador indica persa) |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en los metadatos disponibles. El recuento de parámetros (aproximadamente 596 millones) y el identificador del repositorio apuntan a un modelo de tamaño medio destinado a una tarea concreta de G2P, pero no consta si emplea un transformer estándar, un encoder fonético especializado u otra variante.

Tampoco hay datos públicos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. La etiqueta `conversational` aparece en los metadatos del Hub, lo que sugiere que el repositorio se ha configurado para uso en conversación, aunque no hay descripción que lo confirme.

## Capacidades

- Conversión grafema-fonema para persa, según el nombre del modelo.
- Etiqueta `conversational` en el Hub, lo que indica que el modelo está preparado para interacción conversacional, aunque no se detalla el alcance.
- Compatibilidad con endpoints de inferencia de Hugging Face (`endpoints_compatible`).
- Distribución en GGUF, apta para ejecución local con herramientas como llama.cpp u Ollama.
- No consta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Transcripción fonética para síntesis de voz (TTS) en persa: el modelo puede convertir texto persa en secuencias de fonemas utilizables como entrada de un sistema TTS con vocabulario fonético, aprovechando su especialización G2P.
- Preprocesamiento para reconocimiento de voz (ASR): generar transcripciones fonéticas de referencia para alinear y entrenar modelos de ASR en persa.
- Diccionarios de pronunciación: construir léxicos fonéticos de forma automática para sistemas de lectura en voz alta.
- Normalización de texto previa a pipelines de audio: aplicar la conversión G2P como paso intermedio en aplicaciones de accesibilidad para personas con discapacidad visual.
- Evaluación comparativa de reglas G2P: usar el modelo como referencia frente a conversores basados en reglas en proyectos de investigación sobre fonética persa.
- Prototipado local: con pesos GGUF, puede ejecutarse en una máquina de desarrollo para experimentar con la conversión fonética sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 596 millones de parámetros, en FP16 se requieren aproximadamente 1,2 GB solo para pesos; en cuantización GGUF de 4 bits, en torno a 0,4-0,5 GB.
- GPU recomendadas: no hay datos específicos; por tamaño, el modelo cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores, y también en A10, L4 o A100 sin problemas de capacidad.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con al menos 2-3 GB de VRAM libre en FP16 o menos en cuantización.
- Opciones de despliegue: llama.cpp y Ollama gracias a los pesos GGUF; endpoints de Hugging Face por la etiqueta `endpoints_compatible`; vLLM o TGI si la arquitectura es compatible con transformers, aunque no consta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay información suficiente para establecer una comparativa fiable con modelos G2P de persa comparables, ya que no se dispone de arquitectura, licencia ni benchmarks del modelo.

| Modelo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| hym-persian-g2p-0.6b | 596.049.920 | no disponible | no disponible | Restringido (gated) |
| Alternativas G2P para persa | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar los pesos, lo que condiciona su uso automatizado y su incorporación a pipelines de producción.
- No consta la licencia, por lo que no puede asumirse uso comercial sin verificar las condiciones del repositorio.
- No hay model card ni documentación técnica, lo que impide conocer sesgos, limitaciones de dominio o posibles alucinaciones en la conversión fonética.
- El idioma real de cobertura no está confirmado por metadatos; el persa se infiere únicamente del identificador.
- No se han publicado benchmarks que permitan estimar la precisión de la conversión G2P.
- La fecha de publicación es reciente y el repositorio tiene muy poco uso (1 descarga, 0 likes), por lo que no hay evidencia de comunidad ni pruebas externas.
- La etiqueta `conversational` no va acompañada de ejemplos ni instrucciones de formato de prompt, lo que puede generar problemas de interoperabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hym-ai/hym-persian-g2p-0.6b
