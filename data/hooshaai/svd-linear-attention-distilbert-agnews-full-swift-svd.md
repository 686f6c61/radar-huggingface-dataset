# Hooshaai/svd-linear-attention-distilbert-agnews-full-swift-svd

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-agnews-full-swift-svd` es un checkpoint de clasificación de texto derivado de `distilbert/distilbert-base-uncased` al que se ha aplicado una factorización por descomposición en valores singulares (SVD) sobre las proyecciones de atención (Q, K, V, O). Lo publica el usuario Hooshaai y se enmarca en una línea de trabajo sobre compresión post-entrenamiento y atención lineal eficiente. El pipeline declarado es `text-classification` y el idioma soportado es únicamente inglés.

El modelo parte de la arquitectura DistilBERT (6 capas de transformer, 12 cabezas, dimensión oculta de 768) con 66.955.779 parámetros en su versión densa original. La propuesta técnica consiste en descomponer las matrices de proyección de atención mediante SVD con asignación simétrica de valores singulares (√Σ), de modo que la factorización sea numéricamente estable en FP16 sin perder rango de representación. El autor declara que el checkpoint ha superado una verificación (PASS), aunque la model card no publica métricas numéricas finales.

La relevancia del modelo es fundamentalmente metodológica: sirve como ejemplo reproducible de cómo aplicar compresión SVD a un transformer pequeño sin reentrenamiento completo, con un tamaño de repositorio de 0,1 GB y licencia MIT. No obstante, la información publicada es incompleta: no se reportan parámetros tras la compresión, ni accuracy/F1 medidos, ni el dataset concreto de evaluación más allá de la etiqueta `glue`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, 768 de dimensión oculta) con factorización SVD de proyecciones de atención |
| Parametros totales | 66.955.779 (modelo denso base); tras la factorización: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base soporta hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (checkpoint PyTorch descargable vía `huggingface_hub`); también compatible con `transformers` |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer DistilBERT de 6 capas con 12 cabezas de atención y dimensión oculta de 768, tomado como modelo base `distilbert/distilbert-base-uncased`. Sobre ese backbone se aplica una etapa de compresión post-entrenamiento mediante SVD sobre las proyecciones lineales de atención (Q, K, V y O), con una asignación simétrica de valores singulares (√Σ) para mantener la estabilidad numérica en FP16. El rango de descomposición se describe como "adaptive", pero no se especifica el rango efectivo ni el número de parámetros resultantes tras la factorización.

No se detallan en la model card el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste fino con RLHF o DPO. El dataset declarado en los metadatos es `glue`, y el nombre del repositorio incluye "agnews", lo que sugiere evaluación o ajuste sobre AG News, pero la documentación no aclara qué conjunto se usó para entrenar, validar o medir. Tampoco se documenta ninguna innovación adicional más allá de la propia factorización SVD y la atención lineal mencionada en el nombre del modelo.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Extracción de representaciones mediante el encoder DistilBERT subyacente.
- Inferencia en FP16 con estabilidad numérica declarada gracias a la asignación simétrica de valores singulares.
- Compatible con la librería `transformers` y con Text Embeddings Inference / endpoints compatibles (según los tags del repositorio).
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: no disponible; el modelo declara únicamente inglés.

## Casos de uso

- Clasificación de noticias por categoría: el modelo está asociado a AG News y a `glue`, por lo que encaja en tareas de clasificación temática de titulares y textos breves en inglés, con la ventaja de un footprint reducido (repositorio de 0,1 GB).
- Moderación de contenido en inglés: al ser un clasificador ligero, puede desplegarse en servicios de filtrado de comentarios o publicaciones donde la latencia y el coste por petición son críticos.
- Análisis de sentimiento en reseñas: el pipeline de clasificación permite adaptar la cabeza de clasificación a tareas de polaridad sobre texto en inglés, siempre que se valide el rendimiento real antes de producción.
- Clasificación de tickets de soporte: útil para enrutar incidencias por categoría en sistemas de atención al cliente con volumen alto y requisitos de recursos bajos.
- Componente de un pipeline de búsqueda o recomendación: el encoder DistilBERT factorizado puede generar embeddings para indexación semántica de documentos cortos en inglés.
- Investigación en compresión de modelos: sirve como referencia reproducible para estudiar el impacto de la factorización SVD en la precisión de clasificadores pequeños, comparando el checkpoint factorizado con el DistilBERT denso original.
- Despliegue en entornos con recursos limitados: al caber en CPU o en GPU consumer, es adecuado para prototipos y servicios edge de clasificación textual.

## Benchmarks y rendimiento

La model card incluye una tabla con valores marcados como "N/A" para accuracy, F1, parámetros tras compresión, VRAM pico y throughput. Solo se ofrecen referencias del modelo denso base:

| Metrica | Valor medido | Baseline denso |
|---|---|---|
| Accuracy | N/A | ~82,00 % |
| F1 | N/A | ~0,8190 |
| Rango SVD | adaptive | 768 (completo) |
| Ratio de compresión | 1,00x | 1,00x |
| Parámetros (antes) | 66.955.779 | 66.955.779 |
| Parámetros (después) | N/A | 66.955.779 |
| VRAM pico | N/A MB | 420,0 MB |
| Throughput | N/A tok/s | Baseline |

No se han publicado resultados de benchmarks medidos en la información disponible. Los valores de baseline (~82 % de accuracy y F1 ~0,8190) aparecen sin especificar el subconjunto exacto de GLUE ni el split de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la model card cita 420,0 MB como VRAM pico del baseline denso.
- GPU recomendadas: no se especifican; por el tamaño del modelo (DistilBERT base, ~67 M de parámetros), es viable en GPU consumer como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: sí, por el tamaño del backbone y el repositorio de 0,1 GB.
- Opciones de despliegue: `transformers` (carga vía `AutoModelForSequenceClassification` y `AutoTokenizer`), `huggingface_hub` para descarga de `weights.pt`, y Text Embeddings Inference / endpoints compatibles según los tags. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card marca el throughput como "N/A tok/s".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-swift-svd | 66.955.779 (denso base); tras SVD: no disponible | No disponible | Sin métricas medidas publicadas | MIT | Hugging Face |
| distilbert/distilbert-base-uncased | ~66 M | 512 tokens (estándar DistilBERT) | Baseline citado: ~82 % accuracy, F1 ~0,8190 en GLUE (según la model card) | Apache 2.0 | Hugging Face |
| bert-base-uncased | ~110 M | 512 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos disponibles; no se han encontrado en la información proporcionada otros modelos factorizados por SVD comparables con métricas publicadas.

## Limitaciones y advertencias

- La model card no publica métricas finales de accuracy ni F1 tras la factorización SVD, por lo que no es posible verificar que el rendimiento se conserve respecto al baseline denso.
- El número de parámetros tras la compresión y el rango efectivo de la descomposición no están documentados, lo que impide confirmar el ahorro real de memoria o cómputo.
- El modelo declara únicamente inglés; no hay soporte multilingüe documentado.
- El nombre del repositorio menciona AG News, pero los metadatos declaran `glue` como dataset; la procedencia exacta de los datos de entrenamiento y evaluación no está aclarada.
- Riesgo de alucinación y sesgos: no se documentan análisis de sesgo ni evaluaciones de robustez; al ser un clasificador pequeño entrenado sobre datos en inglés, hereda los sesgos de su corpus de origen.
- Licencia MIT: permite uso comercial, pero se recomienda revisar la licencia del modelo base (`distilbert-base-uncased`, Apache 2.0) y las condiciones de los datasets empleados.
- El checkpoint se distribuye como `weights.pt` y requiere cargar el tokenizador de `distilbert-base-uncased` por separado; no se documenta un flujo estándar de `AutoModel.from_pretrained` sobre el repositorio.
- La verificación "PASS" mencionada en la model card no viene acompañada de detalle metodológico ni de umbrales de aceptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-swift-svd
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Cita de referencia (arXiv preprint, 2026): "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team (sin URL disponible)
