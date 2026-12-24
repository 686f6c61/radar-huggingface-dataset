# laion/clap2m-music-emotion40-arousal-valence

## Resumen

LAION CLAP2-M Music Emotion-40 + Arousal & Valence Regressors es un conjunto de 42 cabezas de regresion afectiva independientes entrenadas sobre el encoder de audio congelado `laion/clap2-medium-audioxl-s1B` (CLAP2-M). El modelo lo desarrolla LAION y se publica en la fecha indicada (diciembre de 2026) bajo licencia CC-BY-4.0. Resuelve un problema concreto: los modelos de emociones entrenados con voz humana sufren un desplazamiento de dominio severo al aplicarse a musica, colapsando estilos instrumentales diversos en unas pocas emociones y sesgando las puntuaciones Z de arousal y valence entre +2,8 y +3,1 desviaciones estandar.

El paquete incluye un ensemble apilado de 42 cabezas en `bf16` de solo 7,36 MB, 42 checkpoints individuales de 175 KB cada uno, estadisticas de calibracion Z-score especificas del dominio musical (calculadas sobre 69.803 segmentos) y codigo de inferencia y entrenamiento. La arquitectura base es un transformer de audio multimodal CLAP2-Medium que produce embeddings de 640 dimensiones a partir de espectrogramas NaFlexMel de 32 kHz.

Su relevancia actual radica en que permite construir embeddings afectivos de musica de 42 dimensiones y usarlos como señal de recompensa en pipelines de RLHF/DPO, filtrado de datasets y recuperacion de catalogo musical, todo con un coste de almacenamiento minimo al reutilizar una unica pasada del encoder congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de audio CLAP2-Medium congelado (encoder de 640 dimensiones, NaFlexMel 32 kHz) + 42 cabezas MLP independientes (640 -> 128 -> 32 -> 1) |
| Parametros totales | 87.489 parametros por cabeza (42 cabezas en un ensemble apilado de 7,36 MB en bf16) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 para cabezas y ensemble; el encoder base se carga via `open_clip` (cuantizaciones del backbone no disponibles) |
| Idiomas soportados | No disponible (modelo de audio, no de texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch `.pt` (ensemble `clap2m_emotion42_stacked_bf16.pt` y checkpoints `per_head/*.pt`) |
| Libreria | open_clip |
| Pipeline | audio-classification |
| Tamano del repositorio | 0,0 GB (segun Hugging Face) |
| Dimensiones de salida | 40 emociones (escala 0-5), arousal (0-5), valence (-2 a +2), mas puntuaciones Z calibradas |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de audio `laion/clap2-medium-audioxl-s1B`, un CLAP2-Medium que integra texto y audio y produce embeddings de 640 dimensiones a partir de caracteristicas NaFlexMel a 32 kHz. Sobre ese embedding congelado se entrenan 42 cabezas MLP independientes con la estructura 640 -> 128 -> 32 -> 1, cada una con 87.489 parametros. Las 40 cabezas de emociones siguen la taxonomia EmoNet-40 con escala de intensidad 0-5; la cabeza de arousal usa escala 0-5 (de calmado/estatico a intensamente energetico) y la de valence usa escala -2 a +2 (de profundamente negativo/oscuro a brillante/alegre).

El entrenamiento se realizo directamente sobre musica con un dataset interno de 14.972 clips balanceados y estratificados por estilo, cubriendo cientos de subgeneros musicales, con una validacion agrupada por cancion del 5%. Cada emocion se entrena de forma independiente con mini-lotes balanceados 50/50 entre clips de intensidad cero (emocion ausente) y clips positivos distribuidos en cuatro estratos de intensidad, una tecnica destinada a evitar la regresion a la media en emociones dispersas. Ademas, se incluyen estadisticas de calibracion Z-score del dominio musical calculadas sobre 69.803 segmentos, de modo que `predict_file()` devuelve tanto puntuaciones crudas como Z-scores calibrados para musica, permitiendo comparar las 42 dimensiones afectivas directamente en tareas de ordenacion y filtrado.

## Capacidades

- Regresion de 40 emociones musicales finas en escala 0-5 segun la taxonomia EmoNet-40 (angustia, contemplacion, asombro, afecto, diversion, satisfaccion, tristeza, ira, triunfo, miedo, anhelo, etc.).
- Regresion de arousal en escala 0-5 y de valence en escala -2 a +2.
- Generacion de embeddings afectivos musicales de 42 dimensiones combinando todas las cabezas.
- Puntuaciones Z calibradas en dominio musical para ordenacion, filtrado y comparacion entre dimensiones.
- Extraccion de embeddings de audio de 640 dimensiones mediante el backbone CLAP2-M compartido con otros modelos de la suite (clasificador de 497 subgeneros, estetica condicionada por subgenero, estetica destilada de AudioBox).
- Uso como reward model en pipelines de RLHF/DPO y de filtrado de datos.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo discriminativo/regresivo de audio.

## Casos de uso

- Etiquetado emocional de catalogos musicales: extraer las 40 intensidades emocionales, arousal y valence para cada pista permite construir fichas afectivas utiles en plataformas de streaming sin anotacion humana.
- Recuperacion y recomendacion basada en emocion: indexar un catalogo con embeddings de 42 dimensiones y recuperar por proximidad emocional (por ejemplo, encontrar pistas con valence alto y arousal medio).
- Filtrado de datasets para entrenamiento de modelos generativos de musica: usar el modelo como reward model para verificar que una pista generada expresa la emocion, arousal o valence solicitados en el prompt, descartando las que no cumplan un umbral.
- RLHF/DPO de modelos de generacion musical: servir de señal de recompensa afectiva durante el ajuste fino, dado que las cabezas son independientes y las puntuaciones Z music-calibradas son directamente comparables.
- Analisis de playlists y radio automatica: segmentar por emociones concretas (contemplacion, triunfo, tristeza) para construir transiciones y curvas de intensidad.
- Deteccion de contenido para moderacion: detectar ira, miedo o emociones negativas en pistas instrumentales o vocales para clasificar contenido sensible o contenidos para audiencias concretas.
- Investigacion en computacion afectiva musical: el paquete incluye estadisticas de calibracion y scripts de entrenamiento (`train.py`), lo que permite reproducir y comparar con modelos entrenados con datos de voz frente a datos musicales.

## Benchmarks y rendimiento

| Tarea | Spearman rho | Pearson r | MAE |
|---|---|---|---|
| Arousal (0-5) | 0,8523 | 0,8544 | 0,3410 |
| Valence (-2 a +2) | 0,7697 | 0,7773 | 0,4298 |
| 40 emociones (media) | 0,4954 | no disponible | no disponible |
| 40 emociones (mediana) | 0,5472 | no disponible | Macro-MAE 5 estratos: 0,9904 |

Cabezas de emocion mas fuertes segun Pearson r: Anger (0,788), Contemplation (0,753), Awe (0,750), Affection (0,750), Amusement (0,732), Contentment (0,724) y Sadness (el valor no aparece completo en la informacion disponible).

Estos resultados proceden de validacion held-out sobre el dataset interno de musica del autor con validacion agrupada por cancion del 5%. No se han publicado comparaciones contra modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM para las cabezas: minimo, el ensemble apilado ocupa 7,36 MB en bf16; es despreciable frente al encoder.
- VRAM dominante: la del encoder CLAP2-Medium cargado con `open_clip`; no se especifica su huella exacta en la informacion disponible.
- GPU recomendadas: no especificadas. El cuello de botella es la inferencia del encoder de audio, no las cabezas; encaja en cualquier GPU consumer con memoria suficiente para el backbone CLAP2-Medium.
- Despliegue: la libreria oficial es `open_clip` con PyTorch; el repositorio incluye `inference.py` y `train.py`. Opciones como vLLM, TGI o llama.cpp no son aplicables a este modelo de audio regresivo.
- Latencia y throughput: no disponibles. La inferencia requiere una pasada del encoder por clip de audio, pero no se publican mediciones.
- Almacenamiento: el repo de las cabezas ocupa aproximadamente 0,0 GB; los 69.803 segmentos usados para calibrar Z-scores no se distribuyen en el repo.

## Comparativa con modelos similares

| Modelo | Tipo | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| laion/clap2m-music-emotion40-arousal-valence | 42 cabezas MLP sobre CLAP2-M congelado | 40 emociones + arousal + valence + Z-scores | CC-BY-4.0 | Hugging Face (0 descargas, 0 likes en la fecha del dato) |
| laion/clap2m-497-subgenre-aesthetics | Cabezas sobre el mismo backbone CLAP2-M | 497 puntuaciones de estetica condicionada por subgenero + embedding de estilo | CC-BY-4.0 | Hugging Face |
| laion/clap2m-497-subgenre-classifier | Clasificador MLP + LoRA del ViT sobre CLAP2-M | 497 clases de subgenero (probabilidades y logits) | CC-BY-4.0 | Hugging Face |
| laion/clap2m-audiobox-aesthetics-distilled | 4x MLP por eje + MLP conjunto + LoRA ViT | Calidad tecnica y estetica general (PQ, CE, CU, PC) | CC-BY-4.0 | Hugging Face |

Los tres modelos acompanantes comparten el mismo encoder congelado `laion/clap2-medium-audioxl-s1B` y permiten combinarse sobre una unica pasada del backbone. No se dispone de datos de modelos externos equivalentes de regresion emocional musical en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo puramente regresivo sobre audio: no genera texto ni responde a prompts linguisticos.
- Las metricas corresponden a validacion interna sobre un dataset propio de 14.972 clips; no hay evaluacion independiente publicada, y el rendimiento en musica fuera de la distribucion de entrenamiento puede degradarse.
- Las cabezas de emociones tienen correlacion media moderada (Spearman medio 0,4954), por lo que algunas emociones concretas son poco fiables; la mediana (0,5472) indica dispersion entre cabezas.
- El modelo esta diseñado para musica; su uso sobre voz, efectos de sonido o audio general no esta garantizado y el autor advierte explicitamente del desplazamiento de dominio entre voz y musica.
- Los sesgos del dataset interno de entrenamiento (estratificado por estilo, pero no auditado externamente) pueden trasladarse a las predicciones; no hay analisis de sesgo por genero, cultura o region.
- Licencia CC-BY-4.0: permite uso comercial y modificacion con atribucion obligatoria a LAION y a los autores del modelo y del backbone.
- El backbone CLAP2-M se carga aparte; hay que revisar por separado las condiciones y licencia del repositorio `laion/clap2-medium-audioxl-s1B`.
- El repositorio figura con 0,0 GB de tamano y 0 descargas en los datos ofrecidos, lo que sugiere un lanzamiento muy reciente sin validacion comunitaria todavia.
- No se especifican los idiomas ni la duracion de audio soportada por el encoder, ni la longitud de contexto temporal de los clips en la informacion disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/laion/clap2m-music-emotion40-arousal-valence
- Backbone compartido CLAP2-M: https://huggingface.co/laion/clap2-medium-audioxl-s1B
- Clasificador de 497 subgeneros: https://huggingface.co/laion/clap2m-497-subgenre-classifier
- Estetica condicionada por subgenero: https://huggingface.co/laion/clap2m-497-subgenre-aesthetics
- Estetica destilada de AudioBox: https://huggingface.co/laion/clap2m-audiobox-aesthetics-distilled
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Paper, blog, repositorio de GitHub y demo: no disponibles en la informacion proporcionada.
