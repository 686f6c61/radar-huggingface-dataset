# apararti/Belka-1

## Resumen

Belka-1 es un modelo de decisión (decision model) desarrollado por el usuario apararti que puntúa un conjunto de respuestas permitidas a una pregunta sobre un texto. En lugar de generar texto libre, devuelve para cada campo una decisión y una probabilidad por cada opción, lo que lo hace adecuado para tareas de clasificación estructurada como analizar reseñas, comparar titulares o enrutar solicitudes de soporte. Una misma petición puede contener varias preguntas y cada campo devuelve su propia decisión.

El modelo se construye sobre el backbone Qwen4-35B-A3B congelado y añade tres cabezas residuales entrenadas que suman 393.408 parámetros en total. La inferencia completa requiere descargar por separado el checkpoint congelado Clef-2 (propiedad de Cloudflare), que aporta el backbone, la normalización de esquema y los logits base. La licencia es MIT y los idiomas declarados son ruso e inglés.

La relevancia de Belka-1 radica en su enfoque de "single-pass" con salida estructurada: sustituye la generación de texto por una puntuación directa sobre opciones, reduciendo la ambigüedad en tareas de decisión y permitiendo procesar múltiples campos en una sola pasada. El autor reporta mejoras medibles frente a un adaptador anterior en un conjunto de evaluación en ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen4-35B-A3B congelado con tres cabezas residuales entrenadas (decision model, single-pass, salida estructurada) |
| Parametros totales | 393.408 parámetros entrenados en las cabezas residuales (el backbone Qwen4-35B-A3B se distribuye por separado como checkpoint congelado Clef-2) |
| Parametros activos | No disponible (el backbone base es Qwen4-35B-A3B, pero no se detallan parámetros activos en la información proporcionada) |
| Longitud de contexto | 16.384 tokens codificados como límite del runner de texto (la evaluación usó entradas mucho más cortas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Belka-1 no es un modelo generativo sino un modelo de decisión. Sobre el backbone congelado Qwen4-35B-A3B se extrae un vector de campo de 2.048 dimensiones y un vector por cada opción antes de la proyección de la cabeza de esquema. Sobre esa representación se entrenan tres cabezas residuales que producen, para cada campo, una decisión, una confianza y un vector de probabilidades por opción; los campos ordenados devuelven además un `expected_score`. El runner rechaza entradas de más de 16.384 tokens codificados.

El entrenamiento utilizó tres fuentes de datos en ruso: `merionum/ru_paraphraser`, `ai-forever/kinopoisk-sentiment-classification` y `ai-forever/headline-classification`, con 3.104 ejemplos de entrenamiento en el adaptador anterior. La comparación con ese adaptador anterior mide conjuntamente dos cambios (más datos de entrenamiento y características de una proyección posterior). En una muestra retenida de 1.800 ejemplos, Belka-1 acertó 75 decisiones más que el adaptador anterior, con una ganancia de 4,17 puntos porcentuales y un intervalo bootstrap pareado del 95 % de 2,72 a 5,67. De 198 decisiones cambiadas, 131 corrigieron errores, 56 perdieron un acierto y 11 cambiaron un error por otro.

## Capacidades

- Clasificación de texto con opciones predefinidas: el modelo puntúa un conjunto de respuestas permitidas y devuelve una decisión con probabilidades por opción.
- Soporte de múltiples preguntas por petición: una misma solicitud puede contener varios campos, cada uno con su propia decisión.
- Tres tipos de campo: `choice` para opciones con nombre, `noul` para decisión binaria y `score` para una lista ordenada que empieza en cero.
- Salida estructurada: cada resultado incluye `decision`, `confidence` y `probabilities`; los campos ordenados añaden `expected_score`.
- Procesamiento en una sola pasada (single-pass) sin generación de texto.
- Capacidades multilingües limitadas a ruso e inglés.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de visión o audio según la información disponible.
- No es un modelo de agentes ni de razonamiento multi-paso: su función es puntuar opciones, no generar planes ni texto.

## Casos de uso

- Análisis de sentimiento en reseñas de cine: el modelo puede clasificar reseñas como positivas, negativas o neutras usando el campo `choice` con las etiquetas de sentimiento, aprovechando que fue entrenado con el dataset `ai-forever/kinopoisk-sentiment-classification`. Es adecuado porque devuelve probabilidades calibradas por opción en una sola pasada.
- Detección de paráfrasis entre dos textos: con el campo `noul` o `choice`, el modelo puede determinar si dos frases son paráfrasis, tarea para la que se entrenó con `merionum/ru_paraphraser`. Útil en deduplicación de contenidos o control de calidad editorial.
- Clasificación de temática de titulares: el modelo puede asignar un tema a un titular mediante el campo `choice` con las categorías definidas, apoyándose en el dataset `ai-forever/headline-classification`. Apropiado para agregadores de noticias o sistemas de etiquetado automático.
- Enrutamiento de solicitudes de soporte: con un campo `choice` que mapee categorías como facturación o soporte técnico, el modelo decide a qué equipo dirigir cada petición, como muestra el ejemplo de la model card.
- Evaluación de múltiples criterios en una sola petición: al soportar varios campos por solicitud, se puede clasificar un mismo texto según varias dimensiones (tema, sentimiento, urgencia) sin repetir la inferencia del backbone.
- Sistemas de puntuación ordenada: con el campo `score`, el modelo puede asignar una puntuación ordinal (por ejemplo, gravedad de una incidencia) y devolver el `expected_score` esperado, útil en priorización de tickets.
- Filtrado y moderación de contenido: clasificación binaria (`noul`) para decidir si un texto cumple una política, con la ventaja de que la decisión es determinista y auditable mediante las probabilidades devueltas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjuntos en ruso:

| Tarea (RU-1800) | Base congelado | Adaptador anterior | Belka-1 | Neto correcto vs anterior |
|---|---:|---:|---:|---:|
| Relación de paráfrasis | 317/600 | 395/600 | 452/600 | +57 |
| Sentimiento de películas | 425/600 | 418/600 | 431/600 | +13 |
| Tema de titular | 524/600 | 527/600 | 532/600 | +5 |
| Total | 1.266/1.800 | 1.340/1.800 | 1.415/1.800 | +75 |

Comparativa con sistemas públicos en los splits de texto de wolframko:

| Sistema | eval_600 | T1-RU | Fuente |
|---|---:|---:|---|
| Belka-1 | 564/600 (94,0 %) | 393/500 (78,6 %) | Evaluación propia |
| Base congelado | 566/600 (94,33 %) | 349/500 (69,8 %) | Misma extracción de características |
| Adaptador anterior | 566/600 (94,33 %) | 375/500 (75,0 %) | Recalculado de la misma pasada congelada |
| Strelka-V2 INT8 | 552/600 (92,0 %) | 356/500 (71,2 %) | Puntuaciones publicadas |
| Strelka-S1-30M v5 Soup | 540/600 (90,0 %) | 395/500 (79,0 %) | Puntuaciones publicadas |
| T-Decision-1-27B | 549/600 (91,5 %) | 378/500 (75,6 %) | Puntuaciones de terceros |

Nota: los dos splits de texto de wolframko se usaron repetidamente durante el desarrollo. Las filas externas usan agregados publicados, por lo que no hay pruebas pareadas frente a esos sistemas. En el split mixto, Belka-1 perdió dos respuestas correctas respecto al adaptador anterior. Las reseñas neutras siguen siendo difíciles: 90 aciertos de 191.

## Requisitos de hardware

- VRAM estimada: la ejecución de referencia usó una NVIDIA A100 de 80 GB, BF16 y una petición cada vez. El pico de memoria reservada de PyTorch durante la extracción de test fue de 67.594 MiB.
- Espacio en disco: aproximadamente 114 GB para los pesos base (checkpoint Clef-2) más el entorno Python.
- GPU recomendadas: NVIDIA A100 80 GB (configuración de referencia validada). No se han validado otras configuraciones de GPU ni el throughput.
- Cabe en GPU de consumo: no disponible; no se ha validado en GPUs de consumo y el requisito de memoria del backbone lo hace inviable en tarjetas consumer habituales.
- Opciones de despliegue: runner Python propio (`decide.py`) con el modelo cargado una vez y peticiones secuenciales. La model card no menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que no se ha validado el throughput en otras configuraciones y que la ejecución de referencia procesaba una petición cada vez.
- Memoria en RAM de host: el runner almacena una tabla de embeddings grande en RAM del host.
- Verificaciones en CPU: `check_heads.py` y `results/recount.py` se ejecutan en CPU sobre vectores sintéticos y reproducen el análisis de precisión pareada sin descargar el checkpoint base.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (eval_600 / T1-RU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Belka-1 | Decision model sobre Qwen4-35B-A3B | 393.408 en cabezas + backbone congelado | 16.384 tokens | 94,0 % / 78,6 % | MIT | Hugging Face (requiere Clef-2 aparte) |
| Strelka-V2 INT8 | Modelo de decisión | No disponible | No disponible | 92,0 % / 71,2 % | No disponible | Hugging Face |
| Strelka-S1-30M v5 Soup | Modelo de decisión | 30M (según nombre) | No disponible | 90,0 % / 79,0 % | No disponible | Hugging Face |
| T-Decision-1-27B | Modelo de decisión | 27B (según nombre) | No disponible | 91,5 % / 75,6 % | No disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, por lo que no sirve para tareas de generación, resumen ni diálogo abierto.
- Idiomas limitados a ruso e inglés; no se declara soporte para castellano ni otros idiomas.
- Los splits de evaluación se usaron repetidamente durante el desarrollo, lo que puede inflar las cifras; las comparativas con sistemas externos no son pareadas.
- En el split mixto, Belka-1 perdió dos respuestas correctas respecto al adaptador anterior: la mejora no es uniforme en todas las tareas.
- Las reseñas neutras son problemáticas (90 aciertos de 191), lo que indica dificultad en clases ambiguas.
- Riesgo de sesgo: los datos de entrenamiento provienen de datasets en ruso de paráfrasis, sentimiento de cine y titulares, por lo que el dominio está acotado y puede no generalizar a otros dominios.
- La inferencia completa exige descargar el checkpoint congelado Clef-2 de Cloudflare con una revisión concreta y unos 114 GB de pesos; no es un despliegue ligero.
- El runner tiene un límite duro de 16.384 tokens codificados y rechaza entradas superiores; la evaluación se hizo con entradas mucho más cortas.
- No se han validado configuraciones de GPU distintas de la A100 80 GB ni el throughput, por lo que el rendimiento en producción es incierto.
- Restricciones de licencia: MIT permite uso comercial, pero el backbone subyacente (Qwen4-35B-A3B y Clef-2) tiene su propia licencia que debe verificarse por separado antes de uso comercial.
- La model card recomienda inspeccionar el código antes de ejecutarlo y ejecutar las comprobaciones en CPU previas.
- No se dispone de datos sobre cuantización, por lo que no se puede asumir reducción de memoria mediante cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apararti/Belka-1
- Backbone Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint congelado Clef-2 (Cloudflare): https://huggingface.co/Cloudflare/clef-2/tree/0fe0dd34811ce7402715d7f37ea48ae3147394df
- Dataset `merionum/ru_paraphraser`: https://huggingface.co/datasets/merionum/ru_paraphraser
- Dataset `ai-forever/kinopoisk-sentiment-classification`: https://huggingface.co/datasets/ai-forever/kinopoisk-sentiment-classification
- Dataset `ai-forever/headline-classification`: https://huggingface.co/datasets/ai-forever/headline-classification
- Split de evaluación Strelka-Corpus (eval_600 y T1-RU): https://huggingface.co/datasets/wolframko/Strelka-Corpus/tree/986736bc2155321d90103618a03566f64b9b77ec/data/text
- Strelka-V2 INT8: https://huggingface.co/wolframko/Strelka-V2/blob/915452c361bca54a80012bad5da0e0a1aca72400/evals/strelka_v2_int8_eval.json
- Strelka-S1-30M v5 Soup: https://huggingface.co/wolframko/Strelka-S1-30M/blob/93968cc2b3d85f60084d979cab81c65f894046a1/eval_summary.json
- Preprint, resultados y guía de reproducción: referenciados en el repositorio del modelo (`./paper/Belka-1.pdf`, `./results/metrics.json`, `./results/README.md`)
