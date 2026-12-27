# finetunes/modernbert-seed_8-20newsgroups

## Resumen

`modernbert-seed_8-20newsgroups` es un ajuste fino de `answerdotai/ModernBERT-base` sobre el conjunto de datos `SetFit/20_newsgroups`, una tarea de clasificacion de texto en 20 categorias de grupos de noticias en ingles. Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones identicas en datos e hiperparametros que solo difieren en la semilla de ajuste, con el proposito explicito de estudiar la variabilidad entre semillas.

El modelo es un encoder transformer de arquitectura ModernBERT con 149,6 millones de parametros y ventana de 512 tokens en el entrenamiento (ModernBERT-base soporta hasta 8192 en su configuracion original, aunque este ajuste trunca a 512). Resuelve una tarea cerrada de clasificacion multiclase, no generacion de texto, y se distribuye con los logits y embeddings de evaluacion para permitir analisis reproducibles.

Su relevancia es metodologica mas que de rendimiento: no busca superar el estado del arte en 20newsgroups, sino servir como pieza de un estudio controlado sobre reproducibilidad, con codigo de entrenamiento, versiones de librerias y semillas documentadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT) con capa lineal de clasificacion de 20 clases |
| Parametros totales | 149.620.244 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en el ajuste) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors en bf16/fp32 segun el repo) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` fijado en el commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`. ModernBERT es un encoder de estilo BERT con mejoras modernas respecto al BERT original (atencion rotatoria, capas de alimentacion con normalizacion mejorada y soporte de secuencias largas). Sobre ese backbone se anade una cabeza de clasificacion lineal para 20 clases y se ajusta sobre la particion `train` de `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`).

El ajuste usa `max_length` 512 con truncado, 4 epocas, batch de 8 con acumulacion de gradientes x2, optimizador AdamW con tasa de aprendizaje 5e-05, weight decay 0.01 y planificador lineal con 6% de warmup en bf16. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo duro 3,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La semilla de ajuste es 8 (inicializa la cabeza de clasificacion, el dropout y el orden de los datos). El repositorio incluye `eval_logits.npy` (logits de todos los ejemplos de test en orden del dataset) y `eval_embeddings.npy` en float16 (entrada de la capa lineal final), ademas del codigo completo en `training/` con `uv.lock`. Los algoritmos deterministas estaban activados, aunque la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y pila de software.

## Capacidades

- Clasificacion de texto en ingles en 20 categorias de 20newsgroups (cosas como deportes, espacio, automoviles, religion, politica, hardware, ventas, etc.).
- Salida de logits por clase utilizable para analisis de confianza, calibracion e incertidumbre.
- Generacion de embeddings de la penultima capa (`eval_embeddings.npy`) reutilizables para agrupacion o analisis de representaciones.
- No soporta generacion de texto, ni tool calling, ni function calling, ni razonamiento multi-paso.
- No soporta vision ni audio.
- Multilingue: no, solo ingles.
- Modo thinking: no aplica.

## Casos de uso

- Estudio de variabilidad entre semillas: el proposito principal del repo es comparar esta ejecucion con las otras 19 de la misma serie usando los logits y embeddings publicados para cuantificar el efecto de la semilla en la frontera de decision.
- Clasificacion de correos y mensajes de grupos de noticias: encaja directamente en la tarea de 20 categorias, con 72,85% de accuracy, adecuado como linea base interna.
- Enrutamiento de tickets o formularios en ingles: el modelo asigna una de 20 etiquetas conocidas y puede usarse como primer filtro antes de un clasificador mas fino.
- Etiquetado asistido en corpus de foros: generar etiquetas iniciales sobre mensajes cortos para revision humana posterior.
- Analisis de incertidumbre y calibracion: los logits publicados permiten estudiar temperaturas de calibracion y curvas de confianza en un conjunto de test fijo.
- Extraccion de embeddings para agrupacion: usar la representacion de la capa final para clustering de mensajes en ingles, validando que la semilla no distorsiona excesivamente las representaciones.
- Pruebas de regresion en pipelines de ML: al ser un ajuste controlado y barato (3,7 minutos), sirve como smoke test de un entorno de entrenamiento o de una integracion con `transformers`.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index para la particion `test` de `SetFit/20_newsgroups` (accuracy y macro F1 sin verificacion externa):

| Metrica | Valor |
|---|---|
| Accuracy | 0,7285 |
| Macro F1 | 0,7191 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,6-1,2 GB en fp32/bf16, aproximadamente 300-600 MB en int8, y del orden de 300 MB en int4; el tamano del repo es de 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el ajuste se realizo en una RTX 5070 Ti y la inferencia cabe de sobra en una RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), `text-embeddings-inference` (etiqueta `endpoints_compatible`), y conversion a ONNX u otras rutas no documentadas en la card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el entrenamiento completo tardo 3,7 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

No se dispone de resultados publicados de modelos comparables en la informacion proporcionada. Como referencias de la misma familia, se puede situar junto a `answerdotai/ModernBERT-base` (modelo base sin cabeza de clasificacion de 20newsgroups) y a las otras 19 semillas de la misma serie publicadas por el mismo autor, que comparten arquitectura, datos e hiperparametros y solo difieren en la semilla.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| modernbert-seed_8-20newsgroups | 149,6M | 512 (truncado en ajuste) | Apache 2.0 | Hugging Face (repo `finetunes`) |
| ModernBERT-base (base) | ~149M | up to 8192 | Apache 2.0 | Hugging Face (`answerdotai`) |
| Otras semillas de la serie | 149,6M | 512 | Apache 2.0 | Hugging Face (`finetunes`) |

## Limitaciones y advertencias

- Modelo de investigacion sobre reproducibilidad, no orientado a produccion; no se ha realizado seleccion de modelo y se publica el estado de la ultima epoca.
- Accuracy del 72,85% y macro F1 del 71,91% en 20newsgroups: inferior a lo que consiguen clasificadores modernos bien ajustados sobre ese dataset, por lo que no debe usarse como referencia de rendimiento maximo.
- Solo ingles. Cualquier texto en otro idioma producira predicciones poco fiables.
- Ventana limitada a 512 tokens con truncado, perdiendo informacion de mensajes largos.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de etiquetas erroneas con alta confianza, sobre todo en clases poco representadas.
- Sesgos conocidos: no documentados en la card; al entrenar sobre 20newsgroups hereda los sesgos de ese corpus (terminologia de la decada de 1990, sesgo tematico hacia trolling y foros tecnicos).
- Licencia Apache 2.0 permite uso comercial; aun asi, la procedencia experimental y la falta de evaluacion en dominios externos desaconsejan su uso directo en produccion sin un reajuste y validacion.
- Reproducibilidad bit a bit solo garantizada en el mismo modelo de GPU (RTX 5070 Ti) y la misma pila de software documentada; el orden de `eval_logits.npy` se corrigio tras el entrenamiento invirtiendo un `LengthGroupedSampler` con semilla, por lo que hay que atenerse a la version publicada.
- No se han publicado benchmarks distintos de accuracy y macro F1, ni evaluaciones de robustez ni de calibracion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_8-20newsgroups
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio (enlace: https://huggingface.co/finetunes/modernbert-seed_8-20newsgroups/tree/main/training)
