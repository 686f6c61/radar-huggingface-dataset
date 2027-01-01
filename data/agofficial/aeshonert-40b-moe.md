# AGofficial/Aeshonert-40B-MoE

## Resumen

Aeshonert-40B-MoE es un modelo multimodal de tipo any-to-any publicado por el autor AGofficial en Hugging Face, que integra en un único checkpoint de PyTorch de 7,0 GB (6,96 GB según la model card) capacidades de generación de texto, visión, generación de imagen, texto a voz y reconocimiento automático de voz. Emplea una arquitectura de mezcla de expertos (MoE) y se distribuye como un asistente local con servidor Python incluido, pensado para ejecutarse sin claves de API ni descargas adicionales.

Su relevancia radica en la propuesta de ejecución completamente local y offline de un sistema multimodal con enrutamiento de expertos por modalidad (texto, voz, imagen), lo que permite desplegarlo en una máquina con una GPU consumer o incluso solo con CPU. El modelo se publica bajo licencia Apache 2.0, está entrenado y evaluado únicamente en inglés y no presenta descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal |
| Parametros totales | 40 000 millones (según el nombre del modelo; no se publica el desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye un checkpoint PyTorch nativo) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt), checkpoint de 6,96 GB |

## Arquitectura y entrenamiento

Aeshonert-40B-MoE es un modelo de mezcla de expertos (MoE) con enrutamiento multiespectral: la model card menciona expertos independientes por modalidad (el «image expert» genera imagen nativa a 512 × 512 con semilla configurable) y comparte un único checkpoint de PyTorch entre texto, visión, imagen y voz. El asistente expone además un selector automático de esfuerzo de generación («Quick» seleccionado automáticamente en las pruebas de texto y voz) y una voz por defecto llamada Sara para la síntesis de voz.

No se publica información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre técnicas de alineación como RLHF o DPO. La model card describe las pruebas con Python 3.12 y PyTorch 2.11, la ejecución preferente en CUDA con respaldo CPU y la inclusión de ejemplos de generación con evaluaciones críticas (se señalan fallos concretos en los poemas y en las afirmaciones sobre el conteo de líneas).

## Capacidades

- Generación de texto en inglés: prosa, poemas (haiku, soneto) y respuestas de chat.
- Visión: lectura y descripción de capturas de pantalla y descripción de vídeo (según la model card).
- Generación de imagen a partir de texto: experto de imagen con resolución nativa de 512 × 512, semilla configurable y primero en la lista de ejemplo («universe», «forest»).
- Texto a voz (TTS): lectura en voz alta de las respuestas con la voz Sara; se adjuntan ficheros WAV de ejemplo.
- Reconocimiento automático de voz (ASR): etiqueta de la model card.
- Tool calling / function calling: soportado (etiqueta `tool-calling`).
- Comportamiento de agente de razonamiento: el banner del repo se describe como «Reasoning agent»; no se detalla el protocolo.
- Multimodal any-to-any: cualquier combinación entrada/salida entre texto, imagen y audio.
- Modo offline completo: servidor local en `127.0.0.1:64542`, sin API keys, sin system prompt.

## Casos de uso

- Asistente local de escritorio para desarrolladores: un único servicio en `python server.py` que responde en texto, lee la respuesta en voz alta y genera diagramas ilustrativos; adecuado por el checkpoint único de 6,96 GB y el arranque offline sin dependencias externas.
- Lectura de capturas de pantalla en automatización de pruebas: el modelo puede describir o interpretar capturas para verificar el estado de una interfaz en pipelines de QA, aprovechando la capacidad de visión y el soporte de imágenes como entrada.
- Generación de recursos gráficos simples en una herramienta de prototipado: su experto de imagen a 512 × 512 sirve para placeholders, iconos o ilustraciones de baja resolución durante el desarrollo.
- Locución automática de guiones cortos: la combinación de texto y TTS con la voz Sara permite producir narración de dos frases o poemas sin un servicio externo, como se ejemplifica con los WAV adjuntos.
- Agente con tool calling en un flujo de automatización personal: la etiqueta `tool-calling` y el diseño de «reasoning agent» permiten conectarlo a funciones locales (ficheros, comandos) en un asistente de escritorio.
- Transcripción de audio corta en entornos sin conectividad: el ASR integrado permite transcribir notas de voz o grabaciones breves en máquinas aisladas (aire-gapped) donde no se puede enviar audio a la nube.
- Evaluación preliminar de un MoE multimodal en laboratorio: útil para investigar enrutamiento por modalidad y coste de inferencia híbrida GPU/CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente evaluaciones cualitativas de ejemplos de generación, con señales de fallos concretos: el soneto no cumple el esquema 5–7–5, la «nota» del soneto afirma erróneamente «10 lines» cuando el poema tiene 14, la descripción de anime clasifica la película *Spirited Away* como serie, y la voz tropieza con números.

## Requisitos de hardware

- Checkpoint completo de 6,96 GB en PyTorch: por debajo de los 40 000 millones de parámetros nominales, sugiere cuantización o compresión interna no documentada; la memoria real de trabajo en GPU se desconoce.
- VRAM estimada: no disponible oficialmente; con un checkpoint de ~7 GB, en principio puede caber en GPU consumer de 12–16 GB, pero no hay cifras verificadas.
- GPU recomendadas: no disponible (la model card solo indica que usa CUDA si está disponible, sin especificar modelos de GPU).
- CPU: soportada mediante `--cpu`, aunque sin cifras de rendimiento.
- Opciones de despliegue: servidor Python propio incluido en el repo (`server.py`, interfaz web en el puerto 64542); no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; los WAV de ejemplo duran entre 1,03 y 1,11 minutos para respuestas de un párrafo o poema, lo que sugiere una síntesis de voz más lenta que tiempo real.
- Software verificado: Python 3.12 y PyTorch 2.11.

## Comparativa con modelos similares

No se dispone de métricas de benchmarks del modelo, por lo que la comparativa es estructural. Se indican alternativas open weight de tipo multimodal o MoE de mayor madurez, sin datos cuantitativos del modelo evaluado.

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aeshonert-40B-MoE | 40 000 M (activos no disponibles) | no disponible | texto, imagen, voz (any-to-any) | Apache 2.0 | HF, 0 descargas |
| Qwen2.5-Open-7B o Qwen2-VL | no disponible | no disponible | texto y visión (sin imagen generada ni TTS) | Apache 2.0 | HF |
| Llama 3.2 11B Vision | no disponible | no disponible | texto y visión | Llama Community Licence | HF |
| Mistral 8x7B (MoE) | 46 700 M totales / ~12 900 M activos | 32 000 | texto | Apache 2.0 | HF |

Nota: los valores de los modelos de comparación se dan a título orientativo de categoría y no provienen de la información de búsqueda; el modelo evaluado no publica datos que permitan una comparación de rendimiento.

## Limitaciones y advertencias

- Idiomas: declarado únicamente en inglés; el rendimiento en castellano no está evaluado.
- Calidad: los propios ejemplos de la model card admiten errores (métrica silábica incorrecta, conteo de líneas erróneo, confusión entre película y serie, tropiezos del TTS con números).
- Contexto: la longitud de ventana no está publicada, lo que impide dimensionar conversaciones largas o documentos extensos.
- Sesgos: no hay documentación sobre sesgos, toxicidad o filtros de seguridad; el comportamiento del modelo en temas sensibles es desconocido.
- Alucinación: sin evaluación de veracidad; el soporte de tool calling y agente no garantiza baja tasa de alucinación.
- Reputación y soporte: 0 descargas y 0 likes; autor sin historial verificado en el momento de la consulta, por lo que el mantenimiento futuro no está garantizado.
- Licencia: Apache 2.0 permite uso comercial con atribución, pero no exime de comprobar la licencia de los datos de entrenamiento (no publicados).
- Producción: sin benchmarks, sin cuantizaciones oficiales y con un servo web propio sin documentación de escalabilidad, no se recomienda para despliegues de alta concurrencia sin pruebas de carga propias.
- TTS/ASR: latencia de voz observada cercana a la duración del audio (>1 min para respuestas de un párrafo), lo que limita su uso interactivo.
- Resolución de imagen limitada a 512 × 512 nativa, insuficiente para la mayoría de usos gráficos profesionales.

## Enlaces

- Hugging Face: https://huggingface.co/AGofficial/Aeshonert-40B-MoE
- Model card completa y ejemplos: https://huggingface.co/AGofficial/Aeshonert-40B-MoE (README)
- Ejemplos de audio TTS (haiku, anime, soneto): `ui/assets/haiku.wav`, `ui/assets/anime.wav`, `ui/assets/sonnet.wav` en el repositorio
- Ejemplos de imagen generada: `ui/assets/universe.png`, `ui/assets/forest.png` en el repositorio
- Servidor local incluido en el repo: `server.py` (puerto 64542)
