# ArifiLabs/Srota-Turn-GGUF

## Resumen

Srota-Turn-GGUF es la version cuantizada en formato GGUF del modelo Suraj527/srota-turn, un clasificador de audio especializado en deteccion de fin de turno (end-of-turn) y turn-taking en conversaciones de voz full-duplex. Lo publica ArifiLabs como parte de su coleccion de modelos de voz local para su runtime nativo en C++20, llama-voice.cpp, y esta pensado para integrarse en pipelines de voz en tiempo real que necesitan decidir cuando el usuario ha terminado de hablar y cuando el asistente puede intervenir sin solaparse.

El modelo original modela conjuntamente los canales de microfono del usuario y de reproduccion del asistente (estereo full-duplex), lo que permite distinguir barge-in real (el usuario interrumpe) de backchannel (sonidos de asentimiento como "si", "vale", "mm"). Con aproximadamente 199,8 millones de parametros, el modelo es lo bastante pequeno como para ejecutarse en CPU sin consumo de VRAM, lo que lo hace relevante para despliegues de voz de baja latencia en entornos sin GPU.

La publicacion incluye tres cuantizaciones (Q4_K, Q5_0 y F16) con checksums SHA-256 verificados, y el autor reporta 8,35 ms por tick de 80 ms en Vulkan para la variante Q4_K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de clasificacion de audio; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 199.815.938 (~199,8 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q4_K, Q5_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo (tipo de backbone, capas, atencion, etc.), solo que se trata de un modelo de clasificacion de audio orientado a turn-taking estereo full-duplex. El modelo procesa de forma conjunta el audio del microfono del usuario y el audio de reproduccion del asistente, lo que permite una decision de fin de turno contextualizada en ambos canales.

El modelo base Suraj527/srota-turn se presenta como el modelo open-weight numero 1 de turn-taking estereo full-duplex en Sesame TurnBench v2, con 0,894 de AUC. No se dispone en la informacion proporcionada de detalles sobre volumen de datos de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La version GGUF es una conversion directa (cuantizacion) del modelo original, realizada con el script tools/convert_srota_turn_to_gguf.py del repositorio llama-voice.cpp.

## Capacidades

- Deteccion de fin de turno (end-of-turn) en conversaciones de voz full-duplex.
- Clasificacion de audio estereo con dos canales simultaneos (microfono del usuario y reproduccion del asistente).
- Distincion entre barge-in (interrupcion real) y backchannel (asentimientos o sonidos de confirmacion).
- Inferencia en streaming causal con estado cacheado.
- Ejecucion en CPU sin VRAM (modo --aux-cpu) o en GPU via Vulkan.
- Integracion con endpoints /v1/realtime y Wyoming EOS en llama-voice.cpp.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; su salida es una clasificacion de turno.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo permite decidir con precision cuando el usuario ha terminado de hablar en un WebSocket /v1/realtime, evitando que el asistente responda antes de tiempo o espere de mas.
- Deteccion de barge-in en telefonia y voicebots: al modelar el canal de reproduccion del asistente junto con el microfono, distingue si el usuario esta interrumpiendo de verdad o solo emitiendo un backchannel, lo que reduce falsos positivos de interrupcion.
- Integracion en pipelines Wyoming (Home Assistant y similares): el modelo se conecta al evento EOS de Wyoming para gestionar el fin de turno en asistentes de voz domoticos locales.
- Despliegue en dispositivos sin GPU: con 123,3 MiB en Q4_K y 0 MiB de VRAM usando --aux-cpu, es adecuado para Raspberry Pi, mini-PC o servidores CPU-only que atienden llamadas concurrentes.
- Sistemas de atencion al cliente automatizada: gestiona conversaciones multi-turno donde el cliente puede dudar o hacer pausas, y el modelo decide si la pausa implica fin de turno.
- Evaluacion y benchmarking de sistemas de voz: sirve como componente de referencia para medir latencia y precision de turn-taking en prototipos full-duplex.
- Voice chat con LLM local: combinado con un STT (por ejemplo, cohere-transcribe-2.0-nano-q5_0.gguf en el ejemplo del autor) y un LLM, forma un pipeline completo de voz a voz en local.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Sesame TurnBench v2 (AUC) | 0,894 (modelo base Suraj527/srota-turn) |
| Latencia por tick (Q4_K, Vulkan) | 8,35 ms por tick de 80 ms |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) para este modelo, ya que no es un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM estimada: 0 MiB en CPU con la opcion --aux-cpu; en GPU, el peso Q4_K ocupa 123,3 MiB, Q5_0 137,4 MiB y F16 381,7 MiB (tamano de fichero; el consumo real en VRAM es del mismo orden).
- GPU recomendadas: cualquier GPU con soporte Vulkan; el autor reporta 8,35 ms por tick de 80 ms en Vulkan con Q4_K. No se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en cualquier GPU consumer y tambien en CPU sin GPU.
- Opciones de despliegue: llama-voice.cpp (runtime nativo C++20 del autor, con llama-voice-cli y llama-voice-server); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 8,35 ms por tick de 80 ms en Vulkan con Q4_K; no se proporcionan datos de throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Srota-Turn-GGUF (Q4_K) | ~199,8 M | no disponible | 0,894 AUC en TurnBench v2 (modelo base) | Apache-2.0 | Hugging Face, 899 descargas |
| SAVA-GGUF (ArifiLabs) | no disponible (26,4 MiB en CPU) | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Suraj527/srota-turn (original) | ~199,8 M | no disponible | 0,894 AUC en TurnBench v2 | Apache-2.0 | Hugging Face |

SAVA-GGUF es el modelo hermano recomendado por el autor para escenarios de un solo canal (VAD + EOT rapido en 26,4 MiB en CPU), frente a Srota-Turn-GGUF, que requiere ambos canales (microfono y reproduccion) para el modo estereo full-duplex.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede haber errores de clasificacion (falsos positivos o negativos de fin de turno) en audio ruidoso o con solapamiento de voces.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; el modelo se entrena sobre audio y su comportamiento puede degradarse con idiomas o acentos no representados en el dataset original.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia.
- Caveats para produccion: requiere ambos canales de audio (estereo) para funcionar segun lo disenado; para un solo canal hay que usar SAVA-GGUF. La integracion depende del runtime llama-voice.cpp (C++20) y de sus endpoints /v1/realtime y Wyoming EOS. Verificar los checksums SHA-256 publicados antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Srota-Turn-GGUF
- Modelo base: https://huggingface.co/Suraj527/srota-turn
- Runtime llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Coleccion completa de Voice GGUFs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
