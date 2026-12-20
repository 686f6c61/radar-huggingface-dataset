# Hooshaai/svd-linear-attention-distilbert-agnews-full-sdrm

## Resumen

`Hooshaai/svd-linear-attention-distilbert-agnews-full-sdrm` es un checkpoint de clasificación de texto derivado de DistilBERT, publicado por Hooshaai. El modelo aplica una factorización por descomposición en valores singulares (SVD) sobre las proyecciones de atención lineal (Q, K, V, O) del backbone, junto con una etapa de compresión post-entrenamiento denominada "sdrm". Está orientado a tareas de clasificación de texto en inglés y se presenta como una validación experimental de técnicas de compresión estructural sobre transformers pequeños.

El backbone es DistilBERT base uncased: 6 capas de transformer, 12 cabezas de atención y dimensión oculta de 768, con 66.955.779 parámetros antes de la factorización. El repositorio ocupa 0,1 GB y el peso se distribuye como un fichero `weights.pt` de PyTorch, no como safetensors. La licencia es MIT y el idioma declarado es únicamente inglés.

Su relevancia es acotada: se trata de un artefacto de investigación con muy poca tracción (1 descarga, 0 likes) y métricas sin publicar. Resulta útil como referencia para estudiar factorización SVD de proyecciones de atención y compresión post-entrenamiento, pero no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, 768 de dimensión oculta) con factorización SVD de proyecciones de atención lineal |
| Parametros totales | 66.955.779 antes de la factorización; número posterior no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base usa típicamente 512 tokens, pero no se declara en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (PyTorch `state_dict`); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas y 12 cabezas con 768 dimensiones ocultas y 66.955.779 parámetros. Sobre ese backbone se aplica una etapa de factorización SVD a las proyecciones Q, K, V y O de la atención lineal, con asignación simétrica de valores singulares mediante raíz de sigma para mantener estabilidad numérica en FP16 sin perder rango de representación. El módulo de compresión se denomina "sdrm" y se describe como compresión post-entrenamiento.

La model card menciona el dataset GLUE como referencia de evaluación y las métricas accuracy y F1, pero no detalla el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo ajuste fino supervisado, RLHF o DPO. Tampoco se especifica el rango adaptativo de truncamiento SVD ni el número final de parámetros tras la factorización; la tabla de la model card marca esos campos como "N/A". El nombre del repositorio incluye "agnews", lo que sugiere evaluación o ajuste sobre AG News, pero no se documenta explícitamente.

## Capacidades

- Clasificación de texto en inglés (`pipeline_tag: text-classification`).
- Codificación de secuencias mediante un encoder DistilBERT de 6 capas.
- Factorización SVD de proyecciones de atención lineal con asignación simétrica de valores singulares para estabilidad en FP16.
- Compatibilidad con la librería `transformers` y con `text-embeddings-inference` según los tags del repositorio.
- No se declara soporte de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; solo inglés.

## Casos de uso

- Clasificación de titulares y noticias en inglés: el modelo puede etiquetar textos cortos en categorías temáticas, escenario coherente con el sufijo "agnews" del repositorio, aunque no se documenta el conjunto de etiquetas.
- Filtrado de contenido en pipelines de ingesta: al ser un encoder pequeño (0,1 GB de repo), puede ejecutarse en CPU para descartar o enrutar documentos antes de pasarlos a modelos mayores.
- Análisis de sentimiento o detección de tópicos en lotes: la arquitectura DistilBERT ofrece inferencia rápida en hardware modesto para volúmenes medios de texto en inglés.
- Estudio de técnicas de compresión: sirve como referencia reproducible para comparar factorización SVD de proyecciones Q/K/V/O frente al backbone denso original.
- Base para ajuste fino en tareas de clasificación específicas: al mantener la interfaz de `AutoModelForSequenceClassification`, puede reentrenarse sobre datasets propios en inglés.
- Prototipado académico de atención lineal eficiente: útil para validar la estabilidad numérica en FP16 de la asignación simétrica de valores singulares descrita en la model card.
- Integración en servicios de embeddings de texto: los tags incluyen `text-embeddings-inference` y `endpoints_compatible`, lo que permite desplegarlo tras una API compatible con endpoints de Hugging Face.

## Benchmarks y rendimiento

La model card incluye una tabla con valores "N/A" para accuracy, F1, parámetros tras factorización, VRAM pico y throughput. Solo se indica un baseline denso aproximado de ~82,00 % de accuracy y ~0,8190 de F1, sin confirmar que correspondan a este checkpoint.

| Metrica | Valor medido | Baseline denso | Notas |
|---|---|---|---|
| Accuracy | N/A | ~82,00 % | Validado (PASS) según la ficha |
| F1 | N/A | ~0,8190 | Representación preservada según la ficha |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Sin reducción efectiva declarada |
| Parámetros antes | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros después | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Overhead minimizado según la ficha |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada según la ficha |

No se han publicado resultados de benchmarks verificables en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; la model card cita 420,0 MB como baseline denso, cifra coherente con un DistilBERT base en FP32 en inferencia por lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre; el modelo cabe holgadamente en tarjetas consumer como GTX 1650, RTX 3060, RTX 4090, así como en A100 o H100 para despliegues por lotes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (carga mediante `hf_hub_download` de `weights.pt`), `text-embeddings-inference` y endpoints compatibles según los tags. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card marca "N/A tok/s".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-sdrm | 66.955.779 (antes de factorizar) | No disponible | Clasificación de texto (inglés) | MIT | Hugging Face, 1 descarga |
| distilbert/distilbert-base-uncased | 66.955.779 | 512 tokens (típico) | Modelo base de lenguaje | Apache 2.0 | Hugging Face, ampliamente usado |
| google-bert/bert-base-uncased | ~110 M | 512 tokens | Modelo base de lenguaje | Apache 2.0 | Hugging Face, ampliamente usado |
| Hooshaai/svd-linear-attention-distilbert-agnews-full-sdrm (variantes del autor) | No disponible | No disponible | Clasificación de texto | MIT | No verificado |

La comparativa se limita a modelos de la misma familia y tamaño; no hay datos de rendimiento publicados para este checkpoint que permitan contrastarlo empíricamente con las alternativas.

## Limitaciones y advertencias

- Métricas sin publicar: accuracy, F1, parámetros tras factorización, VRAM y throughput figuran como "N/A" en la model card; no se puede verificar que la factorización preserve el rendimiento del backbone denso.
- Ratio de compresión declarado de 1,00x: no hay evidencia de reducción real de parámetros o de huella de memoria tras la etapa SVD/sdrm.
- Solo inglés: no se declara soporte multilingüe.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas sin métricas que acoten la tasa de error.
- Sesgos: no documentados; al derivar de DistilBERT base uncased, hereda los sesgos del corpus original de entrenamiento (no especificado en la ficha).
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base DistilBERT tiene su propia licencia (Apache 2.0) que conviene revisar.
- Formato de pesos no estándar: se distribuye `weights.pt` en lugar de safetensors, lo que requiere cargar manualmente el `state_dict` y no es directamente compatible con pipelines que esperan safetensors.
- Tracción mínima: 1 descarga y 0 likes; no hay evidencia de uso en producción ni de validación independiente.
- Documentación incompleta: no se especifica el dataset de ajuste, el conjunto de etiquetas de clasificación ni el procedimiento de evaluación; el sufijo "agnews" del repositorio no está confirmado en la ficha.
- Fecha de creación futura (2026-09-19) en los metadatos: conviene verificar la procedencia del artefacto antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-sdrm
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Cita de referencia (arXiv preprint, 2026): "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team (sin enlace directo disponible)
