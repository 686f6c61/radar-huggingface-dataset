# jashansinghTT/cohost-speech-blackhole

## Resumen

`jashansinghTT/cohost-speech-blackhole` es un paquete de despliegue ("cohost") publicado por el usuario jashansinghTT que empaqueta tres modelos de audio de terceros —`openai/whisper-large-v3` (reconocimiento de voz), `fishaudio/s2-pro` (texto a voz) y `MiniMaxAI/MiniMax-Music3` (texto a musica)— para que se sirvan simultaneamente desde un unico proceso sobre un chip Tenstorrent Blackhole p150. No se trata de un modelo entrenado por el autor: los pesos son los originales, sin modificar, y el valor anadido esta en el empaquetado y la orquestacion.

El problema que resuelve es de infraestructura: un chip Tenstorrent solo puede ser abierto por un proceso a la vez, por lo que varios modelos que comparten chip deben convivir en el mismo proceso. El paquete implementa ese proceso (tipo `cohost` de tt-model), expone cada modelo en su propio endpoint HTTP y serializa las peticiones por turnos, primero en llegar, primero en servirse.

Es relevante para quienes despliegan pilas de voz y musica en hardware Tenstorrent y quieren dejar el resto de chips libres para otros modelos. El repo ocupa 0,9 GB y el autor indica que se necesitan unos 40 GB de disco para los pesos y caches de los tres modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (paquete de despliegue de tres modelos de terceros; no se describe la arquitectura interna de cada miembro) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | per-model (`license: other`, `license_name: per-model`); cada modelo miembro conserva su propia licencia |
| Formato de pesos | No disponible (pesos originales de los modelos base; el paquete usa un tensor-cache propio de unos 27 GB) |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo. Agrupa tres modelos preentrenados con pesos sin modificar: `openai/whisper-large-v3` para transcripcion de audio (API estilo OpenAI en `POST /v1/audio/transcriptions`), `fishaudio/s2-pro` para sintesis de voz (`POST /v1/tts` y `POST /v1/audio/speech`, con voces de referencia bajo `/v1/references/*`) y `MiniMaxAI/MiniMax-Music3` para generacion de musica a partir de letra y descripcion de estilo (`POST /v1/audio/speech`, y trabajos largos mediante `POST /v1/music/jobs` con consulta en `GET /v1/music/jobs/{id}` y descarga en `/v1/music/jobs/{id}/audio`).

La innovacion tecnica es la orquestacion: un unico proceso atiende los tres servidores HTTP, cada uno en su puerto (20000, 20001 y 20002, con un endpoint de estado en 20003 que informa de disponibilidad, memoria de dispositivo y L1 por modelo). Las peticiones se turnan en el chip en orden de llegada. El paquete se publico con tt-model-manager 0.1.0 (esquema de manifiesto 5.1) y requiere una version de tt-model que soporte `kind: cohost` (tt-model-manager `main` desde el commit d121c50). En el primer arranque se convierten pesos y se compilan kernels para el dispositivo (669 s medidos en un host limpio, incluyendo descargas; arranques posteriores unos 110 s).

## Capacidades

- Transcripcion de voz a texto con Whisper large-v3 en `POST /v1/audio/transcriptions` (multipart `file`, estilo OpenAI).
- Sintesis de texto a voz con Fish Audio S2 Pro en `POST /v1/tts` y `POST /v1/audio/speech`, con seleccion de semilla y formato de salida (por ejemplo WAV) y voces de referencia.
- Generacion de musica corta a partir de letra y estilo con MiniMax Music 3 (`input` con la letra, `instructions` con el estilo, `seed` y `audio_duration`).
- Generacion de canciones largas mediante trabajos asincronos (`POST /v1/music/jobs`, consulta de estado y descarga de audio).
- Servicio concurrente de los tres modelos desde un unico proceso sobre un chip, con reparto de turnos por orden de llegada.
- Endpoint de estado (`GET /` en el puerto 20003) con disponibilidad, memoria de dispositivo y L1 por modelo.
- No se documentan capacidades de razonamiento, codigo, tool calling ni agentes: son modelos de audio y el paquete expone sus APIs propias, no una API de chat OpenAI.

## Casos de uso

- Pila de voz completa en un solo chip: transcribir una grabacion con Whisper en el puerto 20000, generar una respuesta hablada con S2 Pro en el 20001 y verificar la salida transcribiendola de nuevo, todo en el mismo proceso y dejando el resto de chips de la caja libres para otros modelos.
- Asistentes de voz y atencion al cliente: el proceso combina reconocimiento y sintesis en endpoints separados, de modo que un orquestador externo puede encadenar transcripcion, generacion de respuesta y locucion sin levantar procesos adicionales en el chip.
- Generacion de canciones cortas a partir de letra y estilo: MiniMax Music 3 acepta la letra en `input` y el estilo en `instructions` (por ejemplo genero y BPM), con `audio_duration` para fijar la duracion; util para demos musicales o prototipos creativos.
- Produccion de piezas musicales largas por lotes: el flujo de trabajos (`POST /v1/music/jobs` y posterior consulta y descarga) permite lanzar generaciones de mayor duracion y recogerlas de forma asincrona sin bloquear el servidor.
- Clonacion o seleccion de voces de referencia: S2 Pro expone `/v1/references/*`, lo que permite registrar voces y usarlas en la sintesis para locuciones con timbre consistente.
- Prototipado en hardware Tenstorrent: el paquete sirve como ejemplo de despliegue `kind: cohost` y de convivencia de varios modelos en un chip, util para equipos que evaluan la plataforma Blackhole p150 antes de montar su propia pila.
- Transcripcion de audio en canalizaciones existentes: al usar una API estilo OpenAI en el puerto 20000, los clientes que ya hablan con ese formato pueden redirigirse al endpoint local sin cambios de codigo.

## Benchmarks y rendimiento

El autor publica mediciones de tiempo de pared en un chip de un QuietBox 2 (Blackhole p300c), con los tres modelos en un proceso y una peticion a la vez:

| Modelo | Peticion | Salida | Concurrencia | N | Tiempo de pared |
|---|---|---|---|---|---|
| S2 Pro | una frase en ingles de 13 palabras, seed 7, WAV | 4,6 s de voz | 1 | 1 | 9,2 s |
| Whisper large-v3 | transcripcion de ese clip de 4,6 s | las mismas palabras | 1 | 1 | 0,4 s |
| MiniMax Music 3 | `audio_duration` 8, seed 3, WAV | 8,0 s de musica | 1 | 1 | 24 s |

El autor indica que la salida no cambia por compartir el chip. No se han publicado resultados de benchmarks de calidad (WER, MOS u otros) en la informacion disponible; las cifras anteriores son de latencia, no de precision.

## Requisitos de hardware

- Hardware obligatorio: chip Tenstorrent Blackhole, en concreto p150 (mesh `P150`) segun la model card; las mediciones se hicieron en un p300c de un QuietBox 2.
- Un chip libre por instancia; un proceso por chip. `--device-id N` permite elegir el chip.
- Disco: unos 40 GB para pesos y caches de los tres modelos; el tensor-cache ocupa unos 27 GB y el repo del paquete 0,9 GB.
- VRAM: no disponible (no es GPU; el paquete corre sobre Tenstorrent, no sobre CUDA).
- No cabe en GPU de consumo: el despliegue depende de hardware Tenstorrent y de Docker.
- Software: Tenstorrent CLI (`uv tool install tenstorrent`) o tt-model directamente, Docker, y una version de tt-model que soporte `kind: cohost` (tt-model-manager `main` desde d121c50).
- Despliegue: `tt serve jashansinghTT/cohost-speech-blackhole` o `tt-model pull` seguido de `tt-model serve`; parada con `tt-model stop`.
- Arranque: 669 s en un host limpio con compilacion de kernels y descargas incluidas; unos 110 s en arranques posteriores; 161 s en un arranque que copio el cache completo (unos 27 GB). El grupo esta listo cuando el log muestra `cohost: all members ready`.
- Latencia y throughput: segun la tabla de rendimiento anterior, con una peticion a la vez; no se publican mediciones con concurrencia mayor que 1.

## Comparativa con modelos similares

No disponible. El paquete no es comparable directamente con un modelo individual, ya que agrupa tres modelos de audio de terceros; las alternativas serian los propios modelos base por separado o despliegues equivalentes en GPU, y no hay datos en la informacion proporcionada para una comparativa cifrada.

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openai/whisper-large-v3 (solo transcripcion) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| fishaudio/s2-pro (solo TTS) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| MiniMaxAI/MiniMax-Music3 (solo musica) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Las peticiones se serializan en el chip por turnos, primero en llegar, primero en servirse: con carga concurrente la latencia de cada peticion crece y no hay prioridades ni cuotas.
- Un chip solo puede ser abierto por un proceso; el paquete monopoliza el chip que se le asigne mientras esta en marcha.
- Requiere hardware Tenstorrent Blackhole p150 y una version de tt-model con soporte de `kind: cohost`; versiones anteriores rechazan el paquete.
- El primer arranque tarda varios minutos por la compilacion de kernels; hay que planificar el arranque en frio.
- Se necesita Docker y unos 40 GB de disco.
- La licencia es `per-model`: cada modelo miembro conserva su propia licencia, por lo que el uso comercial exige revisar por separado las condiciones de Whisper large-v3, S2 Pro y MiniMax Music 3.
- No se documentan idiomas soportados ni sesgos conocidos; las mediciones publicadas son de latencia, no de calidad (WER, MOS u otras).
- El paquete no expone una API de chat OpenAI: cada miembro sirve su propia API HTTP, lo que obliga a adaptar los clientes.
- Riesgo de alucinacion: no documentado en la informacion disponible; los modelos de audio pueden generar transcripciones o locuciones incorrectas y conviene validar la salida en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de uso en produccion.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/jashansinghTT/cohost-speech-blackhole
- Modelo base Whisper large-v3: https://huggingface.co/openai/whisper-large-v3
- Modelo base S2 Pro: https://huggingface.co/fishaudio/s2-pro
- Modelo base MiniMax Music 3: https://huggingface.co/MiniMaxAI/MiniMax-Music3
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
