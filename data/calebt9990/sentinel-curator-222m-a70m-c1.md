# calebt9990/sentinel-curator-222m-a70m-c1

## Resumen

Sentinel-Curator-222M-A70M-C1 es un modelo de clasificación de calidad de datos de preentrenamiento, desarrollado por el usuario calebt9990 y publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un fine-tuning del backbone causal SentinelLooped-MoE-222M-A70M (un transformer con arquitectura MoE y bucles de repetición) al que se le ha eliminado la cabeza de lenguaje (`lm_head`) y se le ha añadido una cabeza de regresión que combina un `masked_mean` y el último token no relleno. El modelo puntúa documentos en una escala de 0 a 10 en cinco ejes: profundidad de razonamiento, importancia del conocimiento, transferencia procedimental, densidad de señal y utilidad general tipo IQ.

Su relevancia radica en que ofrece una alternativa ligera (222M parámetros totales, 70M activos) para curar corpus de preentrenamiento con métricas de densidad educativa y de razonamiento, con un AUROC de 0,9786 en la detección de documentos de alto IQ fuera de dominio frente a ModernBERT-base de 149M (0,9638). El modelo solo procesa los primeros 3.200 caracteres (768 tokens) de cada documento y está entrenado exclusivamente en inglés, por lo que su uso está acotado a la fase de scoring y ranking de corpus, no a filtrado de seguridad, PII o factualidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE y bucles (sentinel-looped-moe) |
| Parametros totales | 222.568.389 |
| Parametros activos | 70M (A70M, según el nombre del modelo) |
| Longitud de contexto | 768 tokens (3.200 caracteres) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (custom_code, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo parte del backbone causal SentinelLooped-MoE-222M-A70M, una arquitectura MoE con mecanismo de bucles (looped transformer) en la que el bloque se ejecuta varias veces (K=1 o K=3 en inferencia). Para la tarea de scoring se descarta la cabeza de lenguaje, se conserva la atención causal y se añade una cabeza de regresión que concatena una media enmascarada (`masked_mean`) con la representación del último token no relleno (`last_nonpad`). La salida son cinco puntuaciones continuas en el rango 0-10 correspondientes a los ejes `reasoning_depth`, `knowledge_importance`, `procedural_transfer`, `signal_density` y `overall_iq_utility`.

El fine-tuning se realizó sobre aproximadamente 13.000 documentos etiquetados por un profesor, en inglés y de dominios STEM, matemáticas, código y web. No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es el uso de un backbone MoE con bucles de repetición como extractor de características para regresión de calidad, junto con la cabeza de agregación `concat[masked_mean, last_nonpad]` que combina información global y local del documento. El modelo espera el formato `[TRACK]\n<texto>`, que la función `score_texts()` aplica automáticamente.

## Capacidades

- Puntuación de calidad de documentos en una escala 0-10 en cinco ejes independientes: profundidad de razonamiento, importancia del conocimiento, transferencia procedimental, densidad de señal y utilidad general tipo IQ.
- Ranking y filtrado de corpus de preentrenamiento según densidad educativa y de razonamiento.
- Procesamiento por lotes (`score_texts`) con soporte de `num_loops` configurable (K=1 o K=3) para equilibrar precisión y rendimiento.
- Eliminación automática de preámbulos LaTeX mediante `strip_latex=True`.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: no disponible; el modelo está entrenado y calibrado solo en inglés.
- Detección de documentos de alto IQ fuera de dominio (AUROC 0,9786 en el conjunto `s1K+LIMO` frente a `pile-dedup`).

## Casos de uso

- Filtrado de corpus de preentrenamiento en inglés: el modelo permite puntuar y ordenar documentos de un dataset tipo FineWeb o Pile para retener los de mayor densidad educativa y descartar los de baja señal. Es adecuado porque su AUROC de 0,9786 en detección de alto IQ y su Spearman de +0,8989 en validación indican una buena correlación con juicios humanos.
- Curación de datasets STEM y matemáticas: al puntuar `reasoning_depth` y `procedural_transfer`, se pueden priorizar explicaciones paso a paso y problemas resueltos sobre material descriptivo o superficial. El eje `reasoning_depth` alcanza un Spearman de +0,9205, el más alto de los cinco.
- Pipeline de dos etapas con Sentinel-Curator-34M-A19M-C1: el modelo de 222M actúa como etapa de scoring fino tras un cribado rápido con el modelo de 34M, reduciendo el coste computacional en corpus de miles de millones de documentos.
- Detección de boilerplate y preámbulos LaTeX: con `strip_latex=True` y el formato `[TRACK]\n<texto>`, el modelo evita que cabeceras de arXiv o licencias depriman artificialmente las puntuaciones, lo que resulta útil en corpus académicos.
- Análisis de diversidad de un corpus existente: puntuar una muestra de 14,87M documentos (como el dataset público `sentinel-fineweb10bt-scores`) permite caracterizar la distribución de calidad por dominio y decidir qué subconjuntos reentrenar o ampliar.
- Evaluación comparativa de fuentes de datos: al puntuar con los mismos ejes documentos de distintas fuentes (web, código, matemáticas), se puede decidir qué fuente aporta más densidad de conocimiento por token antes de invertir en su ingesta.
- Monitorización de drift en corpus de entrenamiento: ejecutando el scorer periódicamente sobre nuevas muestras se detectan cambios en la distribución de calidad y se ajustan los umbrales de filtrado.

## Benchmarks y rendimiento

| Métrica | Sentinel-Curator-222M (K=3) | Sentinel-Curator-222M (K=1) | ModernBERT-base (149M) |
|---|---:|---:|---:|
| Val-1,473 Spearman ρ ↑ | +0.8989 | +0.8828 | +0.9041 |
| Val-1,473 MAE ↓ | 0.3721 | 0.4096 | 0.3776 |
| Val `reasoning_depth` ρ ↑ | +0.9205 | — | +0.9202 |
| External Pile-200 ρ ↑ | +0.9066 | +0.8898 | +0.9133 |
| Blind Human-200 vs Human ρ ↑ | +0.5803 | +0.5942 | +0.5667 |
| OOD High-IQ AUROC (`s1K+LIMO` vs `pile-dedup`) ↑ | 0.9786 | — | 0.9638 |
| OOD Spearman ρ vs ModernBERT (n=800 unseen) ↑ | +0.9469 | — | +1.0000 |
| Throughput (RTX 3060, bs=32) | 63.5 docs/s | 155.5 docs/s | 101.7 docs/s |

Los datos muestran que el modelo con K=3 supera a ModernBERT-base en MAE de validación (0,3721 frente a 0,3776), en AUROC OOD de alto IQ (0,9786 frente a 0,9638) y en correlación con humanos en el conjunto ciego Human-200 (0,5803 frente a 0,5667). ModernBERT-base mantiene ventaja en Spearman de validación (0,9041 frente a 0,8989) y en el conjunto externo Pile-200 (0,9133 frente a 0,9066). En rendimiento, la configuración K=1 alcanza 155,5 docs/s en una RTX 3060, por encima de ModernBERT (101,7 docs/s), mientras que K=3 cae a 63,5 docs/s.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 222M parámetros en fp16 el peso ocupa aproximadamente 0,45 GB, y en cuantización de 8 bits o 4 bits sería aún menor, pero no se han publicado cifras oficiales.
- GPU recomendadas: no se especifican; el benchmark de throughput se realizó en una RTX 3060 con `bs=32`.
- Cabe en GPU de consumo: sí, según el dato de throughput medido en RTX 3060 (63,5 docs/s con K=3 y 155,5 docs/s con K=1).
- Opciones de despliegue: carga mediante `transformers` con `AutoModel` y `AutoTokenizer`, `trust_remote_code=True` y `custom_code`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 63,5 docs/s (K=3) y 155,5 docs/s (K=1) en RTX 3060 con `bs=32`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Val Spearman ρ | OOD High-IQ AUROC | Throughput RTX 3060 | Licencia |
|---|---|---:|---:|---:|---:|---|
| Sentinel-Curator-222M-A70M-C1 (K=3) | 222M totales / 70M activos | 768 tokens | +0.8989 | 0.9786 | 63.5 docs/s | Apache-2.0 |
| Sentinel-Curator-222M-A70M-C1 (K=1) | 222M totales / 70M activos | 768 tokens | +0.8828 | — | 155.5 docs/s | Apache-2.0 |
| ModernBERT-base | 149M | no disponible | +0.9041 | 0.9638 | 101.7 docs/s | no disponible en la información |
| Sentinel-Curator-34M-A19M-C1 | 34M totales / 19M activos (según nombre) | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo de 34M se presenta como socio de etapa 1 para cribado rápido y throughput en 3 GPU, pero no se han publicado sus métricas en la información disponible.

## Limitaciones y advertencias

- Ventana limitada a 3.200 caracteres (768 tokens): solo se puntúa el inicio de cada documento; documentos largos con información relevante al final pueden quedar subestimados.
- No es un filtro de seguridad, PII ni factualidad: mide únicamente densidad educativa y de razonamiento bajo la rúbrica C1; debe combinarse con filtros dedicados de deduplicación, eliminación de canarios, PII y seguridad antes de entrenar.
- Sesgo de formato: cabeceras de boilerplate (por ejemplo, preámbulos `\documentclass` de arXiv) deprimen las puntuaciones si no se eliminan; se recomienda `strip_latex=True`.
- Requisito de formato: espera `[TRACK]\n<texto>`; llamar a `forward()` directamente sobre tokens sin formatear puede descalibrar las puntuaciones.
- Alcance de dominio e idioma: entrenado solo en inglés y en dominios STEM, matemáticas, código y web; las puntuaciones en texto no inglés o en prompts de una sola línea no están calibradas.
- Riesgo de alucinación: no aplica como generador de texto, pero las puntuaciones son aproximaciones de un modelo de regresión y pueden desviarse en documentos atípicos.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y aviso de cambios; conviene revisar las obligaciones de la licencia en el despliegue.
- Dependencia de `custom_code` y `trust_remote_code=True`: la carga requiere ejecutar código del repositorio, lo que implica revisar la implementación antes de usarla en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/calebt9990/sentinel-curator-222m-a70m-c1
- Repositorio de código y CLI: https://github.com/calebtt/sentinel-looped-moe
- Modelo asociado de etapa 1 (34M): https://huggingface.co/calebt9990/sentinel-curator-34m-a19m-c1
- Dataset público de puntuaciones FineWeb-10BT: https://huggingface.co/datasets/calebt9990/sentinel-fineweb10bt-scores
