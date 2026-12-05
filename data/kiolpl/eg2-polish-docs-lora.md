# kiolPL/eg2-polish-docs-lora

## Resumen

El modelo `kiolPL/eg2-polish-docs-lora` es un adaptador LoRA de tipo PEFT desarrollado por el usuario kiolPL sobre el modelo base multimodal `google/embeddinggemma-2`. Su propósito es especializar un retriever de embeddings visuales para la búsqueda de páginas de documentos técnicos polacos directamente a partir de la imagen de la página, sin necesidad de aplicar OCR. El adaptador se entrena para recibir una consulta en texto polaco y devolver un vector que se compara contra el embedding de la imagen de la página del documento.

El proyecto nace como trabajo de ingeniería en la AGH (WIMiIP) y se centra en un nicho muy concreto: manuales y materiales de ingeniería en polaco (mecánica, materiales, energía, geodesia). El adaptador tiene un tamaño aproximado de 20 MB, usa rango LoRA `r=16` y pesos en `float32`, y modifica únicamente la torre lingüística del modelo base, dejando congeladas la torre visual y el proyector multimodal.

Su relevancia actual reside en que demuestra que un ajuste LoRA ligero puede mejorar de forma medible la recuperación visual de documentos en un idioma de bajos recursos como el polaco, manteniendo prácticamente intacto el rendimiento del modelo base en tareas generales de recuperación de texto en inglés (BeIR SciFact). Es, por tanto, un ejemplo útil de adaptación eficiente de un retriever multimodal a una vertical documental concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (EmbeddingGemma 2), con torre lingüística y torre visual |
| Parametros totales | No disponible (el adaptador LoRA ocupa unos 20 MB; el modelo base no reporta cifra en la información) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para texto; la imagen de página se codifica con un límite de 1120 tokens visuales |
| Tipos de cuantizacion | No disponible (pesos del adaptador en `float32`, base en `bfloat16`) |
| Idiomas soportados | Polaco (`pl`) para consultas; el modelo base soporta además otros idiomas no detallados |
| Licencia | Gemma Terms of Use y Gemma Prohibited Use Policy |
| Formato de pesos | `safetensors` (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con `r=16`, `alpha=32` y `dropout=0` aplicado sobre las proyecciones de atención (`q/k/v/o_proj`) y de MLP (`gate/up/down_proj`) de las 24 capas de la parte lingüística del modelo base `google/embeddinggemma-2` (revisión `f9972ac22e696a105c482202646979e33e4b5a1e`). La torre visual y el proyector visual permanecen congelados. Los pesos del adaptador y los estados del optimizador AdamW se mantuvieron en `float32` mientras el modelo base operaba en `bfloat16`.

El entrenamiento se realizó sobre 9113 pares consulta-página procedentes exclusivamente de 31 documentos de entrenamiento, sin solapamiento con los conjuntos `dev`, `test` ni `test2`. De ellos, 9058 son consultas sintéticas generadas por Gemma 4 12B a partir de las imágenes de página (tres estilos por página: palabras clave, pregunta y descripción del problema) y filtradas mediante round-trip top-20 con Qwen3-VL-Embedding-2B; los 55 restantes son pares verificados manualmente. Se usó una época (285 pasos, batch 32), calentamiento lineal del 10 %, decaimiento del learning rate desde `1e-4`, temperatura `0,05` y pérdida InfoNCE con negativos del batch más un negativo seleccionado del mismo documento, enmascarando falsos negativos por encima del 95 % del positivo base y con un anclaje coseno de `0,1` hacia los vectores del modelo base. Cada página se representó como el máximo de similitud entre tres vectores (página completa, mitad superior y mitad inferior). El entrenamiento completo requirió unas 2,5 horas en una RTX 4070 de 12 GB, con un pico de unos 8,3 GB de VRAM.

## Capacidades

- Recuperación visual de documentos: genera embeddings de imágenes de página (hasta 1120 tokens visuales) comparables con embeddings de consultas en texto polaco.
- Búsqueda cross-modal texto-imagen sin OCR: la consulta es texto y el documento es una imagen.
- Extracción de características (`feature-extraction`) mediante `SentenceTransformer`.
- Soporte de prompts de tarea: usa el prefijo `task: search result | query: ` para consultas.
- Representación multivector a nivel de página: permite combinar página completa y mitades superior e inferior.
- Capacidad multilingüe heredada del modelo base, aunque el adaptador está especializado en polaco.
- No se reporta soporte de tool calling, agentes ni modos de razonamiento explícitos.

## Casos de uso

- Búsqueda en manuales técnicos de ingeniería: indexar las páginas de los PDF de mecánica, materiales, energía o geodesia como imágenes y recuperar las más relevantes ante una consulta en polaco, sin depender de OCR.
- Asistente de consulta documental interna: integrar el retriever en un sistema RAG que devuelva páginas escaneadas o con maquetación compleja donde el texto extraído por OCR sería poco fiable.
- Digitalización de archivos técnicos históricos: recuperar contenido de documentos escaneados con tablas, diagramas y fórmulas que el OCR procesa mal, usando la imagen completa de la página.
- Motor de búsqueda vertical para colegios profesionales o departamentos de ingeniería: desplegar una búsqueda semántica sobre corpus de manuales en polaco con latencia baja en CPU (1-3 s en la demo).
- Evaluación comparativa de retrievers multimodales: usar el adaptador como referencia para medir la mejora de un LoRA sobre un modelo base en tareas de recuperación visual en idiomas de bajos recursos.
- Prototipado académico de adaptación de dominio: reutilizar la receta de entrenamiento (LoRA sobre la torre lingüística, negativos en batch, anclaje coseno) para otras verticales documentales.

## Benchmarks y rendimiento

Evaluación sobre el corpus PolEngineerRAGBench v0.2 (49 documentos, 5682 páginas), métrica nDCG@10 (MRR entre paréntesis):

| Conjunto y representación | Base | Con adaptador | Diferencia nDCG@10 [IC 95 %] |
|---|---:|---:|---|
| Ciego (213 preguntas), página completa | 0,612 (0,640) | 0,695 (0,714) | +0,083 [+0,051; +0,115] |
| Ciego (213 preguntas), página + 2 mitades | 0,689 (0,734) | 0,702 (0,727) | +0,014 [−0,014; +0,041] |
| Heldout (122 preguntas), página completa | 0,562 (0,507) | 0,650 (0,604) | +0,088 [+0,029; +0,150] |
| Heldout (122 preguntas), página + 2 mitades | 0,619 (0,571) | 0,672 (0,622) | +0,053 [+0,009; +0,098] |

Control de recuperación general de texto en inglés (BeIR SciFact, 300 preguntas): 0,8531 nDCG@10 con el adaptador frente a 0,8544 del modelo base (−0,0013). Las etiquetas de relevancia del conjunto ciego se generaron con participación de modelos de IA y están pendientes de verificación manual.

## Requisitos de hardware

- El adaptador LoRA ocupa unos 20 MB; el modelo base `google/embeddinggemma-2` requiere memoria adicional no especificada en la información.
- Entrenamiento verificado en una RTX 4070 de 12 GB con pico de 8,3 GB de VRAM durante unas 2,5 horas.
- Inferencia en CPU viable para la demo (codificación de la consulta en 1-3 s), ya que los vectores de las páginas están precalculados.
- Despliegue mediante `sentence-transformers` con `peft` para cargar el adaptador; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- VRAM de inferencia, GPU recomendadas y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `kiolPL/eg2-polish-docs-lora` | LoRA sobre EmbeddingGemma 2 | Adaptador ~20 MB | 1120 tokens visuales por página | nDCG@10 0,695 en conjunto ciego | Gemma Terms |
| `google/embeddinggemma-2` (base) | Retriever multimodal | No disponible | No disponible | nDCG@10 0,612 en conjunto ciego | Gemma Terms |
| `Qwen3-VL-Embedding-2B` | Retriever visual | 2B (según nombre) | No disponible | Usado como filtro de datos, sin resultados comparables publicados | No disponible |

No se dispone de datos de benchmarks de otros adaptadores LoRA comparables en la información proporcionada.

## Limitaciones y advertencias

- Especializado en una única vertical: manuales y materiales de ingeniería polacos (49 PDF); no validado en facturas, escritura manuscrita ni documentos legales.
- Las etiquetas del conjunto ciego se generaron con ayuda de modelos de IA y están pendientes de verificación manual, por lo que los valores pueden variar ligeramente.
- Resultado de un único entrenamiento (`seed = 42`); no se reporta variabilidad entre semillas.
- La licencia Gemma Terms of Use y la Gemma Prohibited Use Policy restringen el uso comercial y determinados usos; es necesario revisarlas antes de producción.
- Riesgo de alucinación no evaluado explícitamente; el modelo es un extractor de características, no un generador.
- La torre visual está congelada, por lo que la adaptación al dominio se limita a la parte lingüística.
- No se documentan sesgos específicos ni cobertura de idiomas más allá del polaco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiolPL/eg2-polish-docs-lora
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
