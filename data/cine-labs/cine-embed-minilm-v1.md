# cine-labs/cine-embed-minilm-v1

## Resumen

cine-embed-minilm-v1 es un modelo de embeddings de frases desarrollado por cine-labs, un fine-tune de sentence-transformers/all-MiniLM-L6-v2 especializado en similitud de catálogo de películas y series de televisión. Forma parte de cine-rec-engine, un motor de recomendación que organiza su espacio vectorial en cinco codificadores intercambiables; este es la variante de bajo coste, pensada para entornos con CPU o presupuesto de almacenamiento ajustado. Con 22,7 millones de parámetros y vectores de 384 dimensiones, ocupa una cuarta parte del tamaño de las variantes de 768 dimensiones del mismo motor.

El modelo resuelve un problema concreto: dado un catálogo de títulos descritos con metadatos (título, año, overview y, opcionalmente, etiquetas cinematográficas), generar representaciones densas que permitan recuperar títulos similares por género y temática. Sobre su modelo base mejora la métrica genre-Jaccard@5 en +0,027 (IC 95% +0,007 a +0,048) en un conjunto de evaluación de 80 títulos de TMDB nunca vistos durante el entrenamiento, y se sitúa estadísticamente a la par de beeFormer en la misma evaluación.

Es relevante ahora porque demuestra que un ajuste fino pequeño y específico de dominio sobre un encoder ligero puede igualar o superar a modelos generalistas mucho mayores en una tarea acotada, con una licencia MIT y un formato compatible con sentence-transformers y text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder de frases, base all-MiniLM-L6-v2) |
| Parametros totales | 22.713.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en FP32; sin variantes GGUF publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT para el fine-tune; la licencia Apache-2.0 del modelo base sigue aplicando a los pesos derivados |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de tipo BERT de 6 capas y 384 dimensiones de salida, heredada de all-MiniLM-L6-v2. El fine-tune se realizó sobre aproximadamente 166.000 pares sintéticos de consulta hacia título generados a partir de un catálogo derivado de TMDB. La model card indica que los datos graduados y los pipelines de ajuste no se publican. No se menciona el uso de RLHF ni DPO, lo cual es coherente con un modelo de embeddings de similitud y no de generación.

La innovación principal no está en la arquitectura, sino en el protocolo de evaluación y en el diseño de entrada. El formato de entrada del lado del catálogo combina `Title`, `Year` y `Overview`, y admite opcionalmente líneas de enriquecimiento cinematográfico (`Emotional arc`, `Pacing`, `Narrative`, `Sub-genres`, `Experience`). No se emplean prefijos de consulta ni de pasaje. La evaluación se realizó sobre 80 títulos de TMDB nunca usados como anclas de entrenamiento, con vecinos extraídos solo de esos 80, y bootstrap pareado sobre títulos con 10.000 remuestreos para cada diferencia.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación de títulos de catálogo.
- Extracción de características (feature-extraction) y uso directo con sentence-transformers.
- Similitud de catálogo orientada a género y temática cinematográfica, con puntuación medida mediante genre-Jaccard@5.
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face.
- Integración como columna intercambiable dentro de cine-rec-engine mediante el espacio `minilm_tuned`.
- Capacidad multilingüe: no disponible; el modelo es solo en inglés.
- Soporte de tool calling, agentes, visión o audio: no disponible (no es un modelo generativo).

## Casos de uso

- Recomendación de títulos en catálogos pequeños o medianos: el modelo genera vectores de 384 dimensiones que permiten búsqueda por similitud coseno sobre un catálogo completo, con un coste de almacenamiento cuatro veces menor que las variantes de 768 dimensiones del mismo motor.
- Despliegue en CPU sin GPU: al derivar de MiniLM y tener 22,7 millones de parámetros, es adecuado para servicios de recomendación en instancias sin acelerador hardware, donde las variantes de 768 dimensiones resultarían caras.
- Búsqueda semántica dentro de una aplicación de cine: dada una descripción libre de una película, el encoder produce un vector que se compara contra los vectores del catálogo para devolver los títulos más próximos en género y temática.
- Filtrado y agrupación de catálogos por similitud: permite construir clústeres de títulos afines o deduplicar entradas con descripciones equivalentes en pipelines de ingesta de metadatos.
- Integración en cine-rec-engine como espacio de bajo coste: el motor descarga el encoder bajo demanda con verificación sha256 y lo usa como una de las cinco columnas intercambiables, de modo que se puede cambiar a una variante de mayor calidad sin modificar el resto del sistema.
- Prototipado rápido y experimentación: al ser un modelo pequeño con licencia MIT y formato sentence-transformers, se puede cargar en un portátil para validar hipótesis de recomendación antes de escalar a los encoders de 768 dimensiones.

## Benchmarks y rendimiento

Los datos proceden del model-index declarado por el autor. La métrica es genre-Jaccard@5 sobre 80 títulos de TMDB nunca vistos durante el entrenamiento.

| Encoder | Dim | Genre-Jaccard@5 (held-out) | Delta vs su base (IC 95%) |
|---|---|---|---|
| cine-embed-bge-v1 | 768 | 0,325 | +0,026 [−0,004, +0,055] |
| cine-embed-e5-enrich-v1 | 768 | 0,310 | +0,054 [+0,026, +0,083] |
| BAAI/bge-base-en-v1.5 | 768 | 0,299 | — |
| cine-embed-mpnet-enrich-v1 | 768 | 0,290 | +0,026 [+0,002, +0,049] |
| cine-embed-mpnet-v1 | 768 | 0,281 | +0,016 [−0,009, +0,040] |
| BAAI/bge-m3 | 1024 | 0,274 | — |
| intfloat/multilingual-e5-large | 1024 | 0,272 | — |
| sentence-transformers/all-mpnet-base-v2 | 768 | 0,271 | — |
| sentence-transformers/paraphrase-multilingual-mpnet-base-v2 | 768 | 0,264 | — |
| beeformer/Llama-movielens-mpnet | 768 | 0,263 | −0,008 [−0,037, +0,021] |
| cine-embed-minilm-v1 | 384 | 0,259 | +0,027 [+0,007, +0,048] |
| intfloat/multilingual-e5-base | 768 | 0,257 | — |
| sentence-transformers/all-MiniLM-L6-v2 | 384 | 0,232 | — |

El autor señala que las diferencias entre familias también se midieron con bootstrap pareado: cine-embed-bge-v1 supera a BAAI/bge-m3 en +0,051 [+0,024, +0,079] y a beeFormer en +0,062 [+0,031, +0,094], ambas significativas. Para este modelo, la mejora sobre su base es de +0,027 con intervalo que no incluye el cero, y la comparación con beeFormer da −0,004 con IC [−0,032, +0,026], es decir, paridad estadística. El autor advierte que los márgenes por debajo de ±0,03 deben tratarse como paridad.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 con los 22,7 millones de parámetros; en la práctica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier modelo desde una GTX 1650 en adelante es suficiente; A100 o H100 no aportan ventaja relevante para este tamaño.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales, e incluso en entornos sin GPU.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference, endpoints de Hugging Face y el propio cine-rec-engine mediante `models/fetch_encoders.py`.
- Latencia y throughput estimados: no disponible; la model card no publica mediciones de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Genre-Jaccard@5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cine-embed-minilm-v1 | 22,7 M | 384 | no disponible | 0,259 | MIT (fine-tune) + Apache-2.0 (base) | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 384 | no disponible | 0,232 | Apache-2.0 | Hugging Face |
| beeformer/Llama-movielens-mpnet | no disponible | 768 | no disponible | 0,263 | no disponible | Hugging Face |
| BAAI/bge-base-en-v1.5 | no disponible | 768 | no disponible | 0,299 | no disponible | Hugging Face |

Frente a su base, cine-embed-minilm-v1 mejora la métrica de dominio con el mismo tamaño y dimensión. Frente a beeFormer, de 768 dimensiones, queda en paridad estadística con la mitad de dimensión. Frente a BAAI/bge-base-en-v1.5, un modelo generalista de 768 dimensiones, queda por debajo en absoluto, lo que el autor atribuye al menor tamaño del encoder.

## Limitaciones y advertencias

- Calidad absoluta por debajo de cine-embed-bge-v1; el autor recomienda elegirlo por velocidad y almacenamiento, no por máxima calidad.
- Solo inglés, heredado del modelo base MiniLM; no cubre consultas en otros idiomas.
- La evaluación se realizó sobre un único catálogo demo de 828 títulos de TMDB con una partición held-out de 80 títulos; los márgenes inferiores a ±0,03 deben tratarse como paridad.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos en la recuperación por similitud cuando las descripciones son ambiguas o muy cortas.
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre un catálogo derivado de TMDB, puede heredar sesgos de cobertura y representación de ese catálogo.
- Restricciones de licencia: el fine-tune es MIT, pero la licencia Apache-2.0 del modelo base sigue aplicando a los pesos derivados; conviene revisar ambas antes de uso comercial.
- Los datos de entrenamiento y los pipelines de ajuste no se publican, lo que limita la reproducibilidad.
- La longitud de contexto no está declarada en la model card; debe consultarse la del modelo base antes de usarlo con descripciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cine-labs/cine-embed-minilm-v1
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Repositorio cine-rec-engine: https://github.com/cine-labs/cine-rec-engine
- Script de evaluación: https://github.com/cine-labs/cine-rec-engine/blob/main/eval/compare_encoders.py
- Manifiesto de encoders: https://github.com/cine-labs/cine-rec-engine/blob/main/models/MANIFEST.json
