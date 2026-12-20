# finetunes/tiny_transformer-seed_3-20newsgroups

## Resumen

`finetunes/tiny_transformer-seed_3-20newsgroups` es un clasificador de texto basado en un transformer encoder de tamano reducido, entrenado desde cero (sin pesos preentrenados, solo tokenizador) sobre el conjunto `SetFit/20_newsgroups`, que contiene documentos de noticias en ingles distribuidos en 20 categorias. Lo desarrolla el usuario `finetunes` y forma parte de una serie de cinco ejecuciones (semillas 0 a 4) que difieren unicamente en la semilla aleatoria, pensadas para estudiar multiplicidad predictiva.

El modelo tiene 9,53 millones de parametros, una arquitectura de 2 capas encoder con `d_model` de 256, 4 cabezas de atencion y FFN de 1024, y un pooling por media seguido de una capa lineal de clasificacion. Su relevancia es metodologica mas que de rendimiento: sirve como referencia reproducible y ligera para analizar variabilidad entre semillas, calibracion y acuerdo entre modelos en tareas de clasificacion de texto.

El contexto maximo de entrada es de 512 tokens (con truncado) y el modelo solo soporta ingles. La licencia es MIT y los pesos se distribuyen en formato safetensors y PyTorch. El rendimiento declarado en el split de test es de 0,556 de accuracy y 0,5478 de macro F1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, pre-LayerNorm, GELU, dropout 0,1) |
| Parametros totales | 9.529.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

El modelo es un transformer encoder elemental entrenado completamente desde cero. Consta de embeddings de tokens y embeddings posicionales aprendidos, 2 capas de encoder con `d_model` 256, 4 cabezas de atencion, FFN de 1024, normalizacion pre-LayerNorm, activacion GELU y dropout de 0,1. Sobre la salida del encoder se aplica mean pooling y una capa lineal de clasificacion con 20 clases.

El tokenizador se toma (solo pesos de vocabulario, no del modelo) de `google/multiberts-seed_0` en el commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`, con WordPiece sin distinguir mayusculas. El entrenamiento usa `SetFit/20_newsgroups` en el commit `f1b91292074e7cfb69be58b642d583ec262f30ed`, con `max_length` 512, 20 epocas, batch 32, optimizador AdamW con `lr` 0,0005, `weight decay` 0,01 (sin aplicar a embeddings, sesgos ni normas), 6 % de warmup lineal seguido de decaimiento lineal, `gradient clipping` 1,0 y precision fp32. No se realiza seleccion de modelo: se publica el estado tras la ultima epoca. El tiempo de entrenamiento fue de 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. No se menciona RLHF, DPO ni decodificacion especulativa.

La reproducibilidad esta documentada con semilla global 3 (Python, NumPy, PyTorch, inicializacion, dropout y orden de datos), commit del repositorio `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5`, versiones de paquetes (`accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0, `transformers` 5.27.1) y algoritmos deterministas activados, con igualdad bit a bit esperada solo en la misma GPU y pila de software.

## Capacidades

- Clasificacion de texto en 20 categorias de noticias en ingles (tarea `text-classification`).
- Inferencia sobre entradas de hasta 512 tokens, con truncado del exceso.
- Salida de logits por ejemplo, lo que permite analisis de calibracion, incertidumbre y multiplicidad predictiva (el repositorio incluye `eval_logits.npy` con los logits de todo el split de test en orden del dataset).
- Integracion con la libreria `transformers` mediante `AutoTokenizer` y la clase `TinyTransformerClassifier`.
- No soporta generacion de texto, razonamiento multi-paso, tool calling, agentes, vision, audio ni modo de pensamiento; es un clasificador puro.
- Soporte multilingue: no, solo ingles.

## Casos de uso

- Estudio de multiplicidad predictiva: al existir cinco ejecuciones con la misma arquitectura y datos pero distinta semilla, se pueden comparar predicciones y logits entre semillas para medir el desacuerdo del modelo en cada ejemplo del conjunto de test.
- Analisis de calibracion e incertidumbre: los logits exportados (`eval_logits.npy`) permiten calcular temperaturas, entropia y metricas de calibracion sobre los 20 clases sin reejecutar el modelo.
- Docencia y formacion en transformers: con 9,5 millones de parametros, 2 capas y un script de entrenamiento de 2,7 minutos, es adecuado para explicar paso a paso el ciclo completo de entrenamiento, evaluacion y publicacion de un modelo.
- Baseline ligero para clasificacion de noticias: sirve como referencia rapida (accuracy 0,556) frente a la cual comparar modelos preentrenados o enfoques clasicos como TF-IDF con regresion logistica.
- Pruebas de infraestructura de despliegue: por su tamano reducido, permite validar pipelines de inferencia (carga de safetensors, tokenizacion, batching) en entornos con recursos limitados antes de pasar a modelos mayores.
- Reproduccion cientifica: la ficha documenta semilla, commits de datasets y tokenizador, versiones de librerias y hardware, lo que facilita replicar exactamente el experimento en la misma GPU y pila de software.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `SetFit/20_newsgroups` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,5560 |
| Macro F1 | 0,5478 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (9,53 millones de parametros, unos 38 MB de pesos) mas el coste de activaciones para secuencias de hasta 512 tokens; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor entreno en una NVIDIA GeForce RTX 5070 Ti, aunque el entrenamiento completo dura 2,7 minutos, por lo que tambien es viable en GPU consumer de gama media o baja.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: carga directa con PyTorch y `transformers` mediante la clase `TinyTransformerClassifier` incluida en el repositorio (`model.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio autor indica que este modelo es una de cinco ejecuciones (semillas 0 a 4) de la misma arquitectura sobre el mismo dataset, pensadas para compararse entre si en lugar de frente a otros modelos.

| Modelo | Parametros | Contexto | Accuracy (20newsgroups test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_3-20newsgroups | 9,53 M | 512 | 0,5560 | MIT | Hugging Face |
| tiny_transformer-seed_0-20newsgroups | no disponible | no disponible | no disponible | no disponible | no disponible |
| tiny_transformer-seed_1-20newsgroups | no disponible | no disponible | no disponible | no disponible | no disponible |
| tiny_transformer-seed_2-20newsgroups | no disponible | no disponible | no disponible | no disponible | no disponible |
| tiny_transformer-seed_4-20newsgroups | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento moderado: accuracy de 0,5560 y macro F1 de 0,5478 en 20 clases, lejos de lo que ofrecen modelos preentrenados de mayor tamano; no es adecuado como clasificador de produccion sin mejora.
- Entrenado desde cero y sin seleccion de modelo: se publica el estado tras la ultima epoca, sin validacion ni early stopping, lo que puede dejar el modelo en un punto no optimo.
- Solo ingles: no soporta otros idiomas.
- Contexto limitado a 512 tokens con truncado: los documentos mas largos pierden informacion.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si hay riesgo de clasificaciones erroneas con alta confianza; los logits deben calibrarse antes de usarse en decisiones automatizadas.
- Sesgos: no se documenta analisis de sesgos; el modelo hereda los sesgos presentes en `SetFit/20_newsgroups`.
- Licencia MIT: permite uso comercial, pero al ser un modelo de investigacion sobre multiplicidad predictiva no se recomienda su uso en produccion sin evaluacion adicional.
- Reproducibilidad bit a bit garantizada solo en la misma GPU (RTX 5070 Ti) y pila de software documentada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_3-20newsgroups
- Dataset `SetFit/20_newsgroups`: https://huggingface.co/datasets/SetFit/20_newsgroups
- Tokenizador `google/multiberts-seed_0`: https://huggingface.co/google/multiberts-seed_0
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (archivo `training/models/tiny_transformer_text_classification/model.py`)
