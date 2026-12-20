# Hooshaai/svd-linear-attention-distilbert-agnews-full-lola

## Resumen

`Hooshaai/svd-linear-attention-distilbert-agnews-full-lola` es un checkpoint de clasificación de texto derivado de DistilBERT (6 capas, 12 cabezas, dimensión oculta 768) al que se ha aplicado una etapa de compresión post-entrenamiento mediante la técnica LOLA y una factorización por descomposición en valores singulares (SVD) de las proyecciones de atención lineal (Q, K, V, O). Lo publica el usuario Hooshaai y se distribuye bajo licencia MIT, en inglés y con pipeline `text-classification`.

El objetivo declarado es reducir la huella del modelo manteniendo la representación, usando una asignación simétrica √Σ de los valores singulares para preservar la estabilidad numérica en FP16. La model card cita GLUE como conjunto de referencia, aunque el nombre del repositorio menciona AG News y el dataset etiquetado en Hugging Face es `glue`, lo que introduce ambigüedad sobre el corpus real de evaluación.

Su relevancia es metodológica más que de rendimiento: sirve como ejemplo reproducible de factorización SVD aplicada a un transformer pequeño, pero la información pública es incompleta (métricas N/A, repo de 0.0 GB, 0 descargas) y no permite validar las afirmaciones de compresión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, dimension oculta 768) con factorizacion SVD de proyecciones de atencion |
| Parametros totales | 66.955.779 (antes de la factorizacion); despues: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite 512 tokens, no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (state dict de PyTorch); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT base sin carcasa (uncased), un transformer encoder de 6 capas con 12 cabezas y 768 dimensiones ocultas, con 66.955.779 parametros en su version densa. Sobre ese backbone se aplica una etapa de factorizacion SVD a las proyecciones Q, K, V y O de la atencion, con rango adaptativo y una asignacion simetrica √Σ de los valores singulares para mantener la condicion numerica en FP16. El modulo de compresion se identifica como `lola` (post-training compression).

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o ajuste supervisado adicional. Tampoco se especifica el procedimiento de calibracion para la factorizacion ni el rango efectivo elegido por capa. La model card cita un articulo propio de 2026 ("Unified SVD Linear Attention and Post-Training Factorization in Large Language Models") como referencia del metodo, sin DOI ni enlace verificable.

## Capacidades

- Clasificacion de texto en ingles (pipeline `text-classification`).
- Codificacion de secuencias para tareas downstream de NLP (sentimiento, topicos, deteccion de spam, etc.).
- Inferencia compatible con `text-embeddings-inference` y endpoints de Hugging Face.
- No se documenta soporte de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue: limitada al ingles segun la etiqueta de idioma.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Clasificacion de titulares y noticias por tematica: el modelo puede etiquetar textos cortos en ingles en un pipeline de agregacion de contenidos, aprovechando que DistilBERT procesa secuencias de hasta 512 tokens con coste bajo.
- Moderacion de comentarios en foros: clasificacion binaria o multiclase de toxicidad o spam en tiempo real, con un modelo de 67 M de parametros que cabe en CPU para picos de trafico moderados.
- Enrutamiento de tickets de soporte: asignar cada ticket a una categoria o cola mediante clasificacion de texto, integrándolo como microservicio detras de un endpoint de Hugging Face.
- Analisis de sentimiento en resenas de producto: inferencia por lotes sobre resenas en ingles, con la ventaja de que la factorizacion SVD reduce el coste de memoria frente al DistilBERT denso.
- Filtrado previo en pipelines de recuperacion (RAG): clasificar documentos candidatos por relevancia o tipo antes de pasarlos a un modelo generativo, reduciendo el numero de llamadas al LLM.
- Investigacion sobre compresion de modelos: servir como punto de partida reproducible para comparar tecnicas de factorizacion SVD y LOLA frente al backbone denso en tareas GLUE.
- Clasificacion de correos en entornos con recursos limitados: despliegue en contenedores pequenos o en dispositivos edge donde un modelo de 67 M de parametros es viable y un LLM no.

## Benchmarks y rendimiento

La model card presenta una tabla con valores explicitamente marcados como no disponibles; solo se aporta una linea base aproximada del modelo denso.

| Metrica | Valor medido | Baseline (denso) |
|---|---|---|
| Accuracy | no disponible (N/A) | ~82,00 % |
| F1 | no disponible (N/A) | ~0,8190 |
| Rango SVD | adaptativo | 768 (completo) |
| Ratio de compresion | 1,00x | 1,00x |
| Parametros antes | 66.955.779 | 66.955.779 |
| Parametros despues | no disponible | 66.955.779 |
| VRAM pico | no disponible | 420,0 MB |
| Throughput | no disponible | baseline |

No se han publicado resultados de benchmarks verificables en la informacion disponible. El ratio de compresion declarado (1,00x) no evidencia reduccion efectiva de parametros, y la metrica de accuracy aparece como N/A pese a la etiqueta "Validated (PASS)".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la linea base densa de DistilBERT se cifra en 420,0 MB de VRAM pico en la model card.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente (GTX 1650, RTX 3060, T4).
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna; no confirmado por el autor.
- Opciones de despliegue: `transformers` (carga via `hf_hub_download` de `weights.pt`), `text-embeddings-inference` y endpoints de Hugging Face segun las etiquetas del repo. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles (marcados como N/A en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-lola | 66.955.779 (antes de factorizar) | no disponible | Clasificacion de texto (en) | MIT | Hugging Face, repo de 0.0 GB |
| distilbert/distilbert-base-uncased | 66.955.779 | 512 tokens | Backbone / clasificacion | Apache 2.0 | Hugging Face, ampliamente usado |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | 512 tokens | Clasificacion de sentimiento | Apache 2.0 | Hugging Face, referencia estandar |
| roberta-base | ~125 M | 512 tokens | Backbone / clasificacion | MIT | Hugging Face |

El modelo comparado no aporta metricas verificables frente a estas alternativas; su interes frente a DistilBERT base es unicamente la factorizacion SVD aplicada a las proyecciones de atencion, sin evidencia publicada de mejora en precision o velocidad.

## Limitaciones y advertencias

- Metricas de evaluacion no disponibles: accuracy y F1 aparecen como N/A, por lo que no se puede confirmar que la factorizacion preserve el rendimiento del backbone denso.
- Ratio de compresion declarado de 1,00x: no hay evidencia de reduccion real de parametros ni de memoria.
- Inconsistencia de dataset: el nombre del repo menciona AG News, la etiqueta de Hugging Face indica `glue` y la model card cita GLUE; el corpus de evaluacion real no esta claro.
- Repo de 0.0 GB y 0 descargas: no se confirma que los pesos esten realmente subidos ni que el checkpoint sea cargable.
- Carga no estandar: el quickstart descarga `weights.pt` con `hf_hub_download` y `torch.load`, en lugar de usar `AutoModelForSequenceClassification.from_pretrained`; puede requerir mapeo manual del state dict.
- Sesgos: no documentados; al derivar de DistilBERT uncased en ingles, hereda los sesgos del corpus original de Wikipedia/BookCorpus.
- Riesgo de alucinacion: no aplica a clasificacion, pero si a la interpretacion de etiquetas en dominios fuera de distribucion.
- Limitacion de idioma: solo ingles; el rendimiento en castellano no esta evaluado ni soportado.
- Licencia MIT: permite uso comercial, pero el modelo base DistilBERT es Apache 2.0 y conviene verificar compatibilidad en productos derivados.
- Caveat para produccion: no usar sin una evaluacion propia en el dominio objetivo; la falta de metricas y de verificacion del checkpoint desaconseja su despliegue directo.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-lola
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Articulo citado (sin enlace verificable): "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team, arXiv preprint, 2026
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repos, demos) para este modelo.
