# calebt9990/sentinel-curator-34m-a19m-c1

## Resumen

Sentinel-Curator-34M-A19M-C1 es un modelo clasificador de calidad de datos de preentrenamiento, desarrollado por el usuario independiente calebt9990. No es un modelo generativo, sino un scorer de cinco ejes que puntua documentos según su densidad educativa y de razonamiento bajo la rúbrica C1. Se construye mediante fine-tuning directo del modelo base calebt9990/sentinel-looped-moe-34m-a19m-c1, del que hereda la arquitectura looped MoE.

El modelo resuelve un problema concreto de los pipelines de curación de datos: filtrar a gran velocidad grandes corpus web y matemáticos antes de un filtrado de precisión superior. Con 34,4 millones de parámetros totales y 19,2 millones activos, alcanza 460 documentos por segundo en una RTX 3060 con una sola pasada (K=1), lo que supone 4,53 veces el throughput de ModernBERT-base (149M) en el mismo hardware.

Su relevancia actual radica en la relación entre coste computacional y calidad de filtrado: con un AUROC de 0,9840 en la detección de documentos de alta calidad fuera de distribución, un modelo de 34M supera en esa métrica a ModernBERT-base (0,9638) siendo más de cuatro veces más rápido. Está pensado como primera etapa de una cascada de dos fases junto a sentinel-curator-222m-a70m-c1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con mezcla de expertos (MoE), código personalizado |
| Parametros totales | 34.556.133 |
| Parametros activos | 19,2M (MoE) |
| Longitud de contexto | 768 tokens (3.200 caracteres por documento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer con capas repetidas en bucle (looped transformer) combinada con mezcla de expertos, según la etiqueta sentinel-looped-moe. El bucle se controla mediante el parámetro num_loops: con K=1 se obtiene la máxima velocidad de triaje y con K=3 se gana precisión a costa de throughput (217,1 frente a 460,2 documentos por segundo en RTX 3060). Los detalles sobre el número de capas, el número de expertos, la dimensión oculta y el mecanismo de enrutamiento no están disponibles en la información proporcionada.

El fine-tuning parte del modelo base sentinel-looped-moe-34m-a19m-c1 y se orienta a una tarea de regresión de calidad con cinco ejes bajo la rúbrica C1. El corpus de entrenamiento se compone de texto en inglés de dominios STEM, matemáticas, código y web, según indica la model card. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable es la combinación de bucle de capas y MoE para obtener un clasificador de muy bajo coste con precisión competitiva frente a encoders densos mucho mayores.

## Capacidades

- Puntuación de calidad de documentos de preentrenamiento en cinco ejes bajo la rúbrica C1.
- Clasificación de densidad educativa y de razonamiento en texto STEM, matemático, de código y web.
- Ejecución con número de bucles configurable (num_loops=1 para triaje rápido, num_loops=3 para mayor precisión).
- Filtrado por pista o track mediante el parámetro tracks (por ejemplo, MATH).
- Eliminación automática de preámbulos LaTeX con la opción strip_latex=True.
- Procesamiento por lotes de alta velocidad: 460,2 documentos por segundo con batch size 32 en RTX 3060.
- Integración en cascada con el modelo de segunda etapa sentinel-curator-222m-a70m-c1.
- No soporta generación de texto, tool calling, agentes, visión ni audio; es exclusivamente un scorer.

## Casos de uso

- Filtrado de etapa 1 en pipelines de curación de datos web: el modelo puntúa cada documento a 460 documentos por segundo en una GPU de consumo y descarta la cola de baja calidad antes de pasar los supervivientes a un filtro más caro, reduciendo el coste total del pipeline.
- Curación de corpus matemáticos: con tracks="MATH" y strip_latex=True, identifica documentos con alta densidad de razonamiento matemático en colecciones como OpenWebMath, conservando el 96 % de los documentos que el modelo de 222M seleccionaría en su top 25 % al quedarse con el top 35 %.
- Preparación de datasets para preentrenamiento de modelos pequeños: permite filtrar corpus de decenas de millones de documentos en horas en lugar de días, algo viable con hardware de una sola GPU consumer.
- Ranking ligero en entornos con restricciones de cómputo: cuando no hay acceso a GPUs de datacenter, el modelo ofrece un AUROC de 0,9840 en detección de alta calidad fuera de distribución con solo 19,2M de parámetros activos.
- Cascada de dos etapas con el modelo de 222M: se usa como prefiltro rápido que retiene el top 50 % y garantiza el 100 % de recall sobre las selecciones del modelo de segunda etapa, que luego se aplica solo a ese subconjunto.
- Investigación sobre calidad de datos: al ser un scorer determinista y de pesos abiertos, sirve para estudiar qué características textuales correlacionan con el rendimiento de modelos entrenados con distintos subconjuntos del corpus.
- Deduplicación asistida por calidad: combinado con hashing o embeddings, el score permite priorizar qué documentos conservar cuando hay versiones redundantes de un mismo contenido.

## Benchmarks y rendimiento

| Metrica | Sentinel-Curator-34M (K=3) | Sentinel-Curator-34M (K=1) | ModernBERT-base (149M) |
|---|---:|---:|---:|
| Spearman ρ en validación (1.473 docs) | +0,8762 | +0,8528 | +0,9041 |
| Spearman ρ externo (Pile-200) | +0,8978 | +0,8704 | +0,9133 |
| Spearman ρ ciego (Human-200 frente a humanos) | +0,5783 | +0,5694 | +0,5667 |
| AUROC fuera de distribución (s1K+LIMO frente a pile-dedup) | 0,9787 | 0,9840 | 0,9638 |
| Throughput en RTX 3060 (bs=32) | 217,1 docs/s (2,13×) | 460,2 docs/s (4,53×) | 101,7 docs/s (1,00×) |

Recall de la cascada de dos etapas con K=1 filtrando OpenWebMath y pile-dedup: conservando el top 35 % se retiene el 96,0 % del top 25 % del modelo de 222M; conservando el top 50 % se retiene el 100,0 % tanto del modelo de 222M como de ModernBERT.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa dado el tamaño del repositorio (0,1 GB) y los 34,4M de parámetros; no se dispone de cifras oficiales por cuantización.
- GPU recomendadas: RTX 3060 o superior para el throughput indicado; cualquier GPU con al menos 2 GB de VRAM debería poder ejecutarlo.
- Cabe en cualquier GPU consumer moderna, incluidas GTX 1650 o RTX 3050, y probablemente en CPU para lotes pequeños, aunque no se han publicado cifras de latencia en CPU.
- Opciones de despliegue: transformers con trust_remote_code=True y AutoModel; el modelo requiere código personalizado, por lo que no es compatible directamente con llama.cpp u Ollama sin conversión. No se menciona soporte de vLLM o TGI.
- Throughput medido: 460,2 documentos por segundo con K=1 y batch size 32 en RTX 3060; 217,1 documentos por segundo con K=3 en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUROC OOD | Throughput RTX 3060 | Licencia |
|---|---|---:|---:|---:|---|
| Sentinel-Curator-34M-A19M-C1 (K=1) | 34,4M totales / 19,2M activos | 768 tokens | 0,9840 | 460,2 docs/s | Apache-2.0 |
| Sentinel-Curator-222M-A70M-C1 | 222M totales / 70M activos | no disponible | no disponible | no disponible | Apache-2.0 |
| ModernBERT-base | 149M | 8.192 tokens | 0,9638 | 101,7 docs/s | Apache-2.0 |

Frente a ModernBERT-base, el modelo sacrifica precisión de ordenación fina (ρ de +0,8528 frente a +0,9041 en validación) y ventana de contexto (768 frente a 8.192 tokens) a cambio de un throughput 4,53 veces mayor y mejor AUROC en detección de alta calidad fuera de distribución. Frente a su hermano de 222M, es más rápido pero menos preciso en la ordenación dentro de documentos ya buenos (ρ de +0,775 frente a +0,904 en OpenWebMath), lo que justifica su uso como primera etapa de cascada.

## Limitaciones y advertencias

- Solo inspecciona los primeros 3.200 caracteres (768 tokens) de cada documento; el resto del texto no influye en la puntuación.
- No es un filtro de seguridad: no detecta toxicidad, PII, copyright ni errores factuales.
- Calibración limitada fuera del inglés; el modelo está entrenado solo con texto en inglés y no se ha evaluado su comportamiento en otros idiomas.
- Documentos muy cortos, de una sola línea, no están bien calibrados.
- La ordenación fina dentro de documentos de buena calidad es más ruidosa que la del modelo de 222M; para máxima precisión debe usarse en cascada.
- Requiere trust_remote_code=True y código personalizado, lo que implica revisar el código del repositorio antes de ejecutarlo en producción.
- El modelo tiene 43 descargas y 0 likes en el momento de la consulta, por lo que su validación por parte de la comunidad es muy limitada.
- No se han publicado datos sobre sesgos específicos más allá de la limitación de dominio e idioma indicada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/calebt9990/sentinel-curator-34m-a19m-c1
- Modelo base: https://huggingface.co/calebt9990/sentinel-looped-moe-34m-a19m-c1
- Modelo de segunda etapa (222M): https://huggingface.co/calebt9990/sentinel-curator-222m-a70m-c1
- Repositorio de código y CLI: https://github.com/calebtt/sentinel-looped-moe
