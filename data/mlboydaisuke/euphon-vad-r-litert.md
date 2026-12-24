# mlboydaisuke/Euphon-VAD-R-LiteRT

## Resumen

Euphon VAD-R LiteRT es una conversion no oficial a LiteRT/TFLite del modelo Euphon VAD-R 1.1 de TetiAI, orientada a deteccion de actividad de voz (VAD) y gestion de turnos en agentes de voz. El modelo escucha simultaneamente al usuario y al agente (si se aporta el audio del agente) y emite cada 20 ms un conjunto de eventos que indican si el usuario esta hablando, ha terminado su turno, esta interrumpiendo al agente (barge-in) o solo emite una respuesta breve de relleno conversacional ("mm-hm").

Se trata de una conversion no oficial realizada por el usuario mlboydaisuke, que incluye los archivos de modelo cuantizados (fp32, fp16 e int8), las reglas del modelo original que transforman las puntuaciones en eventos y un script de inferencia sobre CPU para Linux x86-64 con Python 3.12. No existe aplicacion Android ni codigo probado para macOS, Windows o iPhone; el desarrollo esta en curso y la velocidad de ejecucion aun se esta optimizando.

Su relevancia radica en que resuelve un problema especifico de los agentes de voz en produccion: la deteccion de fin de turno y de interrupcion (barge-in) a partir unicamente del audio, sin transcripcion, con latencia baja y en formato LiteRT, adecuado para despliegues en dispositivos con restricciones de recursos. La licencia es Apache 2.0, permitida para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa audio en ventanas de 20 ms) |
| Tipos de cuantizacion | fp32, fp16, int8 |
| Idiomas soportados | multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT / TFLite |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base tetiai/euphon-vad-r 1.1, ni el numero de parametros, ni los datos de entrenamiento. Lo que si se conoce es su funcionamiento a nivel de interfaz: el modelo analiza el audio del usuario y, opcionalmente, el del agente, y produce puntuaciones que la script de postprocesado traduce en una taxonomia de eventos. El modelo base fue entrenado por TetiAI y esta disponible bajo licencia Apache 2.0 en Hugging Face.

La conversion a LiteRT mantiene las reglas del modelo original para convertir puntuaciones en eventos y ofrece tres variantes de precision. En las pruebas realizadas con diez grabaciones de entre 7 y 120 segundos, la version fp32 replico exactamente los eventos del paquete original `euphon-vad-r` 1.1.2 en 10 de 10 casos, la fp16 en 10 de 10 (identicas en 6 de 10) y la int8 en 5 de 10 (identicas en 0 de 10). No se dispone de informacion sobre el proceso de entrenamiento, ni sobre uso de RLHF, DPO u otras tecnicas.

## Capacidades

- Deteccion de voz (VAD) a partir de audio a 16 kHz, con ventana de decision de 20 ms.
- Emision de eventos de gestion de turnos: `speech_start`, `speech_end`, `end_of_turn`, `barge_in`, `user_backchannel`, `backchannel`, `filler`.
- Deteccion de caracteristicas paralinguisticas del usuario: `user_laugh`, `raised_voice`, `whisper`, `filled_pause`.
- Modo CPU con script de linea de comandos (`euphon_vadr_litert.py`) y clase `Listener` para audio en vivo.
- Soporte multilenguaje: las pruebas incluyeron grabaciones en ingles, italiano y una frase en hindi.
- Funcionamiento sin transcripcion:决策 basado solo en el audio.
- Soporte para audio del agente (fichero WAV adicional a partir del mismo instante) para detectar barge-in y backchannel.

## Casos de uso

- Atencion al cliente telefonica automatizada: el modelo detecta `end_of_turn` tras 0.6 a 1.5 segundos de silencio y reduce la latencia percibida del agente, ya que el sistema puede desencadenar la respuesta sin esperar transcripcion.
- Deteccion de interrupciones en agentes conversacionales: con el audio del agente disponible, el evento `barge_in` permite detener la reproduccion del agente cuando el usuario toma la palabra, evitando solapamientos.
- Gestion de turnos en asistentes de voz en tiempo real: la ventana de 20 ms y los eventos `user_backchannel` y `backchannel` permiten saber si el usuario emite un "mm-hm" que no interrumpe o si la respuesta del agente debe continuar.
- Control de latencia con `filler`: cuando la respuesta del agente tarda mas de 0.7 segundos tras `end_of_turn`, el sistema puede emitir un "hmm..." para mantener la sensacion de escucha activa.
- Analisis de calidad de llamadas y transcripcion posterior: los eventos paralinguisticos (`raised_voice`, `whisper`, `user_laugh`, `filled_pause`) permiten etiquetar segmentos de audio antes de la transcripcion o de la evaluacion.
- Despliegue en dispositivos con restricciones de CPU: al ser LiteRT/TFLite y funcionar en un hilo de CPU (LiteRT 2.5.0), puede integrarse en pipelines embebidos o de borde sin GPU.
- Enrutamiento de audio en centers de llamadas: con grabaciones separadas por canal (usuario y agente) o split de dos pistas, el modelo determina el hablante activo y los puntos de cambio de turno para segmentar la conversacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (como MMLU, HumanEval o GSM8K, ya que no aplican a una tarea de VAD). Se dispone de pruebas de equivalencia de eventos frente al modelo original:

| Fichero | Mismos eventos que el original | Identicos |
|---|---|---|
| fp32 | 10 de 10 | 10 de 10 |
| fp16 | 10 de 10 | 6 de 10 |
| int8 | 5 de 10 | 0 de 10 |

Las metricas de velocidad y memoria reportadas por el autor son las siguientes: en un hilo de un AMD Ryzen 7 5800X junto con otras tareas, el script procesa 120 segundos de audio en 36.1 a 51.7 segundos con fp32 (incluida la carga del modelo, tres grabaciones, una ejecucion cada una), con un pico de memoria de 177 892 KiB (unos 182 MB). En un Intel Xeon E5-2620 v2 ocupado, diez ejecuciones de 20 segundos de audio con los tres ficheros tardaron entre 9.36 y 19.82 segundos cada una.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, la ejecucion documentada es sobre CPU (LiteRT 2.5.0).
- GPU recomendadas: no se documenta soporte ni uso de GPU en la informacion disponible.
- Cabe en GPU consumer: la pregunta no es aplicable al diseno documentado; el modelo corre en CPU con un pico de memoria de unos 182 MB.
- CPU recomendadas: AMD Ryzen 7 5800X (36.1-51.7 s para 120 s de audio con fp32) e Intel Xeon E5-2620 v2 (9.36-19.82 s para 20 s de audio); el autor recomienda medir en el equipo propio antes de usar en vivo.
- Opciones de despliegue: LiteRT (paquete `ai-edge-litert==2.5.0`), `huggingface_hub`, `numpy`, Python 3.12 y el script `euphon_vadr_litert.py` o la clase `Listener`.
- Latencia y throughput estimados: el autor reporta 36.1-51.7 s para 120 s de audio con fp32 en Ryzen 7 5800X y 9.36-19.82 s para 20 s en Xeon E5-2620 v2, variando segun el equipo; no se aporta un valor de throughput normalizado.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Comentario |
|---|---|---|---|---|---|
| Euphon VAD-R LiteRT (fp32/fp16/int8) | Conversion LiteRT de Euphon VAD-R 1.1 | no disponible | no disponible (ventana de 20 ms) | Apache 2.0 | Conversion no oficial, solo Linux x86-64 probado |
| Euphon VAD-R 1.1 (tetiai/euphon-vad-r) | Modelo original, paquete Python `euphon-vad-r` 1.1.2 | no disponible | no disponible | Apache 2.0 | Referencia de eventos; ejecuta con fichero float32 |
| Otros modelos VAD (no disponibles en la informacion) | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos |

## Limitaciones y advertencias

- Es una conversion no oficial: el autor no garantiza exactitud completa respecto al original fuera de las pruebas reportadas; la int8 difiere del original en 5 de 10 grabaciones.
- No existe aplicacion Android ni codigo probado para macOS, Windows o iPhone; solo Linux x86-64 con Python 3.12.
- La velocidad de ejecucion aun se esta optimizando; las cifras de rendimiento pueden variar en el equipo del usuario.
- Sin audio del agente no se generan `barge_in` ni `user_backchannel`; ademas, el script no escucha la respuesta del agente, por lo que un `filler` aparece 0.7 s despues de un `end_of_turn` salvo que el usuario vuelva a hablar.
- El agente se considera "hablando" cuando su fichero supera -50 dB relativos a escala completa, por lo que el fichero del agente debe ser silencioso cuando el agente calla.
- Los ficheros de entrada deben ser WAV con muestras PCM o de coma flotante; se remuestrean a 16 kHz salvo que ya lo esten, y los canales se promedian en uno (las llamadas con dos pistas deben separarse).
- La senal de microfono debe tener eliminado el eco del agente antes de pasarla al modelo.
- Es necesario dejar silencio al final de la grabacion: `end_of_turn` se emite solo tras 0.6 a 1.5 segundos de silencio.
- El modo live `Listener.push()` no convierte la frecuencia de muestreo y exige muestras float32 entre -1 y 1, a 16 kHz mono.
- Riesgos de sesgo o alucinacion: no se dispone de informacion sobre ellos en la model card; al ser un modelo de VAD, no genera texto y el riesgo de alucinacion textual no aplica, aunque si pueden aparecer falsos positivos de eventos de voz.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no obstante, al ser una conversion no oficial del modelo tetiai/euphon-vad-r, conviene revisar la licencia y las condiciones del modelo base por si se anaden requisitos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Euphon-VAD-R-LiteRT
- Modelo base: https://huggingface.co/tetiai/euphon-vad-r
- Paquete original en PyPI: `euphon-vad-r` 1.1.2 (referenciado en la model card; no se proporciona URL completa)
- Demos: no disponible
- Papers: no disponible
- Repositorios adicionales: no disponible
