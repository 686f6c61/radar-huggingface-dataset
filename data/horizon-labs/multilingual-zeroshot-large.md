# Horizon-Labs/multilingual-zeroshot-large

## Resumen

Horizon-Labs/multilingual-zeroshot-large es un clasificador de texto zero-shot multilingue de 568 millones de parametros desarrollado por Horizon Labs. Se construye sobre el backbone de BAAI/bge-m3 (XLM-RoBERTa-large, licencia MIT) y se presenta como alternativa multilingue a facebook/bart-large-mnli, con la diferencia clave de que permite clasificar texto en mas de 30 idiomas en cualquier conjunto de etiquetas definido por el usuario sin entrenamiento adicional. El modelo se distribuye bajo licencia Apache-2.0 y se entreno exclusivamente con datos compatibles con uso comercial, evitando conjuntos como XNLI o ANLI.

El modelo resuelve el problema de la clasificacion de texto flexible en entornos multilingues: en lugar de entrenar un clasificador por tarea, el usuario proporciona las etiquetas candidatas en el momento de la inferencia y el modelo puntua la verosimilitud de cada una mediante formulacion NLI (natural language inference). Soporta etiquetas y plantillas de hipotesis en ingles, mientras que el texto puede estar en cualquiera de los idiomas soportados.

Es relevante ahora porque ofrece una ventana de contexto de 8.000 tokens (aunque el ajuste fino se realizo hasta 1.024 tokens), incluye pesos ONNX para inferencia en CPU (fp32 e int8 con embeddings de 1,5 GB y una concordancia de etiqueta superior del 99-100 %) y se integra con transformers.js, lo que facilita su despliegue tanto en servidores como en navegador. El repositorio ocupa 6,0 GB e incluye safetensors y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large / bge-m3), clasificacion NLI |
| Parametros totales | 567.756.802 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.000 tokens (ajuste fino hasta 1.024 tokens) |
| Tipos de cuantizacion | ONNX fp32 e int8 (embeddings int8 de 1,5 GB); safetensors en precision original |
| Idiomas soportados | multilingual, en, de, fr, es, pt, it, nl, pl, ru, uk, cs, tr, ar, fa, he, hi, bn, zh, ja, ko, vi, id, th, sw, el (mas de 30) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo emplea un encoder transformer basado en XLM-RoBERTa-large, reutilizado desde BAAI/bge-m3 (licencia MIT), con una cabeza de clasificacion NLI de dos etiquetas: `not_entailment` (0) y `entailment` (1). Para cada etiqueta candidata, el modelo puntua si el texto implica la hipotesis "This example is {label}." (o la plantilla personalizada que indique el usuario). Cualquier uso estilo NLI es posible pasando `text` y `text_pair` a un pipeline de `text-classification`.

El entrenamiento combino los conjuntos nyu-mll/multi_nli, stanfordnlp/snli y alisawuffles/WANLI, junto con un dataset sintetico propio (Horizon-Labs/multilingual-zeroshot-synthetic). Segun la model card, se excluyeron deliberadamente conjuntos con licencias no comerciales como XNLI y ANLI. Desde la version v1.1, los datos sinteticos incluyen taxonomias genericas de etiquetas (temas, secciones de noticias, topicos de preguntas, emociones, sentimiento) cuyos nombres solapan con los de algunos benchmarks, lo que el autor advierte explicitamente. No se detalla el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO (no disponible).

## Capacidades

- Clasificacion de texto zero-shot con etiquetas arbitrarias definidas en inferencia, en mas de 30 idiomas.
- Clasificacion multi-etiqueta (`multi_label=True`) para casos en que varias etiquetas aplican simultaneamente.
- Soporte de plantillas de hipotesis personalizadas (`hypothesis_template`) para adaptar la tarea (por ejemplo, intenciones de usuario).
- Uso como modelo NLI generico pasando pares texto-hipotesis.
- Capacidades multilingues amplias: texto en cualquier idioma soportado con etiquetas y plantillas en ingles.
- Integracion con `transformers.js` y pesos ONNX para despliegue en navegador y CPU.
- No dispone de generacion de texto, razonamiento generativo, codigo, matematicas, vision, audio, tool calling ni modo thinking (no disponible).

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar mensajes de clientes en etiquetas como "refund request", "shipping question" o "account problem" en cualquier idioma, usando el pipeline `zero-shot-classification` y una plantilla como "The user wants to {}.".
- Moderacion de contenido multilingue: asignar categorias de riesgo o tematica a textos en decenas de idiomas sin entrenar un clasificador por idioma.
- Clasificacion de intenciones en asistentes conversacionales: usar las etiquetas de intencion como candidatas y aprovechar el soporte multi-etiqueta para turnos ambiguos.
- Etiquetado de noticias y categorizacion editorial: clasificar articulos en secciones (politica, deportes, economia) en multiples idiomas con una sola plantilla en ingles.
- Analisis de sentimiento y emociones: definir etiquetas como "positive", "negative", "neutral" o emociones concretas y aplicar el modelo a resenas de producto multilingues.
- Clasificacion en navegador: desplegar la variante ONNX int8 (1,5 GB) con transformers.js para etiquetar texto en el cliente sin enviar datos a un servidor.
- Filtrado previo en pipelines RAG o de agentes: clasificar consultas entrantes por dominio o intencion antes de enrutarlas a un recuperador o a un modelo generativo.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (precision de etiqueta unica, plantillas en ingles para todos los idiomas). § indica nombres de etiqueta vistos en los datos sinteticos de entrenamiento; ‡ indica entrenamiento parcial con datos no comerciales.

| Benchmark | Este modelo (568M) | small (141M) | base (308M) | bge-m3-zeroshot-v2.0-c (568M) | mDeBERTa-v3-base-xnli (278M) | xlm-roberta-large-xnli (560M) | bge-m3-zeroshot-v2.0 (568M) ‡ |
|---|---|---|---|---|---|---|---|
| MASSIVE intents (60 etiquetas), 16 idiomas | 0.535 | 0.418 | 0.505 | 0.411 | 0.351 | 0.404 | **0.611** |
| MTOP intents (88 etiquetas), 6 idiomas | 0.424 | 0.350 | 0.420 | 0.303 | 0.353 | 0.386 | **0.442** |
| SIB-200 topics (7 etiquetas), 16 idiomas § | 0.834 | 0.797 | 0.826 | 0.782 | 0.654 | 0.526 | **0.837** |

Precision por idioma (media de MASSIVE y SIB-200):

| Idioma | Este modelo | small (141M) | base (308M) | bge-m3-v2.0-c | mDeBERTa-v3-base-xnli | xlm-roberta-large-xnli | bge-m3-v2.0 ‡ |
|---|---|---|---|---|---|---|---|
| Ingles | 0.716 | 0.681 | 0.713 | 0.596 | 0.537 | 0.504 | **0.752** |
| Aleman | 0.685 | 0.600 | 0.675 | 0.607 | 0.527 | 0.472 | **0.748** |
| Frances | 0.704 | 0.653 | 0.703 | 0.617 | 0.526 | 0.487 | **0.753** |
| Espanol | 0.658 | 0.596 | 0.645 | 0.561 | 0.488 | 0.456 | **0.742** |
| Portugues | 0.679 | 0.640 | 0.692 | 0.585 | 0.491 | 0.446 | **0.713** |
| Ruso | 0.663 | 0.633 | 0.671 | 0.597 | 0.497 | 0.453 | **0.724** |
| Polaco | 0.712 | 0.639 | 0.679 | 0.640 | 0.533 | 0.486 | **0.756** |
| Turco | 0.680 | 0.592 | 0.671 | 0.605 | 0.491 | 0.455 | **0.713** |
| Arabe | 0.666 | 0.554 | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos por idioma se cortan en la informacion disponible; no se han publicado filas completas para el resto de idiomas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: en fp16 el modelo de 568M parametros requiere aproximadamente 1,2-1,5 GB de VRAM para los pesos, mas memoria para activaciones y batch. En fp32, alrededor de 2,3 GB.
- Variante ONNX int8: embeddings de 1,5 GB, apta para CPU y para navegador via transformers.js.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090 24 GB) es suficiente; en servidor, A100 o H100 no son necesarias pero ofrecen mayor throughput con batches grandes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM en fp16.
- Opciones de despliegue: pipeline `zero-shot-classification` de transformers, ONNX Runtime (fp32/int8), transformers.js en navegador, y endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor recomienda usar GPU para throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multilingue | Notas |
|---|---|---|---|---|---|
| Horizon-Labs/multilingual-zeroshot-large | 568M | 8.000 tokens (ajuste fino 1.024) | Apache-2.0 | Si (30+ idiomas) | Entrenado solo con datos comerciales; ONNX incluido |
| Horizon-Labs/multilingual-zeroshot-base | 308M | no disponible | Apache-2.0 | Si | Variante mas pequena de la misma familia; precision inferior en MASSIVE/MTOP |
| Horizon-Labs/multilingual-zeroshot-small | 141M | no disponible | Apache-2.0 | Si | Variante mas ligera; menor precision |
| bge-m3-zeroshot-v2.0-c | 568M | no disponible | no disponible (variante comercial) | Si | Mejor en MASSIVE y MTOP, peor en SIB-200 segun los datos del autor |
| xlm-roberta-large-xnli | 560M | no disponible | no disponible | Si | Entrenado con XNLI; peor rendimiento en los benchmarks del autor |

## Limitaciones y advertencias

- El modelo no genera texto: solo puntua la verosimilitud de etiquetas candidatas; no sirve para tareas generativas, codigo, matematicas ni vision.
- Las etiquetas y la plantilla de hipotesis deben estar en ingles; el texto puede estar en cualquier idioma soportado, pero el rendimiento varia por idioma (por ejemplo, 0.658 en espanol frente a 0.716 en ingles en la media MASSIVE/SIB-200).
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de calibracion: las puntuaciones de entailment pueden no estar bien calibradas para umbrales estrictos en produccion.
- Advertencia explicita del autor: los datos sinteticos incluyen taxonomias cuyos nombres de etiqueta solapan con benchmarks (Yahoo Answers, AG News casi exactamente; 31 de 150 intenciones de CLINC150), por lo que en esas filas el modelo no es estrictamente zero-shot respecto a los nombres de etiqueta.
- La ventana de contexto es de 8.000 tokens, pero el ajuste fino se hizo hasta 1.024 tokens; el rendimiento con entradas mas largas no esta validado en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el autor advierte que se excluyeron conjuntos no comerciales del entrenamiento; conviene verificar la procedencia de los datos sinteticos si se requiere cumplimiento estricto.
- El modelo tiene muy poca traccion (173 descargas, 1 like en el momento de la consulta); no hay validacion independiente de terceros.
- No se han publicado datos de sesgos especificos ni evaluaciones de robustez adversarial en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-zeroshot-large
- Demo en Spaces: https://huggingface.co/spaces/Horizon-Labs/multilingual-zeroshot
- Leaderboard de clasificacion zero-shot multilingue: https://huggingface.co/spaces/Horizon-Labs/multilingual-zeroshot-leaderboard
- Coleccion de Horizon Labs: https://huggingface.co/collections/Horizon-Labs/agent-i-o-guards-6ab403c49494bc2b71ca7669
- Codigo fuente: https://github.com/horizon-ai-labs/agent-io-guards
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Dataset sintetico: https://huggingface.co/datasets/Horizon-Labs/multilingual-zeroshot-synthetic
- Datasets de entrenamiento: https://huggingface.co/datasets/nyu-mll/multi_nli, https://huggingface.co/datasets/stanfordnlp/snli, https://huggingface.co/datasets/alisawuffles/WANLI
