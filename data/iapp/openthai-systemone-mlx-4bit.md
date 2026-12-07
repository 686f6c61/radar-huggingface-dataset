# iapp/OpenThai-SystemOne-MLX-4bit

## Resumen

OpenThai-SystemOne-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo iapp/OpenThai-SystemOne (v0.3), un modelo de decision de "sistema 1" para tailandes e ingles desarrollado por iApp y lanzado junto con AIEAT dentro de la familia OpenThai (anteriormente OpenThaiGPT). No es un modelo generativo: resuelve consultas tipadas sobre un estado de texto o JSON en un unico forward pass, devolviendo probabilidades calibradas para preguntas de eleccion multiple (hasta 255 opciones), puntuaciones ordinales y respuestas si/no.

El modelo se construye sobre una torre de texto Qwen3.5-0.8B con preentrenamiento continuado en tailandes, a la que se anade una cabeza de decision de 256 ranuras. Esta version cuantiza la torre completa, incluidos los embeddings de tokens, mientras que la cabeza de decision y las temperaturas por tipo de pregunta se mantienen en fp32. El resultado ocupa 424 MB y esta pensado para ejecutarse en Apple Silicon mediante mlx-lm.

La relevancia de esta ficha radica en que ofrece una alternativa de muy baja latencia (unos 19 ms por decision de tres preguntas en un M3 Max, frente a los 150 ms del modelo PyTorch en MPS) para tareas de clasificacion y decision estructurada en produccion, con una perdida de precision moderada respecto al original en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (torre Qwen3.5-0.8B) con cabeza de decision de 256 ranuras |
| Parametros totales | 752.412.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit affine, group size 64 |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); cabeza de decision en fp32 (head.safetensors) |

## Arquitectura y entrenamiento

La arquitectura parte de una torre de texto Qwen3.5-0.8B sometida a preentrenamiento continuado en tailandes, sobre la que se anade una cabeza de decision de 256 ranuras que opera sobre los estados ocultos finales. El modelo no genera texto: cada consulta tipada (choice, score o noul) se resuelve en un unico forward pass, y la salida se calibra mediante temperaturas especificas por tipo de pregunta almacenadas en fp32. Esta version es una cuantizacion de 4 bits (afin, grupo 64) de la v0.3, commit f3709948; la cuantizacion afecta a la torre y a la tabla de embeddings, mientras que la cabeza y las temperaturas permanecen en fp32, de modo que solo se perturba el estado oculto que lee la cabeza.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base. La model card remite al repositorio del modelo original para los datos completos de entrenamiento y las tablas de benchmarks.

## Capacidades

- Decision tipada en un unico paso: preguntas de eleccion multiple con hasta 255 opciones, puntuaciones ordinales y respuestas si/no sobre un estado de texto o JSON.
- Salida de probabilidades calibradas por opcion, sin generacion de texto libre.
- Procesamiento bilingue tailandes-ingles.
- Evaluado en tareas de clasificacion como analisis de sentimiento, inferencia de lenguaje natural, deteccion de similitud de frases, QA y clasificacion de comentarios civiles.
- Evaluado en seleccion de herramientas (xlam_tools) con una precision de 99,4 en el conjunto de evaluacion tailandes.
- No soporta tool calling generativo ni razonamiento multi-paso: su funcion es la decision directa sobre opciones predefinidas.

## Casos de uso

- Moderacion de contenido en tailandes: el modelo puede clasificar comentarios (por ejemplo, con civil_comments) en categorias de toxicidad mediante preguntas noul, con una precision de 80,3 en la version cuantizada, adecuada para filtrado previo en plataformas con alto volumen.
- Analisis de sentimiento en resenas de productos y restaurantes: con wisesight (46,5) y wongnai (65,2) como referencias, permite etiquetar resenas tailandesas en positivo, negativo o neutro, o asignar puntuaciones ordinales, en un unico forward pass de unos milisegundos.
- Enrutamiento de intenciones en asistentes conversacionales: la pregunta de tipo choice sobre un conjunto cerrado de intents permite decidir la accion del asistente con latencia muy baja (19 ms por tres decisiones en M3 Max), lo que facilita su uso en bucles interactivos.
- Seleccion de herramientas en agentes: con una precision de 99,4 en xlam_tools, puede emplearse como clasificador que elige la herramienta adecuada entre un catalogo definido antes de invocar un LLM generativo, reduciendo coste y latencia.
- Clasificacion de documentos y noticias: con prachathai (98,8 en choice) y sib200_th (77,0), sirve para categorizar articulos o documentos tailandeses por tema en pipelines de ingesta.
- Analisis de resenas y coherencia de resumenes: las preguntas de tipo score sobre summeval-consistency (80,6) y summeval-relevance (25,0) permiten puntuar la calidad de resumenes generados en un sistema de evaluacion automatica.
- Deteccion de similitud y parafrasis: con paws (92,4) y contrastive_th (80,4 en choice), puede alimentar sistemas de deduplicacion o busqueda semantica en tailandes e ingles.

## Benchmarks y rendimiento

Resultados de la model card: exactitud con un unico orden de opciones sobre los primeros 800 registros de cada conjunto, comparando el original en bf16 con esta cuantizacion.

| Subconjunto | bf16 original | Esta version | Delta |
|---|---|---|---|
| aegis2 (noul) | 83,2 | 82,0 | -1,2 |
| boolq (noul) | 79,7 | 77,7 | -2,0 |
| civil_comments (noul) | 79,0 | 80,3 | +1,3 |
| helpsteer2 (score) | 41,6 | 41,6 | 0,0 |
| massive-de-DE (choice) | 88,3 | 79,4 | -8,9 |
| massive-en-US (choice) | 88,3 | 79,7 | -8,6 |
| multinli (choice) | 89,0 | 88,0 | -1,0 |
| paws (noul) | 94,0 | 92,4 | -1,6 |
| pubmedqa (choice) | 64,0 | 64,0 | 0,0 |
| squad2 (noul) | 89,3 | 87,0 | -2,3 |
| summeval-consistency (score) | 75,0 | 80,6 | +5,6 |
| summeval-relevance (score) | 21,7 | 25,0 | +3,3 |
| vitaminc-dev (choice) | 72,5 | 70,6 | -1,8 |
| Macro, bench publico de 13 subconjuntos | 74,3 | 72,9 | -1,3 |
| banking77 (choice) | 59,1 | 52,1 | -7,0 |
| contrastive_th (choice) | 80,7 | 80,4 | -0,3 |
| contrastive_th (noul) | 83,5 | 83,9 | +0,4 |
| contrastive_th (score) | 78,6 | 78,6 | 0,0 |
| massive_th (choice) | 90,6 | 87,5 | -3,1 |
| prachathai (choice) | 98,3 | 98,8 | +0,5 |
| prachathai (noul) | 93,4 | 92,7 | -0,8 |
| sib200_th (choice) | 77,9 | 77,0 | -1,0 |
| wisesight (choice) | 48,9 | 46,5 | -2,4 |
| wongnai (score) | 64,5 | 65,2 | +0,8 |
| xlam_tools (choice) | 99,4 | 99,4 | 0,0 |
| xnli_th (choice) | 79,8 | 79,0 | -0,8 |
| xnli_th (noul) | 86,8 | 86,0 | -0,8 |
| Macro, conjuntos tailandeses | 80,1 | 79,0 | -1,1 |

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 0,4 GB y la model card indica 424 MB para los pesos cuantizados; el modelo completo cabe holgadamente en cualquier Mac con Apple Silicon.
- GPU recomendadas: Apple Silicon (la model card cita un MacBook Pro M3 Max como referencia de medicion). No esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en cualquier equipo Apple Silicon con memoria unificada suficiente para 424 MB mas el runtime de mlx-lm.
- Opciones de despliegue: mlx-lm para la torre, con el cliente incluido (MLXSystemOneClient) que aplica la cabeza de decision sobre los estados ocultos finales. Requiere tambien torch, transformers, safetensors y pydantic.
- Latencia: aproximadamente 19 ms por decision de tres preguntas en tailandes en un M3 Max, frente a unos 150 ms del modelo PyTorch en MPS.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai-SystemOne-MLX-4bit | 752,4 M | no disponible | Decision tipada, 4-bit MLX | Apache-2.0 | Hugging Face |
| iapp/OpenThai-SystemOne (bf16) | no disponible | no disponible | Decision tipada, bf16 | Apache-2.0 | Hugging Face |
| Modelos de clasificacion generativos de 0,5-1 B | no disponible | no disponible | Clasificacion por generacion de texto | variable | Hugging Face |

La informacion disponible no permite comparar con alternativas de la misma categoria con datos de rendimiento verificables; la comparacion mas directa es con el modelo base en bf16, cuyos resultados se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon: el formato MLX 4-bit no es portable a GPU NVIDIA ni a CPU convencional sin conversion.
- No es un modelo generativo: no puede redactar respuestas libres, resumir ni mantener conversaciones; solo responde a preguntas tipadas sobre opciones predefinidas.
- Perdida de precision por cuantizacion: la macro del bench publico baja de 74,3 a 72,9 y la de los conjuntos tailandeses de 80,1 a 79,0. Las caidas mas acusadas se dan en massive-de-DE (-8,9), massive-en-US (-8,6) y banking77 (-7,0), por lo que en tareas de clasificacion de intenciones o de idioma aleman conviene validar el resultado.
- Rendimiento bajo en algunas tareas: summeval-relevance (25,0) y helpsteer2 (41,6) sugieren poca fiabilidad en evaluacion de relevancia y en puntuaciones de calidad de resumenes.
- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse con datos tailandeses e ingleses, cabe esperar sesgos propios de esos corpus.
- Riesgo de alucinacion: limitado al no generar texto, pero las probabilidades calibradas pueden ser erroneas en dominios alejados de los datos de entrenamiento.
- Cobertura linguistica restringida a tailandes e ingles.
- Licencia Apache-2.0, que permite uso comercial con las obligaciones habituales de atribucion y aviso.
- La model card no detalla la longitud de contexto soportada ni el numero de tokens de entrenamiento; conviene consultar el repositorio del modelo base antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iapp/OpenThai-SystemOne-MLX-4bit
- Modelo base: https://huggingface.co/iapp/OpenThai-SystemOne
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo; los resultados devueltos corresponden a la International Association of Privacy Professionals (iapp.org), sin relacion con este proyecto.
