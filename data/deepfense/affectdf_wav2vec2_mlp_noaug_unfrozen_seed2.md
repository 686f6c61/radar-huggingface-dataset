# DeepFense/AffectDF_Wav2Vec2_MLP_NoAug_Unfrozen_Seed2

## Resumen

AffectDF_Wav2Vec2_MLP_NoAug_Unfrozen_Seed2 es un detector binario de deepfakes de voz desarrollado por DeepFense. Se basa en el codificador auto-supervisado XLS-R-300M (fairseq) con un cabezal MLP, entrenado sobre el conjunto AffectDF. A diferencia de la variante congelada del mismo proyecto, aqui el frontend SSL se entrena de forma completa (unfrozen), partiendo del inicializador preentrenado XLS-R-300M y no del checkpoint congelado.

El modelo resuelve la tarea de clasificacion audio-classification para distinguir entre audio spoof (etiqueta 0) y bonafide (etiqueta 1). Es una de tres ejecuciones independientes (seeds 2, 42 y 240), no un ensemble. Su relevancia radica en que documenta de forma reproducible el efecto de descongelar el frontend SSL en deteccion de deepfakes de voz, con resultados held-out completos sobre AffectDF, InTheWild y ASV19.

El repositorio ocupa 3,8 GB e incluye checkpoint, configuraciones, metricas, historial de validacion, manifiestos de protocolo y sumas SHA-256. La seleccion de checkpoint se hizo por EER de validacion (0,5662 % en la epoca 4, paso 21752).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLS-R-300M (wav2vec2, fairseq) como frontend SSL + MLP como backend |
| Parametros totales | no disponible (el frontend XLS-R-300M ronda los 300 M; el total exacto no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 64.600 muestras a 16 kHz (aprox. 4,04 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible para los pesos; datos AffectDF bajo CC BY-NC 4.0; codigo DeepFense Apache-2.0 |
| Formato de pesos | PyTorch (`best_model.pth`, diccionario `model_state` de DeepFense) |

## Arquitectura y entrenamiento

El modelo combina un frontend XLS-R-300M preentrenado (self-supervised speech encoder de fairseq) con un backend MLP cuya arquitectura exacta se especifica en la configuracion guardada. En esta variante el frontend no esta congelado: tanto frontend como backend se entrenan, partiendo del inicializador `xlsr2_300m.pt` (SHA-256 `b08927597f2c9eb2ebd7dcc3ac78ee4b5f6021cbac4b3a6c5a9deec445d80ed9`).

Receta de entrenamiento: particiones oficiales train/validation de AffectDF; audio a 16 kHz con los primeros 64.600 muestras (clips mas cortos se repiten con padding, sin recorte aleatorio); sin aumento de datos; batch size 16; Adam con learning rate 0,0001 y weight decay 0,0001; scheduler exponencial con gamma 0,9; maximo 10 epocas con early stopping de paciencia 3; cross-entropy con pesos [1,0, 1,0]; etiquetas 0=spoof, 1=bonafide. Entorno PyTorch 2.4.1+cu121 con CUDA 12.1. La seleccion de checkpoint usa el mejor EER de validacion.

## Capacidades

- Clasificacion binaria de audio en dos clases: spoof (0) y bonafide (1).
- Deteccion de deepfakes de voz sobre clips de hasta 64.600 muestras a 16 kHz.
- Inferencia con dos puntuaciones: diferencia de logits (`logit_bonafide - logit_spoof`) y project score (logit bonafide).
- Integracion con el framework DeepFense mediante su diccionario `model_state`.
- Evaluacion reproducible con `test.py` o con `evaluation_reference.py` (este ultimo requiere el layout original del estudio, codigo DeepFense, Slurm y datasets del cluster).
- No soporta generacion de texto, tool calling, agentes, vision ni audio generativo: es un clasificador de audio.

## Casos de uso

- Moderacion de contenido en plataformas de audio: clasificar clips subidos por usuarios como bonafide o spoof antes de publicarlos, usando la puntuacion de logit como umbral configurable.
- Verificacion en sistemas de atencion al cliente telefonica: detectar voces sinteticas en llamadas grabadas para marcar posibles intentos de fraude.
- Investigacion en deteccion de deepfakes: linea base reproducible para comparar el efecto de descongelar el frontend SSL frente a la variante congelada del mismo proyecto.
- Evaluacion de robustez entre dominios: el modelo incluye resultados held-out sobre InTheWild y ASV19, util para estudiar generalizacion fuera de AffectDF.
- Auditoria de datasets de voz: filtrar muestras sinteticas en corpus de entrenamiento antes de usarlos en otros modelos de reconocimiento de voz.
- Analisis forense de audio: apoyo a peritajes con una puntuacion objetiva de probabilidad de bonafide sobre segmentos de 4 segundos.
- Benchmarking de frameworks: validar pipelines de DeepFense y reproducir las metricas publicadas (EER de validacion 0,5662 %).

## Benchmarks y rendimiento

Resultados held-out para el seed 2 (evaluaciones fijas de 64.600 muestras, no de utterance completa):

| Objetivo held-out | Enunciados | EER logit difference (%) | EER project score (%) |
|---|---:|---:|---:|
| AffectDF | 175.468 | 11,2584 | 11,2673 |
| InTheWild | 31.779 | 44,1771 | 44,1174 |
| ASV19 | 71.237 | 28,8383 | 29,2865 |

Mejor EER de validacion (project score): 0,5662 % en la epoca 4, paso 21752. EER significa equal error rate; menor es mejor. La puntuacion logit difference es `logit_bonafide - logit_spoof`; la project score es el logit bonafide. Las particiones de test se evaluaron completas y no se usaron para seleccionar checkpoint. `study_summary.json` recoge medias y desviaciones tipicas muestrales entre seeds, sin agrupar resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un frontend de unos 300 M de parametros en fp32 se situa en el orden de 1,5-2 GB de pesos mas activaciones, aunque el dato no esta publicado.
- GPU recomendadas: no especificadas por el autor; el entrenamiento uso CUDA 12.1 y un entorno Slurm (`hg-ssl-sdd.sqsh`).
- Compatibilidad con GPU de consumo: previsiblemente si en GPUs con 4-8 GB de VRAM, aunque no hay cifras publicadas que lo confirmen.
- Opciones de despliegue: el checkpoint usa el diccionario `model_state` de DeepFense y requiere cargarse con ese framework (commit `3f2fe1146c48ea4bacc480dd96d806b6c72c09cf`) y sus dependencias de fairseq. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AffectDF_Wav2Vec2_MLP_NoAug_Unfrozen_Seed2 | XLS-R-300M + MLP (total no disponible) | 64.600 muestras a 16 kHz | EER AffectDF 11,27 %; InTheWild 44,12 %; ASV19 29,29 % | no disponible (datos CC BY-NC 4.0) | Hugging Face, 0 descargas |
| AffectDF_Wav2Vec2_MLP_NoAug_Seed2 (variante congelada) | XLS-R-300M + MLP | 64.600 muestras a 16 kHz | no disponible en la informacion proporcionada | no disponible | Hugging Face |
| Otros detectores de deepfake de voz | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada es con la variante congelada del mismo proyecto; no se dispone de cifras de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse solo sobre AffectDF, el comportamiento fuera de ese dominio depende de la generalizacion observada en InTheWild y ASV19, con EER notablemente peores (44,12 % y 29,29 %).
- Riesgo de alucinacion: no aplica como tal, pero si hay riesgo de falsos positivos y negativos en la clasificacion; el EER de validacion bajo (0,5662 %) no se traslada a los dominios held-out.
- Limitacion de entrada: evaluaciones fijas de 64.600 muestras (aprox. 4 s), no de utterance completa; clips mas largos no se evaluan completos.
- Restricciones de licencia: los datos AffectDF son CC BY-NC 4.0, lo que restringe el uso comercial de los datos; el codigo DeepFense es Apache-2.0, pero el autor indica explicitamente que no se infiere una licencia de pesos a partir de la del codigo. La licencia de los pesos figura como no disponible.
- Uso previsto: investigacion en deteccion de deepfakes de voz.
- Caveat de produccion: el checkpoint requiere el framework DeepFense y el inicializador XLS-R-300M (`xlsr2_300m.pt`) para construir el modelo; hay que editar `config.yaml` con rutas locales de assets, datasets Parquet y directorios de salida. El comando `test.py` no se volvio a ejecutar tras la subida; el estudio uso `evaluation_reference.py`, que depende del layout original del cluster.
- Es una ejecucion individual (seed 2), no un ensemble; los resultados deben interpretarse junto a los otros seeds de `study_summary.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepFense/AffectDF_Wav2Vec2_MLP_NoAug_Unfrozen_Seed2
- Variante congelada: https://huggingface.co/DeepFense/AffectDF_Wav2Vec2_MLP_NoAug_Seed2
- Dataset AffectDF: https://huggingface.co/datasets/DeepFense/AffectDF
- Codigo DeepFense: https://github.com/Yaselley/deepfense-framework
