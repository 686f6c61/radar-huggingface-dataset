# bomze/vocula-masha

## Resumen

Vocula: Masha es un modelo de síntesis de voz (text-to-speech) en ruso desarrollado por bomze, una voz femenina de 3 millones de parámetros (2.936.491 según los metadatos del Hub) entrenada desde cero sobre grabaciones de la actriz Masha del corpus Dialogs. Genera audio a 24 kHz, funciona en tiempo real sobre CPU y soporta streaming, lo que lo posiciona como una alternativa de huella mínima frente a modelos TTS de cientos de millones de parámetros.

El modelo forma parte del proyecto Vocula, una arquitectura TTS pensada para ser entrenada en cualquier idioma con pocos recursos. Incluye un modelo opcional de homógrafos (5 MB) que resuelve la acentuación de palabras con una misma grafía y varias lecturas (por ejemplo, «мук+а» harina frente a «м+ука» tormento). Su relevancia actual radica en que demuestra que un TTS de calidad conversacional puede ejecutarse en CPU con latencias de decenas de milisegundos y licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal propia del framework Vocula; arquitectura interna no detallada en la model card |
| Parametros totales | 2.936.491 (aproximadamente 3M) |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; procesa frases, no contexto conversacional) |
| Tipos de cuantizacion | No disponible; se distribuyen pesos en safetensors y ONNX |
| Idiomas soportados | Ruso (ru) |
| Licencia | OpenRAIL (hereda la del corpus Dialogs); código MIT |
| Formato de pesos | safetensors y ONNX (directorio `onnx/`) |

## Arquitectura y entrenamiento

Vocula es un framework de síntesis de voz minúsculo, con 3M de parámetros, que produce audio a 24 kHz y está diseñado para ser entrenado desde cero en cualquier idioma. La model card no detalla la arquitectura interna (tipo de red, codec o vocoder), pero sí especifica que el modelo se ejecuta con la librería `vocula` (PyTorch) o mediante ONNX Runtime, y que soporta generación en streaming con una latencia de primer byte de 45 ms en CPU.

El entrenamiento se realizó desde cero sobre las grabaciones de Masha, una actriz del corpus Dialogs, un corpus de estudio de habla rusa conversacional con unos 40 minutos... no, aproximadamente cuatro horas de audio y 2.737 frases. Se excluyeron grabaciones susurradas, con risas y poco claras; se ecualizó el volumen y se corrigió ligeramente el timbre. No se menciona uso de RLHF ni DPO. El modelo opcional de homógrafos (5 MB), junto con los diccionarios de acentuación, se distribuye en `bomze/vocula-data` y se descarga en el primer uso.

## Capacidades

- Síntesis de voz en ruso con voz femenina única (Masha), audio a 24 kHz.
- Streaming de audio con latencia de primer byte de 45 ms en CPU.
- Ejecución en tiempo real sobre CPU sin GPU.
- Resolución opcional de homógrafos y acentos léxicos mediante el modelo auxiliar (`homographs="ru"`).
- Marca de acentos (stress marks) y controles de voz descritos en el repositorio.
- Interfaz HTTP compatible con la API de speech de OpenAI (`vocula-serve`).
- CLI (`vocula-speak`) y API de Python (`Vocula.load`).
- Exportación a ONNX para inferencia con onnxruntime.
- No soporta clonación de voz, emociones ni otros idiomas.

## Casos de uso

- Asistentes de voz en ruso en producción: el modelo sintetiza frases en decenas de milisegundos en CPU, lo que permite desplegar asistentes conversacionales sin GPU dedicada.
- Lectura de textos largos en streaming: la generación por streaming con 45 ms de primer byte hace viable la reproducción de artículos o libros por audio en aplicaciones móviles.
- Servicio HTTP compatible con OpenAI: `vocula-serve` expone una API de speech compatible con la de OpenAI, lo que facilita sustituir proveedores externos en pipelines existentes.
- Sistemas embebidos y edge computing: con 3M de parámetros y ejecución en CPU, cabe en dispositivos con recursos limitados donde modelos TTS grandes no son viables.
- Accesibilidad y lectura de pantalla: conversión de texto a voz para interfaces de accesibilidad en ruso con baja latencia.
- Generación de audio para contenido formativo o noticias: locución automatizada de guiones en ruso con licencia OpenRAIL que permite uso comercial.
- Integración en contenedores Docker: el repositorio documenta despliegue en Docker, adecuado para microservicios de TTS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye mediciones de velocidad (no de calidad):

| Máquina | Frase completa | Primer byte (streaming) | Throughput pico | Throughput pico (streaming) |
|---|---|---|---|---|
| CPU, 1 proceso × 4 hilos (por defecto) | 56 ms | 45 ms | 82× | 40× |
| CPU, 16 procesos × 1 hilo | 80 ms | 95 ms | 476× | 393× |
| RTX 4090 (por defecto) | 10 ms | 18 ms | 3049× | 430× |

En un solo hilo de la misma CPU, sin el servicio:

| Frase | PyTorch | ONNX |
|---|---|---|
| 1,9 s | 43 ms (44×) | 31 ms (61×) |
| 6 s | 91 ms (66×) | 72 ms (83×) |
| 10 s | 146 ms (70×) | 128 ms (80×) |

## Requisitos de hardware

- VRAM estimada: prácticamente nula en CPU; en GPU, el modelo de 3M de parámetros ocupa unos pocos MB de memoria.
- GPU recomendadas: cualquier GPU moderna; la model card mide sobre una NVIDIA RTX 4090 (10 ms por frase, 3049× de throughput pico).
- Cabe en cualquier GPU de consumo e incluso en CPU: funciona en tiempo real en un Intel Xeon Ice Lake con 4 hilos.
- Opciones de despliegue: librería `vocula` (PyTorch), ONNX Runtime (`onnx/`), CLI `vocula-speak`, servicio HTTP `vocula-serve` compatible con la API de speech de OpenAI y Docker.
- Latencia y throughput: 56 ms por frase en CPU por defecto; 10 ms en RTX 4090; throughput pico de 82× en CPU (1 proceso × 4 hilos) y 3049× en RTX 4090; streaming con 45 ms de primer byte en CPU.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de modelos comparables en la información disponible. Como referencia cualitativa, los TTS rusos de código abierto habituales (por ejemplo, modelos basados en VITS o Silero) manejan órdenes de magnitud mayores de parámetros; no obstante, no se dispone de cifras verificadas en esta ficha para establecer una comparación numérica.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vocula: Masha | 2.936.491 | No disponible | OpenRAIL | Hugging Face (bomze/vocula-masha) |
| Alternativas TTS rusas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Una sola voz y sin clonación: no es posible generar otras voces ni adaptar el timbre.
- Solo ruso y sin control de emociones.
- Los nombres raros, las interjecciones y los trabalenguas son los casos menos fiables.
- Riesgo de alucinación en la pronunciación: palabras poco frecuentes o ambiguas pueden recibir una lectura incorrecta si no se activa el modelo de homógrafos.
- Licencia OpenRAIL: el uso comercial está permitido, pero quien use o redistribuya el modelo debe cumplir las restricciones de la sección 2 (no infringir la ley, no dañar a menores, no desinformación dañina, no acoso ni difamación).
- La licencia del modelo hereda la del corpus Dialogs; el código de Vocula es MIT.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.
- El modelo de homógrafos y los diccionarios de acentuación se descargan en el primer uso, lo que introduce una dependencia de red en el arranque.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bomze/vocula-masha
- Demo Space: https://huggingface.co/spaces/bomze/vocula-masha-demo
- Repositorio del proyecto: https://github.com/tg-bomze/vocula-tts
- Guía de entrenamiento: https://github.com/tg-bomze/vocula-tts/blob/main/docs/training.md
- Datos de homógrafos y diccionarios: https://huggingface.co/bomze/vocula-data/tree/main/ru/homograph-small
- Corpus Dialogs: https://huggingface.co/datasets/langswap/dialogs-ru-emotional-conversations
- Paper del corpus (Interspeech 2026, DOI 10.21437/Interspeech.2026-809): https://doi.org/10.21437/Interspeech.2026-809
