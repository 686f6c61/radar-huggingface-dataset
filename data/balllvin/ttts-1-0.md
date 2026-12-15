# balllvin/TTTS-1.0

## Resumen

TTTS-1.0 (Text to Text Speech) es un adaptador LoRA desarrollado por el usuario balllvin sobre el modelo base balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4, una variante del modelo Liquid Foundation Model 3 (LFM3) de 1.7B parámetros de Liquid AI. Su propósito no es generar voz directamente, sino reescribir texto en inglés escrito (mensajes de chat, correos, tablas, informes) en un guion optimizado para ser leído en voz alta por un modelo TTS posterior como Kokoro. La idea central es que el texto que funciona bien leído en pantalla no funciona igual escuchado: TTTS-1.0 transforma tablas, listas y Markdown en frases concisas y comprensibles de oído.

El modelo se distribuye como adaptador PEFT (LoRA) con pesos en safetensors y también en formato GGUF, con un tamaño de repositorio de 0.1 GB. Está orientado a accesibilidad y a escenarios de consumo pasivo de información (escuchar actualizaciones mientras se conduce o se camina). El autor publica además un conjunto de evaluación propio, TTTS-Bench, con resultados comparativos frente a otros modelos (Qwen4 35B, Muse Ember 1.1, entre otros) en tareas de reescritura para escucha.

Su relevancia radica en abordar una capa intermedia poco cubierta: la preparación del texto antes del TTS, incluyendo la comparación de filas de tablas y la preservación de preguntas y cifras, algo que los lectores de pantalla convencionales no resuelven bien.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre LFM3-1.7B (transformer, segun modelo base) |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variantes Q4 mencionadas en la model card); safetensors para el adaptador |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (Liquid AI Foundation Model License), etiquetada como "other" en el Hub |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF |

## Arquitectura y entrenamiento

TTTS-1.0 es un adaptador LoRA (library_name: peft) montado sobre el modelo base balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4, una versión del LFM3 de 1.7B parámetros de Liquid AI con cuantización NVFP4 y modificaciones de "abliteration". La arquitectura subyacente corresponde a la familia LFM3 de Liquid AI, aunque la model card no detalla la arquitectura interna ni la longitud de contexto del modelo base.

El adaptador se entrenó para la tarea de reescritura texto-a-texto orientada a escucha, evaluada con el dataset balllvin/TTTS-Bench. La model card menciona comparaciones frente a una versión "Beta" y variantes "compact" y "reader", así como el uso de un lector de escritorio que comprueba hechos, compara filas de tablas y lee preguntas de forma literal antes de pasar el texto al adaptador. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Reescritura de texto en inglés para escucha: convierte mensajes, correos y actualizaciones en guiones concisos y fáciles de seguir de oído.
- Simplificación y síntesis de tablas: puede describir relaciones entre filas (por ejemplo, comparar ratios de clics y pedidos) en lugar de leer celda a celda.
- Eliminación de Markdown y enlaces, y preservación de preguntas como preguntas.
- Descripción de datos de gráficos e informes a partir de valores en texto o JSON de gráfico compatible.
- Segmentación de mensajes largos en pasajes hablados.
- Integración con modelos TTS externos (Kokoro, voz af_heart en los ejemplos) para producir audio final.
- No soporta visión, tool calling ni razonamiento multi-paso de forma nativa según la información disponible.

## Casos de uso

- Accesibilidad para personas con discapacidad visual: el adaptador prepara el texto de correos, chats y documentos para que un lector TTS lo reproduzca de forma comprensible, eliminando Markdown y enlaces y manteniendo preguntas y cifras.
- Consumo de actualizaciones en desplazamiento: un equipo envía resultados de pruebas o métricas y el usuario escucha un resumen mientras conduce o camina, con las relaciones entre datos expresadas en frases cortas.
- Informes y dashboards: el lector de escritorio envía los datos subyacentes de un gráfico o tabla a TTTS-1.0 para que describa dirección, picos o cambios de ranking en lugar de leer cada valor.
- Mensajes largos con audio adjunto: se divide el texto en pasajes hablados y se asocia el audio al mensaje original para que el oyente pueda verificar después un nombre o una cifra.
- Integración en asistentes de chat con botón "Listen": el adaptador actúa como capa intermedia entre el texto del chat y el motor TTS, mejorando la naturalidad de la lectura sin cambiar el modelo de voz.
- Evaluación de pipelines de accesibilidad: el dataset TTTS-Bench permite medir la calidad de reescrituras para escucha con criterios de frases esperadas, valores numéricos y formato plano.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre TTTS-Bench (número de casos superados sobre el total; "—" indica que no se ejecutó):

| Sistema | General | Listening | Unfamiliar |
|---|---:|---:|---:|
| Arete Q4 | 13/32 | 7/24 | 13/24 |
| BS 0.5 Tiny | 12/32 | 4/24 | — |
| Qwen4 35B | 25/32 | 12/24 | — |
| Muse Ember 1.1 | 27/32 | 9/24 | — |
| Beta | 23/32 | 22/24 | 18/24 |
| TTTS-1.0 | 27/32 | 22/24 | 17/24 |
| TTTS-1.0 compact | 23/32 | 23/24 | 18/24 |
| TTTS-1.0 reader | 30/32 | 14/24 | 21/24 |
| TTTS-1.0 desktop | 30/32 | 23/24 | 22/24 |

Un "pass" exige frases esperadas, valores numéricos, formato plano y redacción concisa. La columna Listening evalúa relaciones que el oyente necesita escuchar. No hubo evaluación con oyentes humanos. Los resultados de la fila "desktop" son de desarrollo e incluyen correcciones del parser.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un adaptador LoRA sobre un modelo base de 1.7B, el requisito vendrá determinado por el modelo base y la cuantización elegida (el repo ocupa 0.1 GB, solo el adaptador).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base LFM3-1.7B y de la cuantización GGUF empleada.
- Opciones de despliegue: PEFT (librería indicada en el Hub) y GGUF (compatible con llama.cpp y derivados); no se mencionan vLLM, TGI ni Ollama de forma explícita.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento TTTS-Bench (General / Listening) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TTTS-1.0 | Adaptador LoRA sobre LFM3-1.7B | No disponible | 27/32 · 22/24 | lfm1.0 | Hugging Face |
| Qwen4 35B | 35B (según nombre) | No disponible | 25/32 · 12/24 | No disponible | Referenciado en la model card |
| Muse Ember 1.1 | No disponible | No disponible | 27/32 · 9/24 | No disponible | Referenciado en la model card |
| Beta (versión previa de TTTS) | Adaptador sobre el mismo base | No disponible | 23/32 · 22/24 | lfm1.0 | Rama beta en el repo |

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- No puede ver capturas de pantalla, comprobar información en vivo ni determinar si un resultado A/B es estadísticamente significativo.
- Los resultados de benchmark son automáticos y pueden penalizar paráfrasis válidas y pasar por alto errores; no hay valoración humana de los clips.
- El adaptador por sí solo describió cada fila de tabla por separado en las pruebas; se requiere el lector de escritorio y el modo `--all-rows` para obtener las cifras completas.
- La licencia lfm1.0 (Liquid AI Foundation Model License) puede imponer restricciones al uso comercial; debe revisarse antes de desplegar en producción.
- El recuento de parámetros del Hub no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Riesgo de alucinación en la reescritura de datos numéricos: la model card indica que el lector de escritorio comprueba los hechos contra la tabla, pero el adaptador por sí solo no garantiza fidelidad.
- Sesgos conocidos: no se documentan en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/TTTS-1.0
- Dataset de evaluación: https://huggingface.co/datasets/balllvin/TTTS-Bench
- Modelo base: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4
- Licencia LFM: https://www.liquid.ai/lfm-license
- Demo en vídeo (29 s): https://huggingface.co/balllvin/TTTS-1.0/resolve/main/media/TTTS-1.0.mp4
- Subtítulos de la demo: https://huggingface.co/balllvin/TTTS-1.0/resolve/main/media/TTTS-1.0.srt
- Transcripción de la demo: https://huggingface.co/balllvin/TTTS-1.0/blob/main/media/TTTS-1.0.json
- Mensaje de ejemplo: https://huggingface.co/balllvin/TTTS-1.0/resolve/main/media/message.md
- Audio de tabla: https://huggingface.co/balllvin/TTTS-1.0/resolve/main/media/table.mp3
- Audio de reescritura: https://huggingface.co/balllvin/TTTS-1.0/resolve/main/media/rewrite.mp3
- Rama beta: https://huggingface.co/balllvin/TTTS-1.0/tree/beta
