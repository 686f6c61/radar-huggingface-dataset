# dardan-robotics/gasvid-motion-5s

## Resumen

GasVid Motion 5s es un clasificador temporal de vídeo desarrollado por Dardan Robotics, Inc., disenado para puntuar si una observacion de cinco segundos captada con una camara infrarroja FLIR GF320 se parece a los ajustes de emision mas alta dentro del conjunto de datos GasVid. El modelo es una CNN temporal pequena (113.275 parametros) entrenada desde cero sobre grabaciones reales de liberacion controlada de gas, sin muestras sinteticas ni etiquetas generadas por detectores previos.

Su relevancia radica en que sustituye la localizacion en un unico fotograma (propia de detectores multiescala anteriores) por el analisis de movimiento a lo largo de 40 fotogramas en escala de grises a 8 Hz, lo que permite separar el flujo de referencia mas bajo (5,3 g CH4/h) de los siete ajustes superiores (desde 277,7 g/h). Es un checkpoint de investigacion pensado para revision manual de video y evaluacion offline, no para decisiones operativas de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN temporal sobre mapas de caracteristicas de movimiento (13 planos dependientes del tiempo) |
| Parametros totales | 113.275 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 40 fotogramas a 8 Hz (5 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiquetas y documentacion) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo procesa ventanas de 40 fotogramas en escala de grises (320 x 240, recortando los cuatro primeros pixeles de cada borde). El preprocesado elimina las medias globales de cada fotograma, mide variacion y diferencias con retardo de 1, 3 y 8 fotogramas, y agrupa estas caracteristicas en mapas de 58 x 78. De los 14 planos en cache se descarta el plano de intensidad estatica, de modo que solo los 13 planos dependientes del tiempo entran en la red. La normalizacion se calcula exclusivamente con grabaciones de entrenamiento. La media de las cinco respuestas espaciales mayores se convierte en el logit.

El entrenamiento se realizo en GPU de AWS con 12 videos (2.303 ventanas), muestreo equilibrado de 20 ventanas por objetivo en cada actualizacion, volteos horizontales, cambios de magnitud de movimiento y desplazamientos espaciales. Se usaron 32 epocas de AdamW con recorte de gradiente y un ciclo one-cycle; la epoca 6 se selecciono por exactitud equilibrada de validacion con la perdida como desempate. Las seis grabaciones de validacion fijaron el umbral operativo: 1.002/1.008 ajustes superiores y 144/144 ventanas de referencia. Invertir la secuencia de fotogramas produce las mismas decisiones, lo que es coherente con una senal de movimiento y no con una estimacion direccional.

## Capacidades

- Clasificacion binaria de ventanas de video de cinco segundos: distingue el ajuste de flujo de referencia mas bajo de los siete ajustes superiores.
- Analisis de movimiento temporal sobre 40 fotogramas, en lugar de localizacion en un unico fotograma.
- Preprocesado integrado que estima una pequena traslacion entera y un desplazamiento global de brillo.
- Interfaz de linea de comandos offline para CPU (`screen.py` y `offline.py`).
- Diagnostico opcional del pico de respuesta como coordenada en el fotograma fuente.
- No dispone de etiquetas de pixel para los limites de la pluma ni de cabeza de regresion de caudal.
- No realiza llamadas a herramientas, no es un modelo de lenguaje y no tiene modo de razonamiento.

## Casos de uso

- Revision manual de video de inspeccion de gas: el modelo puntua cada ventana de cinco segundos y permite priorizar que clips revisa un operador, gracias a una exactitud equilibrada del 99,08% en el conjunto de test.
- Auditoria offline de grabaciones historicas: `offline.py` reproduce el benchmark publicado sobre un clip original autorizado, util para verificar resultados de forma reproducible.
- Filtrado previo en pipelines de analisis de camaras infrarrojas estacionarias: al descartar el plano estatico y centrarse en los 13 planos temporales, reduce el coste frente a detectores por fotograma.
- Investigacion sobre detectores de emisiones basados en movimiento: sirve como linea base reproducible (113.275 parametros, entrenamiento documentado) para comparar con detectores multiescala (51,72% de exactitud equilibrada).
- Validacion de perturbaciones de camara: los experimentos con desplazamiento de un pixel y cambios sinusoidales de luma permiten estudiar la robustez frente a artefactos antes de desplegar en campo.
- Resumen por periodos: agregar la puntuacion mediana por ventana clasifico correctamente 90 de 91 periodos de flujo superior y 13 de 13 periodos de referencia, util para informes agregados de una sesion.

## Benchmarks y rendimiento

| Clasificador o proxy de puntuacion | Exactitud equilibrada | Aciertos de flujo superior / 2.184 | Marcas de referencia / 312 |
|---|---:|---:|---:|
| Modelo de camara de cinco segundos | 99,08% | 2.151 | 1 |
| Detector multiescala anterior | 51,72% | 75 | 0 |
| Detector adaptado a camara anterior | 51,83% | 941 | 123 |

Pruebas adicionales disenadas tras ver los resultados de test (requieren replicacion en camaras nuevas):

| Variante de prueba | Aciertos de flujo superior | Marcas entre 312 referencias |
|---|---:|---:|
| Grabacion original | 2.151 | 1 |
| Fotogramas alternos desplazados un pixel horizontal | 2.086 | 44 |
| Misma perturbacion tras estabilizacion entera | 2.151 | 1 |
| Cambio sinusoidal de luma global, amplitud 8 niveles | 2.177 | 204 |

Con el umbral congelado de 0,08, 33 ventanas de flujo superior quedaron por debajo; 30 fallos corresponden al primer ajuste superior y 24 provienen de las dos grabaciones de 18,6 m. La unica marca de referencia fue MOV_1473 en el intervalo 131-136 segundos. El conjunto de test cubre 13 grabaciones y 2.496 ventanas de cinco segundos, correlacionadas entre si.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 113.275 parametros el modelo cabe en cualquier GPU consumer y funciona en CPU.
- GPU recomendadas: no se especifica ninguna; el entrenamiento se realizo en GPU de AWS sin modelo concreto indicado.
- Cabe en GPU consumer: si, en cualquier tarjeta actual (el cuello de botella es el preprocesado de video, no los pesos).
- Opciones de despliegue: interfaz Python offline (`screen.py`, `offline.py`) con Python 3.11+ y FFmpeg con ffprobe; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Exactitud equilibrada | Licencia |
|---|---|---|---|---|
| GasVid Motion 5s | 113.275 | Movimiento en 40 fotogramas | 99,08% | cc-by-4.0 |
| Detector multiescala anterior | no disponible | Localizacion en fotograma central | 51,72% | no disponible |
| Detector adaptado a camara anterior | no disponible | Localizacion en fotograma central | 51,83% | no disponible |

La comparacion mide clasificacion de ventanas, no mejora de IoU espacial. No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las puntuaciones son salidas sigmoideas sin calibracion de probabilidad; un valor parecido a la referencia puede coincidir con una liberacion.
- El estado de revision con decision nula indica resultado no concluyente.
- El resultado no debe usarse para alarmas, autorizaciones, intervencion de valvulas ni comandos de movimiento; se requiere un sensor fisico independiente y el proceso de seguridad del operador.
- La salida no puede confirmar emisiones cero; ninguna categoria especifica concentracion ambiental.
- El test evalua vistas distintas en una unica instalacion controlada (31 grabaciones, solo las 1xxx en test); no hay afirmacion sobre instalaciones independientes ni camaras moviles.
- Ventanas adyacentes comparten contexto aunque contengan imagenes distintas; los recuentos no establecen una tasa de falsas alarmas en campo.
- Umbral fijo de 0,08: 30 de los 33 fallos se concentran en el primer ajuste superior (277,7 g/h), el mas proximo a la referencia.
- Sensibilidad a artefactos: un desplazamiento de un pixel eleva las marcas en referencias de 1 a 44, y una perturbacion sinusoidal de luma de amplitud 8 niveles las eleva a 204.
- Errores de resolucion o longitud detienen la inferencia; entradas planas o congeladas se aplazan.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero el autor la presenta como checkpoint de investigacion para revision manual.
- Solo documentado en ingles y sobre un unico modelo de camara (FLIR GF320).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dardan-robotics/gasvid-motion-5s
- Dataset de ventanas y puntuaciones: https://huggingface.co/datasets/dardan-robotics/gasvid-camera-windows
- Script de auditoria de clips: https://huggingface.co/datasets/dardan-robotics/gasvid-camera-windows/blob/main/scripts/verify.py
- Pesos entrenados: https://huggingface.co/dardan-robotics/gasvid-motion-5s/blob/main/model.safetensors
- Desglose completo de test: https://huggingface.co/dardan-robotics/gasvid-motion-5s/blob/main/benchmark/results.json
