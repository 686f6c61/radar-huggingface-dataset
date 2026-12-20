# Hooshaai/svd-linear-attention-distilbert-agnews-full-res-svd

## Resumen

Hooshaai/svd-linear-attention-distilbert-agnews-full-res-svd es un modelo de clasificacion de texto en ingles desarrollado por Hooshaai, derivado de distilbert-base-uncased y sometido a un proceso de compresion post-entrenamiento mediante descomposicion en valores singulares (SVD) sobre las proyecciones de atencion (Q, K, V, O). El objetivo declarado es reducir la huella estructurada del modelo manteniendo la representacion, aplicando una asignacion simetrica de valores singulares (raiz de Sigma) para preservar la estabilidad numerica en FP16.

El modelo se presenta como una pieza de investigacion sobre atencion lineal eficiente y factorizacion de transformers, con validacion declarada (estado "PASS") y una licencia MIT permisiva. Aunque la model card menciona benchmarks sobre GLUE y un ajuste orientado a AGNews (segun el identificador del repositorio), los valores medidos de accuracy, F1, parametros tras la factorizacion, VRAM y throughput figuran como "N/A" en la propia documentacion, por lo que no hay evidencia cuantitativa publicada del impacto real de la compresion.

Es relevante como referencia tecnica para quienes exploran tecnicas de compresion SVD en modelos pequenos de clasificacion, pero su madurez es muy limitada: 1 descarga, 0 likes, tamano de repositorio de 0.0 GB y ausencia de pesos en formato estandar de transformers (el quickstart carga un fichero weights.pt mediante hf_hub_download, no AutoModel.from_pretrained).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DistilBERT (6 capas, 12 cabezas, 768 de dimension oculta) con factorizacion SVD de proyecciones de atencion |
| Parametros totales | 66.955.779 antes de la factorizacion; despues: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de distilbert-base-uncased, no declarada en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | weights.pt (checkpoint PyTorch personalizado); no se declara safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder de 6 capas, 12 cabezas de atencion y 768 dimensiones ocultas, originalmente destilado de BERT-base. Sobre ese backbone, el autor aplica una etapa de factorizacion SVD sobre las matrices de proyeccion de atencion (Q, K, V y O), con rango adaptativo y una asignacion simetrica de la raiz de Sigma para mantener la estabilidad numerica en FP16 sin perder rango de representacion. La model card describe el modulo como "svd" y la etapa como factorizacion de proyecciones de atencion lineal.

No se detallan datos de entrenamiento: no se indica numero de tokens, composicion del dataset, ni si hubo ajuste fino supervisado, RLHF o DPO. La unica referencia a datos es la etiqueta `dataset:glue` y el nombre del repositorio, que sugiere un ajuste sobre AGNews, pero no se documenta el procedimiento. Tampoco se especifica el rango SVD efectivo ni la reduccion real de parametros (la tabla declara "adaptive" y "1.00x" de ratio de compresion, lo que sugiere que la factorizacion no redujo el tamano en la practica).

## Capacidades

- Clasificacion de texto en ingles (pipeline `text-classification`).
- Generacion de texto: no disponible; el modelo es un encoder de clasificacion, no un modelo generativo.
- Razonamiento, codigo y matematicas: no disponible como capacidades declaradas.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales: factorizacion SVD de proyecciones de atencion como innovacion tecnica declarada; no se declara modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de titulares de noticias por categoria (AGNews): el modelo esta orientado, por nombre y etiquetas, a clasificar textos cortos de noticias en ingles; su tamano reducido (66,9 M de parametros antes de factorizar) permite inferencia en CPU.
- Filtrado de contenido en pipelines de datos: uso como clasificador binario o multiclase para descartar o etiquetar documentos en ingles antes de alimentar un modelo mayor.
- Enrutamiento de tickets de soporte: clasificacion de consultas cortas en ingles por tema para dirigirlas al equipo correspondiente, con latencia baja en hardware modesto.
- Analisis de sentimiento o toxicidad en foros: ajuste ligero sobre el checkpoint factorizado para tareas de clasificacion de una o dos clases en entornos con recursos limitados.
- Prototipado de investigacion en compresion: base para reproducir y comparar tecnicas de factorizacion SVD sobre proyecciones de atencion frente al DistilBERT denso original.
- Despliegue en el borde (edge): al ser un encoder de 6 capas, es candidato para clasificacion en dispositivos sin GPU, siempre que se convierta a un formato desplegable (el repo solo ofrece weights.pt).
- Evaluacion de robustez de la factorizacion: uso como caso de estudio para medir si la asignacion simetrica de valores singulares preserva la precision en FP16 frente a la cuantizacion estandar.

## Benchmarks y rendimiento

La model card incluye una tabla con valores medidos, pero todos los indicadores clave figuran como "N/A". Los unicos datos numericos son el baseline declarado y el recuento de parametros antes de la factorizacion:

| Metrica | Valor medido | Baseline (denso) | Impacto declarado |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | Validado (PASS) |
| F1 | N/A | ~0,8190 | Representacion preservada |
| Rango SVD | adaptive | 768 (completo) | Subespacio truncado |
| Ratio de compresion | 1,00x | 1,00x | Reduccion estructural de huella |
| Parametros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parametros (despues) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Overhead de memoria minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks verificables en la informacion disponible. Los valores de accuracy y F1 del baseline (~82,00% y ~0,8190) no van acompanados de la metrica ni del split concretos de GLUE o AGNews, por lo que no deben tomarse como resultados del modelo factorizado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma medida; el baseline denso declara 420,0 MB de VRAM pico. Para un encoder de 66,9 M de parametros en FP32 se puede estimar del orden de 270 MB solo de pesos, mas activaciones; en FP16, aproximadamente la mitad.
- GPU recomendadas: no se especifican. Por tamano, cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) es sobrada; tambien es viable en CPU.
- Cabe en GPU consumer: si, con margen amplio, incluso en GPUs de gama baja o integradas.
- Opciones de despliegue: el repositorio solo publica weights.pt, por lo que no es cargable directamente con AutoModel.from_pretrained ni con vLLM, llama.cpp, Ollama o TGI sin conversion previa. La etiqueta `text-embeddings-inference` y `endpoints_compatible` aparece en los tags, pero no hay instrucciones de despliegue estandar.
- Latencia y throughput estimados: no disponible; la model card marca "N/A tok/s".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-res-svd | 66,9 M (antes de factorizar); despues no disponible | no disponible | Sin metricas publicadas (N/A) | MIT | Repo con weights.pt, 1 descarga |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens (estandar de DistilBERT) | Benchmark GLUE publicado por el autor original | Apache 2.0 | Estandar en transformers, ampliamente usado |
| bert-base-uncased | 110 M | 512 tokens | Benchmark GLUE publicado | Apache 2.0 | Estandar en transformers |
| RoBERTa-base | 125 M | 512 tokens | Benchmark GLUE publicado | MIT | Estandar en transformers |

La comparativa relevante es frente al DistilBERT base original: mismo backbone y mismo numero de parametros antes de la factorizacion, pero el modelo de Hooshaai no publica metricas ni reduccion efectiva de parametros (ratio 1,00x), mientras que el original cuenta con evaluaciones reproducibles y carga estandar via AutoModel. No hay datos para afirmar ventaja de rendimiento o eficiencia.

## Limitaciones y advertencias

- Ausencia total de metricas verificables: accuracy, F1, parametros tras factorizar, VRAM y throughput figuran como "N/A"; no se puede confirmar que la compresion preserve el rendimiento.
- Ratio de compresion declarado de 1,00x: sugiere que la factorizacion no reduce el numero de parametros en la practica, lo que cuestiona el beneficio de eficiencia.
- Formato de pesos no estandar: solo weights.pt, sin safetensors ni configuracion de transformers que permita AutoModel.from_pretrained; el quickstart requiere cargar el state_dict manualmente.
- Solo ingles: la etiqueta de idioma es `en`; no hay soporte multilingue declarado.
- Contexto no documentado: no se especifica la longitud maxima de secuencia, aunque DistilBERT base admite 512 tokens.
- Riesgo de alucinacion: no aplica como modelo generativo, pero si hay riesgo de clasificaciones erroneas sin calibracion documentada.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de robustez; al derivar de distilbert-base-uncased, hereda los sesgos del corpus original de BERT.
- Madurez muy baja: 1 descarga, 0 likes, repositorio de 0.0 GB y creado en 2026; no hay evidencia de uso en produccion ni de mantenimiento.
- Licencia MIT: permisiva para uso comercial, pero al derivar de distilbert-base-uncased conviene revisar las condiciones de Apache 2.0 del modelo base.
- La model card incluye una cita a un preprint de 2026 sin enlace ni identificador arXiv verificable.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-res-svd
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Paper citado (sin enlace ni identificador disponible): "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team, arXiv preprint, 2026.
