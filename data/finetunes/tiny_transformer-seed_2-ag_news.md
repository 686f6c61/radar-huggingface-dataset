# finetunes/tiny_transformer-seed_2-ag_news

## Resumen

`tiny_transformer-seed_2-ag_news` es un clasificador de texto minimo entrenado desde cero por el usuario `finetunes` sobre el conjunto de datos `fancyzhx/ag_news`, que contiene noticias en ingles etiquetadas en cuatro categorias (World, Sports, Business y Sci/Tech). El modelo sigue una arquitectura transformer muy compacta —embeddings de tokens y posiciones aprendidas, dos capas de encoder y una cabeza lineal de clasificacion— con 9,5 millones de parametros en total.

Forma parte de una serie de cinco ejecuciones (semillas 0 a 4) que difieren unicamente en la semilla aleatoria, disenadas para estudiar la multiplicidad predictiva: el fenomeno por el cual modelos con el mismo entrenamiento pero distinta inicializacion producen predicciones divergentes en ejemplos concretos. El repositorio incluye ademas `eval_logits.npy` con los logits de todo el split de test en orden de dataset, lo que facilita analisis comparativos entre semillas.

Su relevancia es metodologica y educativa: alcanza un 91,78 % de accuracy en test con un entrenamiento de 1,2 minutos en una RTX 5070 Ti, lo que lo convierte en un banco de pruebas reproducible y barato para experimentos de incertidumbre, calibracion y ensembles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas), mean pooling + cabeza lineal |
| Parametros totales | 9.525.764 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (truncado en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en fp32) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

El modelo es un transformer encoder elemental: embedding de tokens, embedding posicional aprendido, dos capas de encoder con `d_model=256`, 4 cabezas de atencion, FFN de 1024, pre-LayerNorm, activacion GELU y dropout de 0,1. Tras el encoder aplica mean pooling sobre la secuencia y una capa lineal de clasificacion de 4 clases. El tokenizador es uncased WordPiece tomado de `google/multiberts-seed_0` (commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`), sin pesos preentrenados.

El entrenamiento se realizo desde cero sobre el split `train` de `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`) con `max_length=128`, 5 epocas, batch 64, AdamW con lr 0,0005, weight decay 0,01 (excluyendo embeddings, sesgos y normas), 6 % de warmup lineal seguido de decaimiento lineal, gradient clipping de 1,0 y precision fp32. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. La semilla global es 2 y se habilitaron algoritmos deterministas; la igualdad bit a bit solo se garantiza en la misma GPU y stack de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, Python 3.13.18, torch 2.16.0, transformers 5.27.1). Tiempo total de entrenamiento: 1,2 minutos.

## Capacidades

- Clasificacion de texto en cuatro clases sobre noticias en ingles (World, Sports, Business, Sci/Tech).
- Inferencia sobre secuencias de hasta 128 tokens; las secuencias mas largas se truncan.
- Salida de logits por clase, util para analisis de incertidumbre y calibracion.
- Reproducibilidad determinista en el mismo hardware y stack de software.
- No soporta tool calling, agentes, generacion de texto libre, vision ni audio.
- No es multilingue: solo ingles.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de este modelo (semilla 2) con los de las semillas 0, 1, 3 y 4 sobre `eval_logits.npy` para medir en que ejemplos de test discrepan las predicciones y cuantificar la incertidumbre del pipeline de entrenamiento.
- Ensenanza de transformers desde cero: el codigo de entrenamiento completo (`training/`) y el modelo de 9,5 M de parametros permiten ilustrar en minutos el ciclo completo de tokenizacion, encoder, pooling y clasificacion.
- Clasificacion rapida de titulares de noticias en ingles: con 91,78 % de accuracy en test, sirve para prototipos de enrutado de noticias por tematica en entornos con recursos muy limitados.
- Baseline en experimentos de calibracion: los logits guardados permiten evaluar tecnicas de temperatura scaling, ensembles o conformal prediction sin reentrenar.
- Pruebas de infraestructura de despliegue: por su tamano reducido es util para validar pipelines de inferencia (TorchServe, BentoML, FastAPI) antes de pasar a modelos mayores.
- Analisis de sensibilidad a la semilla en trabajos academicos: la serie de cinco semillas con el mismo dataset y configuracion constituye un diseno experimental controlado para publicaciones sobre variabilidad de modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Accuracy | ag_news | test | 0,9178 |
| Macro F1 | ag_news | test | 0,9177 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 40 MB para los pesos (9,5 M de parametros), mas el overhead de activaciones y del runtime de PyTorch; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor entreno en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090 y similares; tambien es viable en CPU.
- Opciones de despliegue: inferencia directa con PyTorch y `transformers` segun el ejemplo de la model card (`TinyTransformerClassifier.from_pretrained`). No se documentan exportaciones a ONNX, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el entrenamiento completo de 5 epocas llevo 1,2 minutos en una RTX 5070 Ti, lo que da una idea del coste computacional minimo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy ag_news (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_2-ag_news | 9,5 M | 128 tokens | 0,9178 | MIT | Hugging Face |
| Otras semillas de la misma serie (seed 0, 1, 3, 4) | 9,5 M | 128 tokens | no disponible en la informacion proporcionada | MIT | Hugging Face (mismo autor) |
| Modelos preentrenados tipo BERT-base fine-tuneados en ag_news | ~110 M | 512 tokens | no disponible en la informacion proporcionada | variable | Hugging Face |

No se dispone de datos comparativos de otros modelos en la informacion proporcionada; la comparativa se limita a la propia serie de semillas del autor, cuyo proposito es precisamente medir la variabilidad entre ejecuciones identicas salvo por la semilla.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles: no generaliza a otros idiomas.
- Dominio restringido a noticias de ag_news con cuatro clases; no es un clasificador general.
- Ventana de contexto de 128 tokens: los textos mas largos se truncan, lo que puede perder informacion relevante en articulos extensos.
- Riesgo de sobreajuste a las particularidades del split de entrenamiento de ag_news; el rendimiento en noticias reales fuera de distribucion no esta documentado.
- La metrica de accuracy y macro F1 no esta verificada (`verified: false` en el model-index).
- No hubo seleccion de modelo por validacion: se publica el estado tras la ultima epoca, por lo que no hay garantia de que sea el mejor checkpoint.
- La reproducibilidad bit a bit solo se garantiza en la misma GPU y stack de software; en otro hardware los resultados pueden variar ligeramente.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero el modelo no esta pensado para produccion en tareas criticas sin evaluacion adicional.
- No soporta generacion de texto, tool calling ni agentes; su unico uso es clasificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_2-ag_news
- Dataset ag_news: https://huggingface.co/datasets/fancyzhx/ag_news
- Tokenizador base: https://huggingface.co/google/multiberts-seed_0
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/tiny_transformer-seed_2-ag_news/tree/main/training)
