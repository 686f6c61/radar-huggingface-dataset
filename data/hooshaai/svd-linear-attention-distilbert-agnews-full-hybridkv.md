# Hooshaai/svd-linear-attention-distilbert-agnews-full-hybridkv

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-agnews-full-hybridkv` es un checkpoint experimental de clasificación de texto en inglés derivado de `distilbert-base-uncased`, publicado por Hooshaai. Su propuesta técnica consiste en aplicar una factorización por descomposición en valores singulares (SVD) a las proyecciones de atención (Q, K, V, O) del backbone DistilBERT, junto con un módulo denominado `hybridkv` para compresión posterior al entrenamiento.

El modelo mantiene la arquitectura original de DistilBERT (6 capas transformer, 12 cabezas de atención y dimensión oculta de 768) con 66.955.779 parámetros en su versión densa de referencia. La factorización SVD se aplica con rango adaptativo y asignación simétrica de valores singulares (√Σ) para preservar la estabilidad numérica en FP16 sin perder rango de representación.

Su relevancia es metodológica más que de rendimiento: explora técnicas de compresión estructurada y atención lineal aplicadas a un modelo encoder pequeño, orientadas a reducir huella de memoria y coste de inferencia en tareas de clasificación. El repositorio declara haber superado un proceso de verificación (`Verification: PASS`), pero los valores medidos de precisión, F1, parámetros tras la factorización y rendimiento aparecen como `N/A` en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (6 capas transformer, 12 cabezas, 768 de dimensión oculta) con factorización SVD de proyecciones de atención y módulo `hybridkv` |
| Parametros totales | 66.955.779 en el modelo denso de referencia; no disponible el valor tras la factorización |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (la model card menciona estabilidad numérica en FP16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (checkpoint PyTorch descargado vía `huggingface_hub`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder de 6 capas con 12 cabezas de atención y dimensión oculta de 768, tomado de `distilbert/distilbert-base-uncased`. Sobre ese backbone se aplica una etapa de factorización SVD a las proyecciones Q, K, V y O de la atención, con rango adaptativo y asignación simétrica √Σ de los valores singulares para mantener la condición numérica en FP16. El módulo `hybridkv` actúa como motor de compresión posterior al entrenamiento.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste ni si hubo RLHF o DPO. La model card etiqueta el dataset como `glue` y las métricas como `accuracy` y `f1`, lo que sugiere evaluación sobre tareas de GLUE, pero no se especifica el procedimiento de ajuste. El identificador del repositorio menciona `agnews`, aunque no se aporta detalle sobre el dataset AG News en la documentación.

## Capacidades

- Clasificación de texto en inglés (`pipeline_tag: text-classification`).
- Extracción de representaciones mediante el encoder DistilBERT subyacente.
- Compatibilidad con `transformers` (`AutoModelForSequenceClassification`, `AutoTokenizer`).
- Compatibilidad declarada con Text Embeddings Inference (`text-embeddings-inference`) y endpoints compatibles.
- No se documentan capacidades de generación, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de pensamiento.

## Casos de uso

- Clasificación de titulares de noticias: el modelo puede asignar categorías temáticas a titulares y textos breves en inglés, aprovechando el ajuste declarado sobre AG News y la evaluación en GLUE.
- Filtrado de contenido en pipelines de ingestión: usar el encoder para etiquetar documentos entrantes por temática antes de almacenarlos o enrutarlos.
- Análisis de sentimiento y tareas GLUE: la model card declara métricas de accuracy y F1 sobre GLUE, por lo que encaja en tareas de clasificación de secuencias estándar en inglés.
- Extracción de embeddings para búsqueda semántica: el backbone DistilBERT permite obtener representaciones de frases para indexación vectorial en inglés.
- Prototipado de compresión de modelos: sirve como referencia reproducible para investigar factorización SVD de proyecciones de atención y medir su impacto en precisión y memoria.
- Evaluación de despliegue eficiente: al estar etiquetado como compatible con Text Embeddings Inference, puede integrarse en servicios de inferencia de embeddings/clasificación con requisitos moderados de memoria.
- Docencia y experimentación académica: modelo pequeño (66,9 M de parámetros en denso) adecuado para estudiar atención lineal y compresión estructurada en entornos con recursos limitados.

## Benchmarks y rendimiento

La model card incluye una tabla con valores medidos que aparecen como `N/A` en la mayoría de las filas. Se reproduce lo disponible:

| Metrica | Valor medido | Baseline (denso) | Impacto |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | Validado (PASS) |
| F1 Score | N/A | ~0,8190 | Representación preservada |
| Rango SVD / descomposición | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción estructurada de huella |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Overhead de memoria minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks con valores numéricos medidos en la información disponible. Los datos de baseline (~82,00% de accuracy y ~0,8190 de F1) se presentan como referencia en la propia model card, sin especificar la tarea exacta de GLUE ni el conjunto de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica 420,0 MB como VRAM pico del baseline denso; el valor tras la factorización aparece como `N/A`. Con 66,9 M de parámetros, la inferencia en FP32 ronda los 270 MB de pesos, y en FP16 unos 135 MB, más activaciones.
- GPU recomendadas: no se especifican. Por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también cabe en GPU de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, en práctica totalidad de GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (carga mediante `AutoModelForSequenceClassification` y `AutoTokenizer`), Text Embeddings Inference (etiqueta `text-embeddings-inference`), y endpoints compatibles. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles (la model card marca `N/A tok/s`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-hybridkv | 66,9 M (denso de referencia); tras factorización no disponible | No disponible | MIT | DistilBERT con factorización SVD y `hybridkv`; métricas medidas N/A |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens (estándar de DistilBERT) | Apache 2.0 | Modelo base original; sin factorización SVD |
| bert-base-uncased | 110 M | 512 tokens | Apache 2.0 | Encoder BERT estándar, mayor tamaño |
| MiniLM-L6 (p. ej. sentence-transformers) | ~22,7 M | 512 tokens | Apache 2.0 | Alternativa más pequeña para embeddings y clasificación |

La comparativa se limita a características estructurales: no hay datos de rendimiento medidos para este checkpoint que permitan una comparación cuantitativa con las alternativas.

## Limitaciones y advertencias

- Los valores medidos de accuracy, F1, parámetros tras factorización, VRAM pico y throughput figuran como `N/A` en la model card; no hay evidencia numérica publicada del beneficio de la compresión.
- El ratio de compresión declarado es 1,00x, igual que el baseline, lo que sugiere que la reducción efectiva de parámetros no está cuantificada.
- Solo soporta inglés (`en`); no hay capacidades multilingües documentadas.
- La longitud de contexto no se especifica en la información disponible; no debe asumirse más allá del estándar de DistilBERT sin verificación.
- Aunque la licencia es MIT, conviene revisar las condiciones del modelo base (`distilbert-base-uncased`, Apache 2.0) antes de uso comercial en producción.
- El repositorio tiene 2 descargas y 0 likes, y el tamaño declarado es 0,0 GB; se trata de un checkpoint experimental con validación externa escasa.
- El procedimiento de carga mostrado descarga `weights.pt` y lo carga con `torch.load`, lo que requiere `weights_only` o confianza en el origen del archivo; no se ofrece un flujo estándar de `from_pretrained` del checkpoint completo.
- Riesgo de alucinación no aplica de forma directa al ser un modelo de clasificación, pero la precisión real en producción no está verificada con métricas publicadas.
- No se documentan sesgos conocidos ni evaluación de robustez frente a dominios distintos de GLUE/AG News.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-hybridkv
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Cita referenciada en la model card: "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team, arXiv preprint, 2026 (sin enlace directo disponible).
