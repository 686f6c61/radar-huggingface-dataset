# beileng/rewrite4-medium-q4km

## Resumen

`rewrite4-medium` es un modelo especializado en la reescritura de texto de novelas web chinas, desarrollado por el usuario beileng y publicado bajo licencia Apache 2.0. No es un modelo de generación creativa desde cero: su función es recibir un fragmento de prosa generada por otro modelo (con marcas de probabilidad de "estilo IA" al final de cada frase) y devolver una versión reescrita que conserve trama y personajes pero elimine las fórmulas repetitivas, la traducción literal y el ritmo artificial. Está afinado sobre `Qwen/Qwen3.8-27B`, un transformer denso de 27.320.697.856 parámetros.

La versión publicada en este repositorio es una cuantización GGUF Q4_K_M de 17,0 GB (15,8 GiB), pensada para inferencia local con llama.cpp. El autor recomienda para la mayoría de equipos la variante IQ4_XS (14,4 GB) y reserva FP8 (W8A8) para despliegues con 32 GB de VRAM o más. La familia incluye además planes para versiones large, small y fast basadas en otros modelos base.

El interés actual del modelo reside en su enfoque de "puntuación JEV": un clasificador auxiliar (`jevnovel3 0.8B`) estima la probabilidad de estilo IA por frase y el modelo aprende a reducirla mediante cadenas de pensamiento de edición, además de preservar etiquetas HTML y barras de estado del frontend. La model card insiste en una configuración de muestreo muy concreta (temperatura 0,88-0,90, `min_p` 0,06-0,08, sin `top_p`, `top_k` ni penalización por repetición).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.8-27B) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el autor recomienda configurar el servidor con 14336-16384 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (esta versión); el autor menciona IQ4_XS y FP8 (W8A8) como alternativas recomendadas |
| Idiomas soportados | chino (zh); la model card menciona capacidad de mantener el idioma y dialectos del texto de entrada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.8-27B`, un transformer denso de aproximadamente 27.300 millones de parámetros, y se ajusta mediante un proceso de destilación y LoRA. Según la model card, el entrenamiento utiliza LoRA por capas con rangos efectivos personalizados por módulo y una destilación KL on-policy para la cabeza de decodificación especulativa MTP (multi-token prediction), que el autor reentrena para esta versión.

El conjunto de datos es `v15`, publicado en `beileng/rewrite-v15`, y el objetivo de entrenamiento se apoya en la puntuación JEV: cada frase del texto fuente lleva asociada una probabilidad de estilo IA generada por `jevnovel3 0.8B`, y el modelo aprende a producir una cadena de pensamiento de edición seguida del texto reescrito con esa probabilidad reducida. La model card menciona que `v15` es anterior a la actualización de anclaje de personas de `v16+`, lo que provoca confusiones de referencia ocasionales en escenas con múltiples personajes.

La innovación técnica destacable es la combinación de decodificación especulativa MTP con un modo de razonamiento de edición largo: el modelo genera miles de tokens de diagnóstico antes de la reescritura final. El autor advierte que cualquier penalización por repetición rompe ese razonamiento, porque el modelo cita repetidamente palabras clave del original.

## Capacidades

- Reescritura de prosa en chino con eliminación de fórmulas de estilo IA, traducción literal y ritmo artificial.
- Generación de una cadena de pensamiento de edición (etiquetas think) antes del texto final, con diagnóstico por párrafos.
- Preservación de etiquetas HTML y barras de estado del frontend (`<MagicStatus>`) sin pérdida.
- Mantenimiento del idioma y del dialecto del texto de entrada en textos multilingües.
- Expresión de contenido NSFW, según la model card, con mayor capacidad que la generación anterior `rewrite3`.
- Decodificación especulativa MTP para acelerar la inferencia.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Limpieza de manuscritos de novela web: el modelo recibe capítulos generados por otros LLM con marcas JEV por frase y devuelve una versión con menor probabilidad de estilo IA, útil para autores que publican en plataformas con detección de contenido generado.
- Edición editorial asistida: un editor puede procesar lotes de capítulos y revisar la cadena de pensamiento del modelo para detectar problemas de ritmo, acciones descompuestas o traducción literal antes de publicar.
- Integración en pipelines de publicación: al preservar etiquetas HTML y barras de estado, el texto reescrito puede insertarse directamente en plantillas web sin romper el formato.
- Adaptación de contenido entre dialectos o registros: la capacidad de mantener el idioma de entrada permite reescribir textos en distintos registros sin perder la variedad lingüística original.
- Preprocesado para detectores de IA: reducir la puntuación JEV de un texto antes de pasarlo por clasificadores de contenido generado, en entornos de investigación sobre detección.
- Reescritura de contenido NSFW para plataformas de ficción para adultos, donde el modelo mantiene la trama y los personajes mientras ajusta la expresividad.
- Servicio local con llama.cpp: con la cuantización IQ4_XS (14,4 GB) cabe en GPUs de 16 GB, lo que permite desplegar el modelo en estaciones de trabajo sin infraestructura en la nube.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye una evaluación interna basada en la puntuación JEV sobre 13 muestras de distintos géneros:

| Metrica | Resultado |
|---|---|
| Muestras evaluadas | 13 |
| Tasa de truncamiento | 0/13 |
| JEV medio del original | 0,1692 |
| JEV medio tras reescritura | 0,1045 (-38,2 %) |
| Frases con JEV >= 0,20 (original / tras reescritura) | 173 / 54 (-68,8 %) |
| Frases con JEV >= 0,35 (original) | 92 |
| Coincidencia de 4-gramas con el original | 0,274 |
| Preservación de `<MagicStatus>` | 100 % |

La model card también documenta comparaciones internas de configuraciones de muestreo (con y sin penalización por repetición, con `top_p`/`top_k` frente a `min_p`), pero no ofrece comparaciones con otros modelos en benchmarks públicos.

## Requisitos de hardware

- VRAM estimada: 17,0 GB (15,8 GiB) para esta cuantización Q4_K_M; 14,4 GB para IQ4_XS; el autor cita 16 GB de VRAM como suficiente para IQ4_XS y 32-48 GB para FP8.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, una RTX 4090 (24 GB) puede ejecutar Q4_K_M e IQ4_XS, y A100/H100 quedan sobradas para FP8.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más con IQ4_XS; Q4_K_M requiere al menos 17 GB de VRAM o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp (`llama-server`), vLLM (con soporte de `min_p` en versiones recientes) y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles. El autor menciona que la decodificación especulativa MTP acelera la inferencia y que la variante `rewrite4-fast` busca "inferencia ultrarrápida con 3B activos", pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| rewrite4-medium (este) | 27,3 B densos | no disponible | Reescritura de novela web china con puntuación JEV | Apache 2.0 | GGUF, FP8 |
| rewrite3 | no disponible | no disponible | Generación anterior del mismo autor | no disponible | no disponible |
| rewrite4-flash | no disponible (3B activos según la model card) | no disponible | Variante rápida con anclaje de personas actualizado | no disponible | no disponible |
| Qwen/Qwen3.8-27B (base) | 27,3 B densos | no disponible | Modelo generalista | no disponible | safetensors |

No se dispone de comparaciones con modelos de reescritura de otros autores ni de resultados de benchmarks cruzados.

## Limitaciones y advertencias

- El modelo está entrenado para chino y para reescritura de novelas web; su rendimiento fuera de ese dominio no está documentado.
- La model card advierte de confusiones de referencia ocasionales en escenas con múltiples personajes que cambian de forma rápida, porque el dataset `v15` es anterior a la actualización de anclaje de personas de `v16+`.
- Cualquier penalización por repetición (`repetition_penalty`, `presence_penalty`, `frequency_penalty`) degrada gravemente la salida: el autor documenta pérdida de palabras, términos extraños e inversión de sujeto y objeto incluso con valores de 1,02.
- El uso de `top_p` y `top_k` produce truncamiento de la cola de probabilidad y errores gramaticales; el autor exige desactivarlos y usar solo `min_p`.
- La model card declara el modelo solo para investigación y pide no usarlo para generación ilegal o que infrinja normas.
- El contenido NSFW es una capacidad declarada; su uso en producción requiere revisión de las políticas de la plataforma y de la legislación aplicable.
- Riesgo de alucinación y de alteración de la trama: aunque el modelo busca conservar la dirección y los personajes, no hay garantía de fidelidad total al original.
- El repositorio tiene 1083 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria todavía limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-medium-q4km
- Dataset de entrenamiento: https://huggingface.co/datasets/beileng/rewrite-v15
- Colección rewrite4-flash: https://huggingface.co/collections/beileng/rewrite4-flash-6b1d6649badee1f4161b53bb
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
