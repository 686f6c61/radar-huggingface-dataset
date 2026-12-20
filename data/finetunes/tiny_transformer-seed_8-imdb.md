# finetunes/tiny_transformer-seed_8-imdb

## Resumen

`tiny_transformer-seed_8-imdb` es un clasificador de texto binario entrenado desde cero (from scratch) por el usuario `finetunes` sobre el conjunto de datos `stanfordnlp/imdb`, orientado a la clasificacion de resenas de peliculas en positivo o negativo. El modelo emplea una arquitectura transformer encoder minima: embedding de tokens, embedding posicional aprendido, dos capas de encoder y un pooling por media seguido de una capa lineal de clasificacion, con un total de 9.525.250 parametros.

Forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que difieren unicamente en la semilla aleatoria, disenada para estudiar multiplicidad predictiva: como modelos identicos en arquitectura y datos pueden producir predicciones distintas segun la inicializacion. El repositorio incluye ademas `eval_logits.npy` con los logits de cada ejemplo del split de test, lo que facilita analisis comparativos entre semillas.

Su relevancia es metodologica y educativa mas que de produccion: es un punto de referencia reproducible, ligero y de licencia MIT para experimentos de clasificacion de texto, estudios de varianza entre semillas y validacion de pipelines de entrenamiento deterministas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU) con mean pooling y clasificador lineal |
| Parametros totales | 9.525.250 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | No disponible (entrenado y publicado en fp32) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch / safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder elemental entrenado desde cero. La arquitectura consta de un embedding de tokens junto a un embedding posicional aprendido, dos capas de encoder con cuatro cabezas de atencion, dimension de modelo 256 y capa feed-forward de 1024, con pre-LayerNorm, activacion GELU y dropout de 0.1. Tras el encoder se aplica mean pooling sobre la secuencia y una capa lineal de dos clases para la clasificacion binaria.

El entrenamiento se realizo sobre el split `train` de `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`) y se evaluo en `test`. Se uso un tokenizador WordPiece sin mayusculas derivado de `google/multiberts-seed_0` (solo tokenizador, sin pesos). La configuracion de entrenamiento fue: max_length 512 con truncado, 10 epocas, batch 32, optimizador AdamW con learning rate 0.0005, weight decay 0.01 (sin aplicar a embeddings, sesgos ni normas), 6% de warmup lineal seguido de decaimiento lineal, gradient clipping de 1.0 y precision fp32. No hubo seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo total de entrenamiento fue de 3.3 minutos en una NVIDIA GeForce RTX 5070 Ti. La semilla global (Python, NumPy, PyTorch, inicializacion, dropout y orden de datos) fue 8, con algoritmos deterministas habilitados.

## Capacidades

- Clasificacion binaria de texto en ingles (sentimiento positivo o negativo en resenas de peliculas).
- Generacion de logits por ejemplo, utiles para analisis de incertidumbre y comparacion entre semillas.
- Inferencia ligera en CPU o GPU de gama baja gracias a sus 9.5 millones de parametros.
- Reproducibilidad determinista bajo el mismo hardware y stack de software.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada al ingles (tokenizador WordPiece uncased).

## Casos de uso

- Clasificacion de resenas de peliculas: el modelo puede etiquetar resenas como positivas o negativas en pipelines de analisis de sentimiento sobre dominios similares a IMDB, con una precision reportada de 0.8594 en test.
- Estudio de multiplicidad predictiva: al disponer de 20 semillas y de `eval_logits.npy`, permite medir la varianza de las predicciones entre modelos identicos en arquitectura y datos, un caso de uso central del repositorio.
- Linea base para experimentos academicos: sirve como referencia ligera frente a modelos preentrenados como BERT, permitiendo cuantificar la ganancia de transferencia frente a entrenamiento desde cero.
- Validacion de pipelines de entrenamiento deterministas: con semilla fija y algoritmos deterministas, es util para comprobar que un entorno de entrenamiento (versiones de PyTorch, CUDA, cuDNN) reproduce resultados bit a bit en el mismo hardware.
- Prototipado rapido en entornos con recursos limitados: al entrenar en 3.3 minutos en una GPU consumer y ocupar apenas unos megas de pesos, permite iterar rapidamente sobre tecnicas de clasificacion.
- Filtrado de contenido en herramientas internas: puede emplearse como clasificador auxiliar para descartar o priorizar resenas en ingles dentro de un pipeline de datos, siempre con validacion adicional por su tamano reducido.
- Docencia y demostracion de transformers: su arquitectura minimalista (2 capas, 4 cabezas) lo hace adecuado para explicar el funcionamiento interno de un encoder y el flujo de tokenizacion, embedding, atencion y pooling.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Accuracy | stanfordnlp/imdb | test | 0.8594 |
| Macro F1 | stanfordnlp/imdb | test | 0.8594 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para los 9.5 millones de parametros, mas el overhead de activaciones para secuencias de hasta 512 tokens.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entreno en una NVIDIA GeForce RTX 5070 Ti, pero el modelo cabe holgadamente en GPUs como RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU consumer y tambien en CPU; la inferencia en CPU es viable para lotes pequenos.
- Opciones de despliegue: PyTorch nativo con `transformers` (cargando `TinyTransformerClassifier` y el tokenizador), exportacion a ONNX no documentada, y despliegue via FastAPI o similares; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (formatos GGUF no disponibles).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento completo (10 epocas sobre IMDB) tardo 3.3 minutos en una RTX 5070 Ti, lo que da una idea del bajo coste computacional.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia cualitativa, el modelo se situa en la categoria de clasificadores de sentimiento ligeros entrenados desde cero, frente a alternativas preentrenadas como BERT-base (110 millones de parametros) o DistilBERT (66 millones), que suelen superar el 0.90 de accuracy en IMDB pero requieren mucho mas computo de entrenamiento y no forman parte de una serie de semillas para estudios de multiplicidad. No se dispone de cifras verificadas de esos modelos en la informacion proporcionada, por lo que no se incluye tabla comparativa con valores.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no soporta otros idiomas.
- Dominio muy acotado (resenas de peliculas de IMDB); el rendimiento puede degradarse en otros generos textuales.
- Ventana de contexto limitada a 512 tokens con truncado, lo que descarta informacion en resenas largas.
- Riesgo de sobreajuste al dataset de entrenamiento y de sesgos heredados de las resenas de IMDB (opiniones sesgadas hacia ciertos generos o peliculas).
- Accuracy de 0.8594 en test, inferior a clasificadores preentrenados habituales; no apto para produccion sin validacion adicional.
- No hubo seleccion de modelo: se publica el estado tras la ultima epoca, sin garantia de ser el mejor checkpoint.
- Reproducibilidad bit a bit solo garantizada en el mismo modelo de GPU y stack de software (PyTorch 2.16.0, CUDA 13.2, cuDNN 92801, Python 3.13.18).
- Licencia MIT: permite uso comercial, pero el modelo carece de garantias y de soporte del autor.
- Ausencia de cuantizaciones publicadas (GGUF, etc.) y de integracion documentada con servidores de inferencia como vLLM o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_8-imdb
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Tokenizador base: https://huggingface.co/google/multiberts-seed_0
- Repositorio de codigo de entrenamiento: incluido en el propio repo del modelo (carpeta `training/`)
