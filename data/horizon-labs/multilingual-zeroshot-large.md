# Horizon-Labs/multilingual-zeroshot-large

## Resumen

Horizon-Labs/multilingual-zeroshot-large es un clasificador de texto zero-shot multilingue de 568 millones de parametros desarrollado por Horizon Labs. Se construye sobre el backbone de BAAI/bge-m3 (XLM-RoBERTa-large, licencia MIT) y se formula como un modelo de inferencia de lenguaje natural (NLI): para cada etiqueta candidata, puntua si el texto implica la hipotesis "This example is {label}." (o la plantilla que defina el usuario). No requiere entrenamiento previo para clasificar en categorias arbitrarias.

El modelo resuelve el problema de clasificar texto en mas de 30 idiomas sin disponer de datos etiquetados para cada tarea y idioma. Frente a alternativas como `facebook/bart-large-mnli` (solo ingles), ofrece cobertura multilingue real, una ventana de contexto de 8192 tokens (aunque el ajuste fino se realizo hasta 1024 tokens) y una licencia Apache-2.0 con datos de entrenamiento seleccionados para permitir uso comercial.

Es relevante ahora porque la mayoria de los modelos NLI multilingues populares (XNLI, mDeBERTa-v3-xnli) arrastran restricciones de licencia o proceden de conjuntos no comerciales. Este modelo se entrena exclusivamente con MultiNLI, SNLI, WANLI y un dataset sintetico propio, evitando XNLI y ANLI. La familia incluye variantes small (141M) y base (308M), y esta disponible en safetensors, ONNX y transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large / bge-m3) para clasificacion NLI |
| Parametros totales | 567.756.802 (568M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (ajuste fino hasta 1024 tokens) |
| Tipos de cuantizacion | ONNX fp32 y ONNX int8 (embeddings, 1.5 GB); safetensors fp32 |
| Idiomas soportados | 30+ idiomas: en, de, fr, es, pt, it, nl, pl, ru, uk, cs, tr, ar, fa, he, hi, bn, zh, ja, ko, vi, id, th, sw, el, entre otros |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8), transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en XLM-RoBERTa-large, reutilizado desde BAAI/bge-m3 (licencia MIT). La cabeza de clasificacion produce dos logits: `not_entailment` (0) y `entailment` (1). Para cada etiqueta candidata se evalua la probabilidad de que el texto de entrada implique la hipotesis generada a partir de la plantilla (por defecto "This example is {label}."). El pipeline `zero-shot-classification` de transformers gestiona esta expansion de etiquetas y devuelve puntuaciones normalizadas.

El entrenamiento combina MultiNLI, SNLI, WANLI y el dataset sintetico Horizon-Labs/multilingual-zeroshot-synthetic. Segun la model card, se evitan explicitamente XNLI, ANLI y otros conjuntos con licencias no comerciales. El dataset sintetico incluye taxonomias genericas de etiquetas (temas, secciones de noticias, topicos de preguntas, emociones, sentimiento) cuyos nombres solapan con los de algunos benchmarks, lo que el autor advierte que invalida parcialmente la condicion zero-shot en esas filas. No se documenta el numero exacto de tokens de entrenamiento ni si se aplico RLHF o DPO (no aplicable a un encoder NLI).

## Capacidades

- Clasificacion zero-shot de texto en 30+ idiomas con etiquetas definidas por el usuario.
- Clasificacion multi-etiqueta (`multi_label=True`) cuando varias categorias pueden aplicar simultaneamente.
- Plantillas de hipotesis personalizables (`hypothesis_template`) para adaptar la tarea (intenciones, temas, emociones, etc.).
- Uso generico como modelo NLI: acepta pares `text`/`text_pair` en un pipeline `text-classification`.
- Soporte de contexto largo de hasta 8192 tokens, adecuado para documentos extensos.
- Inferencia en CPU mediante ONNX int8 con 99-100% de coincidencia en la etiqueta top respecto a fp32.
- Compatible con transformers.js para ejecucion en navegador.
- No genera texto, no soporta tool calling ni razonamiento multi-paso; es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar mensajes entrantes en categorias como "refund request", "shipping question" o "account problem" en el idioma del cliente, sin entrenamiento por idioma, gracias a la cobertura multilingue y a las etiquetas definidas en ingles.
- Moderacion de contenido multilingue: detectar categorias de riesgo (spam, toxicidad, autolesion) en foros y comentarios en decenas de idiomas con una sola instancia del modelo.
- Clasificacion de documentos largos: analizar contratos, articulos o informes de hasta 8192 tokens para asignar temas o secciones, aprovechando la ventana extendida frente a clasificadores NLI de 512 tokens.
- Deteccion de intenciones en asistentes conversacionales: usar plantillas como "The user wants to {}." para mapear utterances a acciones (poner alarma, reproducir musica, consultar clima) en multiples idiomas.
- Analisis de sentimiento y emociones por etiqueta: definir etiquetas como "positive", "negative", "frustrated" y clasificar resenas de producto en varios idiomas sin datos etiquetados.
- Etiquetado de datos para pipelines de ML: pre-anotar grandes corpus multilingues con categorias provisionales antes de la revision humana, reduciendo el coste de anotacion inicial.
- Clasificacion en el navegador o en el borde: desplegar la variante ONNX int8 (1.5 GB) con transformers.js para filtrar contenido en cliente sin enviar texto a un servidor.

## Benchmarks y rendimiento

Resultados de exactitud single-label publicados en la model card (plantillas en ingles para todos los idiomas; § indica solapamiento de nombres de etiquetas con el dataset sintetico de entrenamiento):

| Benchmark | Este modelo (568M) | small (141M) | base (308M) | bge-m3-zeroshot-v2.0-c (568M) | mDeBERTa-v3-base-xnli (278M) | xlm-roberta-large-xnli (560M) | bge-m3-zeroshot-v2.0 (568M) |
|---|---|---|---|---|---|---|---|
| MASSIVE intents (60 etiquetas), 16 idiomas | 0.535 | 0.418 | 0.505 | 0.411 | 0.351 | 0.404 | **0.611** |
| MTOP intents (88 etiquetas), 6 idiomas | 0.424 | 0.350 | 0.420 | 0.303 | 0.353 | 0.386 | **0.442** |
| SIB-200 topics (7 etiquetas), 16 idiomas § | 0.834 | 0.797 | 0.826 | 0.782 | 0.654 | 0.526 | **0.837** |

Exactitud media por idioma (media de MASSIVE y SIB-200):

| Idioma | Este modelo | small | base | bge-m3-v2.0-c | mDeBERTa-xnli | xlm-r-large-xnli | bge-m3-v2.0 |
|---|---|---|---|---|---|---|---|
| Ingles | 0.716 | 0.681 | 0.713 | 0.596 | 0.537 | 0.504 | **0.752** |
| Aleman | 0.685 | 0.600 | 0.675 | 0.607 | 0.527 | 0.472 | **0.748** |
| Frances | 0.704 | 0.653 | 0.703 | 0.617 | 0.526 | 0.487 | **0.753** |
| Espanol | 0.658 | 0.596 | 0.645 | 0.561 | 0.488 | 0.456 | **0.742** |
| Portugues | 0.679 | 0.640 | 0.692 | 0.585 | 0.491 | 0.446 | **0.713** |
| Ruso | 0.663 | 0.633 | 0.671 | 0.597 | 0.497 | 0.453 | **0.724** |
| Polaco | 0.712 | 0.639 | 0.679 | 0.640 | 0.533 | 0.486 | **0.756** |
| Turco | 0.680 | 0.592 | 0.671 | 0.605 | 0.491 | 0.455 | **0.713** |
| Arabe | 0.666 | 0.554 | — | — | — | — | — |

La model card solo publica la fila completa de arabe hasta 0.554 para small; el resto de celdas no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 2.3 GB de pesos (568M parametros) mas overhead de activaciones; con contexto de 8192 tokens el consumo puede superar los 4-6 GB segun batch.
- VRAM en ONNX int8: alrededor de 1.5 GB para los embeddings, apto para CPU y GPUs de gama baja.
- GPU recomendadas: cualquier GPU con al menos 8 GB para fp32 con contexto largo (RTX 3060/4060, RTX 4090); A100/H100 para alto throughput con batches grandes.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y superiores; tambien en CPU via ONNX int8.
- Opciones de despliegue: transformers (pipeline `zero-shot-classification`), ONNX Runtime, transformers.js, endpoints compatibles de Hugging Face. No se documenta soporte explicito de vLLM, TGI o llama.cpp (no aplicables a un encoder de clasificacion en la mayoria de casos).
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card recomienda GPU para throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multilingue | Notas |
|---|---|---|---|---|---|
| Horizon-Labs/multilingual-zeroshot-large | 568M | 8192 (fine-tune 1024) | Apache-2.0 | Si (30+ idiomas) | Datos solo comerciales; mejor de su familia |
| bge-m3-zeroshot-v2.0-c | 568M | no disponible | Comercial (variante -c) | Si | Mejor exactitud en MASSIVE y MTOP; el autor lo incluye como referencia |
| mDeBERTa-v3-base-xnli | 278M | 512 | MIT (pero entrenado en XNLI) | Si | Menor rendimiento en los benchmarks reportados |
| xlm-roberta-large-xnli | 560M | 512 | MIT (entrenado en XNLI) | Si | Rendimiento inferior en los benchmarks reportados |
| facebook/bart-large-mnli | 407M | 1024 | MIT | No (solo ingles) | Referencia clasica zero-shot, sin cobertura multilingue |

## Limitaciones y advertencias

- Las etiquetas y la plantilla de hipotesis deben formularse en ingles; el texto de entrada puede estar en cualquier idioma soportado.
- El ajuste fino se realizo hasta 1024 tokens; el rendimiento con contextos cercanos a 8192 tokens no esta validado en la model card.
- Solapamiento de nombres de etiquetas con benchmarks: en SIB-200, Yahoo Answers, AG News y parcialmente CLINC150 (31 de 150 intenciones), el modelo no es estrictamente zero-shot respecto a los nombres de etiqueta, lo que infla las cifras.
- Riesgo de alucinacion no aplica en sentido generativo, pero la calibracion de puntuaciones NLI puede ser deficiente fuera de dominios similares a los de entrenamiento.
- Sesgos inheridos de MultiNLI, SNLI y WANLI (predominantemente ingleses) y del dataset sintetico; la cobertura de idiomas de bajos recursos puede ser desigual.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar que el backbone bge-m3 (MIT) y los datasets cumplan los requisitos del producto.
- No es un modelo generativo: no sirve para resumen, traduccion ni generacion de texto.
- El rendimiento en benchmarks propios lo reporta el autor con su propio script y plantillas; no hay validacion independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-zeroshot-large
- Demo en Spaces: https://huggingface.co/spaces/Horizon-Labs/multilingual-zeroshot
- Leaderboard de clasificacion zero-shot multilingue: https://huggingface.co/spaces/Horizon-Labs/multilingual-zeroshot-leaderboard
- Coleccion de modelos de Horizon Labs: https://huggingface.co/collections/Horizon-Labs/agent-i-o-guards-6ab403c49494bc2b71ca7669
- Codigo fuente: https://github.com/horizon-ai-labs/agent-io-guards
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Dataset sintetico: https://huggingface.co/datasets/Horizon-Labs/multilingual-zeroshot-synthetic
- MultiNLI: https://huggingface.co/datasets/nyu-mll/multi_nli
- SNLI: https://huggingface.co/datasets/stanfordnlp/snli
- WANLI: https://huggingface.co/datasets/alisawuffles/WANLI
