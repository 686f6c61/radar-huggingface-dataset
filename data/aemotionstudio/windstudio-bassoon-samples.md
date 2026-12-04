# AEmotionStudio/windstudio-bassoon-samples

## Resumen

El repositorio `AEmotionStudio/windstudio-bassoon-samples` no contiene un modelo de inteligencia artificial, sino un paquete de muestras de audio (sample pack) de fagot (bassoon) destinado a un motor de sintesis musical llamado MAESTRO Winds Studio. Lo publica el usuario AEmotionStudio en Hugging Face y deriva de la libreria VSCO 2 Community Edition de Versilian Studios, publicada bajo licencia CC0-1.0. El paquete contiene 25 zonas de muestreo en WAV mono a 48 kHz y 24 bits, con un tamano total de 8,6 MB.

El proposito del repositorio es servir como material de sintesis basada en muestras (sample-based synthesis) para reproducir el timbre de un fagot real a partir de notas MIDI, seleccionando la zona mas cercana y aplicando desplazamiento de tono mediante `playbackRate`. No hay pesos neuronales, tokenizador, arquitectura transformer ni capacidad de generacion de texto: es un artefacto de datos de audio.

Dado que no se trata de un modelo de lenguaje, muchas de las secciones habituales de esta ficha (parametros, contexto, benchmarks, tool calling) no aplican y se indican como no disponibles. La ficha se limita a describir el contenido tecnico del repositorio y sus implicaciones practicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un sample pack de audio) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica; audio PCM de 24 bits) |
| Idiomas soportados | no disponible (no aplica; contenido instrumental) |
| Licencia | CC0-1.0 (dominio publico), segun la model card, heredada de VSCO 2 CE |
| Formato de pesos | WAV mono, 48 kHz, 24 bits PCM; 25 zonas; 8,6 MB totales |
| Frecuencia de muestreo | 48000 Hz |
| Duracion por zona | 2,5 s (recortada, normalizada a pico de -3 dBFS, fade de cola de 50 ms) |
| Capas de velocidad | 2 (suave 0-63 / fuerte 64-127) cuando la fuente dispone de ambas grabaciones |
| Tamano del repositorio | 0,0 GB (segun Hugging Face; el pack declara 8,6 MB) |

## Arquitectura y entrenamiento

No existe arquitectura neuronal ni proceso de entrenamiento. El contenido son grabaciones de fagot real tomadas de VSCO 2 Community Edition (Versilian Studios), organizadas en 25 zonas, cada una correspondiente a una combinacion de tono raiz (rootPitch) y capa de velocidad. El runtime MAESTRO Winds Studio selecciona la zona mas proxima a la nota MIDI entrante y aplica un desplazamiento de tono mediante `playbackRate` para cubrir las notas intermedias.

Cada muestra se renderiza durante 2,5 s, se recorta, se normaliza a pico de -3 dBFS y se le aplica un fade de cola de 50 ms. Las capas de velocidad se dividen en el valor MIDI 63 (suave de 0 a 63, fuerte de 64 a 127) para los tonos que cuentan con ambas grabaciones en la fuente. No hay innovaciones de decodificacion especulativa, atencion lineal ni tecnicas de RLHF/DPO, ya que no es un modelo generativo.

## Capacidades

- Reproduccion de muestras de fagot real mediante sintesis basada en muestras.
- Mapeo de notas MIDI a la zona mas cercana con desplazamiento de tono por `playbackRate`.
- Dos capas de velocidad (suave y fuerte) para modelar la dinamica de interpretacion.
- Integracion con el runtime MAESTRO Winds Studio.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (contenido instrumental).
- No dispone de modo thinking, audio generativo ni otras capacidades de IA.

## Casos de uso

- Produccion musical con DAW: cargar las muestras en un sampler (Kontakt, Decent Sampler, SFZ) para disponer de un fagot basico en maquetas y composiciones, aprovechando las 25 zonas y las dos capas de velocidad.
- Maquetacion orquestal rapida: usar el pack para bocetos de arreglos donde se necesita un timbre de fagot reconocible sin adquirir una libreria comercial completa.
- Desarrollo de plugins y motores de sintesis: servir como conjunto de datos de prueba para validar la logica de seleccion de zona y el desplazamiento de tono de MAESTRO Winds Studio.
- Educacion musical: demostrar la sintesis basada en muestras y el efecto de las capas de velocidad en la expresividad de un instrumento de viento.
- Prototipado de videojuegos y multimedia: incorporar un fagot de bajo coste computacional (8,6 MB) en bandas sonoras interactivas o entornos con recursos limitados.
- Investigacion en sintesis de audio: usar el pack como referencia CC0 para experimentos de resintesis, comparacion de tecnicas de pitch-shifting o evaluacion de samplers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no ser un modelo de IA, no aplican metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (no requiere GPU).
- GPU recomendadas: no aplica.
- Cabe en cualquier consumer GPU y en CPU: el pack ocupa 8,6 MB y la carga en memoria es minima.
- Opciones de despliegue: sampler compatible con WAV (Kontakt, Decent Sampler, SFZ, TX16Wx) o el runtime MAESTRO Winds Studio.
- Latencia y throughput: dependen del motor de sintesis y del hardware; no se han publicado mediciones.

## Comparativa con modelos similares

| Producto | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| windstudio-bassoon-samples (este repo) | Sample pack de fagot, 25 zonas | 8,6 MB | CC0-1.0 | Hugging Face |
| VSCO 2 Community Edition (fuente) | Libreria orquestal completa | Mayor (multiples instrumentos y articulaciones) | CC0-1.0 | GitHub (sgossner/VSCO-2-CE) |
| Librerias comerciales de fagot (p. ej. Vienna Symphonic Library, Orchestral Tools) | Sample packs profesionales | Varios GB | Propietaria | Comercial |

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto ni realiza tareas cognitivas; cualquier uso en ese sentido es invalido.
- Solo cubre 25 zonas, por lo que la cobertura de tonos y articulaciones es limitada frente a la libreria completa de VSCO 2 CE.
- El desplazamiento de tono por `playbackRate` puede introducir artefactos en notas alejadas del tono raiz de cada zona.
- La licencia CC0-1.0 se declara en la model card, pero el campo de licencia del repositorio en Hugging Face figura como no disponible; conviene verificar los terminos antes de un uso comercial.
- El repositorio muestra 0 descargas y 0 likes, y un tamano de 0,0 GB en Hugging Face frente a los 8,6 MB declarados: posible inconsistencia en los metadatos.
- No hay informacion sobre autor, fecha de publicacion ni mantenimiento del runtime MAESTRO Winds Studio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AEmotionStudio/windstudio-bassoon-samples
- Fuente de las muestras (VSCO 2 Community Edition): https://github.com/sgossner/VSCO-2-CE
