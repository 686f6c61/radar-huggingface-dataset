# javierbits/Javi0.4-2B

## Resumen

Javi0.4-2B es un modelo multimodal de tipo image-text-to-text publicado por el usuario javierbits en Hugging Face. Se trata de un fine-tune de Javi0.3-2B, que a su vez deriva de la familia Qwen3.5-2B, y conserva intacto el torreón de visión del modelo original. Con 2.274.069.824 parámetros totales y un repositorio de 4,6 GB en safetensors bf16, está pensado para tareas de agente con uso de herramientas (tool calling) y conversación multi-turno.

La particularidad de esta versión es extrema y poco habitual: no hay entrenamiento nuevo. El autor ha modificado una única fila de la matriz de embeddings, la correspondiente al token 51187 (`=open_page`), multiplicándola por 0,84. Al estar la fila atada entre entrada y salida, esto reduce el logit de ese token y sesga al modelo a repetir `web_search` tras un fallo de búsqueda en lugar de abrir una URL inventada.

Es relevante ahora porque demuestra un enfoque de "edición en espacio de pesos" (weight-space editing) para corregir comportamientos concretos de agentes sin reentrenar, con una evaluación cuantitativa del efecto y una licencia Apache 2.0 heredada de Qwen3.5-2B. El modelo está orientado a inglés y se distribuye también en formato GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5): torreón de visión + modelo de lenguaje, embeddings atados entrada/salida |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en el repo principal; GGUF disponible en repositorio aparte (Javi0.4-2B-GGUF) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, un solo shard, 4,2 GB); GGUF |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura Qwen3.5-2B: un transformer con torreón de visión para entrada image-text-to-text y un modelo de lenguaje con embeddings de entrada y salida atados. El autor indica explícitamente que la torre de visión es la de Qwen3.5-2B sin cambios y que la edición afecta únicamente al modelo de lenguaje. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en las etapas previas (Javi0.3-2B), más allá de que Javi0.4-2B es un fine-tune de Javi0.3-2B.

La innovación técnica no es de entrenamiento sino de edición: se multiplica por 0,84 la fila del token 51187 (`=open_page`) en `embed_tokens`. Como la fila está atada entre entrada y salida, el logit de salida para ese token se reduce. El resto de pesos es idéntico byte a byte a Javi0.3-2B. El autor justifica el valor 0,84 como ajuste conservador: con 0,75 el modelo cambiaba 4/4 en la prueba dirigida pero entraba en bucle con 14 búsquedas bajo un bloqueo permanente; con 0,84 mantiene el comportamiento en el arnés con herramientas reales y solo usa una búsqueda extra en una consulta normal. El modelo se entrenó y evaluó con el modo thinking desactivado.

## Capacidades

- Generación de texto conversacional en inglés.
- Entrada multimodal image-text-to-text (torreón de visión de Qwen3.5-2B).
- Tool calling / function calling, con herramientas canónicas como `web_search` y `open_page`.
- Comportamiento de agente multi-paso con recuperación tras fallos de herramientas (reintento de búsqueda en lugar de abrir URLs inventadas).
- Modo thinking disponible en el chat template, aunque el autor recomienda desactivarlo (`enable_thinking: false`).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de audio ni otras modalidades.

## Casos de uso

- Agentes de búsqueda web: el modelo está ajustado para que, tras un fallo de `web_search`, reintente la búsqueda en lugar de abrir una URL construida de memoria, lo que reduce enlaces inventados (0,00 frente a 0,01 en la evaluación).
- Asistentes con tool calling en producción: admite function calling estructurado y se puede integrar en pipelines que requieran llamadas a herramientas con parámetros tipados.
- Automatización de investigación con verificación: útil en flujos donde el agente debe recuperar información y comprobar fuentes, con menor tasa de bucles (0,03 frente a 0,04).
- Prototipado rápido en local: al ser un modelo de 2B en bf16 (4,2 GB) y con GGUF disponible, se puede desplegar en estaciones de trabajo o en un DGX Spark (etiqueta del repo) para pruebas de agentes.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede recibir capturas o imágenes junto a texto en conversaciones multi-turno.
- Evaluación comparativa de técnicas de edición de pesos: sirve como caso de estudio reproducible de cómo una modificación de una sola fila de embeddings altera una decisión de agente, con métricas pareadas publicadas.

## Benchmarks y rendimiento

Evaluación v3 completa: 175 semillas reservadas, 3 ejecuciones, fecha fijada a 2026-10-07, resultados de búsqueda en caché. Jueces: DeepSeek-V4.1-Flash-1017 y mimo-v26-dual.

| Métrica | Javi0.3-2B | Javi0.4-2B |
|---|---:|---:|
| core pass (media de jueces) | 0,35 [0,30; 0,40] | 0,41 [0,36; 0,45] |
| core pass (deepseek) | 0,48 | 0,58 |
| core pass (mimo) | 0,23 | 0,24 |
| recuperación tras fallo de herramienta | 0,55 (n=11) | 0,45 (n=10) |
| enlaces inventados | 0,01 | 0,00 |
| bucles | 0,04 | 0,03 |

Prueba dirigida (8 preguntas canónicas `fail` reservadas, primer `web_search` forzado a fallar, siguiente herramienta con decodificación greedy):

| Modelo | siguiente `web_search` | siguiente `open_page` |
|---|---:|---:|
| Javi0.3-2B | 0/8 | 8/8 |
| Javi0.4-2B | 7/8 | 1/8 |

Diferencia pareada de core pass: +0,06 [0,02; 0,10] (deepseek +0,10 [0,05; 0,16], mimo +0,02 [-0,02; 0,06]), bootstrap al 95 % sobre 175 semillas. El intervalo de deepseek excluye el cero; el de mimo lo cruza, por lo que la magnitud de la mejora es incierta. Mejoran las preguntas de conflicto (0,33 frente a 0,07, n=7) y nodate (0,42 frente a 0,17, n=6); empeoran premise (0,23 frente a 0,29, n=13) y la recuperación tras fallos reales.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 4,5-5 GB para pesos, más overhead de activaciones y caché KV; el repo pesa 4,6 GB y el shard bf16 4,2 GB.
- Cabe en GPU de consumo: RTX 4090 (24 GB), RTX 4080/4070 Ti (16 GB) y previsiblemente en GPUs de 8-12 GB con cuantización GGUF.
- GPU profesionales recomendadas para mayor throughput: A100, H100; el autor menciona DGX Spark como plataforma de referencia (etiqueta `dgx-spark`).
- Opciones de despliegue: Transformers con `AutoModelForImageTextToText`, llama.cpp o lmdeck mediante el GGUF `Javi0.4-2B-GGUF`, y endpoints compatibles (etiqueta `endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada.
- Configuración recomendada de generación: temperatura 0,2, top-p 0,8, top-k 20 y `enable_thinking: false`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Javi0.4-2B | 2,27 B | no disponible | Apache 2.0 | Edición de una fila de embeddings sobre Javi0.3-2B; multimodal; GGUF disponible |
| Javi0.3-2B | 2,27 B (base) | no disponible | Apache 2.0 | Modelo base sin la edición; referencia en los benchmarks |
| Javi0.4-4B | no disponible (control de 4B) | no disponible | no disponible | Control de mayor tamaño citado por el autor |
| Qwen3.5-2B | 2 B (familia) | no disponible | Apache 2.0 | Modelo original del que deriva la arquitectura y la torre de visión |

## Limitaciones y advertencias

- El cambio no añade capacidad de razonamiento nueva: solo sesga una decisión concreta (reintentar búsqueda frente a abrir URL).
- La mejora en core pass es modesta y el intervalo de confianza del juez mimo cruza el cero, por lo que la magnitud del efecto es incierta.
- La recuperación tras fallos reales de herramienta empeoró (0,45 frente a 0,55) y las preguntas de premisa también (0,23 frente a 0,29).
- En opencode/grok, el comportamiento de `webfetch`/`web_fetch` tras un 403 no cambia: la edición solo alcanza la herramienta canónica `open_page`.
- Riesgo de alucinación persistente: aunque los enlaces inventados bajan a 0,00 en la evaluación, el modelo sigue siendo un 2B y puede generar contenido incorrecto.
- Idioma limitado al inglés según la model card.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero se hereda de Qwen3.5-2B; conviene revisar las condiciones de la familia original.
- Requiere desactivar thinking y usar parámetros de muestreo concretos para que las llamadas a herramientas estén bien formadas.
- Longitud de contexto no documentada; no asumir ventanas largas sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/javierbits/Javi0.4-2B
- GGUF: https://huggingface.co/javierbits/Javi0.4-2B-GGUF
- Modelo base: https://huggingface.co/javierbits/Javi0.3-2B
- Control de 4B: https://huggingface.co/javierbits/Javi0.4-4B
- Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Portada del modelo: https://huggingface.co/javierbits/Javi0.4-2B/resolve/main/javi04-cover.png
