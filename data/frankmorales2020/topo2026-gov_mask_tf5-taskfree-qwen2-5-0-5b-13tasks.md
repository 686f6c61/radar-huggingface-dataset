# frankmorales2020/TOPO2026-gov_mask_tf5-taskfree-Qwen2.5-0.5B-13tasks

## Resumen

TOPO2026-gov_mask_tf5 es un checkpoint de clasificación de texto construido sobre Qwen/Qwen2.5-0.5B congelado, entrenado para aprendizaje continuo sin identificador de tarea (task-free continual learning). Lo desarrolla Frank Morales Aguilera en el marco del proyecto TOPO-2026 y resuelve el problema del olvido catastrófico al aprender 13 tareas de clasificación de forma secuencial: en inferencia, cada texto se clasifica entre las 126 clases de todas las tareas sin saber a cuál pertenece. El modelo base tiene 98,6 millones de parámetros y no se modifica; los pesos entrenados son cabezas y máscaras de unidades MLP en los últimos cuatro bloques del transformer.

La innovación principal es un mecanismo de enmascaramiento de unidades (gov_mask) que asigna a cada tarea un subconjunto de unidades MLP de los cuatro últimos bloques, seleccionadas por utilidad de contribución CBP, más una cabeza propia. Una vez asignadas, las unidades se congelan, de modo que con identificador de tarea no hay olvido. Sin identificador, un enrutador basado en estadísticas resumidas de las características de entrenamiento (medias de clase y prototipos k-means, covarianza encogida de Ledoit-Wolf) decide a qué tarea pertenece el texto. No se almacenan textos de entrenamiento.

El resultado declarado es un ACC del 75,23 % sin identificador de tarea frente al 23,38 % del fine-tuning estándar y el 71,62 % de replay con 100 textos por tarea, con un olvido (FGT) del 6,67 % frente al 74,61 % del fine-tuning. El checkpoint liberado (semilla 123) obtiene ACC 75,12 %, PLAST 81,25 %, FGT 6,65 % y ACC 90,04 % con identificador de tarea, y supera la certificación TOPO-2026 (última tarea ≥ 85 %, FGT ≤ 10 %).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B congelado) con cabezas de clasificación y máscaras de unidades MLP por tarea |
| Parámetros totales | 98.624.382 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen2.5-0.5B) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tareas | 13 |
| Clases totales | 126 |
| Tamaño del repo | 0,8 GB |
| Modelo base | Qwen/Qwen2.5-0.5B |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only de 0,5 mil millones de parámetros, que permanece completamente congelado durante todo el entrenamiento. Sobre él se añaden componentes entrenables: unidades MLP en los cuatro últimos bloques, asignadas a cada tarea según su utilidad de contribución CBP con un presupuesto máximo de una cuota igual de las unidades libres, y una cabeza de clasificación específica por tarea. Tras asignarse, las unidades de cada tarea se congelan, lo que garantiza que las tareas ya aprendidas no se degraden cuando llega una nueva.

El entrenamiento es secuencial sobre 13 tareas de clasificación de texto (AG News, SST-2, DBpedia-14, emoción de 6 clases, spam de Enron, IMDB, TREC, BBC, subjetividad, Yelp, intención bancaria de 77 clases, Rotten Tomatoes y Amazon). Para la inferencia sin identificador de tarea, el enrutador `mmaha_cal+fmaha_cal` compara el texto con estadísticas resumidas de las características de entrenamiento de cada tarea (medias de clase, prototipos k-means y covarianza encogida de Ledoit-Wolf), estandarizadas por las puntuaciones de validación de cada tarea. La regla de enrutado se elige sobre validación y no se almacenan textos de entrenamiento, solo estadísticas agregadas.

## Capacidades

- Clasificación de texto en 13 tareas y 126 clases totales sin identificador de tarea (task-free).
- Clasificación con identificador de tarea, con precisión notablemente superior (90,04 % frente a 75,12 %).
- Enrutado automático de tarea basado en estadísticas de características, sin acceso a textos de entrenamiento.
- Aprendizaje continuo sin olvido catastrófico: FGT del 6,65 % frente a más del 74 % del fine-tuning estándar.
- Predicción que devuelve la tarea enrutada, la etiqueta local (con nombre cuando el dataset lo proporciona) y la clase global.
- No soporta generación de texto libre, tool calling, agentes, visión ni audio: es un clasificador, no un modelo generativo de propósito general.
- Capacidades multilingües: no disponibles; las tareas de entrenamiento son en inglés.

## Casos de uso

- Clasificación de tickets de soporte en producción: el modelo puede asignar un texto entrante a una de 126 clases (temas de noticias, sentimiento, intención bancaria, spam, etc.) sin que el sistema tenga que indicar previamente la tarea, lo que simplifica el enrutado en pipelines con dominios heterogéneos.
- Moderación y triaje de contenido: con las tareas de spam (Enron, 96,5 %) y sentimiento, se puede prefiltrar correo o comentarios y derivar solo los casos dudosos a revisión humana.
- Enrutado de intención en asistentes conversacionales: la tarea de intención bancaria (77 clases, 82,9 %) permite clasificar la petición del usuario y dirigirla al flujo adecuado, con inferencia de tarea automática para no exigir al cliente que declare el dominio.
- Análisis de reseñas multdominio: las tareas de IMDB, Yelp, Rotten Tomatoes y Amazon cubren reseñas de cine, negocio y producto; el enrutador elige la tarea adecuada y devuelve la polaridad, útil para paneles de reputación.
- Investigación en aprendizaje continuo: el checkpoint sirve como referencia reproducible (semilla 123) para comparar métodos de continual learning frente a fine-tuning, EWC, SI, replay y HOPE-like, con métricas ACC, PLAST y FGT ya publicadas.
- Clasificación de temas periodísticos: AG News (90,7 %) y BBC (92,4 %) permiten etiquetar noticias por tema en agregadores o sistemas de recomendación editorial.
- Detección de emoción en textos: la tarea de emoción de 6 clases (83,2 %) se puede usar para análisis de opinión pública o priorización de quejas por carga emocional.
- Despliegue en entornos con recursos limitados: al ser un modelo de 0,5 B de parámetros con pesos en safetensors y repo de 0,8 GB, cabe en una GPU de consumo y permite experimentación local sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 13 tareas en test, sin identificador de tarea, media ± desviación típica sobre 5 semillas (rango 123-127):

| Método | ACC | PLAST | FGT | ACC con task ID | TOPO-2026 |
|---|---|---|---|---|---|
| fine-tuning (bp) | 23,38 ± 1,07 | 92,26 ± 0,19 | 74,61 ± 1,21 | 89,09 ± 0,82 | 0/5 |
| EWC | 22,69 ± 3,20 | 92,21 ± 0,23 | 75,33 ± 3,57 | 89,56 ± 1,01 | 0/5 |
| SI | 20,87 ± 5,54 | 92,18 ± 0,37 | 77,26 ± 5,87 | 87,91 ± 1,66 | 0/5 |
| replay (100 textos/tarea) | 71,62 ± 1,77 | 91,80 ± 0,21 | 21,96 ± 2,08 | 91,04 ± 0,39 | 0/5 |
| HOPE-like (CMS, Behrouz et al. 2025) | 21,92 ± 2,32 | 91,74 ± 0,28 | 75,64 ± 2,29 | 87,03 ± 1,28 | 0/5 |
| gov_mask_tf5 (este modelo) | 75,23 ± 0,26 | 81,39 ± 0,26 | 6,67 ± 0,02 | 90,12 ± 0,32 | 5/5 |

Checkpoint liberado (semilla 123): ACC 75,12 %, PLAST 81,25 %, FGT 6,65 %, ACC con task ID 90,04 %, última tarea 87,80 %, certificación TOPO-2026 superada.

Precisión final por tarea en el checkpoint liberado:

| Tarea | Dataset | Precisión final (%) | Inferencia de tarea (%) | Unidades/capa |
|---|---|---|---|---|
| A | News topic (AG News) | 90,7 | 99,0 | 374 |
| B | Sentiment (SST-2) | 39,1 | 44,6 | 64 |
| C | Wikipedia topic (DBpedia-14) | 97,1 | 99,5 | 256 |
| D | Emotion (6) | 83,2 | 99,7 | 417 |
| E | Spam (Enron) | 96,5 | 98,2 | 256 |
| F | Movie review (IMDB) | 65,1 | 78,3 | 256 |
| G | Question type (TREC) | 94,2 | 100,0 | 463 |
| H | News topic (BBC) | 92,4 | 98,2 | 463 |
| I | Subjectivity | 56,2 | 59,7 | 463 |
| J | Business review (Yelp) | 82,3 | 91,8 | 463 |
| K | Banking intent (77) | 82,9 | 99,0 | 64 |
| L | Movie review (Rotten Tomatoes) | 9,0 | 11,3 | 662 |
| M | Product review (Amazon) | 87,8 | 96,1 | 64 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 98,6 M de parámetros; en fp16 requiere aproximadamente 0,2 GB solo para pesos, más overhead de activaciones y del enrutador. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3060, RTX 4090); también funciona en CPU para volúmenes moderados.
- Cabe en GPU de consumo: sí, en todas las gamas actuales, e incluso en iGPU y CPU.
- Opciones de despliegue: el autor proporciona un script de carga propio (`load_gov_mask_tf5.py` con la clase `GovMaskTF5`) que descarga el modelo base automáticamente; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el modelo no es un generador de texto estándar sino un clasificador con cabezas y enrutador personalizados.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Comparación con los métodos de referencia evaluados en el mismo estudio sobre el mismo backbone (Qwen2.5-0.5B congelado, 13 tareas, 126 clases):

| Modelo/método | Parámetros | Contexto | ACC sin task ID | FGT | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gov_mask_tf5 (este) | 98,6 M | no disponible | 75,23 % | 6,67 % | apache-2.0 | Hugging Face |
| replay (100 textos/tarea) | 98,6 M | no disponible | 71,62 % | 21,96 % | no disponible | no disponible |
| fine-tuning (bp) | 98,6 M | no disponible | 23,38 % | 74,61 % | no disponible | no disponible |
| EWC | 98,6 M | no disponible | 22,69 % | 75,33 % | no disponible | no disponible |
| HOPE-like (CMS) | 98,6 M | no disponible | 21,92 % | 75,64 % | no disponible | no disponible |

No se dispone de comparación con clasificadores genéricos de propósito general en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador de 13 tareas concretas, no un modelo generativo: no puede usarse para generación de texto, código, matemáticas ni razonamiento libre.
- El rendimiento es muy desigual entre tareas: Rotten Tomatoes obtiene un 9,0 % y SST-2 un 39,1 %, frente al 97,1 % de DBpedia-14; no es apto para producción en las tareas débiles.
- La inferencia sin identificador de tarea reduce la precisión en aproximadamente 15 puntos (75,12 % frente a 90,04 %); si se conoce la tarea, conviene pasarla explícitamente.
- El enrutador se basa en estadísticas agregadas de las características de entrenamiento; puede degradarse ante distribuciones de texto muy distintas de las de entrenamiento (dominio, idioma o estilo).
- Las tareas de entrenamiento son en inglés; el comportamiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas confiadas en textos ambiguos o fuera de distribución.
- Sesgos: no se documentan análisis de sesgo; al entrenarse sobre datasets públicos de noticias, reseñas y spam, puede heredar sesgos de esos corpus.
- Licencia apache-2.0, que permite uso comercial, pero el modelo base Qwen2.5-0.5B conserva su propia licencia y conviene verificarla.
- Los nombres de etiqueta de algunos datasets (SST-2, Enron, BBC, Subjectivity, Yelp, TREC) faltaban en la exportación original; el autor publica un script de parcheo de `gov_mask_config.json` que no toca los pesos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema mínimo y sin validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frankmorales2020/TOPO2026-gov_mask_tf5-taskfree-Qwen2.5-0.5B-13tasks
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Script de carga `load_gov_mask_tf5.py`: disponible en el repositorio del modelo en Hugging Face
- Referencia citada en el estudio: Behrouz et al. 2025 (HOPE-like, CMS) — enlace no disponible en la información proporcionada
- Paper, blog o demo del proyecto TOPO-2026: no disponibles en la información proporcionada
