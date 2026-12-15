# anmxlr/wisprbroke-lfm2.5-350m

## Resumen

`anmxlr/wisprbroke-lfm2.5-350m` es un ajuste fino (fine-tune) del modelo base LiquidAI/LFM2.5-350M, publicado por el usuario anmxlr en Hugging Face. El modelo está etiquetado como `transcribed_text_cleaner` y `cleanup`, lo que indica que su propósito es limpiar y normalizar texto transcrito automáticamente (por ejemplo, salida de sistemas de reconocimiento de voz como Whisper) antes de su uso posterior.

El modelo hereda la arquitectura y el tamaño del LFM2.5-350M de LiquidAI, un modelo de 350 millones de parámetros orientado a eficiencia en dispositivos con recursos limitados. La licencia es Apache 2.0 y el único idioma declarado es el inglés. El repositorio no incluye información detallada sobre el proceso de entrenamiento, los datos utilizados ni resultados de evaluación, y en el momento de la consulta registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heredada de LiquidAI/LFM2.5-350M (no detallada en la model card) |
| Parametros totales | 350 millones (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo ni el proceso de ajuste. Se sabe que el modelo base es LiquidAI/LFM2.5-350M, un modelo de 350 millones de parámetros de la familia LFM2.5 de LiquidAI, pero no se proporcionan detalles sobre si emplea transformer estándar, arquitectura híbrida u otra variante, ni sobre la longitud de contexto nativa.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se aplicaron técnicas como RLHF, DPO o supervisión con datos sintéticos. Las únicas etiquetas relevantes son `transcribed_text_cleaner` y `cleanup`, que sugieren un ajuste orientado a tareas de limpieza de transcripciones, pero sin especificar el corpus ni el método.

## Capacidades

- Generación de texto en inglés orientada a la limpieza y normalización de transcripciones.
- Corrección de artefactos típicos de texto transcrito (puntuación, mayúsculas, repeticiones, muletillas), según la etiqueta `cleanup`.
- Hereda las capacidades generales de generación de texto del modelo base LFM2.5-350M.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Limpieza de transcripciones de voz: el modelo puede recibir la salida cruda de un sistema ASR (por ejemplo, Whisper) y devolver el texto con puntuación, mayúsculas y estructura corregidas, aprovechando su ajuste específico para tareas de `cleanup`.
- Post-procesado en pipelines de subtitulado: integrado como paso intermedio entre la transcripción automática y la generación de subtítulos, para reducir errores de formato antes de publicar.
- Normalización de notas de reuniones: limpiar transcripciones de reuniones antes de pasarlas a un resumen o a un sistema de búsqueda, mejorando la calidad del texto indexado.
- Preprocesado para RAG sobre contenido hablado: limpiar transcripciones de podcasts o vídeos antes de trocearlas e indexarlas en una base vectorial, reduciendo ruido en los embeddings.
- Corrección de texto dictado en aplicaciones de productividad: actuar como capa de limpieza en herramientas de dictado por voz, donde el usuario habla y el modelo devuelve texto legible.
- Filtrado de ruido textual en datasets: procesar grandes volúmenes de transcripciones para eliminar artefactos antes de usarlas como datos de entrenamiento o evaluación.
- Despliegue en entornos con recursos limitados: al tratarse de un modelo de 350 millones de parámetros, puede ejecutarse en CPU o en GPU de gama baja para tareas de limpieza en tiempo casi real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un modelo de 350 millones de parámetros, la inferencia en FP16 requeriría aproximadamente 0,7 GB de pesos, y en cuantización de 4 bits alrededor de 0,2-0,3 GB, aunque estos valores no están confirmados por el autor.
- GPU recomendadas: no disponible. Por tamaño, el modelo es apto para GPU consumer de gama baja y media (por ejemplo, RTX 3060, RTX 4060) e incluso para ejecución en CPU.
- Cabe en GPU consumer: sí, por el tamaño del modelo base (350M), aunque no hay confirmación explícita del autor.
- Opciones de despliegue: no disponible. Al ser un modelo de la familia LFM2.5, es previsible que pueda ejecutarse con frameworks habituales como llama.cpp, Ollama o vLLM, pero no se documenta en la ficha.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| anmxlr/wisprbroke-lfm2.5-350m | 350M | no disponible | Apache 2.0 | Hugging Face | Fine-tune para limpieza de transcripciones |
| LiquidAI/LFM2.5-350M | 350M | no disponible | no disponible | Hugging Face | Modelo base del que deriva |
| Modelos de limpieza de texto genéricos (p. ej., T5-small) | ~60M-250M | 512-1024 tokens | Apache 2.0 / MIT | Hugging Face | Alternativas para tareas de normalización textual, sin ajuste específico para transcripciones |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte para inglés; el uso con otros idiomas no está garantizado.
- No hay información sobre sesgos conocidos ni sobre el dataset de ajuste, lo que impide evaluar su comportamiento en dominios específicos.
- Riesgo de alucinación: no evaluado; al ser un modelo pequeño (350M), la generación puede introducir contenido no presente en la entrada durante la limpieza.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base LiquidAI/LFM2.5-350M, que no se detalla en la ficha.
- El repositorio registra 0 descargas y 0 likes, y no incluye documentación de entrenamiento ni evaluación, por lo que su fiabilidad en producción no está validada.
- No se especifica la longitud de contexto, lo que limita el procesamiento de transcripciones largas sin troceado previo.
- Caveat importante: la model card es mínima y no documenta el formato de pesos ni los requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/anmxlr/wisprbroke-lfm2.5-350m
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
