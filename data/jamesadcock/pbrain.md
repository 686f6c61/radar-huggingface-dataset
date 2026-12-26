# jamesadcock/pBrain

## Resumen

pBrain (MQA Instruction v3b) es un modelo decoder experimental de 10.098.944 parámetros desarrollado por jamesadcock. Su función no es la generación de texto libre, sino la traducción de una petición corta en inglés a un único objeto JSON que propone una acción concreta: crear un evento de calendario, un temporizador, una alarma, añadir a una lista de la compra o ajustar la iluminación o la calefacción. También puede devolver `clarify` cuando falta información o `unsupported` cuando la operación no está soportada.

El modelo se apoya en una arquitectura transformer decoder de 12 capas con atención multi-query (cuatro cabezas de query compartiendo una única cabeza de clave/valor por capa) y un vocabulario de 4.096 entradas. Fue preentrenado con 200 millones de tokens de TinyStories V2 y FineWeb-Edu, y posteriormente ajustado con instrucciones sintéticas.

Su relevancia es doble: por un lado, demuestra que un modelo de apenas 10 millones de parámetros puede resolver de forma fiable una tarea estructurada de function calling con salida JSON validada por esquema; por otro, sirve como caso de estudio reproducible de un pipeline completo de preentrenamiento e instrucción con código nativo incluido en el propio repositorio.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (pbrain_mqa): 12 capas, ancho 256, 4 cabezas de query con 1 cabeza de clave/valor compartida por capa (MQA), FFN GELU de 1.152 unidades, RoPE, RMSNorm, embeddings atados |
| Parámetros totales | 10.098.944 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 posiciones de caché; el prompt admite hasta 63 tokens más 2 tokens de control y la respuesta hasta 64 tokens |
| Tipos de cuantización | No disponible (el bundle publica pesos en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | SafeTensors (FP32), con código PyTorch nativo y manifiesto SHA-256 |

## Arquitectura y entrenamiento

El modelo es un decoder transformer de 12 capas y ancho 256 con atención multi-query: cuatro cabezas de query comparten una sola cabeza de clave/valor en cada capa, lo que reduce el coste de memoria de la caché KV. Emplea RoPE para la codificación posicional, RMSNorm y embeddings atados entre entrada y salida. El tokenizador tiene 4.096 entradas y el formato de comando es `<BOS>request<SEP>response<EOS>`.

El preentrenamiento se realizó sobre 200 millones de tokens procedentes de TinyStories V2 y FineWeb-Edu, con el mismo tokenizador de 4.096 entradas. Sobre esa base se aplicó un ajuste por instrucciones con comandos sintéticos. La pasada final v3b partió del checkpoint Instruction v2 (semilla 29) durante 512 actualizaciones sobre 32.768 ejemplos, con pérdida calculada únicamente sobre la respuesta. El esquema de salida define un conjunto cerrado de argumentos: 24 títulos de evento, días de la semana y horas en cuartos de hora. La inferencia de la vista previa usa decodificación voraz y rechaza respuestas incompletas o que no cumplen el esquema.

## Capacidades

- Traducción de peticiones cortas en inglés a un único objeto JSON con los campos `tool` y `args`.
- Herramientas soportadas: `add_event` (eventos de calendario), además de temporizadores, alarmas, adiciones a lista de la compra y ajustes de luz y calefacción según la model card.
- Gestión explícita de casos límite: devuelve `clarify` cuando faltan datos y `unsupported` para ediciones, cancelaciones y consultas de eventos existentes.
- Salida estrictamente estructurada y validada contra esquema; la vista previa descarta respuestas inválidas.
- Ejecución local en CPU sin acceso a calendario, fecha actual ni historial de mensajes.
- No soporta conversación abierta ni nombres, fechas o títulos de evento arbitrarios.
- No dispone de tool calling genérico, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Creación de eventos de calendario desde lenguaje natural: el modelo convierte "Schedule book club on Monday at 19:00" en `{"tool":"add_event","args":{"day":"monday","time":"19:00","title":"book club"}}`, con títulos restringidos a un catálogo cerrado de 24 opciones.
- Asistentes de voz o chat para domótica: la petición se transforma en una propuesta JSON de ajuste de luz o calefacción que un sistema posterior valida y ejecuta.
- Temporizadores y alarmas por comando: el modelo emite la herramienta y los argumentos, y el orquestador se encarga de la ejecución real, ya que el modelo nunca ejecuta acciones.
- Filtro de intenciones no soportadas: devuelve `unsupported` ante ediciones, cancelaciones o consultas de eventos existentes, lo que permite enrutar esas peticiones a otro componente.
- Detección de peticiones incompletas: devuelve `clarify` cuando falta la hora u otro dato obligatorio, y el sistema puede formular la pregunta de seguimiento (la pregunta mostrada en la vista previa la genera un helper basado en reglas, no el modelo).
- Referencia educativa y de investigación: el bundle incluye el código PyTorch nativo, el tokenizador, un ejemplo de verificación y el manifiesto SHA-256, lo que permite reproducir el pipeline de preentrenamiento e instrucción en un equipo modesto.
- Prototipado de function calling en entornos con recursos muy limitados: al ser un modelo de 10 millones de parámetros en FP32, cabe en CPU y sirve para validar esquemas y flujos antes de migrar a modelos mayores.

## Benchmarks y rendimiento

Los resultados publicados corresponden a una comparación sobre 600 peticiones sintéticas. El checkpoint v3b con semilla 29 fue seleccionado tras observar esos resultados, por lo que las cifras no constituyen una estimación independiente.

| Medida | v2 semilla 29 | v3b semilla 29 |
|---|---:|---:|
| Respuestas exactas | 497/600 | 550/600 (91,67 %) |
| Reservas nuevas exactas | 167/180 | 167/180 (92,78 %) |
| Acciones no deseadas en ediciones | 41/180 | 5/180 (2,78 %) |
| Acciones no deseadas en peticiones sin acción | 43/360 | 7/360 (1,94 %) |

Agregado de las tres semillas de v3b: 1.638/1.800 respuestas exactas y 40/1.080 llamadas falsas (las 600 peticiones se repiten tres veces). Una coincidencia exacta exige la herramienta y los argumentos previstos más el token de fin; una llamada falsa es una acción válida según el esquema cuando no procedía ninguna acción. La semilla 29 obtuvo 1.000/1.000 en el conjunto de validación estructurada independiente. V3b falló una de nueve comprobaciones cuando la semilla 43 rechazó una petición válida de calefacción.

## Requisitos de hardware

- VRAM estimada: en FP32 los 10.098.944 parámetros ocupan aproximadamente 40 MB de pesos, más la caché de 128 posiciones; el modelo está pensado para ejecutarse en CPU.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, una RTX 4090) lo ejecuta sobradamente, y también cabe en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual, dado su tamaño.
- Opciones de despliegue: la vista previa oficial usa PyTorch nativo en Python 3.12 (macOS o Linux) mediante `predict.py`, con decodificación voraz. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. La única comparación documentada es interna, entre los checkpoints v2 y v3b del propio proyecto (véase la sección de benchmarks). Como referencia de categoría, existen modelos de tamaño similar orientados a function calling o instrucciones, pero la información proporcionada no incluye sus datos ni resultados, por lo que no es posible una comparación rigurosa.

## Limitaciones y advertencias

- El checkpoint v3b se eligió después de revisar los resultados de las tres semillas; las métricas publicadas sobre ese conjunto no son una estimación independiente.
- Los cambios de título y las preguntas indirectas sobre el calendario siguen siendo arriesgados.
- Sin conversación abierta ni soporte fiable para nombres, fechas o títulos de evento arbitrarios; el esquema está cerrado a 24 títulos, días de la semana y horas en cuartos de hora.
- No tiene acceso al calendario, a la fecha actual ni a mensajes previos, lo que limita la resolución de referencias implícitas.
- Toda propuesta debe revisarse: una edición o consulta puede convertirse en una reserva no deseada.
- El modelo solo emite JSON; la pregunta de aclaración de la vista previa procede de un helper basado en reglas.
- Licencia no disponible: no consta permiso explícito para uso comercial.
- El repositorio incluye archivos Python que deben revisarse antes de ejecutarse.
- El idioma soportado es únicamente inglés.
- El proyecto mantiene sus valores por defecto sin cambios pese a la publicación de v3b como versión experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamesadcock/pBrain
- Código fuente del proyecto: https://github.com/jamesadcock/pBrain/tree/9bc1a53a22658790d1097c688fb6636e1dec7c30
- Comparativa de tres semillas y limitaciones: https://github.com/jamesadcock/pBrain/blob/9bc1a53a22658790d1097c688fb6636e1dec7c30/reports/mqa-instruction-v3b/comparison.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
