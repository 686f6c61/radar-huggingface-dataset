# lovetech-ai/multimodal-classifier-tiny

## Resumen

`lovetech-ai/multimodal-classifier-tiny` es un codificador multimodal de 35,68 millones de parámetros activos desarrollado por LoveTech AI para clasificación y regresión sobre datos tabulares combinados con texto libre. Forma parte de una familia de cinco modelos (de `tiny` a `large`) que comparten la misma arquitectura propietaria `A6_tri_k64`, una licencia Apache-2.0 y la API `MultimodalTablePreprocessor`.

El modelo resuelve el problema de mezclar columnas numéricas, variables categóricas y texto no estructurado en un único pipeline, algo que los clasificadores de texto puro o los ensembles GBDT tradicionales abordan con ingeniería de características manual. Con 143 MB en fp32 (71 MB en bf16) y un contexto de hasta 7.991 tokens de texto más 64 columnas nativas, el tier `tiny` está optimizado para inferencia de alto rendimiento en GPU (declarado 4.890 docs/s en RTX 5090 con bf16 a L=128) y para despliegue en CPU o en el borde (32,9 ms/doc).

Es relevante ahora porque propone un enfoque de codificador único para tablas multimodales con licencia permisiva, entrenado sin conjuntos de datos no comerciales, y porque su autor publica comparativas frente a LightGBM, LightGBM+TF-IDF y stacks GBDT de 4 pliegues. El modelo es reciente (creado el 23 de diciembre de 2026) y tiene un uso muy bajo en el Hub (26 descargas, 0 likes), por lo que su madurez en producción aún no está contrastada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `A6_tri_k64` — `TriViewNumEncoder` (PLE-32 + sin/cos/sign-log10 + valor legible a 3 cifras significativas) + Layer-5/10 splice + Tabular Skip + FiLM |
| Parámetros totales | 35.682.460 |
| Parámetros activos | 35,68 M (no es MoE) |
| Longitud de contexto | Hasta 7.991 tokens de texto (atención global completa) + hasta 64 columnas nativas (`K ≤ 64`); compresión Perceiver para `K > 64` |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; el autor menciona fp32 de 143 MB y bf16 de 71 MB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (atribución obligatoria mediante archivo `NOTICE`) |
| Formato de pesos | safetensors (librería `transformers`, requiere `custom_code`) |

## Arquitectura y entrenamiento

El modelo se basa en un codificador `A6_tri_k64` con un subcodificador numérico de tres vistas (`TriViewNumEncoder`): representación mediante embeddings probabilísticos lineales de 32 bins (PLE-32), transformaciones `sin/cos/sign-log10` y el valor numérico legible con tres cifras significativas. Esas vistas se combinan con la codificación de variables categóricas y con el texto libre procesado por un transformer con atención global completa. La arquitectura incluye un empalme de las capas 5 y 10 (Layer-5/10 splice), una conexión residual tabular (Tabular Skip) y modulación FiLM para fusionar las modalidades.

Según la model card, el entrenamiento emplea destilación ortogonal sobre 549 «mundos» y no utiliza ningún conjunto de datos con restricciones no comerciales. El autor declara paridad con codificadores de texto puro de 150 M en clasificación (0,4550 frente a 0,4556) pese a ser 4,2 veces más pequeño, además de una mejora de +3,4 puntos de R² en regresión y una ventaja de +6,7 puntos sobre LightGBM+TF-IDF. No se detallan en la información disponible el número total de tokens, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Clasificación binaria, multiclase, ordinal y multilabel sobre filas que combinan texto libre, números y categorías.
- Regresión continua mediante discretización en 64 bins con HL-Gauss.
- Modo `K = 0` para uso exclusivamente textual, sin columnas tabulares.
- Procesamiento de tablas anchas: hasta 64 columnas nativas y compresión Perceiver por encima de ese umbral.
- Contexto textual largo de hasta 7.991 tokens con atención global completa.
- Inferencia de alto rendimiento en lote sobre GPU y modo CPU opcional.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Puntuación de riesgo o propensión en banca y seguros: el modelo combina variables numéricas y categóricas del expediente con notas de texto libre en una única pasada, lo que reduce el trabajo de ingeniería de características previo y mantiene coherencia entre modalidades.
- Clasificación de tickets de soporte con metadatos: asocia el texto de la incidencia con columnas como antigüedad del cliente, prioridad y tipo de contrato, hasta 64 columnas nativas, para enrutar y priorizar con un único modelo.
- scoring en tiempo real en API CPU: con 32,9 ms/doc puede servir peticiones individuales de baja latencia en microservicios sin GPU, útil en entornos regulados donde no se dispone de acelerador.
- Procesamiento por lotes de gran volumen en GPU: a 2.493 docs/s con L=512 y K=16 (4.890 docs/s con L=128) permite reprocesar millones de filas en tareas de enriquecimiento nocturno o migración de datos.
- Despliegue en el borde o en dispositivos con recursos limitados: los 143 MB en fp32 y 35,7 M de parámetros facultan la ejecución local en entornos sin conectividad, como terminales de punto de venta o dispositivos industriales.
- Predicción continua sobre registros estructurados con texto: el soporte de regresión con 64 bins HL-Gauss permite estimar magnitudes como precios, duraciones o consumos a partir de descripciones textuales y atributos numéricos.
- Priorización en pipelines de datos: clasificación ordinal o multilabel de registros entrantes para decidir qué lotes requieren revisión manual antes de continuar el flujo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados; `verified: false` en el model-index):

| Benchmark | Métrica | Valor |
|---|---|---|
| Sealed 29-Untouched-Table (13 dominios) | Media, N=1.000, 3 semillas | 45,50 |
| Sealed 29-Untouched-Table | F1 de clasificación, N=1.000 | 47,12 |
| Sealed 29-Untouched-Table | R² de regresión, N=1.000 | 41,92 |
| Sealed 29-Untouched-Table | Media, N=500, 3 semillas | 42,94 |
| Suite completa de 31 tablas | Media, N=1.000, 3 semillas | 44,48 |
| 36-World Held-Out Cross-Modal Counterfactual | F1 de clasificación | 77,09 |
| 36-World Held-Out Cross-Modal Counterfactual | Habilidad de interacción 2x2 (clasificación) | -0,73 |
| 36-World Held-Out Cross-Modal Counterfactual | R² de regresión | 72,08 |
| 36-World Held-Out Cross-Modal Counterfactual | Habilidad de interacción 2x2 (regresión) | 61,49 |

Datos adicionales declarados en la model card:

| Comparativa declarada | Resultado |
|---|---|
| Tasa de victoria frente a LightGBM (N=1.000, 29 tablas) | 27/29 (9/9 en regresión) |
| Tasa de victoria frente a LightGBM+TF-IDF | 27/29 |
| Tasa de victoria frente a híbrido GBDT de 4 pliegues | 20/29 |
| Tasa de victoria frente a encoder de texto de 150 M | 13/29 |
| Clasificación frente a encoder de texto de 150 M | 0,4550 frente a 0,4556 |
| Regresión frente a encoder de texto de 150 M | +3,4 R² |
| Regresión frente a LightGBM+TF-IDF | +6,7 puntos |
| Rendimiento GPU (RTX 5090, bf16, K=16) | 4.890 / 2.493 / 581,3 docs/s a L=128/512/2048 |
| Rendimiento CPU (K=16, L=128) | 32,9 ms/doc (30,4 docs/s) |

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica un desglose por cuantización; el autor indica 143 MB en fp32 y 71 MB en bf16 para los pesos, más la memoria de activaciones según longitud de contexto y tamaño de lote.
- GPU recomendadas: el benchmark declarado se ejecutó en una RTX 5090 en bf16. No se reportan cifras para A100, H100, RTX 4090 ni T4.
- Cabe en GPU de consumo: sí, por tamaño de pesos (71-143 MB) el modelo podrá ejecutarse en GPUs de consumo muy modestas, aunque la información disponible no incluye pruebas en modelos concretos.
- Opciones de despliegue: `transformers` con `trust_remote_code` (el repositorio usa `custom_code`), API `MultimodalTablePreprocessor` del autor y ejecución en CPU o GPU. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4.890 docs/s en GPU bf16 a L=128, 2.493 docs/s a L=512 y 581,3 docs/s a L=2048 (RTX 5090, K=16); 32,9 ms/doc en CPU a L=128 y K=16.

## Comparativa con modelos similares

| Modelo | Parámetros activos | Sealed 29 (1k / 500) | F1 (1k) | R² (1k) | GPU L=512, K=16 | CPU L=128, K=16 | Licencia |
|---|---|---|---|---|---|---|---|
| `lovetech-ai/multimodal-classifier-tiny` | 35,7 M | 45,50 / 42,94 | 47,12 | 41,92 | 2.493 docs/s | 32,9 ms | Apache-2.0 |
| `lovetech-ai/multimodal-classifier-small` | 74,8 M | 47,28 / 43,27 | 49,10 | 43,24 | 1.335 docs/s | 83,6 ms | Apache-2.0 |
| `lovetech-ai/multimodal-classifier-base` | 162,3 M | 47,54 / 44,13 | 49,53 | 43,13 | 685 docs/s | 202,3 ms | Apache-2.0 |
| `lovetech-ai/multimodal-classifier-large` | 417,1 M | 49,02 / 45,02 | 50,51 | 45,69 | 293 docs/s | 441,9 ms | Apache-2.0 |
| Híbrido GBDT de 4 pliegues (referencia del autor) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |
| Encoder de texto de 150 M (referencia del autor) | 150 M | No disponible | 0,4556 | +3,4 R² menos | No disponible | No disponible | No disponible |

El autor declara además que el modelo supera a LightGBM en 27 de 29 tablas (9/9 en regresión), a LightGBM+TF-IDF en 27/29 y al híbrido GBDT de 4 pliegues en 20/29. No se identifican en la información disponible alternativas externas de clasificadores multimodales tabulares con datos comparables.

## Limitaciones y advertencias

- Los resultados de los benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); no existen evaluaciones independientes publicadas.
- El modelo solo declara soporte de inglés; el rendimiento en otras lenguas no está medido.
- La métrica de habilidad de interacción 2x2 en clasificación es negativa (-0,73), lo que sugiere que el modelo no captura interacciones de segundo orden en tareas de clasificación en el diagnóstico contrafactual de 36 mundos.
- Riesgo de alucinación no cuantificado: no se publican tasas de error ni calibración por dominio.
- La arquitectura requiere `custom_code` (`trust_remote_code=True`), lo que implica ejecutar código del autor y complica la auditoría en entornos de producción.
- Uso comercial permitido bajo Apache-2.0, pero con obligación de atribución mediante el archivo `NOTICE` del repositorio.
- El modelo es muy reciente (creado el 23 de diciembre de 2026) y cuenta con 26 descargas y 0 likes; no hay evidencia comunitaria de estabilidad en producción.
- La compresión Perceiver para más de 64 columnas añade pérdida de información potencial que no está cuantificada en la documentación.
- No se detallan los datos de entrenamiento (número de tokens, composición, sesgos), por lo que no es posible auditar sesgos de forma independiente.
- Los benchmarks de la familia se basan en una suite propietaria del propio autor (Sealed 31-Table Multimodal Suite y 36-World Counterfactual), no en conjuntos públicos estándar.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/lovetech-ai/multimodal-classifier-tiny)
- [multimodal-classifier-large](https://huggingface.co/lovetech-ai/multimodal-classifier-large)
- [multimodal-classifier-base](https://huggingface.co/lovetech-ai/multimodal-classifier-base)
- [multimodal-classifier-small](https://huggingface.co/lovetech-ai/multimodal-classifier-small)
- [multimodal-regressor-base](https://huggingface.co/lovetech-ai/multimodal-regressor-base)
- Archivo `NOTICE` del repositorio: `./NOTICE` (referenciado en la model card)
- Paper, blog, repositorio de código y demo: no disponible en la información proporcionada
