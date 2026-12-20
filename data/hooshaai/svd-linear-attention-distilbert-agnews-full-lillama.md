# Hooshaai/svd-linear-attention-distilbert-agnews-full-lillama

## Resumen

SVD Linear Attention: DistilBERT × LILLAMA es un checkpoint de clasificacion de texto derivado de `distilbert/distilbert-base-uncased` (66.955.779 parametros) publicado por Hooshaai. Segun la model card, el modelo aplica una etapa de compresion post-entrenamiento denominada "lillama" que descompone mediante SVD las proyecciones de atencion lineal (Q, K, V, O) del backbone DistilBERT, con una asignacion simetrica de valores singulares (raiz de sigma) para mantener estabilidad numerica en FP16 sin perder rango de representacion.

El checkpoint se presenta como validado ("Verification PASS") y orientado a reducir la huella estructural del modelo manteniendo la representacion. Sin embargo, la propia model card deja la mayoria de metricas sin rellenar: la accuracy y el F1 figuran como "N/A", el numero de parametros posteriores a la factorizacion es "N/A" y la relacion de compresion declarada es 1.00x, identica al baseline denso. El repositorio tiene un tamano de 0.0 GB y apenas 2 descargas, por lo que debe tratarse como un artefacto experimental de investigacion mas que como un modelo listo para produccion.

Es relevante ahora porque ejemplifica una linea de trabajo activa: comprimir transformers pequenos mediante factorizacion espectral de las matrices de atencion, una alternativa barata al pruning estructurado y a la cuantizacion para desplegar clasificadores en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DistilBERT (6 capas, 12 cabezas, dimension oculta 768) con proyecciones de atencion factorizadas por SVD |
| Parametros totales | 66.955.779 (modelo denso base; el recuento tras la factorizacion figura como "N/A" en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el backbone DistilBERT-base-uncased admite 512 tokens) |
| Tipos de cuantizacion | no disponible (la model card solo menciona estabilidad en FP16) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (state dict de PyTorch); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder de 6 capas, 12 cabezas de atencion y 768 dimensiones ocultas, inicializado desde `distilbert/distilbert-base-uncased`. Sobre ese backbone se aplica el modulo "lillama", descrito como una etapa de factorizacion post-entrenamiento: las proyecciones Q, K, V y O de la atencion se descomponen mediante SVD con rango adaptativo (frente al rango completo de 768) y se reasignan los valores singulares de forma simetrica con raiz de sigma para evitar inestabilidad numerica en FP16.

No se detalla el proceso de entrenamiento: no hay informacion sobre el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO. La model card etiqueta el dataset como `glue` y las metricas como accuracy y F1, pero no se especifica que tarea concreta de GLUE se uso para el ajuste ni si hubo fine-tuning supervisado adicional tras la factorizacion. Tampoco se documenta el algoritmo exacto de "lillama" ni se aporta el articulo de referencia completo (solo una cita bibtex a un preprint de arXiv de 2026).

## Capacidades

- Clasificacion de texto en ingles (pipeline `text-classification`).
- Extraccion de representaciones mediante el encoder DistilBERT subyacente.
- Inferencia en FP16 con proyecciones de atencion factorizadas.
- No se documenta generacion de texto: el modelo es un encoder de clasificacion, no un modelo causal.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Clasificacion de titulares y noticias: el nombre del repositorio (`agnews`) sugiere ajuste sobre el corpus AG News de cuatro categorias (mundo, deportes, negocios, ciencia/tecnologia); el modelo puede usarse para etiquetar flujos de noticias en tiempo casi real.
- Moderacion de contenido en ingles: un encoder de 6 capas con 66,9 M de parametros permite clasificar comentarios en lotes grandes con coste de inferencia bajo en CPU o GPU de gama media.
- Enrutado de tickets de soporte: clasificar texto entrante en categorias predefinidas antes de pasarlo a un sistema de gestion, aprovechando el bajo coste por inferencia del modelo factorizado.
- Analisis de sentimiento en redes sociales: la arquitectura DistilBERT-base es adecuada para textos cortos en ingles, y la factorizacion SVD busca reducir memoria sin cambiar la interfaz de inferencia.
- Filtrado previo en pipelines de datos: usar el modelo como clasificador rapido para descartar o priorizar documentos antes de enviarlos a un LLM mayor, reduciendo el coste total del pipeline.
- Investigacion sobre compresion de modelos: sirve como referencia reproducible para medir el efecto de la factorizacion SVD de proyecciones de atencion frente al backbone denso, siempre que se completen las metricas ausentes.
- Despliegue en entornos con memoria limitada: con 66,9 M de parametros y un pico de VRAM de referencia de 420 MB en el modelo denso, es viable en GPUs consumer y en contenedores de inferencia pequenos.

## Benchmarks y rendimiento

La model card incluye una tabla de metricas, pero los valores medidos estan sin publicar. Se reproduce lo que consta:

| Metrica | Valor medido | Baseline (denso) | Impacto declarado |
|---|---|---|---|
| Accuracy | N/A | ~82,00 % | Validado (PASS) |
| F1 | N/A | ~0,8190 | Representacion preservada |
| Rango SVD / descomposicion | adaptativo | 768 (completo) | Subespacio truncado |
| Relacion de compresion | 1,00x | 1,00x | Reduccion estructural de huella |
| Parametros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parametros (despues) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Sobrecoaste de memoria minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks con valores numericos verificables en la informacion disponible. Los valores "~82,00 %" de accuracy y "~0,8190" de F1 corresponden al baseline denso de referencia, no al modelo factorizado. La relacion de compresion de 1,00x indica que, con los datos aportados, no se demuestra reduccion efectiva de parametros.

## Requisitos de hardware

- VRAM estimada para inferencia: 420 MB de pico para el modelo denso de referencia en FP16 segun la model card; el valor tras la factorizacion es "N/A". En FP32 el peso del modelo ronda los 268 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el modelo cabe holgadamente en RTX 3060, RTX 4090, A10, L4, A100 y H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU con latencias aceptables para clasificacion por lotes.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`; el tag `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con TEI y endpoints gestionados de Hugging Face. No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI, y el formato `weights.pt` (state dict crudo) complica el despliegue directo sin reconstruir el modelo.
- Latencia y throughput estimados: no disponibles; la model card marca "N/A tok/s".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-lillama | 66.955.779 (denso base; factorizado "N/A") | no disponible (backbone 512) | MIT | Hugging Face, 2 descargas | Factorizacion SVD experimental, metricas sin publicar |
| distilbert/distilbert-base-uncased | 66.955.779 | 512 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base original, sin factorizacion |
| distilbert-base-uncased-finetuned-sst-2-english | 66.955.779 | 512 tokens | Apache 2.0 | Hugging Face | Clasificador de sentimiento afinado y ampliamente validado |
| MiniLM-L6-H384 (p. ej. all-MiniLM-L6-v2) | ~22,7 M | 512 tokens (256 en variantes) | Apache 2.0 | Hugging Face | Alternativa mas pequena para embeddings y clasificacion |

La comparativa se limita a modelos de la misma familia y tamano, ya que no hay datos de rendimiento publicados para el modelo factorizado. Frente al DistilBERT base, la diferencia principal es la factorizacion SVD de las proyecciones de atencion; frente a MiniLM, el modelo de Hooshaai tiene aproximadamente tres veces mas parametros.

## Limitaciones y advertencias

- Metricas sin publicar: accuracy, F1, parametros tras la factorizacion, VRAM pico y throughput figuran como "N/A"; no hay evidencia numerica de que la factorizacion preserve el rendimiento.
- Relacion de compresion de 1,00x: no se demuestra ahorro de parametros ni de memoria respecto al modelo denso.
- Repositorio practicamente vacio: tamano de 0.0 GB y 2 descargas; el archivo `weights.pt` referenciado en el quickstart puede no estar disponible o no corresponder a un checkpoint completo.
- Formato de pesos no estandar: `weights.pt` como state dict crudo obliga a reconstruir manualmente la arquitectura factorizada; no hay safetensors ni configuracion de modelo publicada en la informacion disponible.
- Sesgos conocidos: no documentados; al derivar de DistilBERT-base-uncased y entrenarse en ingles, hereda los sesgos del corpus de preentrenamiento en ingles.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si hay riesgo de etiquetas erroneas en dominios alejados de los datos de ajuste.
- Limitaciones de idioma: solo ingles; el rendimiento en castellano no esta evaluado y previsiblemente sera pobre.
- Restricciones de licencia: MIT, sin restricciones para uso comercial, pero la licencia del modelo base DistilBERT es Apache 2.0; conviene verificar la compatibilidad y conservar los avisos correspondientes.
- Caveat para produccion: el modelo no esta validado para produccion; la ausencia de metricas medidas, de configuracion de modelo y de un formato de pesos desplegable directo lo desaconseja fuera de entornos de investigacion.
- La cita bibtex apunta a un preprint de 2026 no verificado; no se ha localizado el articulo en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-lillama
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Dataset GLUE: https://huggingface.co/datasets/glue
- Perfil del autor: https://huggingface.co/Hooshaai
- No se han encontrado enlaces a paper, blog, repositorio de codigo ni demo adicionales en la informacion disponible.
