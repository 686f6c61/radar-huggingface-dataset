# finetunes/modernbert-seed_12-ag_news

## Resumen
`finetunes/modernbert-seed_12-ag_news` es un modelo de clasificacion de texto en ingles obtenido al afinar `answerdotai/ModernBERT-base` sobre el conjunto de datos `fancyzhx/ag_news`, que agrupa noticias en cuatro categorias (mundo, deportes, negocios y ciencia/tecnologia). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones identicas en datos e hiperparametros que solo difieren en la semilla de afinado, con el objetivo declarado de estudiar la variacion entre semillas.

El modelo tiene 149.607.940 parametros en pesos completos, un tamano de repositorio de 0,6 GB y una ventana de contexto derivada de ModernBERT-base, con un max_length de entrenamiento de 128 tokens. Su interes practico no esta en la tarea en si (clasificacion de noticias es un problema resuelto con alta precision), sino en la reproducibilidad: la model card documenta commits exactos del modelo base y del dataset, versiones de todas las dependencias, hardware y semilla, y publica los logits y embeddings de evaluacion para analizar varianza entre semillas.

La relevancia actual es metodologica: sirve como referencia para medir cuanto cambia la precision de un clasificador afinado al variar unicamente la semilla, algo poco documentado en la literatura de modelos pequenos de clasificacion. Es un modelo de investigacion, no un clasificador listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder con atencion lineal y RoPE); tamano base |
| Parametros totales | 149.607.940 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | base ModernBERT-base (hasta 8.192 tokens); entrenado con max_length 128 |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | text-classification (4 clases de ag_news) |
| Tamano del repositorio | 0,6 GB |
| Modelo base | answerdotai/ModernBERT-base (commit 8949b909ec900327062f0ebf497f51aef5e6f0c8) |
| Dataset | fancyzhx/ag_news (commit eb185aade064a813bc0b7f42de02595523103ca4) |

## Arquitectura y entrenamiento
El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer de ModernBERT con atencion lineal, rotary positional embeddings (RoPE) y soporte nativo para secuencias largas (hasta 8.192 tokens). Sobre ese backbone se anade una cabeza lineal de clasificacion de 4 clases, inicializada con la semilla 12. El entrenamiento se realizo sobre la particion `train` de `fancyzhx/ag_news` durante 2 epocas, con `max_length` de 128 tokens (truncado), batch de 32 y acumulacion de gradientes 1. Optimizador AdamW con learning rate 5e-5, weight decay 0,01, schedule lineal con 6% de warmup y precision bf16.

No se aplico seleccion de modelo: se publica el checkpoint tras la ultima epoca. El tiempo de entrenamiento fue de 5,4 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. Se habilitaron algoritmos deterministas, de modo que la igualdad bit a bit solo se garantiza en la misma GPU y pila de software. Como parte del estudio de reproducibilidad, la model card incluye versiones exactas de `accelerate` (1.16.0), `datasets` (5.2.0), `huggingface-hub` (2.8.0), `numpy` (2.5.5), `scikit-learn` (1.10.0), `torch` (2.16.0) y `transformers` (5.27.1), ademas del `uv.lock` y el codigo completo de entrenamiento en la carpeta `training/` del repositorio.

## Capacidades
- Clasificacion de texto en ingles en 4 categorias de ag_news: mundo, deportes, negocios y ciencia/tecnologia.
- Inferencia directa mediante `pipeline("text-classification")` de `transformers`.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y con endpoints de Hugging Face (tag `endpoints_compatible`).
- Backbone util para extraccion de caracteristicas: la model card publica `eval_embeddings.npy` (float16) con la entrada de la capa lineal final para cada ejemplo de test.
- Ventana de contexto heredada de ModernBERT-base (hasta 8.192 tokens), aunque el modelo fue entrenado solo con 128 tokens.
- Anchura de segmentos de estudio de variabilidad: forma parte de un conjunto de 20 runs con distintas semillas.
- No soporta tool calling, function calling, agentes, generacion de texto libre ni vision. No es un modelo generativo.

## Casos de uso
- Estudio de reproducibilidad y varianza entre semillas: el caso principal. Comparando los logits de `eval_logits.npy` entre los 20 runs se cuantifica la desviacion estandar de precision y F1 atribuible unicamente a la semilla, util para calibrar umbrales de confianza en experimentos de clasificacion.
- Linea base para benchmarking de clasificadores de noticias: sirve como referencia afinada de ModernBERT-base sobre ag_news con 0,9500 de accuracy y 0,9499 de macro F1 en test, contra la que comparar fine-tunes propios o decoders generativos.
- Clasificacion rapida de titulares o entradas cortas en ingles: con `max_length` de 128 tokens, el modelo cubre titulares y leads de noticias, encajando en pipelines de enriquecimiento de feeds o alertas.
- Analisis de sensibilidad a la inicializacion de cabeza: al publicarse embeddings y logits de test, se puede evaluar el calibrado del softmax y la distribucion de errores entre categorias para decidir si merece la pena ensemblar varias semillas.
- Docencia y formacion en fine-tuning con transformers: el repositorio incluye configuracion, codigo y `uv.lock`, lo que permite reproducir el entrenamiento en una GPU consumer en minutos (5,4 min en RTX 5070 Ti).
- Deteccion de deriva de dataset: al fijar commit exacto del dataset, el modelo sirve como referencia estanca para detectar cambios en versiones futuras de `ag_news` o en la libreria `datasets`.
- Prototipado de clasificadores de texto corto en ingles: como cliente de `text-embeddings-inference` o endpoints, permite montar un servicio de inferencia ligero (0,6 GB en disco) para demos internas.

## Benchmarks y rendimiento
Datos declarados por el autor en el model-index de la model card (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| Accuracy (test, ag_news) | 0,9500 |
| Macro F1 (test, ag_news) | 0,9499 |

No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: en bf16 o fp16, alrededor de 0,6 GB de pesos mas activaciones; con cuantizacion de 8 bits o 4 bits puede operar por debajo de 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor entreno en una NVIDIA GeForce RTX 5070 Ti, y el entrenamiento completo duro 5,4 minutos.
- Cabe ampliamente en GPU consumer: RTX 3060, RTX 4060, RTX 4090, incluso iGPU modernas con suficiente memoria.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints de Hugging Face (tag `endpoints_compatible`), y exportacion a ONNX u otros formatos via `optimum` si se necesita.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada (el modelo es de 150 M parametros y secuencias de 128 tokens, por lo que el throughput es alto, pero no hay cifras publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ag_news | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/modernbert-seed_12-ag_news` | 149,6 M | hasta 8.192 (entrenado a 128) | accuracy 0,9500; macro F1 0,9499 (autor) | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| `answerdotai/ModernBERT-base` (sin afinar) | 149,6 M | hasta 8.192 | no disponible | Apache 2.0 | Hugging Face |
| Otros fine-tunes de ModernBERT-base sobre ag_news (incluidas las demas semillas de la serie) | 149,6 M | idem | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (carpeta `finetunes`) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias
- Alcance restringido al ingles y a 4 clases de ag_news; no es un clasificador general de noticias ni cubre otras taxonomias.
- Entrenado con `max_length` 128: aunque ModernBERT-base soporta hasta 8.192 tokens, el modelo no ha sido entrenado para textos largos, por lo que clasificar articulos extensos puede degradar la precision al perder contenido tras el truncado.
- No hubo seleccion de modelo: se publica el checkpoint tras la ultima epoca, sin garantia de que sea el mejor por validacion.
- Riesgo de alucinacion no aplica en el sentido generativo (no genera texto), pero si existe riesgo de clasificacion erronea en entradas fuera de dominio (titulares no periodisticos, textos multilingues o muy cortos).
- Sesgos conocidos: no se documentan en la model card; al entrenar sobre ag_news, hereda la distribucion y sesgos del dataset (predominancia de noticias en ingles, encuadres y vocabulario sesgados al genero periodistico y a la actualidad del dataset).
- Licencia Apache 2.0: permisiva para uso comercial, con obligacion de conservar avisos de licencia; sin embargo, el modelo se concibe como material de investigacion, no como servicio listo para produccion.
- Reproducibilidad bit a bit solo garantizada en el mismo hardware y pila de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, versiones exactas de librerias citadas).
- Estado muy temprano en el Hub: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_12-ag_news
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Commit del modelo base: https://huggingface.co/answerdotai/ModernBERT-base/commit/8949b909ec900327062f0ebf497f51aef5e6f0c8
- Commit del dataset: https://huggingface.co/datasets/fancyzhx/ag_news/commit/eb185aade064a813bc0b7f42de02595523103ca4
- Demos o papers adicionales: no disponibles en la informacion proporcionada
