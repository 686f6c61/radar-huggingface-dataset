# lifeoftomi/embeddinggemma-2-realizationbench-retrieval

## Resumen

`lifeoftomi/embeddinggemma-2-realizationbench-retrieval` es un modelo de embeddings de frases (sentence-transformers) derivado de `google/embeddinggemma-2` mediante un post-entrenamiento orientado a retrieval sensible a restricciones duras. Lo publica el usuario lifeoftomi y resuelve un problema concreto: recuperar listados cortos que satisfacen condiciones exactas (precios, fechas, dias de la semana, horas, especificaciones, niveles, caracteristicas si/no y valores corregidos del tipo "moved to Sunday" o "price now CA$40") por encima de casi-duplicados que incumplen una de esas restricciones.

El modelo parte del checkpoint multimodal completo de EmbeddingGemma-2, pero solo modifica la torre de texto; las torres de vision y audio son identicas byte a byte al modelo base. El ajuste se hace con LoRA (r 16, alpha 32) sobre las proyecciones de atencion y MLP de la torre de texto (5,05 M parametros entrenables) y despues se aplica una interpolacion de pesos WiSE-FT con alpha 0,5 para limitar la perdida en tareas publicas. El resultado pesa 744.371.512 parametros y ocupa 1,7 GB en el repositorio.

Es relevante porque cuantifica con rigor el compromiso entre especializacion y regresion: gana +0,119 de nDCG@10 en el benchmark propio (IC 95% [+0,103, +0,135]) manteniendo las caidas en SciFact y NFCorpus dentro de una tolerancia pre-registrada de 0,01. La licencia Apache-2.0 y el formato safetensors lo hacen directamente desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (EmbeddingGemma-2) con torre de texto ajustada mediante LoRA e interpolacion WiSE-FT; pooling de embeddings de frase |
| Parametros totales | 744.371.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la evaluacion exploratoria aplica un tope de 512 tokens por documento) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en float32 para las 168 tensores interpolados de la torre de texto y bfloat16 para el resto) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, sha256 `779966117eae15f2efb0956cf49c6ae8f77134d3ed25003f7bb4b3217bc289cf`), mas `wise_ft.json` con la receta de construccion |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Google (EmbeddingGemma-2) con torres separadas de texto, vision y audio. Este derivado solo altera la torre de texto: aplica LoRA con rango 16 y alpha 32 sobre las proyecciones de atencion y MLP (5,05 M parametros entrenables) y entrena con Multiple Negatives Ranking Loss (MNRL) usando un negativo duro por triplete mas negativos in-batch. La perdida incorpora Matryoshka a 768/512/256/128 dimensiones, de modo que los embeddings pueden truncarse sin reentrenar.

Los datos son 4.800 tripletes sinteticos (240 reservados para el monitor de perdida de Halo) del dataset `lifeoftomi/realizationbench-retrieval`, con etiquetas generadas por codigo en seis dominios neutros. El entrenamiento usa batch 32, learning rate 1e-4 con decaimiento coseno, 3 epocas, semilla 42 y una sola GPU (peticion a Modal H100, servida en una H200), con 169 segundos de computo; la epoca 1 dio el mejor nDCG@10 de validacion. El ajuste directo perdio 0,030 en SciFact y 0,019 en NFCorpus, por encima del limite de 0,01 fijado antes de entrenar, asi que se aplico una interpolacion WiSE-FT pre-registrada, `base + alpha * (fine-tuned - base)`, eligiendo alpha 0,5 solo con datos de desarrollo (alpha 0,75 ya bajaba NFCorpus-dev en 0,01004). El modelo interpolado se puntuo una unica vez sobre test.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion (pipeline `sentence-similarity`).
- Retrieval sensible a restricciones duras: precios, fechas, dias de la semana, horas, especificaciones numericas, niveles y caracteristicas booleanas.
- Distincion entre un listado objetivo y sus copias casi identicas con una sola restriccion incumplida ("hard-negative rejection" 0,943 en test).
- Manejo de valores corregidos o actualizados ("moved to Sunday", "price now CA$40") frente a la version original.
- Razonamiento multi-restriccion: varias condiciones simultaneas en una misma consulta.
- Embeddings Matryoshka truncables a 768, 512, 256 y 128 dimensiones.
- Capacidades multimodales heredadas del checkpoint base: las torres de vision y audio son identicas al original, aunque el ajuste se ha validado solo sobre texto.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito; es un modelo de embeddings, no generativo conversacional.

## Casos de uso

- Busqueda de productos con filtros estrictos: recuperar articulos que cumplen precio maximo, talla y disponibilidad, penalizando los que fallan una sola condicion; el modelo esta entrenado especificamente para rechazar casi-duplicados que incumplen una restriccion.
- Reservas de viajes y alojamiento: consultas con fecha, numero de noches y numero de huespedes, donde el modelo distingue un hotel con la fecha correcta de otro identico con la fecha desplazada un dia.
- Directorios de servicios y horarios: recuperar comercios abiertos en un dia y franja concretos, incluyendo avisos de cambio de horario ("ahora abre los domingos").
- Catalogos tecnicos de componentes: consultas con especificaciones numericas (potencia, capacidad, voltaje) donde el modelo prioriza el componente que cumple el umbral sobre el que se queda justo por debajo.
- Matching de ofertas de empleo o formaciones con requisitos binarios (nivel, titulacion, idioma), usando la dimension de rechazo de objetivo para evitar candidatos que fallan un requisito eliminatorio.
- Deduplicacion y desambiguacion de anuncios: separar el listado vigente de su version anterior cuando solo cambia un campo (precio, dia, nivel), aprovechando la sensibilidad a valores corregidos.
- Recuperacion hibrida en produccion: combinarlo con BM25 mediante RRF; la propia model card reporta 0,600 de nDCG@10 para la hibrida BM25 + EmbeddingGemma-2 sin ajustar, frente a 0,434 de BM25 sola.

## Benchmarks y rendimiento

Test del benchmark propio: 581 consultas sobre 3.352 documentos, qrels binarios de corpus completo.

| Modelo | nDCG@10 | R@10 | MRR@10 | Rechazo de negativo duro | Rechazo de objetivo |
|---|---|---|---|---|---|
| BM25 | 0,434 | 0,260 | 0,570 | 0,907 | 0,491 |
| all-MiniLM-L6-v2 | 0,494 | 0,283 | 0,636 | 0,907 | 0,467 |
| Qwen3-Embedding-0.6B | 0,535 | 0,312 | 0,670 | 0,923 | 0,512 |
| Hibrida RRF (BM25 + EmbeddingGemma-2) | 0,600 | 0,368 | 0,735 | 0,933 | 0,543 |
| EmbeddingGemma-2 sin ajustar | 0,644 | 0,394 | 0,762 | 0,928 | 0,566 |
| Fine-tune Halo directo (no publicado) | 0,825 | 0,517 | 0,911 | 0,969 | 0,852 |
| **Este modelo** | **0,763** | 0,481 | 0,854 | 0,943 | 0,736 |

Ganancia frente al base sin ajustar: +0,119 nDCG@10, IC 95% [+0,103, +0,135] (bootstrap pareado, 10.000 remuestreos); el 62,8% de las consultas mejoran y el 18,8% empeoran. Por tipo de consulta (nDCG@10 de base a este modelo): semantica 0,930 a 0,980; numerica 0,611 a 0,703; temporal 0,602 a 0,786; categorica/caracteristica 0,726 a 0,846; sensible a contradiccion 0,546 a 0,693; multi-restriccion 0,570 a 0,697. El rechazo de objetivo sube de 0,566 a 0,736.

Comprobacion publica (tolerancia de regresion pre-registrada, sin tope de longitud de documento):

| Tarea | Sin ajustar | Este modelo | Diferencia (IC 95%) | Fine-tune directo |
|---|---|---|---|---|
| mteb/scifact (300 consultas) | 0,8645 | 0,8587 | -0,0057 (-0,0143 a +0,0026) | 0,8344 (-0,030) |
| mteb/nfcorpus (323 consultas) | 0,3587 | 0,3522 | -0,0065 (-0,0149 a +0,0015) | 0,3393 (-0,019) |

Ambas estimaciones puntuales quedan dentro de la tolerancia de 0,01, pero los intervalos cruzan -0,01, por lo que no constituye un resultado formal de no inferioridad. En la evaluacion exploratoria posterior con tope de 512 tokens (M1 Pro, MPS, float32, sentence-transformers 6.3.0), el modelo mantiene +0,1186 de nDCG@10 en el test del benchmark (IC [+0,1026, +0,1350]) y -0,0041 en SciFact; ningun modelo comercial de los comparados supera su puntuacion en el test propio (el mejor sistema off-the-shelf llega a 0,7134). El scoring es determinista: `judge_eval.py` reproduce 0,6445 sin ajustar y 0,7631 con este modelo en semillas 0, 1 y 2.

## Requisitos de hardware

- VRAM estimada: alrededor de 1,5 GB en float16 para los 744 M de parametros, mas overhead de activaciones y del tokenizador; en float32 completa, unos 3 GB.
- GPU recomendadas: H100 o H200 para evaluacion a gran escala (la model card reporta tiempos de entrenamiento de 169 s en una H200); A100 y L40S son suficientes para inferencia por lotes.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas (RTX 3060, 4060, 4070, 4080, 4090). La evaluacion exploratoria se ejecuto en un MacBook con M1 Pro via MPS.
- Opciones de despliegue: sentence-transformers (libreria nativa), vLLM y TGI para servir embeddings a escala, llama.cpp/Ollama solo si se dispone de una conversion a GGUF (no disponible en el repositorio).
- Latencia y throughput: no se publican cifras de inferencia; el pipeline es un encoder de una sola pasada, por lo que el coste por consulta es proporcional al numero de documentos indexados y no requiere generacion autoregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 en el benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 744 M | no disponible | 0,763 | Apache-2.0 | Hugging Face, safetensors |
| EmbeddingGemma-2 sin ajustar | 744 M | no disponible | 0,644 | Apache-2.0 | Hugging Face |
| Qwen3-Embedding-0.6B | ~600 M | no disponible | 0,535 | no disponible en la informacion proporcionada | Hugging Face |
| all-MiniLM-L6-v2 | ~22 M | no disponible | 0,494 | Apache-2.0 | Hugging Face |

La comparacion se limita al benchmark propio del autor; no hay datos de MTEB completos para este modelo en la informacion disponible, por lo que la superioridad fuera de dominios con restricciones duras no esta establecida.

## Limitaciones y advertencias

- El ajuste se ha validado solo en ingles; el campo de idiomas declara unicamente `en`.
- La mejora se concentra en consultas con restricciones duras; en consultas puramente semanticas la ganancia es pequena (0,930 a 0,980) y puede no compensar el cambio de modelo.
- Regresion leve pero real en tareas publicas: -0,0057 en SciFact y -0,0065 en NFCorpus, con intervalos que alcanzan -0,0149; no es un resultado de no inferioridad.
- La evaluacion exploratoria con tope de 512 tokens detecto caidas algo mayores en dos conjuntos publicos, segun advierte la propia model card.
- Riesgo de alucinacion no aplica en el sentido generativo (es un encoder), pero si de falsos positivos en el ranking cuando las restricciones son ambiguas o estan implicitas.
- El dataset de entrenamiento es sintetico y generado por codigo; puede no cubrir la distribucion real de un catalogo en produccion.
- Las torres de vision y audio no se han ajustado: no hay garantia de mejora en retrieval multimodal.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/embeddinggemma-2` y citar correctamente el benchmark y la receta.
- El repositorio tiene 4 descargas y 0 likes; no hay validacion independiente de la comunidad.
- No se documentan limites de contexto ni opciones de cuantizacion; el despliegue en entornos con restricciones de memoria exige convertir los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lifeoftomi/embeddinggemma-2-realizationbench-retrieval
- Dataset de entrenamiento: https://huggingface.co/datasets/lifeoftomi/realizationbench-retrieval
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Repositorio de Halo 1.3.0: https://github.com/whitecircle/halo
- Codigo de retrieval (carpeta `retrieval/` de la rama de competicion): referenciado en la model card, URL completa no disponible en la informacion proporcionada.
