# labhamlet/PinnaNet-IPD

## Resumen

PinnaNet-IPD es un modelo de representacion auto-supervisada para audio binaural (dos canales) desarrollado por labhamlet. Se enmarca en la familia PinnaNet, que parte de GRAM-T-Binaural (denominado PinnaNet-ILD en esta familia) y anade la diferencia de fase interaural (IPD) como dos canales adicionales de entrada: cos(IPD) y sin(IPD). El modelo sigue el paradigma de autoencoder enmascarado multimodal, donde estos canales se enmascaran y reconstruyen junto con los log-mel de ambos oidos.

Con 111.693.568 parametros y un encoder ViT-Base de 12 capas (768 dimensiones, 12 cabezas), el modelo procesa audio binaural a 32 kHz con 128 filtros mel entre 50 y 16.000 Hz. Su relevancia radica en que la IPD es una pista critica para la localizacion espacial de fuentes sonoras, y este modelo la integra de forma explicita en el pipeline de extraccion de caracteristicas, algo poco comun en los modelos de audio auto-supervisados disponibles.

El modelo se distribuye como feature extractor bajo la libreria transformers con codigo personalizado (`trust_remote_code=True`), y esta pensado para servir como base congelada sobre la que entrenar clasificadores o regresores para tareas de audio binaural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT-Base (encoder de 12 capas, 768 dim., 12 cabezas) + decoder de 8 bloques multi-window attention (512 dim.) solo en preentrenamiento |
| Parametros totales | 111.693.568 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa segmentos de 2 segundos / 200 frames por chunk) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de audio, no de texto) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo toma cuatro canales de entrada: log-mel del oido izquierdo, log-mel del oido derecho, cos(IPD) y sin(IPD). Los espectrogramas usan 128 filtros mel entre 50 y 16.000 Hz, ventana de 1.024 muestras y hop de 320 muestras (10 ms) a 32 kHz. La IPD se calcula como la fase del oido izquierdo menos la fase del oido derecho en cada bin STFT; cos(IPD) y sin(IPD) se proyectan a traves del banco de filtros mel y cada banda se divide por la suma de su filtro, obteniendo la media ponderada entre -1 y 1. Los canales IPD no se normalizan adicionalmente; los log-mel se normalizan por capas dentro del modelo.

Los cuatro canales se dividen en parches de 16 bandas mel por 8 frames. El encoder es un ViT-Base de 12 capas (768 dimensiones, 12 cabezas). El decoder, usado solo durante el preentrenamiento, consta de 8 bloques de multi-window attention (512 dimensiones) al estilo MW-MAE. El entrenamiento sigue el pipeline naturalista de GRAM-T-Binaural: clips del conjunto de entrenamiento desbalanceado de AudioSet convolucionados con respuestas al impulso de sala binaurales y mezclados con ruido de fondo convolucionado con sus propias respuestas de sala. No se usaron clips limpios. Por cada escena se muestrearon aleatoriamente 16 segmentos parcialmente solapados de 2 segundos (200 frames), convirtiendo un batch de 96 escenas en un batch efectivo de 1.536 muestras.

## Capacidades

- Extraccion de caracteristicas de audio binaural a 32 kHz con dos canales (oido izquierdo primero); acepta audio mono tratandolo como la misma senal en ambos oidos.
- Tres estrategias de extraccion: "raw" (embeddings por frame, salida de forma batch x time steps x 6144, con 25 pasos por cada 2 segundos), "mean" (media sobre parches por chunk, batch x chunks x 768) y "cls" (token CLS por chunk, batch x chunks x 768).
- Normalizacion de sonoridad opcional mediante `loudness_normalise=True` (escala a -14 dBFS RMS).
- Capacidad de representacion espacial gracias a la inclusion explicita de la IPD, relevante para localizacion de fuentes.
- No es un modelo generativo: no genera texto, codigo ni audio; su funcion es producir embeddings.
- No soporta tool calling, agentes ni razonamiento multi-paso (no aplica a un feature extractor de audio).
- Capacidades multilingues: no aplica.

## Casos de uso

- Localizacion de fuentes sonoras: las caracteristicas extraidas con la estrategia "raw" contienen informacion de fase interaural por frame, lo que permite entrenar un regresor sobre las features congeladas para predecir la direccion de llegada de una fuente en el plano horizontal.
- Clasificacion de sonido ambiental: usar la estrategia "mean" o "cls" para obtener un vector de 768 dimensiones por chunk de 2 segundos y entrenar un clasificador ligero sobre escenas binaurales grabadas en entornos reales.
- Analisis de escenas acusticas en investigacion: el modelo sirve como extractor congelado para comparar representaciones binaurales frente a modelos mono en tareas de percepcion espacial.
- Procesamiento de audio para auriculares y realidad aumentada: extraer embeddings de audio binaural capturado con microfonos de oido para alimentar sistemas de mejora de escucha o deteccion de eventos espaciales.
- Tareas de habla en contexto binaural: el modelo puede alimentar clasificadores de actividad vocal o de calidad de habla cuando la senal proviene de grabaciones de dos canales.
- Pipeline de investigacion reproducible: al estar integrado en transformers con `AutoModel` y `AutoFeatureExtractor`, se puede incorporar en notebooks y scripts de evaluacion sin infraestructura adicional.
- Analisis de ruido y monitorizacion acustica: extraer representaciones de grabaciones binaurales de entorno para detectar patrones o anomalias acusticas mediante clasificadores entrenados sobre las features.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la metrica "accuracy" en los metadatos, pero no incluye cifras concretas ni comparaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 111,7 millones de parametros, en fp32 los pesos ocupan aproximadamente 0,45 GB, y en fp16 aproximadamente 0,22 GB, a lo que hay que sumar las activaciones del encoder y el decoder (el decoder solo se usa en preentrenamiento, pero el repositorio incluye ambos).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo cabe en GPUs consumer de gama media y alta (por ejemplo, RTX 3060 o superiores), aunque no hay datos oficiales.
- Cabe en GPU consumer: si, por el numero de parametros, aunque no se especifican requisitos oficiales.
- Opciones de despliegue: transformers con `trust_remote_code=True`; requiere `torch`, `torchaudio`, `torchvision`, `timm`, `einops` y `matplotlib`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un feature extractor de audio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Canales de entrada | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PinnaNet-IPD (este modelo) | log-mel L, log-mel R, cos(IPD), sin(IPD) | 111.693.568 | No disponible (chunks de 2 s) | No disponible | Hugging Face, transformers con codigo remoto |
| PinnaNet-ILD (GRAM-T-Binaural) | log-mel L, log-mel R (ILD implicita) | No disponible | No disponible | No disponible | https://huggingface.co/labhamlet/gramt-binaural-frame |
| PinnaNet-ITD | log-mel L, log-mel R, ITD | No disponible | No disponible | No disponible | https://huggingface.co/labhamlet/PinnaNet-ITD |

Los tres modelos comparten familia y pipeline de preentrenamiento; la diferencia principal es la pista interaural anadida como canales de entrada. No se dispone de datos de benchmarks comparativos entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- Modelo de feature extraction, no generativo: no produce texto, codigo ni audio; cualquier tarea downstream requiere entrenar una cabeza clasificadora o regresora.
- Entrenado exclusivamente con clips de AudioSet convolucionados con respuestas de sala binaurales y ruido de fondo; no se usaron clips limpios, lo que puede introducir sesgos hacia condiciones acusticas reverberantes.
- La IPD solo es significativa en frecuencias bajas y medias; en bandas altas la fase interaural es ambigua, lo que puede limitar la utilidad de esos canales en ciertos rangos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; hay que revisar el codigo antes de desplegarlo en entornos sensibles.
- El decoder incluido en el repositorio solo se usa en preentrenamiento; su presencia incrementa el tamano del repo (0,4 GB) aunque no sea necesario para inferencia.
- No hay datos publicados sobre sesgos, tasas de alucinacion (no aplica) ni rendimiento en idiomas, ya que el modelo no procesa texto.
- El modelo acepta audio mono tratandolo como la misma senal en ambos oidos, lo que anula la informacion espacial y puede degradar el rendimiento en tareas que dependen de la IPD.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/labhamlet/PinnaNet-IPD
- PinnaNet-ILD (GRAM-T-Binaural): https://huggingface.co/labhamlet/gramt-binaural-frame
- PinnaNet-ITD: https://huggingface.co/labhamlet/PinnaNet-ITD
- Paper GRAM: https://arxiv.org/abs/2506.00934
- Dataset AudioSet: https://huggingface.co/datasets/agkphysics/AudioSet
