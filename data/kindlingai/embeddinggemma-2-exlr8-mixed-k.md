# kindlingai/embeddinggemma-2-exlr8-mixed-k

## Resumen

EmbeddingGemma 2 EXLR8 Mixed K es una cuantizacion del modelo de embeddings `google/embeddinggemma-2`, publicada por el usuario `kindlingai` en Hugging Face. Se trata de una variante comprimida del modelo base orientada a tareas de recuperacion de informacion (retrieval), con especial atencion a la preservacion de la calidad del embedding tras la cuantizacion. El repositorio ocupa 0,9 GB y esta etiquetado como `base_model:quantized`, lo que indica que es una conversion de pesos del modelo original, no un modelo entrenado desde cero.

La relevancia de esta publicacion radica en su enfoque empirico: el autor compara directamente las puntuaciones de recuperacion del modelo cuantizado frente al modelo en BF16 sobre un conjunto de tareas estandar (SciFact, NFCorpus, ArguAna, XPQA en varios idiomas y CSN en varios lenguajes de programacion). Los resultados muestran que la variante K4 (rama `main`) mantiene una diferencia media de apenas +0.0003 respecto a BF16, mientras que las variantes K3 y K2 degradan progresivamente la calidad.

No se dispone de informacion sobre el proceso de cuantizacion, la arquitectura interna del modelo base ni los detalles de entrenamiento en la informacion proporcionada. La model card se limita a presentar la tabla comparativa de rendimiento entre variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/embeddinggemma-2, orientado a embeddings) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | K4 (rama `main`), K3 (rama `k3`), K2 (rama `k2`); comparado contra BF16 |
| Idiomas soportados | no disponible (se evaluan tareas en arabe, chino, hindi y aleman, ademas de ingles) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0,9 GB; el tag `base_model:quantized` sugiere pesos cuantizados) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base `google/embeddinggemma-2` en la documentacion proporcionada. Por el nombre y las tareas evaluadas (retrieval, STS, code search), se trata de un modelo de embeddings de texto, pero no se detallan el tipo de transformer, el numero de capas, la dimension del embedding ni la longitud de contexto.

Tampoco se documenta el proceso de cuantizacion empleado por `kindlingai`: no se especifica el algoritmo (GPTQ, AWQ, cuantizacion de bloques, etc.), el numero de bits por peso ni el esquema de escalas. Lo unico inferible es la existencia de tres variantes nombradas K4, K3 y K2, con degradacion creciente de calidad a medida que disminuye el indice K. No hay informacion sobre datos de entrenamiento, RLHF, DPO ni innovaciones tecnicas del modelo base.

## Capacidades

- Generacion de embeddings de texto para tareas de recuperacion (retrieval) y busqueda semantica.
- Similitud semantica de frases, evaluada mediante STS-B con correlacion de Spearman.
- Recuperacion multilingue: se evaluan tareas XPQA en arabe, chino, hindi y aleman.
- Busqueda de codigo: se evaluan tareas CSN en Python, Java y Go.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio; el modelo es exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en produccion con requisitos de memoria ajustados: la variante K4 mantiene practicamente la calidad de BF16 (diferencia media +0.0003) con un repositorio de 0,9 GB, lo que permite desplegar recuperacion densa en entornos con VRAM limitada.
- Recuperacion de documentos cientificos: el rendimiento en SciFact (0.8520 en K4 frente a 0.8514 en BF16) lo hace adecuado para sistemas de busqueda sobre literatura cientifica.
- Busqueda de codigo en repositorios: las puntuaciones en CSN Python (0.9539), Java (0.9111) y Go (0.9679) en K4 permiten usar el modelo para indexar y recuperar fragmentos de codigo en herramientas de desarrollo.
- Recuperacion multilingue en arabe, chino, hindi y aleman: las tareas XPQA muestran que K4 mantiene o mejora ligeramente BF16 en arabe (+0.0066) y chino (+0.0056), util para sistemas de busqueda con usuarios en esos idiomas.
- Deduplicacion y agrupamiento de textos: las puntuaciones en STS-B (0.8744 en K4) permiten usar el modelo para medir similitud entre pares de frases en pipelines de limpieza de datos.
- Sistemas de recomendacion basados en contenido: los embeddings pueden indexarse en una base vectorial para recuperar items similares a partir de descripciones textuales, con la ventaja de un modelo de menos de 1 GB.
- Prototipado en entornos con poca GPU: dado el tamano del repo (0,9 GB), la variante K4 es viable en GPUs de consumo para experimentacion, aunque no se dispone de datos de latencia ni throughput.

## Benchmarks y rendimiento

Resultados publicados en la model card. Las columnas K4, K3 y K2 corresponden a las ramas `main`, `k3` y `k2` respectivamente; Δ es la diferencia frente a BF16.

| Tarea | BF16 | K4 (main) | Δ K4 | K3 (k3) | Δ K3 | K2 (k2) | Δ K2 |
|---|---|---|---|---|---|---|---|
| SciFact | 0.8514 | 0.8520 | +0.0005 | 0.8309 | −0.0205 | 0.7629 | −0.0886 |
| NFCorpus | 0.3691 | 0.3646 | −0.0045 | 0.3624 | −0.0066 | 0.3332 | −0.0359 |
| ArguAna | 0.5887 | 0.5881 | −0.0006 | 0.5903 | +0.0016 | 0.5832 | −0.0055 |
| XPQA Arabic | 0.4657 | 0.4723 | +0.0066 | 0.4545 | −0.0112 | 0.3895 | −0.0762 |
| XPQA Chinese | 0.6307 | 0.6363 | +0.0056 | 0.6364 | +0.0057 | 0.6217 | −0.0090 |
| XPQA Hindi | 0.7437 | 0.7460 | +0.0023 | 0.7463 | +0.0027 | 0.7276 | −0.0160 |
| XPQA German | 0.7526 | 0.7514 | −0.0013 | 0.7472 | −0.0054 | 0.6851 | −0.0675 |
| CSN Python | 0.9550 | 0.9539 | −0.0012 | 0.9558 | +0.0007 | 0.9453 | −0.0097 |
| CSN Java | 0.9163 | 0.9111 | −0.0052 | 0.9155 | −0.0007 | 0.9024 | −0.0139 |
| CSN Go | 0.9667 | 0.9679 | +0.0012 | 0.9628 | −0.0038 | 0.9551 | −0.0116 |
| STS-B (Spearman) | 0.8750 | 0.8744 | −0.0005 | 0.8720 | −0.0029 | 0.8613 | −0.0136 |
| Media Δ | | | +0.0003 | | −0.0037 | | −0.0316 |
| Solapamiento top-10 con BF16 (media retrieval) | | 90% | | 82% | | 64% | |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,9 GB, por lo que la variante K4 deberia caber en GPUs de consumo con al menos 2-4 GB de VRAM libre, aunque no se confirma en la informacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable dado el tamano del repo, pero no confirmado por el autor.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento retrieval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kindlingai/embeddinggemma-2-exlr8-mixed-k (K4) | no disponible | no disponible | Media Δ +0.0003 vs BF16; top-10 overlap 90% | no disponible | Hugging Face |
| google/embeddinggemma-2 (BF16) | no disponible | no disponible | Referencia de la tabla | no disponible | Hugging Face |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion no aplicable directamente (modelo de embeddings), pero la cuantizacion puede introducir perdida de matiz semantico, especialmente en las variantes K3 y K2.
- La variante K2 degrada la calidad de forma notable: media Δ −0.0316 y solapamiento top-10 de solo 64% frente a BF16; no se recomienda para produccion.
- La variante K3 presenta una degradacion moderada (media Δ −0.0037, solapamiento 82%); su uso en produccion debe validarse por tarea.
- La licencia no esta indicada en la informacion disponible, por lo que no se puede confirmar si permite uso comercial.
- No se especifican los idiomas soportados oficialmente; las evaluaciones multilingues se limitan a arabe, chino, hindi y aleman ademas del ingles.
- No se documenta la longitud de contexto del modelo base, lo que impide planificar el troceado de documentos largos.
- El modelo es exclusivamente de embeddings: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- El autor es un usuario individual (`kindlingai`), no el desarrollador original del modelo base; conviene verificar la reproducibilidad del proceso de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/embeddinggemma-2-exlr8-mixed-k
- Modelo base: https://huggingface.co/google/embeddinggemma-2
