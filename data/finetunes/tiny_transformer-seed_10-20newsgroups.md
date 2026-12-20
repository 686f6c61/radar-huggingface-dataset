# finetunes/tiny_transformer-seed_10-20newsgroups

## Resumen

`tiny_transformer-seed_10-20newsgroups` es un clasificador de texto de tipo transformer encoder entrenado desde cero por el usuario `finetunes` sobre el conjunto de datos `SetFit/20_newsgroups`, que contiene documentos de noticias en ingles repartidos en 20 categorias. El modelo combina embeddings de tokens y posicionales aprendidos, dos capas de encoder transformer, pooling por media y una cabeza lineal de clasificacion, con un total de 9.529.876 parametros.

Forma parte de una familia de 20 ejecuciones (semillas 0 a 19) que solo difieren en la semilla aleatoria, disenadas para estudiar multiplicidad predictiva: como modelos con la misma arquitectura y datos pueden discrepar en sus predicciones. El repositorio incluye `eval_logits.npy` con los logits de cada ejemplo de test en orden del dataset, lo que facilita ese analisis.

Es relevante como referencia reproducible y ligera para investigacion sobre variabilidad entre semillas, calibracion y ensembles, no como modelo de proposito general. Su entrenamiento completo dura 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti y alcanza una precision de 0,554 en test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, pre-LayerNorm, GELU, dropout 0.1) |
| Parametros totales | 9.529.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado, `max_length=512`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch / safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de dimension `d_model=256`, 4 cabezas de atencion y FFN de 1024 unidades, con pre-LayerNorm, activacion GELU y dropout de 0,1. La entrada pasa por un embedding de tokens (tokenizer WordPiece sin case de `google/multiberts-seed_0` en el commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`) y un embedding posicional aprendido; tras las dos capas de encoder se aplica mean pooling y una capa lineal de clasificacion hacia 20 clases.

El entrenamiento se realizo sobre el split `train` de `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), evaluando en `test`, con secuencias truncadas a 512 tokens, 20 epocas, batch de 32, AdamW con learning rate 0,0005, weight decay 0,01 (excluyendo embeddings, sesgos y normas), 6 % de warmup lineal seguido de decaimiento lineal, clipping de gradiente 1,0 y precision fp32. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo tardo 2,7 minutos.

La reproducibilidad es un objetivo explicito del repositorio: la semilla global (Python, NumPy, PyTorch, inicializacion, dropout y orden de datos) es 10, se habilitaron algoritmos deterministas y se documentan las versiones exactas de paquetes (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, `scikit-learn` 1.10.0, `numpy` 2.5.5, `huggingface-hub` 2.8.0) y el hardware (NVIDIA GeForce RTX 5070 Ti, CUDA 13.2, cuDNN 92801, Python 3.13.18). La igualdad bit a bit solo se garantiza en la misma GPU y pila de software.

## Capacidades

- Clasificacion de texto en 20 categorias de noticias en ingles (tarea de `text-classification`).
- Generacion de logits por ejemplo via `TinyTransformerClassifier`, util para analisis de incertidumbre y ensembles.
- Inferencia rapida y ligera: 9,5 M de parametros y contexto de 512 tokens.
- Reproducibilidad determinista documentada (semilla, versiones, hardware).
- No es un modelo generativo: no produce texto, no hace razonamiento, codigo, matematicas ni vision.
- No soporta tool calling, function calling ni uso como agente.
- Multilingue: no; solo ingles.
- No dispone de modo thinking ni capacidades de audio.

## Casos de uso

- Estudio de multiplicidad predictiva: entrenar y comparar las 20 semillas de la familia para medir cuantos ejemplos de test reciben predicciones distintas y cuantificar la variabilidad del clasificador.
- Construccion de ensembles: combinar los logits de las 20 ejecuciones (almacenados en `eval_logits.npy`) mediante voto mayoritario o promedio de probabilidades para mejorar la precision respecto a una sola semilla.
- Investigacion sobre calibracion y deteccion de incertidumbre: usar los logits por ejemplo para ajustar temperatura o comparar metodos de estimacion de confianza en un clasificador pequeno y controlado.
- Docencia y formacion: ejemplo minimo y reproducible de un transformer encoder desde cero (2 capas, 9,5 M de parametros) para explicar tokenizacion, pooling y clasificacion en un aula o taller.
- Baseline rapido para clasificacion de noticias en ingles: referencia de precision (0,554) y macro F1 (0,5479) en 20newsgroups antes de probar modelos preentrenados o fine-tuned.
- Pruebas de infraestructura y pipelines de entrenamiento: validar scripts de entrenamiento determinista, integracion con `transformers` y `accelerate`, o flujos de publicacion en el Hub en menos de 3 minutos por ejecucion.
- Analisis de sensibilidad a la semilla en entornos academicos: estudiar como el orden de datos y la inicializacion afectan el rendimiento final sin seleccion de modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `SetFit/20_newsgroups` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,5540 |
| Macro F1 | 0,5479 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas o pocos cientos de MB en fp32 para 9,5 M de parametros; no disponible una cifra oficial.
- GPU recomendadas: cualquier GPU consumer moderna; el autor entreno en una NVIDIA GeForce RTX 5070 Ti (2,7 minutos por ejecucion).
- Cabe ampliamente en GPU consumer (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para inferencia.
- Opciones de despliegue: `transformers` con `AutoTokenizer` y la clase `TinyTransformerClassifier` del repositorio (`training/models/tiny_transformer_text_classification/model.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia interna, la familia completa incluye 20 ejecuciones (semillas 0 a 19) con la misma arquitectura y datos; este repositorio corresponde a la semilla 10.

## Limitaciones y advertencias

- Precision moderada (0,554 de accuracy, 0,5479 de macro F1): es un modelo pequeno entrenado desde cero, no un clasificador de estado del arte.
- Solo ingles: no soporta otros idiomas.
- Contexto limitado a 512 tokens con truncado; documentos mas largos pierden informacion.
- Riesgo de sesgos heredados del dataset `SetFit/20_newsgroups` (noticias en ingles de los anos 90), no analizado en la model card.
- No hubo seleccion de modelo: se publica el estado tras la ultima epoca, lo que puede no ser el mejor punto de la curva de entrenamiento.
- Reproducibilidad bit a bit solo garantizada en la misma GPU y pila de software; en otro hardware puede haber diferencias.
- Licencia MIT: permite uso comercial, pero el modelo no esta pensado para produccion como clasificador general.
- No es un modelo generativo ni soporta tool calling, agentes o razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_10-20newsgroups
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Tokenizer base: https://huggingface.co/google/multiberts-seed_0
