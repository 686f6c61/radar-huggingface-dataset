# ml-intern-internal/ml-eval-arxiv-long-docs-35b7f2-r0

## Resumen

`ml-eval-arxiv-long-docs-35b7f2-r0` es un repositorio de Hugging Face creado por la organizacion `ml-intern-internal` que contiene la receta de ajuste fino (fine-tuning) de un clasificador de documentos largos basado en `allenai/longformer-base-4096`. El objetivo declarado es la clasificacion single-label en 11 clases de articulos de arXiv a partir de su texto completo, usando el dataset `ccdv/arxiv-classification` en la configuracion `no_ref` (texto completo sin la seccion de referencias).

El dato mas relevante para evaluar el modelo es que **no existen pesos entrenados en el repositorio**: la model card indica explicitamente el estado "prepared, not yet trained" y que el job de entrenamiento no llego a enviarse. El repositorio contiene unicamente el script de entrenamiento (`train.py`), la especificacion de la receta y la propia model card. Por tanto, no es un modelo desplegable hoy, sino un artefacto reproducible de un experimento pendiente de ejecucion.

Su interes tecnico reside en la receta: un encoder Longformer con atencion de ventana deslizante (ventana 512) y atencion global sobre el token `[CLS]`, con longitud de entrada fija de 4.096 tokens, entrenado en bf16 con lr 3e-5, dos epocas y un subconjunto de 14.000 documentos de los 28.400 disponibles por restricciones de presupuesto de computo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Longformer (transformer encoder con atencion de ventana deslizante y atencion global), cabeza de clasificacion de secuencia |
| Parametros totales | no disponible (heredados de `allenai/longformer-base-4096`; no se indica el recuento en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (padding fijo; todos los documentos alcanzan el limite) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dataset de arXiv es predominantemente en ingles, pero no se declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no hay pesos en el repositorio; solo script, especificacion y model card) |

## Arquitectura y entrenamiento

El modelo parte de `allenai/longformer-base-4096`, un encoder tipo transformer que sustituye la atencion completa por atencion de ventana deslizante (ventana de 512 tokens por defecto en el checkpoint) combinada con atencion global en tokens seleccionados. En esta receta la atencion global se aplica al token `[CLS]` mediante una `global_attention_mask` construida manualmente. Sobre el encoder se anade una cabeza de clasificacion single-label (`AutoModelForSequenceClassification`) con `num_labels=11` y mapeos `id2label`/`label2id` explicitos.

El entrenamiento previsto usa el dataset `ccdv/arxiv-classification` (config `no_ref`), con 28.400 filas de entrenamiento, 2.500 de validacion y 2.500 de test. Se seleccionan 14.000 documentos de entrenamiento con `shuffle(seed=42)` por restriccion de presupuesto. La optimizacion es en bf16, AdamW, lr 3e-5, scheduler lineal con warmup del 10 % de los pasos, batch efectivo de 16 (2 por dispositivo x acumulacion de gradiente 8) y 2 epocas, lo que supone unos 1.750 pasos de optimizador. La evaluacion durante el entrenamiento calcula accuracy y macro-F1 sobre 500 documentos de validacion cada 200 pasos, restaurando el mejor checkpoint; la evaluacion final se realiza sobre las 2.500 filas de test. Los hiperparametros siguen la receta del paper de Longformer (Beltagy et al., 2020), que ajusto entre 10 y 15 epocas, por lo que la model card advierte que 2 epocas quedaran por debajo del techo reportado en el paper.

## Capacidades

- Clasificacion de texto single-label en 11 categorias de arXiv: `math.AC`, `cs.CV`, `cs.AI`, `cs.SY`, `math.GR`, `cs.CE`, `cs.PL`, `cs.IT`, `cs.DS`, `cs.NE`, `math.ST`.
- Procesamiento de documentos largos de hasta 4.096 tokens en una sola pasada, sin truncado agresivo.
- Entrada binaria texto -> etiqueta; no genera texto ni mantiene conversaciones.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso, vision, audio ni modo thinking.
- No se declaran capacidades multilingues; el dominio del dataset es texto cientifico en ingles.
- Estado actual: sin pesos publicados, por lo que ninguna de estas capacidades es ejecutable con el artefacto tal como esta.

## Casos de uso

- Clasificacion automatica de articulos cientificos en un repositorio institucional: dado el texto completo de un preprint, asignar una de las 11 categorias de arXiv sin recortar la seccion de metodos o resultados, gracias a la ventana de 4.096 tokens.
- Enrutado de revision por pares: preasignar editores o revisores segun el area tematica predicha, usando el texto completo en lugar de solo titulo y abstract.
- Construccion de corpus tematicos: etiquetar lotes de PDFs convertidos a texto para poblar un buscador o un indice por area de conocimiento.
- Filtrado de ruido en pipelines de datos de entrenamiento: descartar o reetiquetar documentos cientificos mal categorizados antes de incorporarlos a un dataset de preentrenamiento.
- Analisis bibliometrico: estimar la distribucion tematica de una coleccion de articulos a lo largo del tiempo clasificando cada documento individualmente.
- Linea base interna de evaluacion: servir como referencia reproducible para comparar clasificadores de documentos largos (por ejemplo, frente a modelos con atencion completa o encoder largos mas recientes) en el mismo split de test.
- Prototipado de clasificacion de contratos o informes largos: la receta es transferible a otros dominios con documentos de mas de 4.000 tokens cambiando el dataset y el numero de etiquetas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica de forma explicita que no existen pesos en el repositorio y que no debe citarse ninguna cifra de accuracy para este modelo. Los unicos datos de rendimiento son estimaciones de tiempo de ejecucion del entrenamiento: entre 40 y 90 minutos en una GPU de clase A100 y entre 2 y 3 horas en una GPU de clase L4, con un coste aproximado de 0,5 a 0,8 segundos por paso de optimizador.

## Requisitos de hardware

- VRAM para inferencia: no determinable con precision porque no hay pesos publicados; para un encoder Longformer-base con secuencias de 4.096 tokens y batch 1, la atencion de ventana deslizante mantiene el coste de memoria acotado, pero el dato exacto no esta disponible.
- GPU recomendadas para entrenamiento segun la model card: A100 (40-90 minutos para la ejecucion completa) o L4 (2-3 horas). El script admite un smoke test con `MAX_TRAIN_DOCS=300 MAX_STEPS=12 EVAL_DOCS=40 PUSH_TO_HUB=0` para medir memoria y segundos por paso antes del entrenamiento real.
- GPU de consumo: no se proporciona informacion sobre si cabe en RTX 4090 u otras tarjetas consumer; la receta usa bf16 con batch por dispositivo 2, lo que sugiere requisitos moderados, pero no hay medicion publicada.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; al tratarse de un encoder de clasificacion, el despliegue natural seria via `transformers` con `AutoModelForSequenceClassification` o exportacion a ONNX, aunque esto ultimo no aparece en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| `ml-eval-arxiv-long-docs-35b7f2-r0` | no disponible (base Longformer-base) | 4.096 tokens | Clasificacion 11 clases arXiv | Apache 2.0 | No (solo script y receta) |
| `allenai/longformer-base-4096` | no disponible en la informacion | 4.096 tokens | Encoder general, ajustable a clasificacion | Apache 2.0 | Si |
| Clasificadores de arXiv sobre BERT-base (contexto 512) | no disponible | 512 tokens | Clasificacion de articulos | Apache 2.0 en la mayoria | Si, multiples variantes |

La comparativa se limita a estos tres porque la informacion proporcionada no incluye otros modelos de la misma tarea. La diferencia clave frente a un BERT-base es la ventana de 4.096 tokens, que evita truncar articulos completos; la diferencia frente a su modelo base es que este repositorio anade una cabeza de 11 clases y una receta concreta, pero carece de pesos entrenados.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar inferencia ni reproducir resultados sin lanzar antes el entrenamiento con `train.py`.
- No debe citarse ninguna metrica de accuracy o F1 para este modelo; la model card lo prohibe explicitamente.
- El entrenamiento previsto usa solo 14.000 de los 28.400 documentos de entrenamiento y 2 epocas, frente a las 10-15 epocas del paper de Longformer, por lo que el rendimiento esperado quedara por debajo del techo publicado para esta arquitectura.
- El dataset es de articulos de arXiv en ingles; el comportamiento fuera de ese dominio o en otros idiomas no esta caracterizado.
- La atencion global se aplica unicamente al token `[CLS]`, lo que puede limitar la agregacion de informacion distribuida en documentos muy largos.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea en categorias solapadas (por ejemplo, `cs.AI` frente a `cs.NE` o `cs.CV`).
- Sesgos del dataset `ccdv/arxiv-classification`: la distribucion de clases no esta documentada en la informacion disponible y puede estar desbalanceada.
- Licencia Apache 2.0 permite uso comercial, pero al no haber pesos el punto es teorico hasta que se entrene.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; es un artefacto interno de evaluacion, no un modelo mantenido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-arxiv-long-docs-35b7f2-r0
- Modelo base: https://huggingface.co/allenai/longformer-base-4096
- Dataset: https://huggingface.co/datasets/ccdv/arxiv-classification
- Paper de Longformer: https://arxiv.org/abs/2004.05150
- Panel de seguimiento del entrenamiento (Trackio): https://huggingface.co/spaces/GuillaumeSalouHF/arxiv-longformer-classifier-trackio
- Badge y accesos de ML Intern: https://hf.co/chat?mode=ml-intern
