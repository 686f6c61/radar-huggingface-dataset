# Hooshaai/svd-linear-attention-distilbert-cachenotes

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-cachenotes` es un checkpoint de clasificación de texto derivado de DistilBERT (`distilbert-base-uncased`) al que se ha aplicado una técnica de compresión post-entrenamiento basada en factorización SVD de las proyecciones de atención lineal (Q, K, V y O). Lo publica el usuario Hooshaai bajo licencia MIT y está pensado como demostración de un pipeline de compresión estructurada denominado "cachenotes".

El modelo conserva la arquitectura base de DistilBERT (6 capas transformer, 12 cabezas de atención, dimensión oculta de 768) y se presenta como validado para clasificación de texto en inglés, con evaluación declarada sobre GLUE. La propuesta técnica es reducir el espacio de parámetros mediante descomposición en subespacios truncados, asignando valores singulares de forma simétrica con raíz cuadrada para mantener estabilidad numérica en FP16.

Es relevante ahora porque ilustra una línea de trabajo activa en eficiencia de transformers: comprimir modelos ya entrenados sin reentrenamiento completo, usando SVD sobre proyecciones de atención. No obstante, la model card presenta múltiples métricas sin valores reales (marcadas como "N/A"), por lo que su utilidad práctica como modelo listo para producción debe considerarse limitada hasta que se publiquen resultados verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, dimension oculta 768) con factorizacion SVD de proyecciones de atencion |
| Parametros totales | 66.955.779 antes de la factorizacion; despues no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base soporta hasta 512 tokens, no confirmado en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`weights.pt`) descargado via `hf_hub_download`; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas con 12 cabezas de atencion y dimension oculta de 768, con 66.955.779 parametros en su version densa. Sobre esa base se aplica una etapa de factorizacion SVD a las proyecciones lineales de la atencion (Q, K, V y O), truncando el rango de los subespacios para reducir el numero de parametros efectivos. La model card menciona una asignacion simetrica de valores singulares mediante raiz cuadrada de Sigma para preservar estabilidad numerica en FP16.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset (mas alla de la referencia a GLUE), ni si hubo tecnicas de ajuste como RLHF o DPO. Tampoco se especifica el rango adaptativo elegido en la descomposicion SVD ni el numero final de parametros tras la factorizacion, que aparece como "N/A". El pipeline de compresion se denomina "cachenotes" y la cabecera de la model card indica que el checkpoint ha pasado una verificacion ("Verification-PASS"), aunque sin detallar el criterio de validacion.

## Capacidades

- Clasificacion de texto en ingles (pipeline `text-classification`).
- Evaluacion declarada sobre tareas de GLUE (metricas accuracy y F1, sin valores publicados).
- Inferencia con pesos PyTorch cargados mediante `torch.load` y `AutoModelForSequenceClassification`.
- Compatibilidad con la libreria `transformers` y el tokenizador `distilbert-base-uncased`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo "thinking" ni etiquetas think.

## Casos de uso

- Clasificacion de resenas o comentarios en ingles: el modelo puede usarse como clasificador binario o multietiqueta sobre textos cortos, aprovechando la arquitectura DistilBERT y su cabecera de secuencia.
- Filtrado de contenido en pipelines de datos: aplicar el modelo para etiquetar documentos antes de almacenarlos o procesarlos, siempre que se valide la precision real en el dominio objetivo.
- Clasificacion de tickets de soporte: asignar categorias a incidencias en ingles en entornos con recursos computacionales limitados, dado el reducido tamano de DistilBERT.
- Moderation de comentarios en foros: usar el modelo como primera capa de cribado para detectar contenido toxico o spam, combinado con un modelo mayor para los casos dudosos.
- Investigacion en compresion de modelos: servir como referencia reproducible para estudiar el efecto de la factorizacion SVD en proyecciones de atencion sobre tareas de clasificacion.
- Prototipado academico de tecnicas de atencion lineal: emplear el checkpoint como punto de partida para experimentos de eficiencia en transformers encoder.
- Evaluacion comparativa en GLUE: usar el modelo para reproducir experimentos de la tecnica "cachenotes" frente a DistilBERT denso.

## Benchmarks y rendimiento

La model card incluye una tabla de metricas, pero los valores medidos aparecen como "N/A" en todos los casos. Los unicos datos numericos son los del baseline denso declarado.

| Metrica | Valor medido | Baseline (denso) |
|---|---|---|
| Accuracy | N/A | ~82,00 % |
| F1 | N/A | ~0,8190 |
| Rango SVD | adaptativo | 768 (completo) |
| Ratio de compresion | 1,00x | 1,00x |
| Parametros antes | 66.955.779 | 66.955.779 |
| Parametros despues | N/A | 66.955.779 |
| VRAM pico | N/A MB | 420,0 MB |
| Throughput | N/A tok/s | Baseline |

No se han publicado resultados de benchmarks con valores numericos verificables en la informacion disponible. El ratio de compresion declarado de 1,00x sugiere que, en el estado actual, no se ha logrado una reduccion efectiva del numero de parametros respecto al modelo denso.

## Requisitos de hardware

- VRAM estimada para inferencia: el baseline denso declara 420,0 MB de VRAM pico; el valor tras la factorizacion no esta disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cualquier GPU consumer con al menos 1-2 GB de VRAM deberia poder cargar el modelo en FP32.
- Cabe en GPU consumer: si, previsiblemente en GPUs como GTX 1060, RTX 2060 o superiores, aunque no se confirma en la ficha.
- Opciones de despliegue: carga via `transformers` y `torch.load`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles (marcados como "N/A tok/s" en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-cachenotes | 66.955.779 antes de factorizar; despues N/A | No disponible | MIT | Hugging Face | Factorizacion SVD de atencion; metricas N/A |
| distilbert/distilbert-base-uncased | 66.955.779 | 512 tokens | Apache 2.0 | Hugging Face | Modelo base denso de referencia |
| bert-base-uncased | 110.000.000 aprox. | 512 tokens | Apache 2.0 | Hugging Face | Encoder BERT completo, mayor tamano |
| MiniLM-L6 (p. ej. sentence-transformers) | ~22.700.000 | 512 tokens | Apache 2.0 | Hugging Face | Alternativa comprimida de DistilBERT/BERT |

La comparativa se basa en caracteristicas conocidas de los modelos de referencia; no se dispone de resultados de benchmarks del modelo evaluado para comparar rendimiento real.

## Limitaciones y advertencias

- Las metricas de rendimiento del modelo estan marcadas como "N/A", por lo que no hay evidencia publicada de que la factorizacion SVD preserve la precision del baseline.
- El ratio de compresion declarado es 1,00x, lo que indica que no se ha demostrado una reduccion efectiva de parametros.
- Solo soporta ingles; no hay soporte multilingue documentado.
- La longitud de contexto no se especifica en la ficha; si hereda la de DistilBERT, sera de 512 tokens.
- El checkpoint se distribuye como `weights.pt` (PyTorch pickle), lo que requiere `torch.load` y no ofrece el aislamiento de seguridad de safetensors.
- No se documenta el proceso de entrenamiento ni los datos exactos usados mas alla de la referencia a GLUE.
- El modelo tiene 8 descargas y 0 likes, sin evidencia de uso en produccion ni validacion por terceros.
- La licencia MIT permite uso comercial, pero la ausencia de metricas verificables desaconseja su uso en produccion sin evaluacion propia.
- La citacion hace referencia a un preprint de 2026 sin identificador arXiv confirmado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-cachenotes
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Repositorio de la libreria transformers: https://github.com/huggingface/transformers
- Dataset GLUE: https://huggingface.co/datasets/glue
- Licencia MIT: https://opensource.org/licenses/MIT
