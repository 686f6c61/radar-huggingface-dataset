# finetunes/modernbert-seed_8-ag_news

## Resumen

`modernbert-seed_8-ag_news` es un modelo de clasificacion de texto en ingles obtenido mediante fine-tuning de `answerdotai/ModernBERT-base` sobre el conjunto de datos `fancyzhx/ag_news`, que contiene noticias etiquetadas en cuatro categorias. Lo publica el usuario `finetunes` bajo licencia Apache 2.0 y esta disenado como una de las 20 ejecuciones controladas del mismo experimento, variando unicamente la semilla de fine-tuning (en este caso, la semilla 8).

El modelo resuelve el problema de clasificacion automatica de noticias en cuatro categorias (mundo, deportes, negocios y ciencia/tecnologia) con una precision declarada de 0,9508 en el split de test. Su relevancia no radica en una innovacion arquitectonica propia, sino en su caracter reproducible y en que permite estudiar la variabilidad entre semillas de entrenamiento con datos e hiperparametros identicos.

Arquitectonicamente es un encoder ModernBERT-base con 149,6 millones de parametros y una ventana de contexto de 8.192 tokens (aunque el fine-tuning se realizo con `max_length` de 128 tokens). El repositorio incluye logits y embeddings del conjunto de evaluacion para facilitar analisis posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder de tipo transformer) |
| Parametros totales | 149.607.940 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en el modelo base; fine-tuning con max_length 128 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior mediante herramientas estandar) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`), un encoder transformer de 149,6 millones de parametros. Se anade una cabeza de clasificacion lineal sobre la representacion final para las cuatro clases de `ag_news`. El conjunto de datos `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`) se uso en su split `train` para entrenamiento y `test` para evaluacion.

El fine-tuning se realizo durante 2 epocas con `max_length` de 128 tokens (truncando secuencias mas largas), batch size 32 sin acumulacion de gradientes, optimizador AdamW con learning rate 5e-05, weight decay 0.01, planificador lineal con 6% de warmup y precision bf16. No hubo seleccion de modelo: se publica el modelo de la ultima epoca. El entrenamiento completo duro 5,4 minutos sobre una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. Se habilitaron algoritmos deterministas; la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y pila de software. La semilla de fine-tuning (inicializacion de la cabeza clasificadora, dropout y orden de datos) fue 8. El codigo, configuracion y `uv.lock` completos estan en la carpeta `training/` del repositorio, y se incluyen `eval_logits.npy` (logits de cada ejemplo de test en orden del dataset) y `eval_embeddings.npy` (entrada de la capa lineal final, en float16).

## Capacidades

- Clasificacion de texto en ingles en cuatro categorias de noticias (mundo, deportes, negocios y ciencia/tecnologia).
- Inferencia directa mediante `pipeline("text-classification")` de la libreria `transformers`.
- Compatible con Text Embeddings Inference (etiqueta `text-embeddings-inference`) y con endpoints de Hugging Face.
- Reproducibilidad experimental: semilla documentada, commits fijados de modelo base y dataset, versiones exactas de paquetes y codigo de entrenamiento incluido.
- Artefactos de analisis: logits y embeddings del split de test para estudiar variabilidad entre semillas.
- No soporta tool calling, generacion de texto libre, vision, audio ni razonamiento multi-paso: es un modelo exclusivamente discriminativo de clasificacion.

## Casos de uso

- Clasificacion automatica de titulares y noticias en agregadores: el modelo asigna una de las cuatro categorias de `ag_news` con una precision declarada de 0,9508, adecuado para enrutar contenido en un pipeline de ingestion.
- Estudio de variabilidad entre semillas: al ser una de 20 ejecuciones con datos e hiperparametros identicos, permite medir la dispersion de metricas y comparar logits entre semillas usando `eval_logits.npy`.
- Analisis de estabilidad de representaciones: los embeddings de `eval_embeddings.npy` permiten estudiar como cambia la geometria de la capa previa a la clasificacion segun la semilla.
- Filtrado y etiquetado de corpus en investigacion: util para preetiquetar noticias en ingles antes de revision manual en estudios de medios o analisis de sesgo de cobertura.
- Linea base reproducible en benchmarks de clasificacion: con codigo, semilla y versiones fijadas, sirve como referencia controlada frente a otros fine-tunings sobre `ag_news`.
- Despliegue ligero en produccion: con 149,6 millones de parametros y secuencias de 128 tokens, puede servirse en CPU o en GPU de gama media mediante `transformers` o Text Embeddings Inference para tareas de clasificacion de baja latencia.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | ag_news / test | 0,9508 |
| Macro F1 | ag_news / test | 0,9508 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,3 GB para pesos (149,6 millones de parametros), mas memoria de activaciones segun batch y longitud; el modelo base cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (el propio autor uso una RTX 5070 Ti para entrenar en 5,4 minutos); para inferencia son suficientes GPUs como RTX 3060, RTX 4090 o incluso CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre en fp16, y tambien en CPU.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference (etiqueta `text-embeddings-inference`), endpoints compatibles de Hugging Face; cuantizacion posterior posible con herramientas estandar aunque no se documentan formatos concretos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ag_news | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_8-ag_news | 149,6 M | 8.192 (fine-tuning a 128) | Accuracy 0,9508 / Macro F1 0,9508 | apache-2.0 | Hugging Face |
| Otros fine-tunings de ModernBERT-base sobre ag_news (otras semillas del mismo autor) | 149,6 M | 8.192 | no disponible en esta ficha | apache-2.0 | Hugging Face |
| ModernBERT-base (sin fine-tuning) | 149,6 M | 8.192 | no disponible (no es clasificador de ag_news por defecto) | apache-2.0 | Hugging Face |
| Clasificadores BERT-base fine-tuned en ag_news | ~110 M | 512 | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos de benchmarks de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: al estar entrenado solo con `ag_news`, hereda los sesgos de ese corpus (noticias en ingles, distribucion de categorias y estilo periodistico de la fuente original); no se han auditado sesgos especificos.
- Riesgo de alucinacion: no aplica generacion de texto, pero la clasificacion puede ser erronea en dominios alejados de noticias o en textos muy largos truncados a 128 tokens.
- Limitaciones de contexto e idioma: solo ingles; el fine-tuning trunca a 128 tokens, por lo que informacion relevante mas alla de ese limite se descarta aunque el modelo base soporte 8.192.
- Uso comercial: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar las condiciones del dataset `ag_news` y del modelo base.
- Caveats de produccion: el modelo publicado es el de la ultima epoca sin seleccion de modelo; las metricas del `model-index` no estan verificadas (`verified: false`); la reproducibilidad bit a bit solo se garantiza en la misma GPU y pila de software; los archivos `eval_logits.npy` fueron reordenados al orden del split de test tras el entrenamiento, segun indica la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_8-ag_news
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
