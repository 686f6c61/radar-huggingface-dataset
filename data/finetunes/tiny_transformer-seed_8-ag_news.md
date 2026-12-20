# finetunes/tiny_transformer-seed_8-ag_news

## Resumen

`tiny_transformer-seed_8-ag_news` es un clasificador de texto muy pequeno (9,5 millones de parametros) entrenado desde cero sobre el conjunto de datos `fancyzhx/ag_news`, que contiene noticias en ingles etiquetadas en cuatro categorias (World, Sports, Business y Sci/Tech). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que solo difieren en la semilla aleatoria, disenadas para estudiar la multiplicidad predictiva: hasta que punto modelos con el mismo entrenamiento pero distinta inicializacion discrepan en sus predicciones.

El modelo es un transformer encoder minimo (embedding de tokens, embedding posicional aprendido, dos capas de encoder, mean pooling y una capa lineal de clasificacion) con dimension de modelo 256, 4 cabezas de atencion y FFN de 1024. Su interes no es la competicion por rendimiento, sino la reproducibilidad: el repositorio documenta la semilla global, el commit exacto del codigo, las versiones de las librerias y el hardware empleado, y publica los logits de todo el split de test en `eval_logits.npy` para permitir analisis de desacuerdos entre semillas.

Con una precision de 0,9175 y un macro F1 de 0,9174 en test, el modelo sirve como linea base ligera y trazable para tareas de clasificacion de noticias en ingles, y como material de investigacion sobre variabilidad entre ejecuciones de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas), embedding de tokens + embedding posicional aprendido, mean pooling, cabeza lineal de clasificacion |
| Parametros totales | 9.525.764 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (entrenado y publicado en fp32) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch / safetensors (libreria `pytorch`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder elemental con `d_model` 256, 4 cabezas de atencion, FFN de 1024, pre-LayerNorm, activacion GELU y dropout de 0,1. La secuencia se representa con un embedding de tokens y un embedding posicional aprendido; tras las dos capas de encoder se aplica mean pooling sobre la secuencia y una capa lineal proyecta a las 4 clases de `ag_news`. El tokenizador es un WordPiece sin mayusculas tomado de `google/multiberts-seed_0` (solo el tokenizador, sin pesos preentrenados).

El entrenamiento se realizo desde cero sobre el split `train` de `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), con `max_length` 128, 5 epocas, batch de 64, AdamW con learning rate 0,0005, weight decay 0,01 (excluido en embeddings, sesgos y normas), warmup lineal del 6 % seguido de decaimiento lineal, gradient clipping de 1,0 y precision fp32. No hubo seleccion de modelo: se publica el modelo tras la ultima epoca. El entrenamiento completo tardo 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. No se empleo RLHF, DPO ni datos externos al dataset.

## Capacidades

- Clasificacion de texto en ingles en 4 categorias de noticias (World, Sports, Business, Sci/Tech).
- Inferencia sobre secuencias de hasta 128 tokens; las secuencias mas largas se truncan.
- Salida de logits por clase, lo que permite probabilidades, umbrales y analisis de calibracion.
- Reproducibilidad determinista documentada: semilla global 8, commit de codigo `ed77409e8a17d8bbd0000a4fdbac315de17e131a` y versiones exactas de librerias.
- Publicacion de `eval_logits.npy` con los logits de todos los ejemplos de test en orden de dataset, pensado para comparar predicciones entre semillas.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Clasificacion automatica de titulares de noticias: el modelo asigna cada titular a una de las cuatro categorias de `ag_news` con un coste computacional minimo, adecuado para etiquetar grandes volumenes en pipelines de ingestas de prensa.
- Linea base reproducible en investigacion: al fijar semilla, commit y versiones, sirve como referencia controlada para comparar tecnicas de regularizacion o arquitecturas en clasificacion de texto.
- Estudio de multiplicidad predictiva: junto con las otras 19 semillas de la serie y `eval_logits.npy`, permite medir la tasa de desacuerdo entre modelos identicos en entrenamiento y distintos en inicializacion.
- Filtrado de contenidos en tiempo real: su tamano de 9,5 M de parametros y su contexto de 128 tokens permiten desplegarlo en CPU para clasificar flujos de titulares o resumenes breves con latencia baja.
- Prototipado en entornos con recursos limitados: al caber en cualquier GPU de consumo e incluso en CPU, es util para validar pipelines de datos y metricas antes de invertir en modelos mayores.
- Educacion y docencia: el codigo de entrenamiento completo y el modelo de dos capas permiten ilustrar el ciclo completo de entrenamiento de un transformer desde cero, incluida la tokenizacion WordPiece y el mean pooling.
- Analisis de sesgos y calibracion por categoria: los logits por ejemplo facilitan estudiar que clases concentran los errores y como varian entre semillas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | `fancyzhx/ag_news` / test | 0,9175 |
| Macro F1 | `fancyzhx/ag_news` / test | 0,9174 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (9,5 M de parametros, aproximadamente 38 MB de pesos, mas activaciones para batch y secuencias de 128 tokens).
- GPU recomendadas: cualquier GPU moderna; el autor entreno en una NVIDIA GeForce RTX 5070 Ti, pero el modelo cabe holgadamente en GPU de consumo como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 1 GB de VRAM; tambien es viable en CPU para inferencia por lotes.
- Opciones de despliegue: PyTorch con la clase `TinyTransformerClassifier` incluida en el repositorio (`training/models/tiny_transformer_text_classification/`) y el tokenizador de `transformers`; no se documentan exportaciones a ONNX, GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles; el unico dato temporal publicado es el tiempo de entrenamiento (1,2 minutos para 5 epocas en una RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en ag_news (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tiny_transformer-seed_8-ag_news` | 9,5 M | 128 tokens | 0,9175 | MIT | Hugging Face |
| Otras semillas de la serie `tiny_transformer-seed_N-ag_news` | 9,5 M | 128 tokens | no disponible en esta ficha | MIT | Hugging Face (mismo autor) |
| Modelos preentrenados tipo BERT-base fine-tuned en ag_news | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas preentrenadas no se puede completar con datos verificados en la informacion proporcionada; el modelo debe entenderse como una linea base desde cero, no como un competidor de encoders preentrenados de mayor tamano.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles y sobre un unico dataset de noticias; el dominio de aplicacion es estrecho y no se garantiza generalizacion a otros generos textuales.
- Contexto maximo de 128 tokens: titulares o parrafos largos se truncan, con perdida de informacion.
- Riesgo de alucinacion no aplica en sentido generativo (no produce texto libre), pero si existe riesgo de clasificaciones erroneas o poco calibradas en categorias ambiguas.
- Sesgos conocidos: no se documentan analisis de sesgo; al derivar de `ag_news`, hereda la distribucion y los sesgos de ese corpus.
- Sin seleccion de modelo: se publica el checkpoint de la ultima epoca, no el mejor segun validacion, por lo que puede no ser el punto optimo de rendimiento.
- Reproducibilidad bit a bit solo garantizada en el mismo modelo de GPU y pila de software; en otro hardware los resultados pueden diferir ligeramente.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero el modelo no incluye garantias.
- No dispone de cuantizaciones publicadas ni de integracion con servidores de inferencia estandar, por lo que su despliegue requiere cargar la clase personalizada del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_8-ag_news
- Dataset `fancyzhx/ag_news`: https://huggingface.co/datasets/fancyzhx/ag_news
- Tokenizador de referencia `google/multiberts-seed_0`: https://huggingface.co/google/multiberts-seed_0
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/tiny_transformer-seed_8-ag_news/tree/main/training)
