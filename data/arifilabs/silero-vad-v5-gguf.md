# ArifiLabs/Silero-VAD-v5-GGUF

## Resumen

Silero VAD v5 (GGUF) es la conversion a formato GGUF del detector de actividad de voz Silero VAD v5, desarrollado originalmente por el equipo Silero (snakers4) y empaquetado por ArifiLabs para su uso con el runtime nativo en C++20 `llama-voice.cpp`. El modelo resuelve la tarea de voice activity detection (VAD), es decir, determinar en tiempo real que segmentos de una senal de audio contienen voz humana y cuales son silencio o ruido, una pieza critica en cualquier pipeline de reconocimiento de voz (STT), transcripcion o asistente conversacional.

La relevancia de esta ficha radica en el empaquetado: frente a la distribucion habitual del modelo original via PyTorch TorchScript u ONNX Runtime, esta version es un unico fichero GGUF de 1,18 MiB que se ejecuta en C++20 puro sin dependencias externas de runtime, con un rendimiento declarado de 1.819x tiempo real sobre CPU y 0 MiB de VRAM. Es, por tanto, una alternativa orientada a despliegues embebidos, servidores ligeros y entornos donde no se quiere arrastrar un stack de Python.

El modelo no es un LLM: no tiene arquitectura transformer generativa ni parametros de lenguaje. Los metadatos del Hub indican 309.633 parametros de pesos, coherente con una red neuronal pequena de deteccion de voz. El unico idioma declarado es ingles (`en`), aunque la tarea de VAD es esencialmente acustica y no depende del idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de deteccion de actividad de voz (VAD); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 309.633 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de audio por ventanas; no disponible el tamano de ventana exacto) |
| Tipos de cuantizacion | No disponible; se distribuye un unico GGUF de 1,18 MiB |
| Idiomas soportados | Ingles (`en` declarado en metadatos) |
| Licencia | MIT |
| Formato de pesos | GGUF (`silero-vad-v5.gguf`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de la red (capas, tipo de celulas o diseno exacto). Se sabe que se trata del modelo Silero VAD v5 original de snakers4, un detector de voz de muy baja huella que normalmente se ejecuta mediante PyTorch TorchScript o ONNX Runtime, y que ArifiLabs ha convertido a GGUF mediante la herramienta `tools/convert_silero_vad_to_gguf.py` de su repositorio `llama-voice.cpp`, con la implementacion de inferencia en `src/models/silero_vad.cpp`.

No se dispone de datos sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO (no aplicables en sentido estricto a un detector de voz). La innovacion tecnica destacable del empaquetado es la ejecucion en C++20 puro sin dependencias de runtime, con un rendimiento declarado de 1.819x tiempo real en CPU y 0 MiB de VRAM, acompanado de limites de recorte (trim bounds) con disparador de Schmitt para preservar el habla al segmentar.

## Capacidades

- Deteccion de actividad de voz (VAD) por ventanas de audio, con salida de probabilidad de presencia de habla.
- Segmentacion de audio con limites de recorte que preservan el habla (Schmitt-trigger speech-preserving trim bounds).
- Ejecucion en CPU a 1.819x tiempo real con 0 MiB de VRAM, segun el autor.
- Integracion como componente servidor-side en `llama-voice-server` junto a modelos STT (por ejemplo, `cohere-transcribe-2.0-nano-q5_0.gguf`).
- Runtime nativo en C++20 sin dependencias externas (`llama-voice.cpp`).
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: es exclusivamente un detector de voz.
- Capacidades multilingues: no declaradas; el metadato de idioma es `en`, aunque la tarea es acustica.

## Casos de uso

- Segmentacion previa a STT en servidores de transcripcion: el modelo se coloca delante del motor de reconocimiento para recortar silencios y ruido, reduciendo el audio enviado al STT y el coste computacional; su huella de 1,18 MiB y 0 MiB de VRAM lo hace adecuado para servidores compartidos.
- Asistentes de voz con deteccion de turno: integrado en `llama-voice-server`, permite detectar cuando el usuario empieza y termina de hablar antes de invocar el STT y el LLM, con latencia baja al ejecutarse a 1.819x tiempo real en CPU.
- Despliegue embebido sin Python: al ser un GGUF ejecutado en C++20 puro, encaja en dispositivos o contenedores donde no se quiere instalar PyTorch ni ONNX Runtime.
- Filtrado de audio en pipelines de grabacion: descarta automaticamente tramos sin voz en grabaciones largas (reuniones, podcast, llamadas) antes de almacenarlas o transcribirlas.
- Puerta de activacion en sistemas de atencion al cliente: evita que el sistema procese silencio o ruido de fondo como si fuera habla, reduciendo falsos positivos en la transcripcion.
- Preprocesado en aplicaciones de voz offline: al no requerir GPU ni runtime pesado, es viable en equipos de escritorio o edge para dictado y notas de voz.
- Combinacion con `SAVA-GGUF`: el autor recomienda anadir SAVA-GGUF junto a este modelo cuando se necesita inmunidad frente a ruido de ventilador o agua y cierre de turno prosodico de 224 ms.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado por el autor es el throughput de inferencia: 1.819x tiempo real en CPU con 0 MiB de VRAM.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MiB (ejecucion en CPU, segun el autor).
- GPU recomendadas: no aplica; el modelo esta disenado para CPU.
- Cabe en cualquier equipo: el fichero GGUF ocupa 1,18 MiB y no requiere GPU.
- Opciones de despliegue: `llama-voice.cpp` (`llama-voice-cli` y `llama-voice-server`), con descarga mediante `llama-voice-cli --download silero-vad --models-dir models`.
- Latencia y throughput: 1.819x tiempo real en CPU declarado por el autor; no se detallan latencias absolutas por ventana ni la CPU de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Silero VAD v5 (GGUF, ArifiLabs) | 309.633 | No disponible | 1.819x RT en CPU, 0 MiB VRAM | MIT | Hugging Face (GGUF) |
| Silero VAD v5 original (snakers4) | No disponible en la informacion | No disponible | Via PyTorch TorchScript / ONNX Runtime | MIT | GitHub (snakers4/silero-vad) |
| SAVA-GGUF (ArifiLabs) | No disponible | No disponible | Cierre de turno prosodico de 224 ms; inmunidad a ruido de ventilador/agua | No disponible en la informacion | Hugging Face (coleccion ArifiLabs) |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de otros detectores VAD (por ejemplo, WebRTC VAD) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un detector de voz, no un modelo generativo: no produce texto ni responde preguntas.
- El idioma declarado es `en`; no hay validacion multilingue documentada, aunque la tarea sea acustica.
- El rendimiento de 1.819x tiempo real es una cifra del autor sin CPU de referencia ni metodologia publicada; debe validarse en el hardware objetivo.
- No se documentan sesgos, tasas de falsos positivos/negativos ni comportamiento en condiciones de ruido extremo para esta version GGUF.
- El autor recomienda usar SAVA-GGUF en escenarios con ruido de ventilador o agua, lo que sugiere que Silero VAD v5 puede degradarse en esos entornos.
- Licencia MIT: permite uso comercial con atribucion; no hay restricciones adicionales documentadas.
- El repositorio tiene 132 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es limitada.
- La fecha de creacion del repositorio (2026-12-10) y el tamano de repo indicado como 0.0 GB en metadatos no coinciden con el fichero de 1,18 MiB descrito; conviene verificar el contenido real del repositorio antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Silero-VAD-v5-GGUF
- Modelo original (snakers4/silero-vad): https://github.com/snakers4/silero-vad
- Runtime C++20 (ArifiLabs/llama-voice.cpp): https://github.com/ArifiLabs/llama-voice.cpp
- Coleccion de GGUFs de voz de ArifiLabs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
