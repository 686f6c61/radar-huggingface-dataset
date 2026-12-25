# MinimaML/clap-htsat-unfused-4bit

## Resumen

MinimaML/clap-htsat-unfused-4bit es una version cuantizada y comprimida del modelo CLAP (Contrastive Language-Audio Pretraining) de LAION, desarrollada por Minima Machine Learning. CLAP es un modelo multimodal que alinea representaciones de audio y texto en un espacio comun, permitiendo tareas de clasificacion zero-shot de eventos sonoros: nombrar un sonido en texto ("un perro ladrando", "cristal rompiendose") y localizarlo en un clip de audio, o bien proporcionar ejemplos de audio para recuperar clips similares.

La relevancia de esta version reside en su reduccion drastica de tamano: el archivo principal ocupa 59,7 MB frente a los 614,5 MB del original (una decima parte), y existe una variante solo-audio de 15,3 MB. Esto habilita su despliegue en dispositivos con recursos limitados (on-device) manteniendo una calidad cercana al modelo original, con una perdida de aproximadamente 1,15 puntos en la tarea de busqueda por texto en el benchmark FSD50K.

El modelo hereda la arquitectura HTSAT (Hierarchical Token-Semantic Audio Transformer) en su variante unfused del base model laion/clap-htsat-unfused, con encoder de audio y encoder de texto entrenados de forma contrastiva. La cuantizacion se aplica a las matrices grandes mediante codigos de 2 a 4 bits con escalas por bloque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (HTSAT unfused) para audio y texto, basado en laion/clap-htsat-unfused |
| Parametros totales | no disponible (tamano de repo 0,1 GB; archivo principal 59,7 MB en 4-bit) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion por bloques de 2 a 4 bits: parte de audio 4 bits (bloque de 64), parte de texto 3 bits (bloque de 128), tabla de palabras 2 bits; componentes pequenos en 16 bits |
| Idiomas soportados | no disponible (el encoder de texto opera sobre titulos y descripciones de sonidos; la model card no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario compacto `.small` (59,7 MB y 15,3 MB), cargable mediante `load_small.py` |

## Arquitectura y entrenamiento

El modelo parte de laion/clap-htsat-unfused, un modelo de pretraining contrastivo audio-texto que combina un encoder de audio basado en HTSAT (Hierarchical Token-Semantic Audio Transformer, unfused) con un encoder de texto que proyecta ambos dominios a un espacio vectorial alineado. La cuantizacion desarrollada por MinimaML almacena cada matriz grande como codigos de 2 a 4 bits, con una escala por bloque de numeros (bloques de 64 en la parte de audio y de 128 en la parte de texto) y una lista de niveles por matriz ajustada segun la fuerza de uso de cada entrada. Los tensores pequenos se mantienen en 16 bits.

Tras la cuantizacion, la parte de texto se reentreno durante 300 pasos para reproducir las respuestas del modelo original sobre titulos y descripciones de sonidos, excluyendo los clips y nombres de la evaluacion. La evaluacion se realizo sobre FSD50K (4.234 clips de evaluacion con licencias CC0 o CC-BY, 989 colaboradores, 200 nombres de sonido; 178 usados en las pruebas de ejemplo), con la metrica mAP x 100 y rangos de confianza del 95 % entre colaboradores.

## Capacidades

- Clasificacion zero-shot de eventos sonoros mediante consultas textuales ("a dog barking", "rain", etc.).
- Recuperacion de audio por texto: dado un nombre de sonido, obtiene la puntuacion de similitud con el clip.
- Recuperacion de audio por ejemplo: usando la variante sound-only, promedia los embeddings de unos pocos clips de ejemplo y puntua nuevos clips por similitud coseno.
- Generacion de embeddings de audio normalizados (L2) via `get_audio_features`.
- Procesamiento de audio a 48 kHz mono como numpy array.
- Etiquetado automatico de colecciones de sonidos (sound-event-detection).
- Aprendizaje por ejemplo con 1, 5 o 20 clips de referencia.
- No soporta generacion de texto libre, tool calling, vision ni capacidades de agentes; es un modelo de embedding/ranking multimodal audio-texto.

## Casos de uso

- Clasificacion automatica de bibliotecas de sonidos: con la variante de texto-audio, se etiquetan miles de clips nombrando las categorias sonoras; el tamano de 59,7 MB permite procesar colecciones grandes en CPU.
- Dispositivos embebidos y aplicaciones on-device: la variante sound-only de 15,3 MB cabe en memoria de microcontroladores o moviles para detectar sonidos concretos (roturas de cristal, alarmas) con ejemplos de referencia.
- Recuperacion de audio por texto en buscadores de archivos: indexar embeddings de audio y consultar en lenguaje natural con la cabecera de texto del modelo comprimido.
- Moda de moda/accesibilidad/vigilancia ligera: detectar eventos sonoros especificos en tiempo casi real en un dispositivo sin GPU, usando aprendizaje por ejemplo con 5 o 20 clips de referencia.
- Aprendizaje por ejemplo para dominios nuevos: promediar embeddings de una docena de clips propios y detectar el evento en grabaciones nuevas sin reentrenar, gracias a la libreria sound-only.
- Preprocesado de datasets de audio para anotacion debil: etiquetar automaticamente con nombres de sonido y luego refinar, reduciendo el coste manual en pipelines de datos.
- Prototipado rapido de modulos de audio en aplicaciones de investigacion: carga con `transformers` (5.27) y `load_small.py` en Python, sin necesidad de infraestructura de GPU.
- Busqueda de similitud entre clips dentro de una misma coleccion: usar el embedding de audio normalizado y comparar por producto escalar para recomendar bonitos sonidos similares.

## Benchmarks y rendimiento

Evaluacion sobre FSD50K (4.234 clips de evaluacion con licencias CC0/CC-BY; 989 colaboradores; 200 nombres de sonido; rangos del 95 % entre colaboradores). Metrica: mAP x 100.

| Prueba | Original | Este modelo | Diferencia |
|---|---|---|---|
| Buscar sonidos por su nombre | 55,42 | 54,27 | -1,15 [-1,58; -0,68] |
| Buscar sonidos con 1 ejemplo (sound-only) | 39,52 | 39,03 | -0,49 [-0,60; -0,36] |
| Buscar sonidos con 5 ejemplos (sound-only) | 60,41 | 59,84 | -0,57 [-0,74; -0,38] |
| Buscar sonidos con 20 ejemplos (sound-only) | 68,63 | 67,92 | -0,71 [-0,91; -0,51] |

Advertencia del autor: CLAP se entreno con sonidos de Freesound y FSD50K proviene de Freesound, por lo que las puntuaciones absolutas estan probablemente sobrestimadas para ambos modelos; la metrica relevante es la diferencia entre ellos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el archivo principal ocupa 59,7 MB y la variante sound-only 15,3 MB, por lo que la inferencia es viable en CPU sin GPU.
- GPU recomendadas: no disponible; por el tamano, cualquier GPU consumer es sobrada; el modelo esta pensado para on-device.
- Cabe en consumer GPU: si, con amplio margen (RTX 3060, RTX 4090, etc. sin problema).
- Opciones de despliegue: carga via Python con `numpy`, `torch` y `transformers` (probado con 5.27) y el script `load_small.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica, es un modelo de embeddings, no de generacion autoregresiva).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Benchmark FSD50K (mAP x 100, por nombre) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MinimaML/clap-htsat-unfused-4bit | 59,7 MB (4-bit) / 15,3 MB sound-only | no disponible | 54,27 | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| laion/clap-htsat-unfused (original) | 614,5 MB | no disponible | 55,42 | Apache 2.0 | Hugging Face |
| laion/clap-htsat-fused | no disponible en la informacion | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos: CLAP se entreno con sonidos de Freesound y los benchmarks proceden de FSD50K, tambien de Freesound; los resultados absolutos estan sobrestimados y no representan la generalizacion a otros corpus de audio.
- Riesgo de alucinacion de etiquetas: en clasificacion zero-shot, nombres fuera de la distribucion de entrenamiento pueden producir puntuaciones altas espurias; conviene calibrar con ejemplos reales.
- Limitaciones de contexto: no se documenta la longitud de ventana de audio soportada por el procesador; el ejemplo de uso asume clips de 48 kHz mono, sin detalles sobre clips largos.
- Limitaciones de idioma: la model card no especifica idiomas; el encoder de texto se evaluo sobre titulos y descripciones en ingles en los ejemplos.
- Restriccion de licencia: Apache 2.0, permite uso comercial; el modelo original de LAION y sus config y tokenizer se incluyen sin modificar bajo la misma licencia.
- Caveat de produccion: el formato `.small` no es estandar y requiere el script `load_small.py` del autor; los pesos no se cargan con `from_pretrained` convencional de `transformers`.
- Validacion limitada: el modelo tiene 0 descargas y 0 likes; la cuantizacion se ajusto sobre una mitad de FSD50K y se evaluo en la otra, pero no hay una validacion independiente de terceros.
- No apto para tareas generativas: sin generacion de texto, tool calling ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/MinimaML/clap-htsat-unfused-4bit
- Modelo base: https://huggingface.co/laion/clap-htsat-unfused
- Dataset de evaluacion FSD50K: https://zenodo.org/records/4060432
