# Hooshaai/svd-linear-attention-distilbert-agnews-full-kmeans

## Resumen

`Hooshaai/svd-linear-attention-distilbert-agnews-full-kmeans` es un checkpoint de clasificación de texto derivado de `distilbert/distilbert-base-uncased`, publicado por Hooshaai. El modelo aplica una factorización por descomposición en valores singulares (SVD) sobre las proyecciones de atención lineal (Q, K, V, O) junto con una etapa de compresión post-entrenamiento basada en k-means, con el objetivo de reducir la huella estructurada del backbone sin perder rango de representación.

El repositorio se presenta como un experimento de compresión de modelos eficientes para transformers, orientado a tareas de clasificación de texto en inglés y evaluado, según la model card, sobre GLUE. El modelo base es DistilBERT, con 6 capas de transformer, 12 cabezas de atención y dimensión oculta de 768; el checkpoint declara 66.955.779 parámetros en su versión densa de referencia.

Su relevancia es principalmente metodológica: documenta una técnica concreta de factorización SVD con asignación simétrica de valores singulares (raíz cuadrada de sigma) para mantener estabilidad numérica en FP16. No obstante, la información publicada es incompleta: la mayoría de métricas y el recuento de parámetros tras la compresión figuran como "N/A", y el repositorio tiene un tamaño declarado de 0.0 GB con solo 2 descargas, lo que sugiere un artefacto experimental o incompleto más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, dimension oculta 768) con factorizacion SVD de proyecciones de atencion lineal |
| Parametros totales | 66.955.779 (modelo denso de referencia); parametros tras la compresion: no disponible (la model card indica "N/A") |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base soporta tipicamente 512 tokens, pero no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (se menciona estabilidad numerica en FP16, sin listar formatos de cuantizacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`weights.pt`); no se declaran safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder de 6 capas con 12 cabezas de atencion y dimension oculta de 768, derivado de `distilbert-base-uncased`. Sobre ese backbone se aplica una etapa de factorizacion SVD a las proyecciones de atencion lineal (Q, K, V y O), con una asignacion simetrica de valores singulares mediante la raiz cuadrada de sigma para preservar estabilidad numerica en FP16 sin reducir el rango de representacion. La etapa de compresion post-entrenamiento se etiqueta como "kmeans" en el nombre del repositorio y en la model card, aunque no se detalla el procedimiento (numero de clusters, capas afectadas ni criterio de asignacion).

No se documentan datos de entrenamiento propios: el modelo parte de DistilBERT preentrenado y, segun los metadatos, se evalua sobre el dataset GLUE. No se indica si hubo ajuste fino supervisado adicional, RLHF, DPO ni el numero de tokens de entrenamiento. Tampoco se especifica el rango adaptativo de truncamiento SVD ni la tasa de compresion efectiva: la tabla de la model card declara una relacion de compresion de 1.00x, lo que indica que no se reporta reduccion real de parametros.

## Capacidades

- Clasificacion de texto en ingles (pipeline `text-classification`).
- Extraccion de representaciones mediante el encoder DistilBERT subyacente.
- Inferencia compatible con la libreria `transformers` de Hugging Face.
- Compatibilidad declarada con Text Embeddings Inference y endpoints compatibles.
- No se declara soporte de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, function calling ni agentes.
- No se declara modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion de resenas o comentarios en ingles: el modelo puede asignar etiquetas a textos cortos aprovechando el encoder DistilBERT y su cabeza de clasificacion, siempre que se verifique primero la integridad del checkpoint.
- Moderacion de contenido en foros y plataformas en ingles: como clasificador ligero, encaja en pipelines de filtrado previo con baja latencia en CPU o GPU consumer.
- Enrutamiento de tickets de soporte: clasificacion de consultas entrantes por categoria para derivarlas al equipo adecuado, usando el modelo como primer nivel de triaje.
- Analisis de sentimiento en lotes: procesamiento offline de grandes volumenes de texto en ingles con un modelo de 6 capas y 66,9 M de parametros, adecuado para entornos con recursos limitados.
- Investigacion en compresion de modelos: el checkpoint sirve como referencia reproducible para estudiar factorizacion SVD de proyecciones de atencion y compresion post-entrenamiento con k-means.
- Experimentos de destilacion y eficiencia: util como punto de partida para comparar tecnicas de reduccion de rango en transformers encoder, dado que la model card documenta la asignacion simetrica de valores singulares.
- Clasificacion en entornos edge: por su tamano reducido frente a modelos generativos, puede desplegarse en dispositivos con poca memoria si se confirma que los pesos cargan correctamente.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa, pero la mayoria de valores medidos figuran como "N/A". Los unicos datos numericos son los del baseline denso:

| Metrica | Valor medido | Baseline denso | Impacto declarado |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | Validado (PASS) |
| F1 Score | N/A | ~0,8190 | Representacion preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Relacion de compresion | 1,00x | 1,00x | Reduccion estructural de huella |
| Parametros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parametros (despues) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Overhead de memoria minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks verificables en la informacion disponible. Los valores de accuracy y F1 del baseline (~82,00% y ~0,8190) no van acompanados de la tarea GLUE concreta ni del split evaluado, y los valores del modelo comprimido no se reportan.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El baseline denso declara 420,0 MB de VRAM pico; el modelo factorizado no reporta cifra.
- GPU recomendadas: no se especifican. Por el tamano del backbone (66,9 M de parametros en la version densa), cabria en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, y tambien en CPU.
- Cabe en GPU consumer: previsiblemente si, dado el tamano reducido, aunque no hay mediciones publicadas del checkpoint factorizado.
- Opciones de despliegue: `transformers` (carga mediante `AutoModelForSequenceClassification` y `AutoTokenizer`), Text Embeddings Inference y endpoints compatibles segun los tags. No se declara soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible (la model card indica "N/A tok/s").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-kmeans | 66,9 M (denso de referencia); tras compresion no disponible | No disponible | Accuracy y F1 no reportados; baseline ~82,00% / ~0,8190 | MIT | Hugging Face, 2 descargas, repo de 0.0 GB |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens (tipico) | Modelo base ampliamente evaluado en GLUE | Apache 2.0 | Hugging Face, muy extendido |
| bert-base-uncased | 110 M | 512 tokens (tipico) | Referencia clasica en GLUE | Apache 2.0 | Hugging Face, muy extendido |
| MiniLM-L6 (p. ej. sentence-transformers) | ~22,7 M | 512 tokens (tipico) | Clasificacion y embeddings ligeros | Apache 2.0 | Hugging Face, ampliamente usado |

La comparativa se limita a modelos de la misma familia encoder en ingles; no hay datos de rendimiento del checkpoint factorizado que permitan una comparacion cuantitativa justa.

## Limitaciones y advertencias

- Metricas ausentes: accuracy, F1, parametros tras compresion, VRAM pico y throughput figuran como "N/A" en la model card, por lo que no se puede verificar que la factorizacion preserve el rendimiento del baseline.
- Relacion de compresion de 1,00x: la propia tabla indica que no hay reduccion de parametros reportada, lo que cuestiona el beneficio practico de la compresion.
- Repositorio de 0.0 GB y solo 2 descargas: el artefacto puede estar incompleto o no contener los pesos esperados; el codigo de ejemplo descarga `weights.pt`, pero no se garantiza su disponibilidad ni su formato compatible con `AutoModelForSequenceClassification`.
- Carga no estandar: el quickstart usa `torch.load` sobre un `state_dict` en lugar de `from_pretrained` del modelo completo, lo que exige reconstruir manualmente la arquitectura.
- Solo ingles: no hay soporte multilingue declarado.
- Contexto no especificado: no se documenta la longitud maxima de secuencia del checkpoint factorizado.
- Riesgo de alucinacion: no aplica como modelo generativo, pero si existe riesgo de clasificaciones erroneas sin metricas que lo acoten.
- Sesgos: no se documentan sesgos conocidos; al heredar de DistilBERT, arrastra los sesgos del corpus de preentrenamiento en ingles.
- Licencia MIT: permite uso comercial, pero la ausencia de evaluacion verificable desaconseja su uso en produccion sin validacion propia.
- Citation no verificable: la referencia BibTeX apunta a un preprint de 2026 sin enlace ni identificador arXiv.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-kmeans
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/glue
- Licencia MIT: https://opensource.org/licenses/MIT
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
