# AEmotionStudio/windstudio-trumpet-samples

## Resumen

El repositorio `AEmotionStudio/windstudio-trumpet-samples` no contiene un modelo de inteligencia artificial, sino un paquete de muestras de audio (sample pack) de trompeta. Se trata de un conjunto de 20 zonas de multisampling extraidas de la libreria VSCO 2 Community Edition de Versilian Studios, publicada bajo licencia CC0-1.0. El autor, AEmotionStudio, lo distribuye como recurso auxiliar para el runtime "MAESTRO Winds Studio", un motor de sintesis que selecciona la muestra mas cercana a una nota MIDI entrante y aplica pitch-shifting mediante `playbackRate`.

El paquete no incluye pesos, tokenizador ni arquitectura de red neuronal; su proposito es servir como material de referencia sonoro para instrumentos virtuales. Cada zona corresponde a una combinacion de altura (rootPitch) y capa de velocidad (velocity layer), muestreada a 48 kHz, mono, PCM de 24 bits y con una duracion de 2,5 segundos por zona, normalizada a −3 dBFS y con un fundido de cola de 50 ms. El tamano total del paquete es de 6,9 MB.

Dado que la informacion disponible no describe un modelo de lenguaje ni de otro tipo, esta ficha documenta el artefacto tal como aparece publicado, senalando explicitamente los campos no disponibles y sin inferir especificaciones tecnicas que no consten en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un sample pack de audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (contenido sonoro no linguistico) |
| Licencia | CC0-1.0 (dominio publico), segun la model card |
| Formato de pesos | WAV PCM 24 bits, mono, 48 kHz (20 zonas) |

## Arquitectura y entrenamiento

No aplica: el artefacto no es un modelo entrenado. La model card describe un proceso de derivacion a partir de la libreria VSCO 2 Community Edition (Versilian Studios), de la que se seleccionan 20 zonas, cada una correspondiente a una pareja (rootPitch, velocity layer). Las zonas se recortan a 2,5 s, se normalizan en pico a −3 dBFS y se les aplica un fundido de cola de 50 ms. Las capas de velocidad se separan en MIDI velocity 63 (suave 0-63 / fuerte 64-127) cuando la fuente dispone de ambas grabaciones para una altura dada.

El consumo previsto es a traves del runtime MAESTRO Winds Studio, que elige la zona mas cercana a la nota MIDI entrante y aplica pitch-shifting por `playbackRate`. No se documentan procesos de entrenamiento, RLHF, DPO ni innovaciones de atencion, porque no existen en este tipo de artefacto.

## Capacidades

- Reproduccion de muestras de trompeta real grabadas a 48 kHz, mono, 24 bits.
- Multisampling con 20 zonas que cubren distintas alturas y dos capas de velocidad (suave y fuerte) cuando la fuente lo permite.
- Integracion con el runtime MAESTRO Winds Studio mediante seleccion de zona por nota MIDI y pitch-shifting con `playbackRate`.
- Base para instrumentos virtuales, librerias de musica y prototipos de sintesis.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio de entrada ni capacidades multilingues.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Prototipado de instrumentos virtuales de viento-metal: el pack permite construir un instrumento de trompeta basico en un DAW o en un motor propio seleccionando la zona mas cercana y aplicando pitch-shifting, sin necesidad de grabar muestras propias.
- Desarrollo y pruebas del runtime MAESTRO Winds Studio: sirve como conjunto de validacion para comprobar la logica de seleccion de zona y el comportamiento del pitch-shifting por `playbackRate` en el rango de notas cubierto.
- Demos y maquetas musicales: al estar en dominio publico (CC0-1.0), puede incorporarse en maquetas y composiciones sin obligaciones de atribucion ni restricciones de uso comercial.
- Educacion y experimentacion en sintesis de audio: util para ilustrar multisampling, capas de velocidad y normalizacion en cursos de produccion musical o ingenieria de audio.
- Integracion en librerias de samples libres: el pack puede redistribuirse dentro de bibliotecas CC0 mas amplias o combinarse con otros instrumentos de VSCO 2 CE.
- Pruebas de rendimiento de motores de muestreo: con 20 zonas y 6,9 MB, es un conjunto ligero para medir latencia de carga de muestras y consumo de memoria en dispositivos embebidos o moviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (no es un modelo de IA).
- GPU recomendadas: no aplica; el artefacto es audio y no requiere GPU.
- Cabida en GPU de consumo: no aplica.
- Opciones de despliegue: runtime MAESTRO Winds Studio (segun la model card); cualquier motor de muestreo o DAW que cargue WAV PCM 24 bits a 48 kHz.
- Latencia y throughput: no disponibles; dependen del motor de muestreo y del hardware de audio.
- Almacenamiento: 6,9 MB para el paquete completo (20 zonas).

## Comparativa con modelos similares

| Artefacto | Tipo | Tamano | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| windstudio-trumpet-samples (este) | Sample pack de trompeta | 6,9 MB, 20 zonas | WAV 24 bits, 48 kHz, mono | CC0-1.0 | Hugging Face |
| VSCO 2 Community Edition (fuente) | Libreria orquestal completa | no disponible en la informacion | no disponible en la informacion | CC0-1.0 | GitHub (sgossner/VSCO-2-CE) |
| Otros sample packs de trompeta | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, codigo ni razonamiento; cualquier expectativa en ese sentido es erronea.
- Cobertura limitada: solo 20 zonas y 2,5 s por zona, insuficiente para articulaciones complejas (legato, vibrato, sordinas) que la libreria completa VSCO 2 CE si ofrece.
- Capas de velocidad solo cuando la fuente dispone de grabacion suave y fuerte para la altura; en el resto de alturas hay una sola capa.
- El pitch-shifting por `playbackRate` degrada la calidad fuera del rango de la zona raiz; no se documentan limites exactos de transposicion.
- La licencia CC0-1.0 se declara en la model card, pero el campo de licencia del repositorio en Hugging Face aparece como "no disponible"; conviene verificar antes de un uso comercial critico.
- No se documentan sesgos, alucinaciones ni limitaciones de idioma porque el artefacto no es linguistico.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AEmotionStudio/windstudio-trumpet-samples
- Fuente de las muestras (VSCO 2 Community Edition): https://github.com/sgossner/VSCO-2-CE
