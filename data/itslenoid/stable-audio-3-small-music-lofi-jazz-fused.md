# itslenoid/stable-audio-3-small-music-lofi-jazz-fused

## Resumen

El modelo `itslenoid/stable-audio-3-small-music-lofi-jazz-fused` es un checkpoint fusionado de generación de audio a texto especializado en jazz lo-fi, desarrollado por el usuario itslenoid. Se construye sobre el modelo base `stabilityai/stable-audio-3-small-music` (denominado `sm-music`), al que se le ha incorporado permanentemente un adaptador DoRA de tipo rows (rank 8, alpha 8, 141 capas fusionadas) entrenado específicamente para producir pistas de jazz lo-fi con tempo entre 65 y 85 BPM. El resultado es un checkpoint autocontenido que no requiere cargar el adaptador por separado ni el modelo base original.

La relevancia de este modelo radica en su enfoque práctico: permite generar clips de audio de 45 a 50 segundos en aproximadamente 9 segundos sobre Apple Silicon (M1 Pro), consumiendo unos 2,26 GB de memoria unificada. Está diseñado para ejecutarse localmente mediante la librería MLX de Apple, lo que lo hace accesible para desarrolladores que trabajan en entornos macOS sin necesidad de GPUs dedicadas de gran tamaño.

El modelo se distribuye bajo la licencia Stability AI Community License, al ser una obra derivada del modelo base de Stability AI. El repositorio ocupa 1,7 GB y contiene el checkpoint comprimido en formato `.npz` de aproximadamente 1,56 GB. La información disponible sobre arquitectura interna, número de parámetros y contexto es limitada, ya que la model card se centra en el proceso de fine-tuning y en las instrucciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de difusión para audio, `stable-audio-3-small-music`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (generación de clips de 45-50 s en los ejemplos) |
| Tipos de cuantizacion | fp16 (DiT en fp16 según los ejemplos); no se documentan otras |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | Stability AI Community License (`stability-ai-community`) |
| Formato de pesos | `.npz` comprimido (~1,56 GB) |
| Framework | MLX (Apple Silicon) |
| Modelo base | `stabilityai/stable-audio-3-small-music` |
| Adaptador fusionado | DoRA rows, rank 8, alpha 8, 141 capas |
| Pasos de entrenamiento | 1.000 |
| Tamano del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

El modelo es un checkpoint fusionado del modelo base `stabilityai/stable-audio-3-small-music`, un modelo de generación de audio texto-a-audio. La model card no detalla la arquitectura interna del modelo base (tipo de backbone, número de parámetros, mecanismo de difusión), por lo que estos datos se consideran no disponibles. Lo que sí se documenta es el proceso de adaptación: se entrenó un adaptador DoRA de tipo rows con rank 8 y alpha 8 sobre 141 capas, que posteriormente se fusionó de forma permanente en los pesos base mediante una operación de merge de diccionarios y guardado en numpy.

El entrenamiento se realizó con la herramienta Bard sobre MLX, durante 1.000 pasos, con una tasa de aprendizaje de 3e-4, longitud de recorte latente de 1300 (aproximadamente 120 segundos), recorte aleatorio activado, muestreador de timesteps uniforme, dropout CFG de 0,1, dist-shift completo y gradient checkpointing activado. El dataset de entrenamiento, `itslenoid/jazz-lofi`, se generó con la herramienta Synthetic-Conductor y consta de 507 segmentos de 23 a 30 segundos cada uno, provenientes de 120 pistas fuente distribuidas en 5 subgéneros de jazz lo-fi: Rainy Rhodes Chill (14 pistas), Midnight Study Beats (24), Noir Minor Lo-Fi (30), Neo-Soul & Jazz Hop (24) y Reharmonized Tape Loops (24). El tiempo total de entrenamiento fue de 1.919 segundos (unos 32 minutos) y la fusión del adaptador tardó entre 2 y 3 segundos.

## Capacidades

- Generación de audio texto-a-audio especializada en jazz lo-fi, con tempo recomendado entre 65 y 85 BPM.
- Producción de clips de 45 a 50 segundos en una sola pasada (single-pass sequential).
- Control mediante prompts descriptivos que incluyen instrumentos (piano cálido, Rhodes desafinado, guitarra suave, saxofón melancólico), texturas (vinilo, cinta, lluvia) y estados de ánimo (nocturno, acogedor).
- Generación local en Apple Silicon mediante MLX, sin necesidad de GPU dedicada.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de texto más allá del prompt de entrada.
- No se documentan capacidades multilingües (el modelo es de audio, no de texto).
- No se documenta modo thinking, visión ni audio de entrada.

## Casos de uso

- Producción musical independiente: un artista puede generar bases de jazz lo-fi de 45-50 segundos para usar como pistas de fondo o samples, ajustando el prompt para obtener el tempo, los instrumentos y la textura deseados. El modelo está especializado en este subgénero concreto, lo que reduce la necesidad de iterar sobre prompts genéricos.
- Creación de contenido para streaming y vídeo: generación rápida (unos 9 segundos por clip) de música de fondo para vídeos de YouTube, podcasts o directos, con la posibilidad de producir variaciones temáticas (estudio nocturno, lluvia, café) según el contexto visual.
- Desarrollo de aplicaciones de música generativa: integración del checkpoint en una app macOS o iOS mediante MLX, aprovechando que es autocontenido y no requiere cargar el adaptador por separado, lo que simplifica el despliegue en producción.
- Prototipado rápido de ideas musicales: compositores que necesitan explorar arreglos de jazz lo-fi (progresiones, instrumentación, tempo) antes de grabar con músicos reales, usando el modelo como herramienta de bocetado.
- Generación de bandas sonoras para videojuegos indie: creación de bucles musicales cohesivos para entornos de juego (cafeterías, estudios, escenas nocturnas) con la ventaja de que el modelo está afinado para un estilo concreto y produce resultados consistentes.
- Investigación en adaptación de modelos de audio: el repositorio sirve como ejemplo reproducible de fine-tuning con DoRA sobre MLX, incluyendo el dataset, las herramientas (Synthetic-Conductor, Bard) y los hiperparámetros, útil para investigadores que quieran replicar el pipeline con otros géneros.
- Personalización de asistentes de bienestar o concentración: aplicaciones de productividad que generan música lo-fi bajo demanda para sesiones de estudio o relajación, con control sobre el tempo y el ambiente sonoro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento documentados son operativos: generación de un clip de 45-50 segundos en aproximadamente 9 segundos sobre un Apple M1 Pro con 16 GB de memoria unificada, con un pico de RAM de unos 2,26 GB. El entrenamiento de 1.000 pasos tardó 1.919 segundos y la fusión del adaptador entre 2 y 3 segundos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,26 GB de memoria unificada en Apple Silicon (medido en M1 Pro de 16 GB).
- GPU recomendadas: Apple Silicon (M1 Pro o superior según los ejemplos documentados); no se documenta soporte para GPUs NVIDIA, AMD ni otras plataformas.
- Cabe en GPUs de consumo: sí, en equipos Apple Silicon con al menos 8 GB de memoria unificada (el consumo medido es de 2,26 GB, aunque el sistema operativo y el resto del stack requieren margen adicional).
- Opciones de despliegue: MLX (librería nativa de Apple), con el script wrapper `sa3_fused.py` que registra el checkpoint como `fused` en `DIT_CHOICES`; también se puede usar como reemplazo directo del archivo `dit_sm-music_f16.npz` en el flujo de `stable-audio-3/optimized/mlx/`.
- Latencia y throughput estimados: aproximadamente 9 segundos por clip de 45-50 segundos en M1 Pro, en modo single-pass sequential con 16 pasos y CFG 3.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `itslenoid/stable-audio-3-small-music-lofi-jazz-fused` | no disponible | no disponible | Stability AI Community | Hugging Face, MLX | Checkpoint fusionado especializado en jazz lo-fi, autocontenido, ~1,56 GB |
| `itslenoid/stable-audio-3-small-music-lofi-jazz-lora` | no disponible | no disponible | MIT | Hugging Face, MLX | Adaptador LoRA de 9,6 MB, requiere el modelo base `sm-music` |
| `stabilityai/stable-audio-3-small-music` | no disponible | no disponible | Stability AI Community | Hugging Face | Modelo base generalista de generación de audio texto-a-audio |

La comparativa se limita a las variantes del mismo modelo base y su adaptador, ya que la información disponible no incluye otros modelos de generación de audio comparables con datos verificables de parámetros, contexto o benchmarks.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está afinado exclusivamente para jazz lo-fi entre 65 y 85 BPM; fuera de ese rango de tempo o de ese género, la calidad puede degradarse de forma significativa.
- Dataset de entrenamiento pequeño y sintético: 507 segmentos de 120 pistas fuente generadas con Synthetic-Conductor, lo que puede limitar la diversidad y favorecer la repetición de patrones aprendidos.
- Riesgo de alucinación auditiva: como modelo generativo, puede producir artefactos, disonancias o estructuras musicales incoherentes, especialmente con prompts ambiguos o fuera de distribución.
- Licencia restrictiva: la Stability AI Community License impone condiciones para uso comercial que deben revisarse antes de desplegar el modelo en producción; no es una licencia permisiva tipo MIT o Apache.
- Dependencia de Apple Silicon: el checkpoint está en formato `.npz` para MLX, lo que limita su uso a hardware Apple; no se documenta compatibilidad con CUDA, ROCm ni otros backends.
- Sin datos de benchmarks: no hay métricas objetivas publicadas (FAD, CLAP score, etc.) que permitan comparar la calidad del audio generado con otros modelos.
- Idiomas no aplicables: al ser un modelo de audio, no se documentan capacidades lingüísticas, pero los prompts de ejemplo están en inglés, lo que sugiere que el modelo base puede estar optimizado para descripciones en ese idioma.
- Tamaño de clip limitado en los ejemplos: las muestras documentadas son de 45-50 segundos; no se especifica si el modelo puede generar clips más largos de forma fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itslenoid/stable-audio-3-small-music-lofi-jazz-fused
- Modelo base: https://huggingface.co/stabilityai/stable-audio-3-small-music
- Adaptador LoRA alternativo: https://huggingface.co/itslenoid/stable-audio-3-small-music-lofi-jazz-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/itslenoid/jazz-lofi
- Herramienta Synthetic-Conductor: https://github.com/project-kingmaker/synthetic-conductor
- Herramienta de fine-tuning Bard: https://github.com/project-kingmaker/bard
