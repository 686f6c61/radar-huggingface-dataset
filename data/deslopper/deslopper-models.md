# Deslopper/deslopper-models

## Resumen

Deslopper es un repositorio de modelos de clasificación de texto desarrollado por Deslopper que agrupa siete familias de modelos (Scalar, CORAL, MLL, Expanded, Ranker, Soft CRF y Staged). Su objetivo es estimar localmente salidas similares a las de Pangram (un detector comercial de texto generado por IA) sobre pasajes o fragmentos, orientándose al análisis de escritura académica y a la detección de pasajes presumiblemente generados por IA. El repositorio se publica bajo licencia Apache 2.0 y se distribuye en la librería `transformers`.

El modelo base declarado es Microsoft DeBERTa-v3-base, un transformer encoder con 184 millones de parámetros y ventana de contexto de 512 tokens, aunque el repositorio ocupa 18,8 GB, lo que sugiere pesos múltiples para las siete familias de modelos. Es relevante ahora porque ofrece una alternativa ejecutable en local frente a APIs propietarias de detección de texto IA, con métricas de evaluación públicas sobre dos conjuntos académicos de 24 párrafos cada uno.

Los autores son Siva Rajesh Kasa, Santhosh Kasa y Owais Makroo. El repositorio no está pensado para atribuir autoría ni para seleccionar revisiones: solo produce estimaciones de probabilidad o clasificación por pasaje.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base: Microsoft DeBERTa-v3-base) |
| Parametros totales | Aproximadamente 184 millones por checkpoint base (no se detalla el total agregado de las siete familias) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de DeBERTa-v3-base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (checkpoint base DeBERTa-v3-base bajo MIT) |
| Formato de pesos | Pesos transformers (no se detalla el formato exacto en la información disponible) |

## Arquitectura y entrenamiento

Deslopper se construye sobre Microsoft DeBERTa-v3-base, un transformer encoder con atención desacoplada y embeddings mejorados, adecuado para tareas de clasificación de secuencias. Sobre ese backbone se entrenan siete variantes orientadas a tareas ligeramente distintas: Scalar (regresión escalar de fracción IA), CORAL (regresión ordinal), MLL (clasificación multietiqueta/multiclase), Expanded (variante ampliada), Ranker (comparación de revisiones del mismo texto), Soft CRF (etiquetado estructurado con CRF blando) y Staged (clasificación por etapas). El Ranker no se evalúa sobre el conjunto de pasajes únicos porque su tarea es comparar revisiones, no clasificar un pasaje aislado.

No se detalla en la información disponible el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de las siete cabeceras de clasificación y la referencia a Pangram 4.1 como objetivo de aproximación.

## Capacidades

- Clasificación de texto por pasaje orientada a estimar la fracción de contenido generado por IA.
- Producción de etiquetas de tres clases (AI, Mixed, Human) en las variantes que lo soportan.
- Regresión continua de la fracción IA en las variantes Scalar, CORAL y Expanded.
- Etiquetado estructurado de secuencias con CRF blando (variante Soft CRF).
- Clasificación por etapas (variante Staged).
- Comparación entre revisiones de un mismo documento (variante Ranker).
- Ejecución local mediante la CLI `deslopper detect` con entradas JSONL (campo `text` y `id` opcional).
- Salida con hashes exactos de la entrada y predicciones específicas por modelo.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling, agentes, visión, audio y modo razonamiento: no disponibles.

## Casos de uso

- Auditoría local de manuscritos académicos: procesar párrafos de artículos en JSONL con `deslopper detect` para obtener fracciones IA por pasaje sin enviar texto a servicios externos.
- Revisión editorial de envíos a conferencias: usar las variantes MLL o CORAL para asignar etiquetas AI/Mixed/Human a párrafos marcados por revisores y priorizar los casos más sospechosos.
- Detección de cambios entre versiones de un documento: emplear Ranker para comparar dos revisiones del mismo texto y señalar secciones reescritas con mayor probabilidad de contenido generado.
- Integración en pipelines de gestión editorial: el formato JSONL con hashes de entrada permite trazabilidad y verificación de integridad en flujos automatizados.
- Investigación en detección de texto IA: los siete modelos permiten estudiar el comportamiento de distintos enfoques (regresión escalar, ordinal, multiclase, CRF blando) sobre el mismo backbone.
- Filtrado previo en conjuntos de datos: clasificar grandes lotes de pasajes para separar contenido humano de contenido presumiblemente sintético antes de tareas de entrenamiento o análisis.
- Evaluación comparativa de detectores: usar las salidas como referencia local para calibrar o contrastar con otros detectores comerciales.

## Benchmarks y rendimiento

Evaluación pública sobre dos conjuntos académicos de 24 párrafos cada uno, usando Pangram 4.1 como referencia (pre-2023 ML papers con 24 párrafos etiquetados Human; envíos ICLR 2027 marcados por revisores con 22 AI, 1 Mixed y 1 Human):

| Modelo | Error absoluto medio de fracción IA | Concordancia tres etiquetas |
|---|---:|---:|
| Soft CRF | 0.067 | 89.6% |
| Staged | 0.155 | 45.8% |
| Scalar | 0.041 | n/a |
| MLL | 0.035 | 95.8% |
| Expanded | 0.043 | n/a |
| CORAL | 0.032 | 93.8% |

El Ranker no se evalúa en este conjunto porque compara revisiones del mismo texto. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El tamaño del repositorio es de 18,8 GB, lo que implica espacio en disco suficiente para los pesos de las siete familias.
- VRAM estimada para inferencia: no disponible explícitamente; con DeBERTa-v3-base (184 M de parámetros) una única variante en fp32 ronda 0,7 GB, pero el conjunto completo de siete familias requiere más memoria si se cargan simultáneamente.
- GPU recomendadas: no disponibles en la documentación; por tamaño del backbone cabe en GPUs consumer (RTX 3060/4060 en adelante), aunque el repositorio completo puede requerir más espacio en disco que VRAM si se cargan los modelos de forma secuencial.
- Cabe en GPU consumer: sí, al menos por variante individual, según el tamaño del backbone.
- Opciones de despliegue: `transformers` y CLI `deslopper detect` (documentada en el repositorio de GitHub). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deslopper (DeBERTa-v3-base backbone) | ~184 M por variante | 512 tokens | Clasificación de pasajes IA | Apache 2.0 (MIT en base) | Hugging Face + GitHub |
| Detectores comerciales tipo Pangram 4.1 | No disponible | No disponible | Detección de texto IA | Propietaria | API |
| DeBERTa-v3-base (clasificación genérica) | 184 M | 512 tokens | Clasificación general | MIT | Hugging Face |

No se dispone de información sobre otros modelos open source directamente comparables en el mismo nicho y tamaño.

## Limitaciones y advertencias

- El repositorio agrupa siete familias distintas; los resultados varían notablemente entre ellas (error absoluto medio entre 0.032 y 0.155; concordancia entre 45.8% y 95.8%), por lo que la elección de variante afecta sustancialmente al resultado.
- La evaluación pública se realizó sobre solo 24 párrafos por conjunto, una muestra muy pequeña que limita la generalización de las métricas.
- Los modelos estiman salidas similares a Pangram 4.1 y no establecen autoría; no deben usarse para acusaciones de autoría o fraude sin revisión humana.
- El Ranker no se evalúa en el conjunto de pasajes únicos, por lo que su rendimiento fuera de tareas de comparación de revisiones no está respaldado.
- El uso de un backbone con ventana de 512 tokens limita el análisis a fragmentos cortos; documentos largos deben segmentarse.
- No se documentan sesgos conocidos, rendimiento multilingüe ni riesgos específicos de alucinación más allá de la naturaleza probabilística de la clasificación.
- Licencia Apache 2.0 en el repositorio; el checkpoint base DeBERTa-v3-base conserva su licencia MIT, que debe respetarse.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Deslopper/deslopper-models
- Repositorio GitHub y guía de instalación: https://github.com/deslopper/deslopper/blob/v0.4.0rc1/README.md#install
- Modelo base DeBERTa-v3-base: https://huggingface.co/microsoft/deberta-v3-base
- Licencia base DeBERTa: licenses/DeBERTa-LICENSE.txt (en el repositorio)
- Cita BibTeX: CITATION.bib (en el repositorio)
