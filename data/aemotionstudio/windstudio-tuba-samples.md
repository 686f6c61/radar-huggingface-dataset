# AEmotionStudio/windstudio-tuba-samples

## Resumen

Winds Studio — tuba sample pack (v1) es un paquete de muestras de audio de una tuba real, no un modelo de inteligencia artificial. Lo publica el usuario AEmotionStudio bajo el identificador `windstudio-tuba-samples` en Hugging Face y deriva de la libreria VSCO 2 Community Edition de Versilian Studios, distribuida en dominio publico (CC0-1.0). El paquete contiene 23 zonas de muestreo, cada una correspondiente a una combinacion de nota raiz y capa de velocidad, renderizadas a 48 kHz, mono, PCM de 24 bits en WAV, con 2,5 segundos por zona.

El proposito del paquete es servir como banco de muestras para el motor de sintesis MAESTRO Winds Studio, que selecciona la zona mas cercana a una nota MIDI entrante y aplica un desplazamiento de tono mediante `playbackRate`. Las capas de velocidad se dividen en el valor MIDI 63 (suave de 0 a 63, fuerte de 64 a 127) siempre que la fuente disponga de ambas grabaciones para una altura determinada.

No se trata, por tanto, de un modelo de lenguaje ni de un sistema entrenado con parametros: no hay arquitectura neuronal, pesos, tokenizador ni ventana de contexto. La ficha que sigue adapta la estructura solicitada a la naturaleza real del artefacto, indicando de forma explicita los campos que no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (banco de muestras de audio, no modelo neuronal) |
| Parametros totales | No aplica |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible (audio PCM de 24 bits, sin cuantizacion de pesos) |
| Idiomas soportados | No aplica (contenido instrumental, sin voz) |
| Licencia | CC0-1.0 (dominio publico), segun la model card |
| Formato de pesos | WAV mono, 48 kHz, PCM 24 bits; 23 zonas; 7,9 MB en total |
| Duracion por zona | 2,5 s (recortada, normalizada a pico de −3 dBFS, fundido de cola de 50 ms) |
| Tamano del repositorio | 0,0 GB (segun Hugging Face; el contenido declarado suma 7,9 MB) |
| Fuente | VSCO 2 Community Edition (Versilian Studios) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento. El artefacto es un conjunto de grabaciones de tuba real, muestreadas y organizadas en 23 zonas. Cada zona corresponde a un par (altura raiz, capa de velocidad) extraido del conjunto mas amplio de multisamples de VSCO 2 CE. El procesado aplicado es de postproduccion de audio: recorte a 2,5 segundos, normalizacion de pico a −3 dBFS y fundido de salida de 50 ms.

El consumo previsto es mediante el motor MAESTRO Winds Studio, que realiza una seleccion de zona por proximidad de altura MIDI y un desplazamiento de reproduccion (`playbackRate`) para cubrir las notas intermedias. La division de capas de velocidad en el valor MIDI 63 permite alternar entre muestras suaves y fuertes cuando la fuente dispone de ambas. No hay datos de tokens, composicion de dataset, RLHF ni DPO, porque no aplican a este tipo de recurso.

## Capacidades

- Reproduccion de muestras de tuba real a 48 kHz, mono, 24 bits.
- Cobertura de 23 zonas de muestreo con altura raiz y capa de velocidad definidas.
- Dos capas de dinamica (suave 0-63 y fuerte 64-127) para las alturas que disponen de ambas grabaciones en la fuente.
- Desplazamiento de tono mediante `playbackRate` para notas fuera de las alturas raiz.
- Integracion con el runtime MAESTRO Winds Studio para seleccion de zona por nota MIDI.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Produccion musical con instrumentos virtuales: el paquete se carga en un sampler o en el motor MAESTRO Winds Studio para interpretar lineas de tuba en arreglos orquestales o bandas de viento, con 23 zonas suficientes para un boceto rapido.
- Maquetas y preproduccion: al ocupar 7,9 MB, se puede incorporar al proyecto desde el primer momento sin penalizar el tamano del repositorio ni los tiempos de carga.
- Bandas sonoras de videojuegos: la licencia CC0 permite incrustar las muestras en el binario del juego sin obligaciones de atribucion ni riesgo de copyleft.
- Educacion musical y demostraciones tecnicas: sirve para ilustrar el funcionamiento de un sampler con capas de velocidad y desplazamiento de tono en talleres o documentacion.
- Prototipado de motores de sintesis: util como banco de pruebas reducido para validar la logica de seleccion de zona y `playbackRate` antes de migrar a la libreria completa de VSCO 2 CE.
- Contenido audiovisual de bajo presupuesto: al ser dominio publico, se puede usar en videos, podcasts o instalaciones sin gestion de derechos.
- Pruebas de pipelines de audio: su tamano reducido y su formato homogeneo (WAV 48 kHz/24 bits) lo hacen comodo para tests automatizados de carga, resampleado y reproduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no ser un modelo de aprendizaje automatico, no existen metricas tipo MMLU, HumanEval o GSM8K aplicables.

## Requisitos de hardware

- VRAM de GPU: no aplica; el recurso se carga en memoria RAM del host o del sampler.
- Huella en memoria: aproximadamente 7,9 MB de datos de audio en formato WAV, mas la sobrecarga del motor de reproduccion.
- GPU recomendadas: ninguna en particular; cualquier CPU moderna puede reproducir las muestras.
- Compatibilidad con GPU de consumo: irrelevante para este artefacto.
- Opciones de despliegue: runtime MAESTRO Winds Studio, samplers de software compatibles con WAV (Kontakt, Decent Sampler, sfizz, entre otros) o reproduccion directa mediante bibliotecas de audio.
- Latencia y throughput: no disponibles; dependen del motor de muestreo y de la configuracion de audio del sistema, no del paquete en si.

## Comparativa con modelos similares

| Recurso | Contenido | Tamano | Licencia | Notas |
|---|---|---|---|---|
| Winds Studio — tuba sample pack (v1) | 23 zonas de tuba, 48 kHz/24 bits | 7,9 MB | CC0-1.0 | Subconjunto reducido de VSCO 2 CE |
| VSCO 2 Community Edition (completo) | Biblioteca orquestal completa con mas alturas, articulaciones y opciones de microfono | No disponible en la informacion proporcionada | CC0-1.0 | Fuente original del paquete |
| Otras librerias de tuba comerciales | Multisamples con articulaciones y micros | No disponible | Propietarias | No disponibles en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona, no procesa lenguaje natural ni admite instrucciones.
- Cobertura limitada: solo 23 zonas y una duracion de 2,5 s por zona; las notas sostenidas o los fraseos largos requeriran bucles o edicion externa.
- Sin articulaciones adicionales: el paquete no incluye staccato, legato, sordinas ni opciones de microfono, a diferencia de la libreria VSCO 2 CE completa.
- El desplazamiento de tono mediante `playbackRate` altera el timbre fuera de las alturas raiz; cuanto mayor sea la distancia a la nota raiz, mas artificial sonara el resultado.
- El repositorio muestra 0,0 GB en Hugging Face frente a los 7,9 MB declarados en la model card; conviene verificar el contenido real antes de integrarlo en produccion.
- La licencia CC0-1.0 se indica en la model card, pero el campo de licencia del repositorio aparece como no disponible; se recomienda confirmar los terminos en la fuente original (VSCO 2 CE) antes de un uso comercial.
- No hay garantias de soporte, versionado ni mantenimiento por parte del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AEmotionStudio/windstudio-tuba-samples
- Fuente original VSCO 2 Community Edition: https://github.com/sgossner/VSCO-2-CE
