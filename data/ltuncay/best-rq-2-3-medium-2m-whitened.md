# ltuncay/BEST-RQ-2.3-medium-2M-whitened

## Resumen

BEST-RQ-2.3-medium-2M-whitened es un codificador de audio auto-supervisado desarrollado por Ludovic Tuncay, publicado en Hugging Face bajo el identificador `ltuncay/BEST-RQ-2.3-medium-2M-whitened`. Se trata de un modelo ViT-M (Vision Transformer de tamano medio adaptado a espectrogramas de audio) entrenado con el objetivo BEST-RQ (BERT-based Speech pre-Training with Random-projection Quantizer) durante 2.000.000 de pasos de optimizacion. Su funcion es extraer representaciones (embeddings) de audio mono a 16 kHz, tanto a nivel de frame como a nivel de clip, en un espacio de 512 dimensiones.

El modelo no genera texto ni transcribe audio: es un extractor de caracteristicas (`feature-extraction`) pensado para servir como base en tareas posteriores de reconocimiento de voz, clasificacion de audio, deteccion de eventos sonoros o recuperacion por similitud. Con 38.685.216 parametros (aproximadamente 38,7 millones) y un repositorio de 0,2 GB, es lo bastante ligero para ejecutarse en GPU de consumo, lo que lo hace atractivo para prototipado e investigacion.

La variante `whitened` aplica transformaciones de blanqueado (whitening) ajustadas sobre datos equilibrados de AudioSet, de forma separada para frames y para el pooler de clip. El autor advierte explicitamente de que promediar frames blanqueados no equivale a usar `pooler_output`, un detalle critico para quien integre el modelo en un pipeline. La licencia es MIT, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-M (Vision Transformer de tamano medio) con objetivo auto-supervisado BEST-RQ |
| Parametros totales | 38.685.216 (~38,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio mono a 16 kHz; numero maximo de frames no especificado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (modelo acustico independiente del idioma; el autor no declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo sigue la familia BEST-RQ-2 descrita en el paper arXiv:2606.30700. La arquitectura es un ViT-M que opera sobre representaciones espectro-temporales del audio y produce dos salidas: `last_hidden_state` con embeddings por frame y `pooler_output` con un embedding agregado de clip, ambos de 512 dimensiones. El preentrenamiento emplea el objetivo BEST-RQ, que sustituye la prediccion de tokens discretos por una proyeccion aleatoria cuantizada: se enmascara el 80% de los parches de entrada y el modelo debe predecir los indices de un codebook esferico de e-means con 8.192 entradas.

Los datos de entrenamiento se muestrearon con una mezcla esperada del 80% de YT-Temporal-1B y el 20% de AudioSet, lo que aporta variedad acustica (habla espontanea, musica, eventos sonoros) frente a un corpus puramente de voz. El entrenamiento se prolongo durante 2.000.000 de pasos de optimizacion, aplicando decaimiento coseno en el ultimo 10% de los pasos. La innovacion diferencial de esta variante es el blanqueado posterior: se ajustan transformaciones separadas sobre datos de AudioSet balanceados para normalizar las representaciones de frame y de clip, lo que mejora la isotropia del espacio de embeddings para tareas de similitud.

## Capacidades

- Extraccion de embeddings de audio a nivel de frame (512 dimensiones por frame) y a nivel de clip (512 dimensiones por clip).
- Entrada de audio mono a 16 kHz mediante `AutoFeatureExtractor` con `trust_remote_code=True`.
- Representaciones auto-supervisadas utiles como inicializacion o congeladas para fine-tuning en tareas de habla y audio general.
- Espacio de embeddings blanqueado, adecuado para busqueda por similitud, clustering y clasificacion con cabezas ligeras.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un extractor de caracteristicas.
- No incorpora capacidades de vision, audio generativo ni thinking mode.
- Capacidades multilingues: no declaradas; al ser un modelo acustico, su comportamiento depende de los datos de preentrenamiento (principalmente ingles por YT-Temporal-1B).

## Casos de uso

- Clasificacion de eventos sonoros: congelar el encoder y entrenar una cabeza lineal sobre `pooler_output` para etiquetar clips de AudioSet o escenas urbanas; el modelo ya vio el 20% de AudioSet durante el preentrenamiento.
- Deteccion de palabras clave (keyword spotting): usar los embeddings por frame (`last_hidden_state`) como entrada a un clasificador temporal ligero para activacion por voz en dispositivos de bajo consumo.
- Recuperacion de audio por similitud: indexar `pooler_output` en una base vectorial para buscar clips acusticamente parecidos (por ejemplo, localizar fragmentos musicales o jingles en un archivo).
- Preprocesamiento para ASR: emplear los frames como caracteristicas de entrada a un decoder CTC o attention-based en lugar de MFCC o filterbanks, aprovechando la representacion aprendida.
- Segmentacion y diarizacion de hablantes: alimentar los embeddings de frame a un modelo de clustering para separar intervenciones en una reunion grabada.
- Deteccion de anomalias acusticas en entornos industriales: entrenar un autoencoder o un modelo de densidad sobre los embeddings de clip para marcar sonidos fuera de distribucion (golpes, fugas, fallos de maquinaria).
- Prototipado rapido en investigacion: al ocupar 0,2 GB y 38,7 M de parametros, cabe en una GPU de consumo y permite iterar sobre pipelines de audio sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de ASR (WER), clasificacion (mAP, accuracy) ni recuperacion, y la busqueda web no aporto datos del paper arXiv:2606.30700.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (38,7 M de parametros equivalen a ~155 MB de pesos), por lo que el modelo completo cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para el encoder, pero utiles si se procesan lotes grandes.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050 y superiores; tambien puede ejecutarse en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers con `trust_remote_code=True` (via oficial), exportacion a ONNX o TorchScript para servir con Triton u otros runtimes; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientadas a modelos generativos.
- Latencia y throughput estimados: no disponibles. Al ser un ViT-M sobre espectrogramas, el coste crece de forma aproximadamente lineal con la duracion del audio; se recomienda medir con el hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEST-RQ-2.3-medium-2M-whitened | ~38,7 M | audio mono 16 kHz | Embeddings de audio auto-supervisados | MIT | Hugging Face |
| wav2vec 2.0 Base | ~95 M | audio 16 kHz | Embeddings de habla auto-supervisados | MIT | Hugging Face |
| HuBERT Base | ~95 M | audio 16 kHz | Embeddings de habla auto-supervisados | MIT | Hugging Face |
| AST (Audio Spectrogram Transformer) | ~87 M | espectrograma | Clasificacion de audio supervisada | BSD-3 | Hugging Face |

La comparativa se limita a modelos de la misma categoria (encoders de audio de tamano pequeno-medio). BEST-RQ-2.3 ofrece un tamano menor que wav2vec 2.0 Base y HuBERT Base, y a diferencia de estos entrena sobre una mezcla de habla y audio general (YT-Temporal-1B + AudioSet), lo que puede favorecer tareas no estrictamente de voz. No se dispone de numeros de rendimiento comparativo para respaldar una recomendacion cuantitativa.

## Limitaciones y advertencias

- Modelo exclusivamente extractor de caracteristicas: no genera transcripciones ni texto; usarlo como si fuera un ASR produce resultados invalidos.
- El autor advierte de que promediar los frames blanqueados no equivale a `pooler_output`; para features de clip debe usarse el pooler.
- Requiere `trust_remote_code=True` y codigo personalizado; conviene revisar el codigo antes de cargarlo y fijar el mismo commit en los dos loaders para reproducibilidad.
- Dependencias sensibles: la model card exige versiones compatibles de PyTorch y torchaudio; desajustes pueden romper la carga.
- Preentrenamiento dominado por YT-Temporal-1B (80%), un corpus mayoritariamente en ingles: el comportamiento en otros idiomas no esta documentado.
- Riesgo de sesgos acusticos heredados de YouTube y AudioSet (dominancia de contenido occidental, musica popular y habla inglesa).
- Al ser un encoder, no hay riesgo de alucinacion textual, pero si de representaciones poco fiables en dominios acusticos alejados del entrenamiento.
- Licencia MIT: permite uso comercial, pero no se ofrece garantia ni soporte; el autor no publica una politica de uso responsable.
- Sin datos de benchmarks publicados, no es posible garantizar su rendimiento frente a alternativas consolidadas en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ltuncay/BEST-RQ-2.3-medium-2M-whitened
- Paper original BEST-RQ-2: https://arxiv.org/abs/2606.30700
- Repositorio de recetas y resultados: https://github.com/LudovicTuncay/audio-embeddings
- Coleccion de la familia BEST-RQ-2: https://huggingface.co/collections/ltuncay/best-rq-2-family-6aad761396dfe31da48ff91a
