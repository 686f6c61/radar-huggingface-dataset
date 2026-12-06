# jesusnoseq/e5-small-skills

## Resumen

E5 Small Skills v0.1 es un modelo de embeddings derivado de intfloat/multilingual-e5-small, publicado por el usuario jesusnoseq. Está especializado en la comparación semántica de nombres de competencias, alias y breves enunciados de experiencia profesional, con soporte para inglés y español. Su objetivo es distinguir competencias equivalentes (por ejemplo, `k8s` frente a `Kubernetes`), competencias relacionadas y falsos parecidos (por ejemplo, `Java` frente a `JavaScript`), un problema habitual en sistemas de emparejamiento de ofertas y candidatos.

El modelo mantiene la arquitectura BERT del E5 Small original, con 117.653.760 parámetros y embeddings de 384 dimensiones, pero trunca las entradas a 64 tokens, incluyendo prefijo y tokens especiales. No es un modelo generativo: produce vectores normalizados que se comparan por producto escalar (similitud coseno). Se distribuye con licencia MIT y en formatos safetensors y ONNX (incluida una cuantización INT8 dinámica para CPU con AVX-512 VNNI).

Su relevancia actual radica en que aborda una tarea concreta y mal cubierta por los embeddings genéricos: el emparejamiento de competencias según la clasificación ESCO de la Comisión Europea. La model card reporta mejoras sustanciales de ROC AUC frente al modelo base en varios conjuntos de evaluación, aunque con un tamaño de muestra reducido y rendimiento variable entre conjuntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), base intfloat/multilingual-e5-small |
| Parametros totales | 117.653.760 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens (incluyendo prefijo y tokens especiales) |
| Tipos de cuantizacion | ONNX INT8 dinámica (`model_qint8_avx512_vnni.onnx`, orientada a x86 AVX-512 VNNI); pesos safetensors en precisión original |
| Idiomas soportados | en, es |
| Licencia | MIT (no relicencia los datos fuente de ESCO) |
| Formato de pesos | safetensors, ONNX |
| Dimension de embeddings | 384 |
| Libreria | sentence-transformers (>= 5.7) |
| Pipeline | sentence-similarity |
| Tamano del repo | 1,1 GB |

## Arquitectura y entrenamiento

El modelo parte de intfloat/multilingual-e5-small, un encoder transformer BERT de 117,6 millones de parámetros que genera embeddings de 384 dimensiones. El fine-tune conserva esa arquitectura y añade una restricción práctica: las entradas se truncan a 64 tokens, lo que limita su uso a frases cortas o nombres de competencias individuales, no a currículos o descripciones de puesto completas.

Los datos de entrenamiento se derivan de la clasificación ESCO v1.2.1 de la Comisión Europea (descargas en inglés y español), usando etiquetas de competencias y ocupaciones, etiquetas alternativas, traducciones, descripciones y relaciones entre competencias. A ello se añadieron alias curados, falsos parecidos habituales, enunciados de experiencia redactados manualmente y variaciones sintéticas. El objetivo de fine-tuning combina ranking con múltiples negativos sobre tripletas, CoSENT y una pérdida de bandas de puntuación sobre pares etiquetados. No se documenta en la información disponible el número total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generación de embeddings de similitud semántica para nombres de competencias, alias y frases cortas de experiencia.
- Distinción entre competencias equivalentes, relacionadas y falsos parecidos léxicos.
- Soporte bilingüe inglés y español en el mismo espacio vectorial.
- Comparación simétrica mediante prefijo `query: ` en ambas entradas y producto escalar de vectores normalizados.
- Exportación ONNX con cuantización INT8 dinámica para inferencia en CPU.
- Integración con la librería sentence-transformers y con text-embeddings-inference (tag `text-embeddings-inference`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de embeddings.

## Casos de uso

- Emparejamiento de competencias en ofertas de empleo: normalizar variantes como `k8s` y `Kubernetes` a una misma representación para consolidar taxonomías de skills en portales de empleo.
- Deduplicación de catálogos de competencias: detectar entradas equivalentes o casi equivalentes en bases de datos internas de skills, usando las bandas de coseno sugeridas (≥ 0,80 equivalente, 0,60–0,80 relacionada).
- Búsqueda semántica de candidatos por competencia: indexar enunciados breves de experiencia y recuperar los más próximos a una competencia consultada, con revisión humana posterior.
- Enriquecimiento de perfiles con ESCO: mapear competencias libres escritas por usuarios a conceptos de la clasificación ESCO en inglés o español.
- Filtrado de falsos positivos léxicos: evitar que `Java` y `JavaScript` se traten como la misma competencia en sistemas de matching automático.
- Análisis de brechas de competencias: comparar las competencias requeridas en una oferta con las declaradas por un candidato y señalar coincidencias y carencias.
- Clasificación de texto corto en pipelines de RR. HH.: generar features de similitud para modelos posteriores de ranking, siempre con supervisión humana.

## Benchmarks y rendimiento

Resultados reportados en la model card, en modo simétrico, comparando exportaciones INT8 de ambos modelos con un texto por lote de inferencia. ROC AUC considera coincidencias tanto los pares equivalentes como los relacionados.

| Conjunto | Pares | AUC base | AUC fine-tuned | Coincidencias ≥ 0,60 | No coincidencias < 0,60 |
|---|---:|---:|---:|---:|---:|
| Demo bench (selección de checkpoint) | 50 | 0,557 | 1,000 | 100% | 100% |
| Desarrollo con vocabulario no visto (`heldout.txt`) | 53 | 0,710 | 0,916 | 71% | 88% |
| Conjunto previo inspeccionado (`test_final.txt`) | 29 | 0,457 | 0,678 | 44% | 62% |
| Conjunto no usado para ajuste (`test_v3.txt`) | 25 | 0,787 | 0,907 | 90% | 80% |
| Conceptos ESCO reservados | 1.200 | 0,984 | 0,990 | 95% | 98% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los pesos (117,6 M de parámetros); en la práctica cabe en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) permite lotes grandes, aunque el modelo está pensado para CPU.
- Cabe en cualquier GPU consumer y en CPU convencional; la exportación INT8 dinámica está orientada a CPU x86 con AVX-512 VNNI.
- Opciones de despliegue: sentence-transformers (backend PyTorch o ONNX), text-embeddings-inference.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La model card recomienda `batch_size=1` para reproducir la evaluación, ya que la cuantización dinámica puede hacer que una puntuación dependa de los demás textos del lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| jesusnoseq/e5-small-skills | 117,6 M | 64 tokens | en, es | MIT | Fine-tune especializado en competencias ESCO; embeddings de 384 dimensiones |
| intfloat/multilingual-e5-small (base) | 117,6 M | 512 tokens | multilingüe | MIT | Modelo generalista; AUC inferior en los conjuntos de competencias reportados |
| Otros modelos de embeddings multilingües pequeños | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Los benchmarks de competencias son pequeños (entre 25 y 1.200 pares) y el rendimiento varía notablemente entre conjuntos; en `test_final.txt` el AUC cae a 0,678.
- Las abreviaturas no vistas, las competencias implícitas y los nombres de productos parecidos pueden clasificarse erróneamente.
- Diseñado para frases cortas o enunciados individuales; no debe usarse con currículos completos ni descripciones de puesto largas debido al truncamiento a 64 tokens.
- Las bandas de coseno sugeridas (≥ 0,80, 0,60–0,80, < 0,60) son puntos de partida, no probabilidades, y deben validarse con datos propios.
- La evaluación no establece idoneidad para ranking, cribado o rechazo de candidatos; los scores deben servir para señalar posibles evidencias de competencia sujetas a revisión humana.
- La licencia MIT del modelo no relicencia los datos fuente de ESCO; su reutilización está sujeta a los términos de la Comisión Europea.
- No es un fine-tune oficial de la Comisión Europea ni está respaldado por ella.
- Riesgo de sesgos derivado de la taxonomía ESCO y de los alias y variaciones sintéticas añadidos manualmente; no se documentan análisis de sesgo en la información disponible.
- No apto para generación de texto, razonamiento ni tareas fuera del emparejamiento semántico de competencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jesusnoseq/e5-small-skills
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Informe técnico de Multilingual E5: https://arxiv.org/abs/2402.05672
- Clasificación ESCO: https://esco.ec.europa.eu/en
- Descargas de ESCO: https://esco.ec.europa.eu/en/use-esco/download
- Preguntas frecuentes y términos de reutilización de ESCO: https://esco.ec.europa.eu/en/about-esco/faq
