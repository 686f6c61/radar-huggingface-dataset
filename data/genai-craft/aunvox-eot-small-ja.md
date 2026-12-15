# genai-craft/aunvox-eot-small-ja

## Resumen

Aunvox EOT Small JA es un modelo especializado en deteccion de fin de turno (end-of-turn, EOT) para dialogo conversacional en japones. Lo desarrolla genai-craft como un fine-tuning de google/gemma-4-E2B-it, un modelo base de aproximadamente 4.650 millones de parametros, orientado a una tarea concreta de clasificacion de texto: determinar si el hablante ha terminado su turno o si va a continuar.

El modelo resuelve un problema critico en sistemas de voz conversacional y agentes de dialogo: la deteccion precisa de turnos (turn-taking) evita cortes prematuros del usuario y reduce la latencia percibida en asistentes por voz. Al estar especializado en japones, cubre un nicho con poca oferta de modelos open source dedicados a esta tarea.

Su relevancia actual radica en que los pipelines de voz (ASR + LLM + TTS) requieren componentes ligeros y precisos para gestionar la interrupcion y el relevo de turno, y este modelo ofrece una alternativa afinada especificamente para ello, distribuida en formato GGUF para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de google/gemma-4-E2B-it, transformer) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones no especificadas) |
| Idiomas soportados | Japones (ja) |
| Licencia | aunvox-model-license-1.0 (licencia "other", acceso restringido) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer de aproximadamente 4.650 millones de parametros. Sobre esa base se ha realizado un fine-tuning especifico para la tarea de clasificacion de fin de turno en conversaciones en japones, segun indican los metadatos del repositorio (pipeline text-classification, tags turn-taking y end-of-turn).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el ajuste. Tampoco se detallan innovaciones tecnicas adicionales mas alla de la especializacion de la tarea. El modelo se distribuye en formato GGUF, lo que sugiere un enfoque orientado a inferencia local y eficiente en CPU/GPU de consumo.

## Capacidades

- Clasificacion de fin de turno (end-of-turn detection) en conversaciones en japones.
- Deteccion de turn-taking para sistemas de dialogo y voz.
- Generacion de texto heredada del modelo base Gemma 4 (capacidad residual, no el objetivo principal del fine-tuning).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al japones segun los metadatos.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de voz en japones: el modelo clasifica si el usuario ha terminado de hablar antes de que el sistema responda, reduciendo interrupciones prematuras en pipelines ASR + LLM + TTS.
- Sistemas de atencion al cliente automatizada: integrado en un bot telefonico para gestionar el relevo de turno en conversaciones multi-turno en japones.
- Agentes conversacionales con barge-in: permite detectar cuando el usuario quiere tomar la palabra en sistemas de voz con interrupcion.
- Transcripcion y diarizacion asistida: como componente de post-procesado para segmentar turnos en transcripciones de llamadas o reuniones en japones.
- Integracion en frameworks de dialogo (Rasa, Dialogflow, pipelines propios): como clasificador ligero previo a la generacion de respuesta.
- Despliegue en edge o local: gracias al formato GGUF, puede ejecutarse en equipos con recursos limitados para aplicaciones de voz embebidas.
- Evaluacion de calidad conversacional: para analizar datasets de dialogo y etiquetar puntos de fin de turno en corpus japoneses.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.647 millones de parametros en GGUF, las cuantizaciones de 4 bits rondarian los 2,5-3 GB y las de 8 bits unos 5 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas de VRAM en cuantizacion 4 bits, aunque no hay confirmacion oficial.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; vLLM y TGI no confirmados para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables especializados en deteccion de fin de turno en japones.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Licencia aunvox-model-license-1.0: es una licencia "other" cuyos terminos de uso comercial no se detallan en la informacion disponible; es necesario revisarla antes de uso en produccion.
- Idioma limitado al japones: no se garantiza un rendimiento adecuado en otros idiomas.
- Tarea muy especializada: el modelo esta afinado para clasificacion de fin de turno; su uso como LLM generativo general no esta validado.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no disponible.
- Longitud de contexto: no disponible, lo que limita planificar conversaciones con historial extenso.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion comunitaria muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/genai-craft/aunvox-eot-small-ja
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
