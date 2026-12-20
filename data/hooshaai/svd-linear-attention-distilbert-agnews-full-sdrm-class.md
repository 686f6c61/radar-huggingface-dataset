# Hooshaai/svd-linear-attention-distilbert-agnews-full-sdrm-class

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-agnews-full-sdrm-class` es un checkpoint de clasificación de texto derivado de `distilbert-base-uncased` al que se ha aplicado una técnica de compresión post-entrenamiento basada en descomposición SVD de las proyecciones de atención (Q, K, V y O). Lo publica Hooshaai dentro de una línea de trabajo sobre "SVD linear attention" y factorización de modelos, y se distribuye bajo licencia MIT con pesos en formato PyTorch (`weights.pt`).

El objetivo declarado es reducir la huella del backbone mediante truncado de subespacios en las matrices de atención, manteniendo la representación original gracias a una asignación simétrica de valores singulares (√Σ) pensada para estabilidad numérica en FP16. El modelo base tiene 66.955.779 parámetros, 6 capas Transformer, 12 cabezas de atención y dimensión oculta de 768, con un contexto máximo de 512 tokens (heredado de DistilBERT).

La relevancia es limitada: se trata de un experimento de compresión con 1 descarga y 0 likes, sin métricas medidas publicadas (accuracy y F1 figuran como "N/A") y con un ratio de compresión declarado de 1,00x, es decir, sin reducción efectiva del tamaño. Debe tratarse como una prueba de concepto de investigación, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (Transformer encoder, 6 capas, 12 cabezas, 768 de dimensión oculta) con proyecciones de atención factorizadas por SVD |
| Parametros totales | 66.955.779 (modelo base denso; el número de parámetros tras la factorización figura como "N/A") |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de DistilBERT; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (solo se menciona entrenamiento/inferencia en FP16 por la asignación √Σ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`weights.pt`); no se publican safetensors ni GGUF |
| Pipeline | text-classification |
| Modelo base | `distilbert/distilbert-base-uncased` |
| Tamaño del repositorio | 0,1 GB |
| Dataset declarado | `glue` (el nombre del modelo menciona AG News, no incluido en los tags de dataset) |
| Métricas declaradas | accuracy, f1 |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder de 6 capas con 12 cabezas de atención y dimensión oculta de 768, destilado por Sanh et al. a partir de BERT-base. Sobre ese backbone, el autor aplica una etapa de "post-training factorization" en la que las matrices de proyección de atención (Q, K, V y O) se descomponen mediante SVD y se truncan a un rango adaptativo. La innovación técnica declarada es la asignación simétrica de valores singulares (√Σ) para preservar la estabilidad numérica en FP16 sin perder rango de representación.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo ajuste fino con RLHF o DPO. Los tags de dataset apuntan a GLUE, mientras que el identificador del modelo menciona AG News; esta discrepancia no se aclara en la model card. Tampoco se documenta el procedimiento exacto de selección del rango adaptativo ni la técnica de "linear attention" más allá de la factorización de proyecciones. El ratio de compresión declarado es 1,00x, lo que indica que, en la práctica, el checkpoint no reduce el número de parámetros respecto al modelo denso.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`), con métricas declaradas de accuracy y F1.
- Codificación de secuencias de hasta 512 tokens mediante el tokenizador de DistilBERT (`distilbert-base-uncased`, vocabulario WordPiece en minúsculas).
- Inferencia en FP16 con estabilidad numérica reforzada por la asignación simétrica de valores singulares.
- Compatibilidad con la librería `transformers` y con Text Embeddings Inference / endpoints compatibles (según los tags).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades multimodales (visión, audio) ni multilingües más allá del inglés.
- No se documenta una cabecera de clasificación específica: el quickstart carga un `state_dict` de pesos factorizados, no un `AutoModelForSequenceClassification` con configurado número de etiquetas.

## Casos de uso

- Clasificación de titulares y noticias en inglés: el identificador apunta a AG News y el pipeline es `text-classification`, por lo que el uso natural es etiquetar textos cortos en una de varias categorías editoriales, aprovechando el contexto de 512 tokens de DistilBERT.
- Filtrado de contenido en pipelines de datos: al ser un modelo de 67 M de parámetros y 0,1 GB de repositorio, puede ejecutarse en CPU para descartar o etiquetar documentos antes de pasarlos a un modelo mayor.
- Análisis de sentimiento y tareas GLUE: el dataset declarado es GLUE, de modo que el checkpoint encaja en experimentos de clasificación de pares de frases o sentimiento en inglés.
- Investigación en compresión de modelos: sirve como referencia reproducible para estudiar el efecto de la factorización SVD de proyecciones de atención en un transformer encoder pequeño.
- Evaluación de estabilidad numérica en FP16: la asignación √Σ permite comparar la degradación de precisión de la factorización frente al backbone denso en hardware con soporte FP16.
- Prototipado de servicios de inferencia ligeros: los tags de `text-embeddings-inference` y `endpoints_compatible` permiten desplegarlo detrás de una API compatible con TEI para pruebas de concepto.
- Docencia y experimentación con `transformers`: el quickstart descarga `weights.pt` y carga un `state_dict`, lo que facilita inspeccionar tensores factorizados capa por capa.

## Benchmarks y rendimiento

La model card incluye una tabla con valores medidos y de referencia, pero la mayoría de las métricas medidas figuran como "N/A". Los únicos datos numéricos son los del baseline denso y los parámetros del modelo base:

| Metrica | Valor medido | Baseline (denso) | Impacto declarado |
|---|---|---|---|
| Accuracy | N/A % | ~82,00 % | Validado (PASS) |
| F1 | N/A | ~0,8190 | Representación preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción estructural de huella |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Overhead de memoria minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks medidos en la información disponible. Los valores de accuracy (~82 %) y F1 (~0,819) corresponden al baseline denso de referencia, no al modelo factorizado, y no se indica a qué tarea concreta de GLUE o AG News se refieren.

## Requisitos de hardware

- VRAM estimada para inferencia: el baseline denso declara 420,0 MB de VRAM pico; el valor del modelo factorizado figura como "N/A". Con 67 M de parámetros, la inferencia en FP32 ocupa aproximadamente 270 MB de pesos y en FP16 unos 135 MB, más activaciones para secuencias de hasta 512 tokens.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no se requieren A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GTX 1660 pueden ejecutarlo con holgura.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer con más de 2 GB de VRAM, y también en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (según el quickstart), Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles. No se publican pesos GGUF, por lo que llama.cpp y Ollama no son viables sin conversión previa.
- Latencia y throughput estimados: no disponibles; la model card deja ambas cifras como "N/A".

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Hooshaai/svd-linear-attention-distilbert-agnews-full-sdrm-class` | 66,96 M (base denso) | 512 | MIT | Hugging Face, 1 descarga | Factorización SVD de atención; métricas medidas no publicadas |
| `distilbert/distilbert-base-uncased` | 66,96 M | 512 | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base original; sin factorización; ecosistema maduro |
| `distilbert/distilbert-base-uncased-finetuned-sst-2-english` | 66,96 M | 512 | Apache 2.0 | Hugging Face | Ajuste fino oficial para sentimiento; métricas publicadas |
| `google/bert_uncased_L-6_H-768_A-12` | ~67 M | 512 | Apache 2.0 | Hugging Face | BERT de 6 capas no destilado; alternativa arquitectónica |

La comparativa relevante es con el propio `distilbert-base-uncased`: mismo tamaño nominal, misma ventana de contexto y mismo tokenizador, pero con un ecosistema de herramientas, métricas publicadas y mantenimiento muy superiores. El checkpoint de Hooshaai no demuestra aún ventajas medibles de compresión (ratio 1,00x) ni de precisión (valores "N/A").

## Limitaciones y advertencias

- Métricas no verificadas: accuracy, F1, parámetros tras factorización, VRAM pico y throughput figuran como "N/A" en la propia model card; no hay evidencia publicada del beneficio de la factorización.
- Ratio de compresión de 1,00x: el checkpoint no reduce el tamaño respecto al modelo denso, por lo que el argumento de eficiencia no está respaldado por los datos declarados.
- Discrepancia de dataset: los tags indican `glue` pero el identificador del modelo menciona AG News; no se aclara qué tarea se usó realmente para el ajuste.
- Formato de pesos no estándar: se distribuye `weights.pt` como `state_dict` en lugar de safetensors, y el quickstart no muestra cómo cargarlo en un `AutoModelForSequenceClassification` con cabecera de clasificación configurada.
- Solo inglés: no hay soporte multilingüe; el tokenizador es `uncased`, por lo que se pierde información de mayúsculas.
- Contexto limitado a 512 tokens: inadecuado para documentos largos sin troceado previo.
- Riesgo de alucinación y sesgos: al ser un modelo de clasificación no genera texto libre, pero hereda los sesgos de DistilBERT entrenado con datos web en inglés; no se documenta ningún análisis de sesgo.
- Licencia MIT: permite uso comercial, pero al derivar de `distilbert-base-uncased` (Apache 2.0) conviene conservar las atribuciones correspondientes.
- Madurez muy baja: 1 descarga, 0 likes, creado en septiembre de 2026 y actualizado en diciembre de 2026; sin issues, discusiones ni validación externa conocida.
- Sin soporte de cuantización documentado: no hay pesos GGUF ni recetas de cuantización publicadas, lo que limita el despliegue en entornos sin PyTorch.
- La referencia bibliográfica citada es un preprint de 2026 sin enlace ni identificador verificable en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-sdrm-class
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
- Paper de DistilBERT (referencia del backbone): https://arxiv.org/abs/1910.01108
- Paper de BERT (arquitectura original): https://arxiv.org/abs/1810.04805
