# alkove-ai/alkove-cue-1

## Resumen

alkove-cue-1 es un modelo de deteccion de actividad de voz (VAD) y deteccion de fin de turno disenado para agentes de voz en tiempo real. Lo desarrolla alkove-ai como parte de Alkove, un SDK de voz on-device que ejecuta aislamiento de voz, wake word, voiceprint, actividad de voz y pronunciacion en el navegador o en el movil sin enviar audio a un servidor. El modelo resuelve dos problemas complementarios: estimar cada 30 ms la probabilidad de que alguien este hablando y estimar la probabilidad de que el usuario haya terminado su turno, incluyendo si lo ha hecho con una vacilacion.

Tecnicamente es un modelo muy compacto (1,3 MB en pesos int8) que procesa audio mono a 16 kHz en tramas de 480 muestras (30 ms). Internamente se organiza en tres planes encadenados: `speech` convierte el audio en un frame latente de 192 dimensiones, y dos cabezas (`vad` y `turn`) leen ese frame. La salida de `turn` incorpora una entrada `far_end` que indica si el agente (el extremo lejano) esta hablando, lo que permite al modelo distinguir el solapamiento de turnos.

Su relevancia actual radica en que sustituye o complementa detectores clasicos como Silero VAD en pipelines de agentes conversacionales (LiveKit Agents, Pipecat, Home Assistant Assist) con un modelo que ademas predice el fin de turno, reduciendo la latencia percibida en asistentes de voz. Se distribuye con licencia Apache-2.0 y un formato de pesos propio (`.alk`) ejecutable de forma nativa o en WebAssembly sobre el motor Alkove, escrito en Rust.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal por tramas con tres planes encadenados (`speech`, `vad`, `turn`); detalles de capas no disponibles |
| Parametros totales | No disponible (pesos int8 de 1,3 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa tramas de 480 muestras (30 ms) con estado recurrente por plan (5848 floats en `speech`, 128 en `vad` y `turn`) |
| Tipos de cuantizacion | int8 (pesos del modelo) |
| Idiomas soportados | No declarados explicitamente; los benchmarks cubren 7 idiomas (ingles, frances, espanol, entre otros) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.alk` (formato propio del motor Alkove, documentado) mas manifiesto JSON |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de la organizacion en planes. El plan `speech` recibe `audio` (float32 `[1, 480]`, 16 kHz mono, rango -1..1) y emite `frame` (float32 `[1, 1, 192]`). Los planes `vad` y `turn` consumen ese frame: `vad` produce `speech` (probabilidad de que alguien hable, con un paso de retardo de 30 ms) y `turn` recibe ademas `far_end` (1 mientras habla el agente, 0 si se desconoce) y emite `turn` (probabilidad de fin de turno) y `hesitation` (probabilidad de que el turno termine en una vacilacion), ambas con un paso de retardo.

Cada plan mantiene su propio estado entre llamadas (inicializado a ceros) y el estado de `turn` debe reiniciarse al final de cada turno. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los benchmarks indican que las decisiones de umbral se ajustaron sobre la mitad de los streams de evaluacion (96 de 192), y que el entrenamiento se apoya en datos de Common Voice (CC0) y MUSAN (CC BY 4.0) para ruido, musica y voces de television.

## Capacidades

- Deteccion de actividad de voz: probabilidad de que alguien este hablando cada 30 ms a partir de audio de 16 kHz.
- Deteccion de fin de turno: probabilidad de que el usuario haya terminado su intervencion, pensada para leerse en las pausas.
- Deteccion de vacilacion: probabilidad de que el turno termine en una hesitation, util para decidir si esperar antes de responder.
- Conciencia del extremo lejano: la entrada `far_end` permite tener en cuenta si el agente esta hablando, evitando cortes prematuros.
- Procesamiento en tiempo real: 2,4 ms por segundo de audio en un Galaxy Z Fold8 y 3,3 ms por segundo en un Apple M1 Max, con un solo hilo.
- Ejecucion on-device: nativa en Rust o en WebAssembly, sin envio de audio a servidores.
- Integracion con frameworks de agentes de voz: LiveKit Agents (como VAD y turn detector), Pipecat (VAD analyzer y turn analyzer) y Home Assistant Assist via Wyoming.
- No soporta generacion de texto, codigo, vision ni tool calling; es un componente especializado de senal de audio.

## Casos de uso

- Agentes de voz en atencion al cliente: el modelo actua como VAD y detector de fin de turno dentro de LiveKit Agents, permitiendo que el agente responda en cuanto el usuario termina en lugar de esperar un tiempo fijo de silencio.
- Asistentes de voz en el navegador: mediante el SDK de Alkove en WebAssembly, se puede ejecutar la deteccion de voz y de turno en el cliente sin enviar audio al servidor, reduciendo costes y mejorando la privacidad.
- Integracion con Pipecat: se usa como analizador de VAD y de turno en pipelines de voz, aportando la senal `turn` para gestionar interrupciones y solapamientos.
- Domotica con Home Assistant: a traves de `wyoming-alkove`, se coloca delante del reconocimiento de voz de Assist para segmentar el habla y decidir cuando el usuario ha acabado la orden.
- Aplicaciones moviles nativas: con el SDK de Android o el paquete Swift de iOS, se integra en asistentes on-device que necesitan baja latencia y funcionamiento sin conexion.
- Deteccion de interrupciones (barge-in): la combinacion de `speech`, `turn` y `far_end` permite decidir cuando el usuario interrumpe al agente y cuando simplemente ha hecho una pausa, evitando cortes erroneos.
- Filtrado de audio en llamadas o grabaciones: la probabilidad de habla por trama sirve para recortar silencios, segmentar hablantes o activar la grabacion solo cuando hay voz.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| Pausas cerradas erroneamente con 300 ms de latencia (%) | 31,5 |
| Latencia al 10 % de pausas cerradas erroneamente (ms) | 635 |

Evaluacion propia del autor sobre 192 streams de un minuto (96 usados para ajustar umbrales), con voces de Common Voice y ruido/musica de MUSAN:

| Escenario | Cue | Silero VAD v6 |
|---|---|---|
| Detras de alkove-focus-1 con voiceprint: habla perdida | 7,75 % | 8,0 % |
| Detras de alkove-focus-1 con voiceprint: falsos inicios (96 min) | 10 | 5 |
| Detras de alkove-focus-1 con voiceprint: abierto durante silencios | 4,5 % | 4,1 % |
| Microfono crudo: habla perdida | 6,95 % | 7,21 % |
| Microfono crudo: falsos inicios (96 min) | 15 | 17 |
| Microfono crudo: abierto durante silencios | 7,4 % | 7,3 % |

En solitario detras de alkove-focus-1 con voiceprint: sin falsos inicios sobre ruido para ambos; sobre musica sola, 0,4 falsos inicios por minuto (igual que Silero); sobre voces de television, 2,0 por minuto y abierto el 12 % del tiempo (Silero: 2,3 y 15 %).

Rendimiento de ejecucion (tres planes, un hilo):

| Plataforma | Tiempo por segundo de audio |
|---|---|
| Galaxy Z Fold8 (Android 17), nativo | 2,4 ms |
| Apple M1 Max (macOS), nativo | 3,3 ms |

## Requisitos de hardware

- VRAM: no aplica; el modelo pesa 1,3 MB en int8 y esta pensado para CPU.
- GPU: no requiere GPU. Se ejecuta en CPU de un solo hilo.
- Consumer: cabe en cualquier dispositivo, incluidos moviles (Galaxy Z Fold8) y portatiles (Apple M1 Max); no necesita GPU dedicada.
- Despliegue: motor Alkove (Rust, Apache-2.0), nativo o en WebAssembly; SDK de Alkove para navegador (npm), paquete `alkove` de Python, SDK de Android y paquete Swift de iOS; integraciones con LiveKit Agents, Pipecat y Wyoming.
- Latencia y throughput: 2,4 ms por segundo de audio en Galaxy Z Fold8 y 3,3 ms por segundo en M1 Max (tres planes, un hilo); el coste por trama de 30 ms es inferior a 0,1 ms en esos dispositivos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto/ventana | Fin de turno | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| alkove-cue-1 | VAD + fin de turno | 1,3 MB (int8) | Tramas de 30 ms con estado | Si (`turn`, `hesitation`) | Apache-2.0 | Hugging Face, motor Alkove, SDKs |
| Silero VAD v6 | VAD | No disponible | Tramas | No | MIT | Ampliamente disponible |
| Detector de fin de turno de LiveKit | Fin de turno | No disponible | No disponible | Si | No disponible | LiveKit Agents |

En los benchmarks del autor, alkove-cue-1 y Silero VAD v6 presentan cifras de habla perdida y silencios abiertos muy proximas, con mas falsos inicios para Cue en el escenario con voiceprint (10 frente a 5 en 96 minutos) y menos en microfono crudo (15 frente a 17). La diferencia principal es que alkove-cue-1 anade las salidas `turn` y `hesitation`, que Silero no ofrece.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor como no verificados y las decisiones de umbral se ajustaron sobre la mitad de los streams evaluados, por lo que puede existir cierto sobreajuste.
- La model card no detalla la arquitectura interna, el volumen de entrenamiento ni la composicion exacta del dataset, lo que dificulta evaluar su robustez fuera de los escenarios descritos.
- El modelo esta disenado para audio mono a 16 kHz; otros formatos o frecuencias de muestreo requieren remuestreo previo.
- Los umbrales recomendados (0,7 para inicio de habla, 0,4 durante 600 ms para fin, 0,6 para fin de turno) son heuristicas; en produccion conviene calibrarlos por dominio.
- El estado de `turn` debe reiniciarse al final de cada turno; no hacerlo degrada las predicciones.
- La deteccion de fin de turno se ha evaluado principalmente en ingles, frances y espanol (7 idiomas en el benchmark); el rendimiento en otros idiomas no esta documentado.
- No se declaran sesgos especificos, pero al entrenarse con Common Voice y MUSAN puede heredar sesgos de esos corpus (acentos, generos, condiciones acusticas).
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso de copyright del fichero NOTICE.
- El formato `.alk` es propio del motor Alkove; usarlo fuera de ese ecosistema requiere implementar el formato, que esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alkove-ai/alkove-cue-1
- Sitio de Alkove: https://alkove.ai
- Motor Alkove (Rust): https://github.com/alkove-ai/alkove
- Documentacion del formato `.alk`: https://github.com/alkove-ai/alkove/blob/main/crates/engine/FORMAT.md
- SDK de Android: https://github.com/alkove-ai/alkove/tree/main/android
- Paquete Swift para iOS: https://github.com/alkove-ai/alkove/tree/main/ios
- SDK de navegador (npm): https://www.npmjs.com/package/alkove
- Paquete Python: https://pypi.org/project/alkove/
- Plugin para LiveKit Agents: https://pypi.org/project/livekit-plugins-alkove/
- Plugin para Pipecat: https://pypi.org/project/pipecat-alkove/
- Plugin para Wyoming (Home Assistant): https://pypi.org/project/wyoming-alkove/
- Dataset LiveKit eot-bench: https://huggingface.co/datasets/livekit/eot-bench-data
- Modelo relacionado alkove-focus-1: https://huggingface.co/alkove-ai/alkove-focus-1
