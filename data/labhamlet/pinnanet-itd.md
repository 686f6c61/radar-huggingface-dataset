# labhamlet/PinnaNet-ITD

## Resumen

PinnaNet-ITD es un modelo de representaciones de audio auto-supervisado para audio binaural (dos canales), desarrollado por el usuario labhamlet. Se trata de una variante de la familia GRAM-T-Binaural (PinnaNet-ILD) que anade la diferencia de tiempo interaural (ITD) como tercer canal de entrada: junto a los espectrogramas log-mel del oido izquierdo y derecho, el modelo recibe el ITD por banda mel y tramo temporal, y lo reconstruye junto con los espectrogramas mediante un esquema de enmascaramiento (masked autoencoder).

El modelo emplea un encoder ViT-Base de 12 capas (768 dimensiones, 12 cabezas) sobre parches de 16 bandas mel por 8 tramos, con un decoder de 8 bloques de atencion multi-ventana (512 dimensiones) usado solo durante el preentrenamiento. Con unos 111,5 millones de parametros y extraccion de caracteristicas a 32 kHz, esta pensado como extractor de features congeladas para tareas posteriores de audio binaural.

Su relevancia radica en que la incorporacion explicita del ITD reduce el error de localizacion sonora frente a la variante que solo usa ILD, y en que el pipeline de entrenamiento utiliza escenas sonoras naturalistas (AudioSet convolucionado con respuestas de impulso binaurales y ruido de fondo), lo que lo hace adecuado para condiciones acusticas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT-Base (12 capas, 768 dim., 12 cabezas) + decoder MW-MAE de 8 bloques (512 dim.) solo en preentrenamiento |
| Parametros totales | 111.529.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en ventanas de 2 segundos; 25 tramos por ventana) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo recibe tres canales de features: espectrograma log-mel del oido izquierdo, espectrograma log-mel del oido derecho y el ITD por banda mel y tramo temporal en segundos. Los espectrogramas usan 128 filtros mel entre 50 y 16.000 Hz, ventana de 1.024 muestras y hop de 320 muestras (10 ms) a 32 kHz. El ITD se calcula a partir de la diferencia de fase interaural (IPD) proyectada por el banco de filtros mel, dividiendo el angulo entre 2 pi f (frecuencia central de la banda) y recortando a +-1 ms; dentro del modelo se estandariza con media 1,7 microsegundos y desviacion tipica 236,6 microsegundos, almacenadas con los pesos. Las tres senales se dividen en parches de 16 bandas mel por 8 tramos y se procesan con un encoder ViT-Base. El decoder de 8 bloques de atencion multi-ventana (512 dimensiones) se emplea unicamente durante el preentrenamiento.

El entrenamiento sigue el pipeline naturalista de GRAM-T-Binaural: clips del conjunto de entrenamiento desbalanceado de AudioSet se convolucionan con respuestas de impulso de sala binaurales y se mezclan con ruido de fondo tambien convolucionado con sus propias respuestas de sala. No se usaron clips limpios sin procesar. Por cada escena sonora se calculan los tres canales y se muestrean aleatoriamente 16 parches parcialmente solapados (la model card se interrumpe en este punto). El objetivo de preentrenamiento es tipo masked autoencoder: el canal ITD se enmascara y se reconstruye junto con los espectrogramas log-mel de ambos oidos.

## Capacidades

- Extraccion de caracteristicas de audio binaural a 32 kHz (canal izquierdo primero); acepta audio mono tratandolo como la misma senal en ambos oidos.
- Tres estrategias de salida: "raw" (embeddings por tramo temporal, forma batch x tramos x 6144, 25 tramos por cada 2 segundos), "mean" (media sobre parches por fragmento, batch x fragmentos x 768) y "cls" (token CLS por fragmento, batch x fragmentos x 768). El autor recomienda "raw".
- Normalizacion opcional de sonoridad a -14 dBFS RMS mediante `loudness_normalise=True` en el feature extractor.
- Soporte para tareas posteriores de localizacion sonora, clasificacion de sonido ambiental y tareas de habla entrenando un clasificador o regresor pequeno sobre las features congeladas.
- No dispone de generacion de texto, tool calling, capacidades de agente ni modo de razonamiento: es un modelo de representacion, no generativo.

## Casos de uso

- Localizacion sonora en sistemas de asistencia auditiva: las features "raw" por tramo temporal, combinadas con el canal ITD, permiten entrenar un regresor de direccion de llegada con un error de localizacion menor que la variante ILD, segun la evaluacion del autor.
- Clasificacion de eventos sonoros en entornos reales: el preentrenamiento con AudioSet convolucionado con respuestas de impulso de sala y ruido de fondo hace que las features sean robustas a reverberacion, adecuadas para vigilancia acustica o monitorizacion ambiental.
- Analisis de escenas sonoras para robotica: un robot con microfonos estereo puede usar el modelo como extractor congelado para distinguir fuentes y su posicion relativa antes de entrenar una politica de navegacion.
- Procesado de audio para realidad aumentada: las representaciones binaurales sirven para tareas de separacion o mejora orientadas a renderizado espacial, aprovechando que el modelo captura diferencias interaurales de tiempo y nivel.
- Investigacion en percepcion auditiva: el modelo permite estudiar que informacion espacial (ITD frente a ILD) aporta cada canal comparando las tres variantes de la familia (ILD, ITD, IPD) con el mismo pipeline.
- Deteccion de habla y tareas de voz en condiciones reverberantes: las features "cls" o "mean" por fragmentos de 2 segundos pueden alimentar clasificadores de actividad vocal o de calidad de habla en grabaciones de campo.
- Extraccion de embeddings para busqueda y recuperacion de audio: la salida "mean" (768 dimensiones por fragmento de 2 segundos) permite indexar clips y recuperar sonidos similares por similitud vectorial.

## Benchmarks y rendimiento

La model card menciona una metrica de accuracy y afirma que la incorporacion del ITD reduce el error de localizacion sonora en su evaluacion, pero la informacion disponible se interrumpe antes de mostrar la tabla de resultados. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 111,5 millones de parametros, los pesos en precision completa (fp32) ocupan aproximadamente 446 MB, y en fp16/bf16 unos 223 MB, a lo que hay que sumar activaciones y el coste del feature extractor (espectrogramas mel e ITD).
- GPU recomendadas: no disponible; por tamano, cualquier GPU con al menos 2-4 GB de VRAM libre deberia ser suficiente para inferencia en fp16, aunque el autor no publica requisitos.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas consumer como RTX 3060, RTX 4060 o superiores; no hay datos oficiales que lo confirmen.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unica via documentada); no se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo de features de audio no es esperable que esos motores lo soporten.
- Latencia y throughput estimados: no disponible.
- El repositorio ocupa 7,1 GB, lo que sugiere que incluye pesos del encoder y del decoder junto con otros artefactos; conviene revisar el contenido antes de descargarlo.

## Comparativa con modelos similares

| Modelo | Canales de entrada | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PinnaNet-ITD (este) | log-mel izq., log-mel der., ITD | 111,5 M | no disponible | no disponible | Hugging Face (labhamlet/PinnaNet-ITD) |
| PinnaNet-ILD (GRAM-T-Binaural) | log-mel izq., log-mel der. (ILD implicito) | no disponible | no disponible | no disponible | Hugging Face (labhamlet/PinnaNet-ILD) |
| PinnaNet-IPD | log-mel izq., log-mel der., cos y sin de IPD | no disponible | no disponible | no disponible | Hugging Face (labhamlet/PinnaNet-IPD) |

Las tres variantes comparten arquitectura y pipeline de entrenamiento; la diferencia es el canal espacial adicional. Segun el autor, PinnaNet-ITD obtiene un error de localizacion sonora menor que la variante ILD. No se dispone de comparativas con modelos de audio de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es un riesgo relevante para produccion.
- El modelo es un extractor de features, no un sistema completo: requiere entrenar cabeceras especificas para cada tarea posterior.
- La evaluacion publicada es limitada en la informacion disponible (solo se menciona accuracy como metrica y una mejora cualitativa en localizacion); no hay numeros verificables de benchmarks.
- Entrenado exclusivamente con clips de AudioSet procesados con respuestas de impulso y ruido de fondo; no se usaron clips limpios, lo que puede sesgar el comportamiento en audio de estudio sin reverberacion.
- Sesgos conocidos: no disponibles; al derivar de AudioSet, es esperable el sesgo de clases y de condiciones de grabacion del dataset, pero el autor no lo documenta.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las features pueden no representar bien eventos fuera de la distribucion de AudioSet.
- La model card esta incompleta en la seccion de entrenamiento (se corta en el muestreo de parches) y no detalla el procedimiento de evaluacion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el codigo antes de usarlo en entornos de produccion.
- El repositorio ocupa 7,1 GB para un modelo de 111,5 M de parametros, lo que puede deberse a pesos duplicados o al decoder incluido; verificar antes de desplegar.
- Soporte de audio limitado a 32 kHz y a ventanas de 2 segundos por fragmento; no hay informacion sobre el maximo de audio procesable de una vez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/labhamlet/PinnaNet-ITD
- Variante PinnaNet-ILD (GRAM-T-Binaural): https://huggingface.co/labhamlet/PinnaNet-ILD
- Variante PinnaNet-IPD: https://huggingface.co/labhamlet/PinnaNet-IPD
- Paper GRAM (arXiv:2506.00934): https://arxiv.org/abs/2506.00934
- Dataset AudioSet (agkphysics/AudioSet): https://huggingface.co/datasets/agkphysics/AudioSet
