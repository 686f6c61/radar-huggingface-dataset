# DeepFense/EmoFake_Wav2Vec2_AASIST_NoAug_Unfrozen_Seed240

## Resumen

EmoFake_Wav2Vec2_AASIST_NoAug_Unfrozen_Seed240 es un detector binario de deepfakes de voz desarrollado por DeepFense. Combina un codificador auto-supervisado de habla XLS-R-300M (fairseq) como frontend con una arquitectura AASIST como backend de clasificacion, y se ha afinado sobre el conjunto de datos EmoFake. A diferencia de la variante congelada del mismo estudio, aqui el frontend SSL se entrena de forma completa junto con el backend.

El modelo resuelve la tarea de discriminacion entre audio real (bonafide) y audio sintetico o manipulado (spoof), con etiquetas 0=spoof y 1=bonafide. Es una de las tres ejecuciones independientes (semillas 2, 42 y 240) del estudio, no un ensemble. Su relevancia radica en que documenta un protocolo de evaluacion reproducible con resultados held-out en tres conjuntos: EmoFake, InTheWild y ASV19.

El repositorio ocupa 3,8 GB e incluye el checkpoint `best_model.pth`, configuraciones YAML, metricas de validacion y test, manifiestos de procedencia y sumas SHA-256. La licencia de los pesos no se declara de forma explicita; el codigo DeepFense es Apache-2.0 y el dataset EmoFake se distribuye bajo CC BY-NC-ND 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Frontend XLS-R-300M (wav2vec2 SSL, fairseq) + backend AASIST |
| Parametros totales | no disponible (XLS-R-300M implica ~300 M en el frontend; total exacto no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 64.600 muestras a 16 kHz (~4,04 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (XLS-R es multilingue por preentrenamiento, pero no se declara en la ficha) |
| Licencia | no disponible para los pesos; codigo DeepFense Apache-2.0; dataset EmoFake CC BY-NC-ND 4.0 |
| Formato de pesos | PyTorch (`best_model.pth`, diccionario `model_state` de DeepFense) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas. El frontend es XLS-R-300M, un codificador wav2vec2 auto-supervisado preentrenado por fairseq, inicializado desde `xlsr2_300m.pt` (SHA-256 `b08927597f2c9eb2ebd7dcc3ac78ee4b5f6021cbac4b3a6c5a9deec445d80ed9`). El backend es AASIST, una arquitectura de clasificacion anti-spoofing cuya configuracion exacta queda definida en el YAML guardado. En esta variante `model.frontend.args.freeze` se cambia de `true` a `false`, de modo que tanto el frontend como el backend se entrenan. No se parte del checkpoint congelado, sino del inicializador preentrenado.

La receta de entrenamiento usa las particiones oficiales train/validation de EmoFake, audio a 16 kHz, primeros 64.600 muestras (los clips mas cortos se rellenan repitiendo, sin recorte aleatorio), sin aumento de datos, batch size 16, Adam con learning rate 0,0001 y weight decay 0,0001, scheduler exponencial con gamma 0,9, maximo 10 epocas y early stopping con paciencia 3. La seleccion del checkpoint se hace por mejor EER de validacion. La funcion de perdida es entropia cruzada con pesos [1,0, 1,0]. Entorno: PyTorch 2.4.1+cu121 y CUDA 12.1.

## Capacidades

- Clasificacion binaria de audio de habla: real (bonafide) frente a sintetico o manipulado (spoof).
- Deteccion de deepfakes de voz en clips de hasta ~4,04 s (64.600 muestras a 16 kHz).
- Salida mediante logits; el estudio reporta dos puntuaciones: diferencia de logits (`logit_bonafide - logit_spoof`) y logit bonafide del proyecto.
- Inferencia sobre audio de 16 kHz; clips mas cortos se rellenan por repeticion antes de la evaluacion.
- No soporta tool calling, agentes, vision, audio generativo ni razonamiento multi-paso: es un clasificador puro.
- Capacidades multilingues no declaradas, aunque el frontend XLS-R tiene preentrenamiento multilingue.

## Casos de uso

- Moderacion de contenido en plataformas de audio: clasificar clips subidos por usuarios para marcar posibles voces sinteticas antes de su publicacion, usando la ventana fija de 64.600 muestras.
- Verificacion en llamadas y atencion al cliente: analizar fragmentos de audio de ~4 s para detectar intentos de suplantacion con voz clonada en canales telefonicos.
- Investigacion en deteccion de deepfakes: punto de partida reproducible con semillas documentadas y metricas held-out en EmoFake, InTheWild y ASV19 para comparar variantes congeladas frente a no congeladas.
- Auditoria de datasets de voz: filtrar corpus de habla antes de usarlos en entrenamiento de modelos TTS o ASR, descartando muestras etiquetadas como spoof.
- Evaluacion de sistemas anti-spoofing: usar el modelo como referencia o linea base en estudios comparativos de deteccion de audio sintetico.
- Analisis forense de audio: apoyo a peritos que necesitan una puntuacion cuantitativa de probabilidad de bonafide sobre segmentos cortos de grabacion.
- Pruebas de robustez: evaluar el comportamiento del detector frente a distintos generadores de voz sintetica en conjuntos como InTheWild o ASV19.

## Benchmarks y rendimiento

Resultados held-out publicados para la semilla 240 (evaluaciones fijas de 64.600 muestras, no de utterance completa):

| Conjunto objetivo | Enunciados | EER diferencia de logits (%) | EER score del proyecto (%) |
|---|---:|---:|---:|
| EmoFake | 35.000 | 0,4571 | 0,4464 |
| InTheWild | 31.779 | 13,8044 | 13,7952 |
| ASV19 | 71.237 | 55,6355 | 55,6355 |

Mejor EER de validacion (score del proyecto): 0,0000 % en la epoca 2, paso 6826. El EER se calcula con el punto de tradeoff agrupado por empates mas cercano, sin inversion de polaridad. Las particiones de test no se usaron para seleccionar checkpoints. `study_summary.json` recoge medias y desviaciones estandar muestrales por semilla, sin agrupar resultados entre semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un frontend de ~300 M de parametros y ventanas de 64.600 muestras, se espera un consumo moderado (del orden de pocos GB en FP32/FP16), pero no hay cifra publicada.
- GPU recomendadas: no disponible; el entrenamiento se ejecuto en un cluster con CUDA 12.1 y PyTorch 2.4.1+cu121.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el modelo requiere el entorno de DeepFense con dependencias de fairseq.
- Opciones de despliegue: DeepFense (`test.py --config ... --checkpoint ...`), cargando `best_model.pth` con `strict=True`; no se mencionan exportaciones a GGUF, ONNX ni integracion con vLLM, llama.cpp, Ollama o TGI (no aplica, es un clasificador de audio).
- Latencia y throughput: no disponibles.
- Nota de despliegue: es necesario editar `config.yaml` para apuntar `model.frontend.args.ckpt_path` a `xlsr2_300m.pt`, las rutas de Parquet locales y los directorios de salida escribibles. El dataset EmoFake publicado en Hugging Face usa shards con audio embebido que deben materializarse antes de usar datasets basados en rutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmoFake_Wav2Vec2_AASIST_NoAug_Unfrozen_Seed240 | ~300 M en frontend (total no disponible) | 64.600 muestras (~4,04 s) | EER EmoFake 0,4464 %; InTheWild 13,7952 %; ASV19 55,6355 % | Pesos no disponible; codigo Apache-2.0; dataset CC BY-NC-ND 4.0 | Hugging Face (0 descargas, 0 likes) |
| EmoFake_Wav2Vec2_AASIST_NoAug_Seed240 (variante congelada) | ~300 M en frontend | 64.600 muestras | no disponible en esta ficha | no disponible | Hugging Face |
| Otras semillas del estudio (2 y 42) | ~300 M en frontend | 64.600 muestras | medias y desviaciones en `study_summary.json`, no detalladas aqui | no disponible | Hugging Face |

No se han identificado en la informacion proporcionada otros modelos comparables de deteccion de deepfakes de voz con datos publicados.

## Limitaciones y advertencias

- La licencia de los pesos no esta declarada; el codigo es Apache-2.0 pero no se infiere licencia de pesos a partir de la del codigo. Uso previsto: investigacion en deteccion de deepfakes de voz.
- El dataset EmoFake retiene terminos CC BY-NC-ND 4.0, lo que restringe uso comercial y obras derivadas del dataset.
- Evaluacion limitada a ventanas fijas de 64.600 muestras; no se han publicado resultados sobre utterance completa.
- Rendimiento muy degradado en dominios fuera de EmoFake: EER de 13,8 % en InTheWild y 55,6 % en ASV19, lo que indica escasa generalizacion a otros conjuntos y generadores.
- El EER de validacion de 0,0000 % sugiere posible sobreajuste al conjunto de validacion de EmoFake; conviene tratar las cifras de EmoFake con cautela.
- Riesgo de alucinacion no aplica (clasificador), pero si de falsos positivos y negativos en audio real con ruido o condiciones acusticas distintas.
- Requiere un entorno especifico (DeepFense en commit `3f2fe1146c48ea4bacc480dd96d806b6c72c09cf`, dependencias de fairseq, asset `xlsr2_300m.pt`) y pasos manuales de configuracion; el comando `test.py` no se reejecuto tras la subida.
- No es un ensemble: es una ejecucion independiente de la semilla 240; los resultados no deben promediarse con otras semillas.
- Sesgos conocidos no documentados; idiomas soportados no declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepFense/EmoFake_Wav2Vec2_AASIST_NoAug_Unfrozen_Seed240
- Variante congelada (semilla 240): https://huggingface.co/DeepFense/EmoFake_Wav2Vec2_AASIST_NoAug_Seed240
- Dataset EmoFake: https://huggingface.co/datasets/DeepFense/EmoFake
- Codigo DeepFense: https://github.com/Yaselley/deepfense-framework
