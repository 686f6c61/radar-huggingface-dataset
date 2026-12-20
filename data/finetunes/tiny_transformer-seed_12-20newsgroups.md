# finetunes/tiny_transformer-seed_12-20newsgroups

## Resumen

`tiny_transformer-seed_12-20newsgroups` es un clasificador de texto basado en un transformer encoder muy pequeno (9,5 millones de parametros) entrenado desde cero sobre el conjunto de datos `SetFit/20_newsgroups`, que contiene documentos de noticias en ingles repartidos en 20 categorias. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones identicas en arquitectura y datos que solo difieren en la semilla aleatoria (semillas 0 a 19), con el objetivo de estudiar la multiplicidad predictiva: hasta que punto dos modelos con el mismo entrenamiento pero distinta inicializacion producen predicciones distintas.

El modelo no es un modelo fundacional ni un LLM generativo: es un encoder de dos capas (d_model 256, 4 cabezas de atencion, FFN de 1024) con embeddings de tokens y posiciones aprendidos, mean pooling y una capa lineal de clasificacion sobre 20 clases. Se entrena en unos 2,7 minutos en una RTX 5070 Ti y alcanza un 55,27 % de accuracy y un 54,51 % de macro F1 en el split de test, cifras moderadas que reflejan la simplicidad deliberada del diseno.

Su relevancia es metodologica mas que de rendimiento: sirve como pieza reproducible para analizar variabilidad entre semillas, calibracion, incertidumbre y ensembles de clasificadores pequenos, y como ejemplo minimo de una pipeline de entrenamiento desde cero con trazabilidad completa de versiones y commits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas) con token embedding, positional embedding aprendido, mean pooling y cabeza lineal |
| Parametros totales | 9.529.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

Otros datos tecnicos relevantes: d_model 256, 4 cabezas de atencion, FFN de 1024, pre-LayerNorm, activacion GELU, dropout 0,1. Tokenizador WordPiece uncased derivado de `google/multiberts-seed_0` (solo tokenizador, sin pesos). El repositorio incluye ademas `eval_logits.npy` con los logits de todos los ejemplos de test en el orden del dataset.

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder minimo: embedding de tokens sumado a un embedding posicional aprendido, dos capas de encoder con atencion multi-cabeza (4 cabezas, dimension de modelo 256), normalizacion pre-LayerNorm, red feed-forward de 1024 unidades con GELU y dropout de 0,1. Tras las capas se aplica mean pooling sobre la secuencia y una capa lineal que proyecta a las 20 clases del dataset. El total es de 9,53 millones de parametros, un orden de magnitud por debajo de los encoders tipo BERT-base.

El entrenamiento se realiza desde cero (sin inicializacion previa de pesos) sobre `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), usando el split `train` y evaluando en `test`. Se trunca a 512 tokens, se entrena 20 epocas con batch de 32, optimizador AdamW con lr 5e-4, weight decay 0,01 (excluido en embeddings, sesgos y normas), warmup lineal del 6 % seguido de decaimiento lineal, gradient clipping de 1,0 y precision fp32. No hay seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo dura 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La reproducibilidad esta documentada con semilla global 12 (python/numpy/torch, inicializacion, dropout y orden de datos), commit del repo `ed77409e8a17d8bbd0000a4fdbac315de17e131a`, versiones exactas de paquetes y `uv.lock`; se indica que la igualdad bit a bit solo cabe esperar en el mismo modelo de GPU y stack de software.

## Capacidades

- Clasificacion de texto en 20 categorias de noticias (clasificacion multiclase con logits por clase).
- Generacion de logits por ejemplo, lo que permite analisis de confianza, calibracion y comparacion entre semillas.
- Procesamiento de documentos en ingles de hasta 512 tokens (truncando el resto).
- Inferencia determinista en modo eval con PyTorch y `transformers`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni comportamiento de agente.
- Capacidad multilingue: no, solo ingles.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Estudio de multiplicidad predictiva: entrenar o cargar las 20 ejecuciones (semillas 0 a 19) y comparar sus predicciones sobre el mismo test para medir el porcentaje de ejemplos donde los modelos discrepan, usando `eval_logits.npy` para analizar margenes y confianza.
- Ensemble de clasificadores pequenos: combinar los logits de varias semillas mediante votacion o promedio de probabilidades para reducir varianza en la clasificacion de noticias, aprovechando que cada modelo ocupa apenas decenas de MB.
- Analisis de calibracion e incertidumbre: usar los logits del split de test para trazar curvas de fiabilidad, calcular entropia predictiva y estudiar si la accuracy del 55,27 % se corresponde con la confianza declarada.
- Docencia y prototipado de transformers: servir como ejemplo minimo y reproducible (menos de 3 minutos de entrenamiento) para explicar atencion, pooling, LayerNorm y el ciclo completo de entrenamiento con `accelerate` y `datasets`.
- Baseline de clasificacion de noticias en ingles: punto de partida rapido para comparar tecnicas de aumento de datos, cambios de tokenizador o ajustes de hiperparametros antes de escalar a encoders preentrenados como BERT o RoBERTa.
- Pruebas de integracion de pipelines de clasificacion: validar el flujo tokenizador-modelo-postprocesado en entornos CI con un modelo de peso reducido y dependencias fijadas por `uv.lock`.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split `test` de `SetFit/20_newsgroups`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,5527 |
| Macro F1 | 0,5451 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (9,5 millones de parametros, unos 38 MB solo de pesos, mas activaciones y tokenizador); con cuantizacion no documentada, el margen es amplio.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el autor entreno en una NVIDIA GeForce RTX 5070 Ti, y el modelo cabe sin problema en RTX 3060, RTX 4090 o incluso CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: inferencia directa con PyTorch y `transformers` (el codigo de ejemplo usa `TinyTransformerClassifier.from_pretrained` y `AutoTokenizer`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo no son las vias naturales.
- Latencia y throughput estimados: no disponibles; el unico dato temporal es el entrenamiento completo en 2,7 minutos con batch 32 en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en 20newsgroups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_12-20newsgroups | 9,5 M | 512 | 0,5527 (test) | MIT | Hugging Face |
| Otras semillas de la misma serie (seeds 0-19) | 9,5 M | 512 | no disponible en esta ficha | MIT | Hugging Face |
| Encoders preentrenados tipo BERT-base | ~110 M | 512 | no disponible en esta ficha | variable | Hugging Face |

No se dispone de resultados comparativos de otros modelos sobre el mismo split en la informacion proporcionada; la unica comparacion directa posible es entre las 20 ejecuciones de la propia serie, que comparten arquitectura, datos e hiperparametros y difieren solo en la semilla.

## Limitaciones y advertencias

- Rendimiento moderado: 55,27 % de accuracy y 54,51 % de macro F1 en 20 clases implican una tasa de error cercana al 45 %, insuficiente para produccion sin un modelo mayor o preentrenado.
- Entrenado desde cero y sin preentrenamiento: no aprovecha representaciones linguisticas generales, por lo que generaliza peor que encoders preentrenados con menos datos.
- Solo ingles: no cubre otros idiomas.
- Contexto limitado a 512 tokens con truncado: documentos mas largos pierden informacion sin aviso.
- Riesgo de sobreajuste al split de test si se usa para seleccionar hiperparametros, dado que no hubo seleccion de modelo y se publica la ultima epoca.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza en la misma GPU y stack de software; en otro hardware los resultados pueden variar ligeramente.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo se distribuye sin garantias y su autoria corresponde al usuario `finetunes`; conviene conservar el aviso de copyright.
- No es un modelo generativo: no debe emplearse para tareas de generacion, dialogo, agentes ni tool calling.
- Sin datos de sesgo ni evaluaciones de robustez publicadas; el dataset 20newsgroups tiene una distribucion historica concreta de noticias que puede no reflejar dominios actuales.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_12-20newsgroups
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Tokenizador de origen: https://huggingface.co/google/multiberts-seed_0
- Codigo de entrenamiento: incluido en el repositorio del modelo, carpeta `training/` (commit `ed77409e8a17d8bbd0000a4fdbac315de17e131a`)
