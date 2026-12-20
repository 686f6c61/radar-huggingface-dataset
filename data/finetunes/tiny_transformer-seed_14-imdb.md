# finetunes/tiny_transformer-seed_14-imdb

## Resumen

`tiny_transformer-seed_14-imdb` es un clasificador de texto binario entrenado desde cero sobre el conjunto de datos `stanfordnlp/imdb` (resenas de peliculas en ingles, dos clases: positiva y negativa). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que difieren unicamente en la semilla aleatoria, con el objetivo de estudiar la multiplicidad predictiva (predictive multiplicity) en modelos pequenos.

El modelo es un transformer encoder elemental de 9,5 millones de parametros: embedding de tokens, embedding posicional aprendido, dos capas de encoder, mean pooling y una cabeza lineal de clasificacion. No emplea pesos preentrenados: solo reutiliza el tokenizador WordPiece sin caja (uncased) de `google/multiberts-seed_0`. Alcanza un 86,57 % de accuracy y de macro F1 en la particion de test del dataset.

Su relevancia es fundamentalmente metodologica y educativa: sirve como referencia reproducible y ligera para analizar variabilidad entre semillas, calibracion, desacuerdo entre modelos y comportamiento de clasificadores entrenados desde cero, no como un modelo de produccion para tareas generales de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas), embedding de tokens + embedding posicional aprendido, mean pooling, cabeza lineal |
| Parametros totales | 9.525.250 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado, `max_length=512`) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32, sin variantes cuantizadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `pytorch`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de dos capas con `d_model=256`, 4 cabezas de atencion y una red feed-forward de 1024 unidades, con pre-LayerNorm, activacion GELU y dropout de 0,1. La entrada se procesa con un tokenizador WordPiece sin caja tomado de `google/multiberts-seed_0` (commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`), sin pesos preentrenados asociados. Tras las capas de encoder se aplica mean pooling sobre la secuencia y una proyeccion lineal a dos clases.

El entrenamiento se realizo desde cero sobre la particion `train` de `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), con 10 epocas, tamano de lote 32, AdamW con learning rate 0,0005 y weight decay 0,01 (no aplicado a embeddings, sesgos ni normas), calentamiento lineal del 6 % seguido de decaimiento lineal, recorte de gradiente 1,0 y precision fp32. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo duro 7,0 minutos en una NVIDIA GeForce RTX 5070 Ti. La semilla global (Python, NumPy, PyTorch, inicializacion, dropout y orden de datos) es 14, con algoritmos deterministas activados; la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y pila de software. El repositorio incluye `eval_logits.npy` con los logits de cada ejemplo de test en el orden del dataset.

## Capacidades

- Clasificacion binaria de texto (sentimiento positivo o negativo) en ingles.
- Procesamiento de documentos de hasta 512 tokens, con truncado del resto.
- Inferencia rapida y determinista en CPU o GPU de gama baja dado su tamano reducido.
- Salida de logits por clase, util para analisis de calibracion y umbrales personalizados.
- Generacion de texto: no soportada.
- Razonamiento, codigo y matematicas: no soportadas.
- Tool calling y function calling: no soportados.
- Uso en agentes o razonamiento multi-paso: no soportado.
- Capacidades multilingues: limitadas al ingles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo forma parte de una serie de 20 ejecuciones con distintas semillas sobre el mismo dataset; comparando sus logits (`eval_logits.npy`) se puede medir el desacuerdo entre modelos y la variabilidad de las predicciones cerca del umbral.
- Analisis de sentimiento en resenas de productos o peliculas en ingles: con un contexto de 512 tokens y un 86,57 % de accuracy en el dominio de resenas, es adecuado para prototipos de clasificacion de opiniones breves o medianas.
- Filtrado y enrutamiento de contenido en pipelines de datos: por su bajo coste computacional y su licencia MIT, puede usarse para etiquetar grandes volumenes de texto en ingles antes de pasarlos a modelos mayores.
- Linea base en experimentos de investigacion: sirve como referencia reproducible (semilla, commits y versiones fijadas) frente a la que comparar modelos preentrenados o tecnicas de ajuste fino en clasificacion de texto.
- Docencia y formacion: al ser un transformer entrenado desde cero con codigo incluido en el repositorio, es util para explicar el funcionamiento interno de un encoder y el efecto de la semilla en el entrenamiento.
- Evaluacion de calibracion y umbrales: los logits por ejemplo permiten ajustar el umbral de decision o aplicar tecnicas de calibracion para reducir falsos positivos en un dominio concreto.
- Analisis de sesgo y robustez en resenas: al estar entrenado solo con `stanfordnlp/imdb`, puede emplearse para estudiar como un modelo pequeno generaliza (o no) a dominios cercanos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | `stanfordnlp/imdb` / test | 0,8657 |
| Macro F1 | `stanfordnlp/imdb` / test | 0,8657 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (9,5 M de parametros, unos 38 MB de pesos, mas activaciones para secuencias de hasta 512 tokens).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti en 7 minutos. Para inferencia basta una GPU integrada o incluso CPU.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (GTX 10xx en adelante, RTX 20xx/30xx/40xx/50xx), y tambien en CPU.
- Opciones de despliegue: PyTorch con `transformers` (cargando `TinyTransformerClassifier` desde el repositorio), exportacion a ONNX o TorchScript; no se proporcionan pesos GGUF ni integracion directa con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano y arquitectura se espera una latencia de milisegundos por lote pequeno en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en IMDB (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tiny_transformer-seed_14-imdb` | 9,5 M | 512 tokens | 0,8657 | MIT | Hugging Face |
| `tiny_transformer-seed_*` (otras 19 semillas de la misma serie) | 9,5 M | 512 tokens | no disponible | MIT | Hugging Face |
| `google/multiberts-seed_0` (solo tokenizador usado aqui) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos con otros clasificadores de sentimiento en la informacion proporcionada; las cifras de las otras semillas y de modelos preentrenados no estan disponibles en este contexto.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre resenas de peliculas en ingles: el rendimiento fuera de ese dominio o en otros idiomas no esta garantizado.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si de clasificaciones erroneas en textos ambiguos, sarcasticos o fuera de distribucion.
- Sesgos conocidos: los heredados de `stanfordnlp/imdb` (vocabulario, tematicas y estilo de las resenas de la epoca del dataset); no se han publicado analisis de sesgo.
- Truncado a 512 tokens: los textos mas largos pierden informacion, lo que puede degradar la prediccion.
- Sin seleccion de modelo: se publica el estado tras la ultima epoca, sin garantia de que sea el mejor checkpoint.
- Reproducibilidad limitada: la igualdad bit a bit solo se garantiza con la misma GPU y pila de software (Python 3.13.18, torch 2.16.0, transformers 5.27.1, CUDA 13.2).
- Licencia MIT: permite uso comercial y modificacion, pero sin garantias por parte del autor.
- No es un modelo de proposito general: no genera texto, no razona y no soporta tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_14-imdb
- Dataset `stanfordnlp/imdb`: https://huggingface.co/datasets/stanfordnlp/imdb
- Tokenizador base `google/multiberts-seed_0`: https://huggingface.co/google/multiberts-seed_0
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (archivo `model.py` en `training/models/tiny_transformer_text_classification/`)
