# ArifiLabs/Srota-Turn-GGUF

## Resumen

Srota-Turn-GGUF es la distribucion en formato GGUF del modelo Suraj527/srota-turn, un clasificador de deteccion de fin de turno (end-of-turn) disenado para conversacion de voz full-duplex en estereo. Su particularidad frente a otros detectores de turno es que modela de forma conjunta el canal del microfono del usuario y el canal de reproduccion del asistente, lo que permite distinguir cuando el usuario esta interrumpiendo de verdad (barge-in) frente a cuando solo emite senales de escucha como "ajá" o "ya" (backchannel). Con 199.815.938 parametros totales y orientado a audio-classification, el repositorio ofrece cuantizaciones ligeras (Q4_K de 123,3 MiB) que lo hacen viable en CPU o GPU de consumo.

El mantenimiento corresponde a ArifiLabs, que publica el runtime nativo en C++20 llama-voice.cpp y la conversion de pesos a GGUF bajo licencia Apache-2.0 (misma licencia que el modelo base). Se integra en endpoints `/v1/realtime` y en el protocolo Wyoming, por lo que su uso previsto son pipelines de asistente de voz con baja latencia.

Su relevancia actual radica en que los asistentes de voz en tiempo real necesitan decisiones de turno en decenas de milisegundos; segun la model card, Srota-Turn logra 0,894 de AUC en Sesame TurnBench v2 y procesa un tick de 80 ms en unos 8,35 ms en Vulkan, con opcion de ejecutarse integramente en CPU (`--aux-cpu`) consumiendo 0 MiB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de audio full-duplex en estereo; arquitectura interna del modelo base no documentada) |
| Parametros totales | 199.815.938 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por ventanas de tick de 80 ms) |
| Tipos de cuantizacion | F16 (sin cuantizar), Q5_0 y Q4_K |
| Idiomas soportados | no disponible (tarea independiente del idioma; no se declaran idiomas) |
| Licencia | Apache-2.0 para los pesos; el runtime y scripts de conversion de Arifi Labs usan MITNC-1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de datos publicados en la informacion proporcionada sobre la arquitectura interna del modelo base Suraj527/srota-turn (tipo de red, atencion, capas o esquema de entrenamiento). Si se detalla que es un modelo de turn-taking estereo full-duplex que modela simultaneamente el audio del microfono del usuario y la reproduccion del asistente, y que su objetivo es la clasificacion de fin de turno frente a senales de escucha.

En cuanto a la evolucion para su uso en produccion, la model card documenta que ArifiLabs convirtio los pesos a GGUF mediante implementaciones en C++20 e introdujo una inferencia causal en streaming con cache, lo que permite evaluar ticks de 80 ms sin recalcular el contexto de audio anterior. Las variantes Q4_K y Q5_0 reducen el tamano a 123,3 MiB y 137,4 MiB respectivamente, frente a los 381,7 MiB (477,0 MiB sin comprimir) de la version F16.

## Capacidades

- Clasificacion de audio de dos canales para deteccion de fin de turno (end-of-turn) con entradas estereo (microfono del usuario + reproduccion del asistente).
- Diferenciacion entre interrupcion genuina (barge-in) y senales de escucha o backchannel.
- Inferencia causal en streaming con cache, pensada para evaluacion continua por ticks de 80 ms.
- Integracion con los endpoints `/v1/realtime` y con el protocolo Wyoming para deteccion de fin de turno.
- Ejecucion en CPU con `--aux-cpu` (0 MiB de VRAM) o en GPU mediante Vulkan.
- No dispone de generacion de texto, vision, tool calling ni capacidades agenticas: es exclusivamente un modelo de clasificacion de audio.

## Casos de uso

- Asistentes de voz full-duplex con barge-in: el modelo permite cortar la generacion del asistente cuando el usuario realmente interrumpe, evitando falsos positivos por respuestas de escucha, gracias al modelado conjunto de ambos canales de audio.
- Atencion al cliente telefonica o por voz IP: se integra como componente de deteccion de turno dentro de un pipeline tipo `/v1/realtime` para gestionar conversaciones multi-turno con baja latencia (unos 8 ms por tick de 80 ms en GPU).
- Servidores Wyoming (Home Assistant y ecosistema de voz local): sustituye heuristicas de deteccion de silencio por una decision neural de fin de turno con un consumo de 0 MiB de VRAM en modo CPU.
- Aplicaciones de voz en el borde o embebidas: con la cuantizacion Q4_K (123,3 MiB) y CPU, es viable en hardware modesto sin GPU dedicada.
- Evaluacion y comparacion de modelos de turno: el runtime incluye un comparador de audio lado a lado de 25 modelos en arifilabs.com/llama-voice-cpp/benchmarks.html, util para benchmarking interno de pipelines de voz.
- Sistemas de dictado o transcripcion en tiempo real: la deteccion de fin de turno evita segmentaciones prematuras cuando el locutor hace pausas, siempre que se disponga de audio estereo con la referencia de reproduccion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Sesame TurnBench v2 (AUC) | 0,894 (posicion #1 entre modelos open-weight de turn-taking estereo, segun la model card) |
| Latencia por tick (80 ms, GPU Vulkan) | 8,0-8,35 ms |
| Latencia por tick (80 ms, CPU) | 22,2 ms (3,6x mas rapido que la version previa segun el autor) |
| Tamano Q4_K | 123,3 MiB |
| Tamano Q5_0 | 137,4 MiB |
| Tamano F16 | 381,7 MiB en disco (477,0 MiB sin comprimir) |

No se han publicado en la informacion proporcionada resultados comparativos detallados (tablas por modelo) mas alla del dato de TurnBench v2 y las latencias de ejecucion del runtime.

## Requisitos de hardware

- VRAM estimada: 0 MiB en modo CPU con `--aux-cpu`; en GPU, el modelo completo cabe en cualquier GPU moderna (123,3 MiB en Q4_K, 137,4 MiB en Q5_0, 381,7 MiB en F16 mas el overhead del runtime).
- GPU recomendadas: cualquier GPU con soporte Vulkan; el autor cita resultados sobre Vulkan sin especificar modelos concretos de GPU. La carga es despreciable para RTX 4090, A100 o H100.
- GPU de consumo: cabe en practicamente cualquier GPU de consumo, integrada o discreta, por su reducido tamano.
- CPU: opcion realista y recomendada por el autor para este modelo (22,2 ms por tick de 80 ms con el modelo Q8_0 de 240 MiB en la medicion publicada).
- Opciones de despliegue: llama-voice.cpp (runtime nativo C++20, version v0.7.3 con 48/48 tests), servidor `llama-voice-server` con endpoints `/v1/realtime` y Wyoming EOS. No se mencionan adaptadores para vLLM, Ollama o TGI, dado que es un modelo de clasificacion de audio y no de texto.
- Latencia y throughput: 8,0-8,35 ms por tick de 80 ms en Vulkan y 22,2 ms por tick en CPU, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Tarea | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Srota-Turn-GGUF (este) | 199,8 M; 123,3 MiB en Q4_K | Deteccion de fin de turno estereo (2 canales) | Ticks de 80 ms | Apache-2.0 (pesos) | Hugging Face (GGUF) |
| SAVA-GGUF (Arifi Labs) | 26,4 MiB | VAD + fin de turno en un solo canal (microfono) | no disponible | no disponible | Hugging Face / coleccion ArifiLabs |
| Suraj527/srota-turn (modelo base) | 199,8 M | Deteccion de fin de turno estereo | no disponible | Apache-2.0 | Hugging Face |

No se dispone de otros comparables documentados en la informacion proporcionada. La model card sugiere elegir SAVA-GGUF cuando solo se dispone de audio de microfono, y Srota-Turn-GGUF cuando se tienen ambos canales (microfono y reproduccion del asistente).

## Limitaciones y advertencias

- Requiere audio estereo con los dos canales separados (microfono y reproduccion); con audio mono no aprovecha su principal ventaja y el autor recomienda SAVA-GGUF en ese caso.
- Es un modelo de clasificacion de audio: no genera texto ni respuestas, no soporta tool calling ni razonamiento agentico.
- No se han publicado datos sobre sesgos, composicion del dataset de entrenamiento ni idiomas cubiertos.
- Riesgo de falsos positivos o falsos negativos en entornos con ruido, eco o reproduccion defectuosa: no se documentan pruebas de robustez acustica en la informacion disponible.
- Licencias: los pesos son Apache-2.0, pero el runtime y los scripts de conversion de Arifi Labs se publican bajo MITNC-1.0, que deberia revisarse antes de un uso comercial.
- El rendimiento (AUC 0,894, latencias) proviene de mediciones del propio autor en su plataforma; conviene validarlo en el entorno de produccion concreto.
- La integracion practica depende del runtime llama-voice.cpp en su version v0.7.3 o superior; no hay soporte documentado en otros motores de inferencia.
- Los enlaces de verificacion (checksums SHA-256 de cada GGUF) se publican en el README del repositorio y deben comprobarse antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Srota-Turn-GGUF
- Modelo base original: https://huggingface.co/Suraj527/srota-turn
- Runtime nativo C++20 (llama-voice.cpp v0.7.3): https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space demostrativo: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Coleccion completa de GGUF de voz de ArifiLabs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Pagina de producto: https://arifilabs.com/llama-voice-cpp/
