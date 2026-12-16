# lifeoftomi/embeddinggemma-2-realizationbench-retrieval

## Resumen

`lifeoftomi/embeddinggemma-2-realizationbench-retrieval` es un modelo de embeddings de frases obtenido mediante post-entrenamiento de `google/embeddinggemma-2` para recuperación sensible a restricciones duras. Lo publica el usuario lifeoftomi como participación en la competición White Circle Halo (pista `ft-gemma`), usando la herramienta Halo 1.3.0. El objetivo es recuperar listados cortos que cumplen restricciones explícitas (precios, fechas, días de la semana, horas, especificaciones, niveles, características sí/no o valores corregidos como "moved to Sunday") por delante de duplicados cercanos que incumplen una de esas restricciones.

La construcción combina un ajuste LoRA (r 16, alpha 32) sobre las proyecciones de atención y MLP de la torre de texto con una interpolación de pesos WiSE-FT a alpha 0,5 entre el modelo ajustado y la base, para contener la regresión en tareas públicas de recuperación. El resultado es un checkpoint multimodal heredado de la base en el que solo cambia la torre de texto: las torres de visión y audio son idénticas byte a byte a las de `google/embeddinggemma-2`. El repositorio ocupa 1,7 GB y se distribuye con licencia Apache-2.0.

Es relevante porque muestra un caso práctico de ajuste de un embedder multimodal para un dominio de recuperación con restricciones numéricas y temporales, con evaluación pre-registrada y control explícito de regresiones fuera de dominio, algo poco habitual en adaptaciones publicadas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embedder multimodal basado en `google/embeddinggemma-2` (torres de texto, visión y audio); solo se modifica la torre de texto |
| Parametros totales | No disponible (el recuento de parámetros del Hub no está verificado y no debe usarse para inferir tamaño) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; las evaluaciones usan documentos sin límite y, en una comprobación exploratoria, un tope de 512 tokens por documento |
| Tipos de cuantizacion | No disponible (pesos en safetensors; 168 tensores interpolados de la torre de texto en float32, resto en bfloat16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, sha256 `779966117eae15f2efb0956cf49c6ae8f77134d3ed25003f7bb4b3217bc289cf`) |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-2` en el commit `f9972ac22e696a105c482202646979e33e4b5a1e`, un checkpoint multimodal completo. El ajuste se aplicó únicamente a la torre de texto mediante LoRA con rango 16 y alpha 32 sobre las proyecciones de atención y MLP, lo que supone 5,05 millones de parámetros entrenables. La función de pérdida fue MNRL (Multiple Negatives Ranking Loss) con un negativo duro por triplete más negativos in-batch, con dimensiones Matryoshka de 768/512/256/128. Se usaron 4.800 tripletes (240 reservados para el monitor de pérdida de Halo), batch 32, learning rate 1e-4 con decaimiento coseno, 3 épocas y semilla 42, en una sola GPU (solicitud a Modal H100, servida por una H200) durante 169 segundos. La época 1 obtuvo el mejor nDCG@10 de desarrollo.

El ajuste directo superó el límite pre-registrado de regresión de 0,01 nDCG@10 en dos tareas públicas (SciFact perdió 0,030 y NFCorpus 0,019), por lo que se aplicó una interpolación de pesos WiSE-FT `base + alpha * (fine-tuned - base)` sobre la torre de texto, con alpha seleccionado solo con datos de desarrollo. El valor elegido fue alpha 0,5 (alpha 0,75 caía NFCorpus-dev en 0,01004). Los datos de entrenamiento provienen de `lifeoftomi/realizationbench-retrieval`, un conjunto sintético con seis dominios neutros y etiquetas generadas por código.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación (`pipeline_tag: sentence-similarity`).
- Recuperación sensible a restricciones duras: precios, fechas, días de la semana, horas, especificaciones, niveles y características sí/no.
- Discriminación frente a negativos duros: rechaza duplicados cercanos que incumplen una sola restricción y variantes de subtipo hermano.
- Manejo de valores corregidos en el texto del listado (por ejemplo, "moved to Sunday" o "price now CA$40").
- Soporte de dimensiones Matryoshka (768/512/256/128) para truncar embeddings y ajustar coste de almacenamiento y búsqueda.
- Torre de visión y torre de audio heredadas sin cambios de la base multimodal, aunque el ajuste y la evaluación documentados se centran en texto.
- Integración con la librería `sentence-transformers` y compatibilidad con endpoints del Hub.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Búsqueda en catálogos de alojamiento o inmuebles con filtros expresados en lenguaje natural: el modelo prioriza anuncios que cumplen precio, fecha y número de habitaciones frente a anuncios casi idénticos que fallan una condición, gracias al entrenamiento con negativos duros de una restricción.
- Recuperación de ofertas de empleo o cursos con requisitos de nivel, modalidad y horario: la mejora en consultas de tipo categórico/feature (0,726 a 0,846 nDCG@10) lo hace adecuado para rankear listados que deben cumplir requisitos binarios.
- Búsqueda de eventos y reservas con restricciones temporales: el salto en consultas temporales (0,602 a 0,786 nDCG@10) permite ordenar entradas por día de la semana, hora o fecha corregida sin post-procesado específico.
- Sistemas RAG sobre documentación con condiciones numéricas o de versión: el modelo puede usarse como recuperador de primera etapa en pipelines con `sentence-transformers`, aprovechando las dimensiones Matryoshka para reducir el índice a 256 o 128 dimensiones.
- Deduplicación y control de calidad de anuncios: la capacidad de rechazar duplicados con una restricción alterada (tasa de rechazo de negativos duros de 0,943) sirve para detectar listados casi idénticos con precios o fechas divergentes.
- Ranking híbrido con BM25: la combinación RRF de BM25 con EmbeddingGemma-2 alcanzó 0,600 nDCG@10 en el benchmark, por lo que el modelo encaja como componente semántico de un recuperador híbrido en motores tipo Elasticsearch u OpenSearch.
- Evaluación de calidad de catálogos sintéticos: el modelo se entrenó con etiquetas generadas por código, así que puede emplearse para validar que un generador de listados produce variantes correctamente diferenciadas.

## Benchmarks y rendimiento

Resultados en el split de test del benchmark: 581 consultas sobre 3.352 documentos, qrels binarios de corpus completo.

| Modelo | nDCG@10 | R@10 | MRR@10 | Rechazo de negativos duros | Rechazo del objetivo |
|---|---|---|---|---|---|
| BM25 | 0,434 | 0,260 | 0,570 | 0,907 | 0,491 |
| all-MiniLM-L6-v2 | 0,494 | 0,283 | 0,636 | 0,907 | 0,467 |
| Qwen3-Embedding-0.6B | 0,535 | 0,312 | 0,670 | 0,923 | 0,512 |
| RRF híbrido (BM25 + EmbeddingGemma-2) | 0,600 | 0,368 | 0,735 | 0,933 | 0,543 |
| EmbeddingGemma-2 sin ajustar | 0,644 | 0,394 | 0,762 | 0,928 | 0,566 |
| Ajuste Halo directo (no publicado) | 0,825 | 0,517 | 0,911 | 0,969 | 0,852 |
| Este modelo | 0,763 | 0,481 | 0,854 | 0,943 | 0,736 |

La ganancia frente al modelo sin ajustar es de +0,119 nDCG@10 con IC del 95 % [+0,103, +0,135] (bootstrap emparejado con 10.000 remuestreos); el 62,8 % de las consultas mejoraron y el 18,8 % empeoraron. Por tipo de consulta (nDCG@10 sin ajustar a este modelo): semántica 0,930 a 0,980, numérica 0,611 a 0,703, temporal 0,602 a 0,786, categórica/feature 0,726 a 0,846, sensible a contradicciones 0,546 a 0,693 y multi-restricción 0,570 a 0,697. La tasa de rechazo del objetivo pasó de 0,566 a 0,736.

Comprobación pública pre-registrada (nDCG@10 en splits de test de BEIR, sin tope de longitud de documento):

| Tarea | Sin ajustar | Este modelo | Diferencia (IC 95 %) | Ajuste directo |
|---|---|---|---|---|
| mteb/scifact (300 consultas) | 0,8645 | 0,8587 | -0,0057 (-0,0143 a +0,0026) | 0,8344 (-0,030) |
| mteb/nfcorpus (323 consultas) | 0,3587 | 0,3522 | -0,0065 (-0,0149 a +0,0015) | 0,3393 (-0,019) |

Ambas estimaciones puntuales quedan dentro de la tolerancia de 0,01, pero los intervalos de confianza rebasan -0,01, por lo que no constituye un resultado de no inferioridad estadística. Una evaluación exploratoria posterior con tope de 512 tokens por documento (MacBook M1 Pro, MPS, float32, sentence-transformers 6.3.0) encontró caídas algo mayores en dos conjuntos públicos; los datos completos de esa tabla no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repositorio ocupa 1,7 GB y los pesos están en bfloat16 con 168 tensores de la torre de texto en float32.
- GPU recomendadas: la evaluación de la competición se ejecutó en una H100 con la imagen de Halo 1.3.0; el entrenamiento se hizo en una H200 (solicitud a Modal H100). No se documentan requisitos mínimos.
- GPU de consumo: no se documenta compatibilidad con GPU de consumo; la evaluación exploratoria se realizó en un MacBook con M1 Pro usando MPS, lo que indica que el modelo cabe en memoria unificada de un portátil Apple.
- Opciones de despliegue: `sentence-transformers`, endpoints del Hub (etiqueta `endpoints_compatible`), y el script `retrieval/scripts/judge_eval.py` de la rama de competición. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La puntuación es determinista en las semillas 0, 1 y 2 (nDCG@10 0,6445 sin ajustar y 0,7631 con este modelo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | nDCG@10 en el benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | No disponible | No disponible | 0,763 | Apache-2.0 | Hugging Face |
| EmbeddingGemma-2 sin ajustar | No disponible | No disponible | 0,644 | Apache-2.0 | Hugging Face (google/embeddinggemma-2) |
| Qwen3-Embedding-0.6B | 0,6B | No disponible | 0,535 | No disponible en la información | Hugging Face |
| all-MiniLM-L6-v2 | No disponible | No disponible | 0,494 | No disponible en la información | Hugging Face |
| BM25 | No aplica | No aplica | 0,434 | No aplica | Implementaciones estándar |

La comparación se limita al benchmark de recuperación de este repositorio; no hay datos de otros benchmarks para los modelos alternativos en la información disponible.

## Limitaciones y advertencias

- El ajuste está entrenado con datos sintéticos de seis dominios neutros y etiquetas generadas por código, por lo que puede no generalizar a dominios reales con vocabulario y restricciones distintas.
- La regresión en tareas públicas queda dentro de la tolerancia pre-registrada de 0,01 nDCG@10, pero los intervalos de confianza rebasan ese umbral: no hay evidencia de no inferioridad estadística.
- En la evaluación exploratoria con tope de 512 tokens por documento se observaron caídas algo mayores en dos conjuntos públicos; el modelo no está validado para documentos largos truncados.
- Solo se declara inglés como idioma soportado.
- El modelo es un embedder, no un generador: no produce texto, no hace tool calling ni razonamiento multi-paso.
- La interpolación WiSE-FT reduce la ganancia en dominio frente al ajuste directo (0,763 frente a 0,825 nDCG@10), una pérdida deliberada para contener regresiones fuera de dominio.
- Las torres de visión y audio son idénticas a las de la base y no se han evaluado tras el ajuste; su comportamiento en tareas multimodales no está documentado.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base `google/embeddinggemma-2` y de los datos sintéticos asociados.
- Riesgo de alucinación no aplica en el sentido habitual de generación, pero sí existe riesgo de falsos positivos en la recuperación cuando las restricciones están implícitas en lugar de explícitas.
- El recuento de parámetros del Hub no está verificado y no debe usarse para estimar tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lifeoftomi/embeddinggemma-2-realizationbench-retrieval
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Dataset de entrenamiento: https://huggingface.co/datasets/lifeoftomi/realizationbench-retrieval
- Repositorio de Halo: https://github.com/whitecircle/halo
