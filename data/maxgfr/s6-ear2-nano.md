# maxgfr/s6-ear2-nano

## Resumen

s6-ear2-nano es un detector de fin de turno (end-of-turn) para agentes de voz, desarrollado por maxgfr y publicado bajo licencia Apache 2.0. No es un modelo generativo: es un clasificador de audio binario que, dada la última ventana de 4 segundos de audio a 16 kHz, decide si el hablante ha terminado su turno. Su relevancia radica en el tamano: 631.936 bytes en formato GGUF con pesos ternarios, lo que permite ejecutarlo en el navegador vía WASM con una latencia de 2,39 ms por ventana.

El modelo es un estudiante destilado de Smart Turn v3.2 (Pipecat), entrenado durante 240 minutos en una Apple M5 con semilla 1. Sustituye a s6-ear-nano, que compartia un unico modelo ternario entre deteccion de fin de turno y palabras clave y fallo tres de sus cuatro puertas de validacion (0,5681 en end-of-turn). Esta version elimina el preentrenamiento con codec y se centra en una unica tarea con un grafo dedicado.

La arquitectura es deliberadamente pequena: proyeccion de parches, 4 bloques de encoder s2, attention pooling heredado de Smart Turn y una cabeza de 2 capas, sumando 1.306.178 parametros ternarios. El front end extrae 40 bandas log-mel mas 3 canales de prosodia (log f0, voicing, energia) cada 10 ms. Supero su puerta pre-registrada con 0,8993 de exactitud sobre 31.527 clips de test de Smart Turn v3.2, frente al umbral de 0,85.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ternaria dedicada a clasificacion de audio: proyeccion de parches, 4 bloques de encoder s2, attention pooling, cabeza de 2 capas |
| Parametros totales | 390.338 (dato de safetensors); 1.306.178 parametros ternarios segun model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 4 segundos a 16 kHz (equivalente a 64.000 muestras) |
| Tipos de cuantizacion | Ternaria (pesos de -1, 0, +1); formato GGUF |
| Idiomas soportados | Ingles (en), frances (fr); evaluado tambien en vietnamita, marathi y bengali con rendimiento inferior |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (631.936 bytes) |

## Arquitectura y entrenamiento

El modelo es un clasificador binario de audio disenado especificamente para deteccion de fin de turno en agentes de voz. La arquitectura consta de una proyeccion de parches sobre las caracteristicas de entrada, cuatro bloques de encoder s2, un mecanismo de attention pooling tomado de Smart Turn y una cabeza de clasificacion de dos capas. Los pesos son ternarios (-1, 0, +1), lo que reduce drasticamente el tamano del archivo a 631.936 bytes. El front end procesa audio mono a 16 kHz extrayendo 40 bandas log-mel mas tres canales de prosodia (log f0, voicing y energia) con un salto de 10 ms.

El entrenamiento se realizo como destilacion de Smart Turn v3.2, usando el dataset pipecat-ai/smart-turn-data-v3.2-train, durante 240 minutos en una unica Apple M5 con semilla 1. No hubo preentrenamiento con codec ni RLHF/DPO; es un entrenamiento supervisado de destilacion puro. La puerta de validacion se congelo antes de escribir codigo de la version 2 y el arnes se verifico contra el numero publicado por Pipecat antes de leer el resultado del test.

## Capacidades

- Clasificacion binaria de fin de turno: dada una ventana de 4 segundos de audio, devuelve si el hablante ha terminado su turno.
- Deteccion basada en prosodia: incorpora log f0, voicing y energia ademas de las bandas log-mel, lo que le permite captar senales de entonacion y pausa.
- Ejecucion en navegador via WASM: la build de navegador coincide con la nativa con un error de 1,2e-7 y la misma decision en 20 de 20 clips.
- Inferencia de baja latencia: 2,39 ms por ventana en WASM.
- Soporte multilingue limitado: entrenado y evaluado principalmente en ingles y frances; rendimiento degradado en vietnamita (0,7749), marathi (0,7907) y bengali (0,7950).
- Integracion con VAD externos: disenado para consultarse cuando un VAD (Silero, WebRTC VAD) detecta 200 ms de silencio tras al menos 150 ms de habla.
- No soporta generacion de texto, tool calling, agentes multi-paso ni vision. Es exclusivamente un clasificador de audio.

## Casos de uso

- Agentes de voz en tiempo real: el modelo se integra en el pipeline de un agente conversacional para decidir cuando el usuario ha terminado de hablar. Con 2,39 ms por decision en WASM, es adecuado para entornos de navegador donde la latencia es critica y el presupuesto de computo es limitado.
- Deteccion de fin de turno en navegador: gracias a su tamano de 631.936 bytes y su build WASM, puede ejecutarse integramente en el cliente sin enviar audio a un servidor, reduciendo latencia y preservando privacidad. La demo oficial lo ejecuta en el navegador con microfono.
- Sustitucion de modelos mas pesados en produccion: frente a Smart Turn v3.2 (8,7 MB, ~32 ms nativo), este modelo ofrece 0,63 MB y ~2,4 ms en WASM a cambio de 2,7 puntos de exactitud. Es adecuado cuando el tamano y la velocidad priman sobre la precision absoluta.
- Sistemas embebidos y edge computing: el formato GGUF ternario y el bajo numero de parametros permiten desplegarlo en dispositivos con recursos muy limitados, como Raspberry Pi o microcontroladores con capacidad de inferencia.
- Telefonia y call centers automatizados: integrado con un VAD, puede gestionar la deteccion de fin de turno en conversaciones telefonicas, con un temporizador de respaldo de 2.500 ms de silencio para compensar los falsos negativos en habla real.
- Investigacion en destilacion de modelos de audio: sirve como caso de estudio de destilacion de un modelo grande (Smart Turn v3.2) a un modelo ternario extremadamente pequeno, con puerta pre-registrada y resultados publicados incluyendo fallos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Umbral requerido |
|---|---|---|---|
| Smart Turn v3.2 test (31.527 clips) | Exactitud | 0,8993 | >= 0,85 y >= profesor - 0,08 |
| Smart Turn v3.2 test (umbral tau85) | Tasa de corte indebido (not-finished) | 0,0847 | <= 0,20 |
| Smart Turn v3.2 test (umbral tau85) | Tasa de deteccion (finished) | 0,8627 | >= 0,80 |
| WASM | Latencia por ventana | 2,39 ms | <= 5 ms |
| Tamano de archivo | Bytes | 631.936 | <= 3 MB |
| LiveKit eot-bench (17.934 cortes) | AUC | 0,7299 | (profesor: 0,7838) |
| LiveKit eot-bench (umbral tau85) | Tasa de acierto en finales reales | 0,5253 | - |

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos (631.936 bytes); el modelo cabe en cualquier GPU, CPU o incluso en memoria de un navegador.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Para despliegues de alto throughput, cualquier GPU moderna (RTX 4090, A100, H100) es sobredimensionada.
- Cabe en GPU consumer: si, en cualquier GPU consumer e integrada; tambien en CPU y en WASM en navegador.
- Opciones de despliegue: llama.cpp (formato GGUF), WASM en navegador, Rust nativo (crate sky_infer::turn), integracion via Pipecat u otros frameworks de agentes de voz.
- Latencia y throughput: 2,39 ms por ventana de 4 segundos en WASM; ~32 ms nativo para Smart Turn v3.2 como referencia comparativa. El throughput depende del pipeline de audio y del VAD asociado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud (test) | Licencia | Tamano |
|---|---|---|---|---|---|
| s6-ear2-nano | 390.338 (1.306.178 ternarios) | 4 s audio | 0,8993 | Apache 2.0 | 0,63 MB |
| Smart Turn v3.2 (profesor) | No disponible | No disponible | 0,9260 | No disponible | 8,7 MB |
| s6-ear3-nano (sucesor) | No disponible | No disponible | 0,7197 en eot-bench a 0,2 s | Apache 2.0 | No disponible |
| s6-ear-nano (predecesor) | No disponible | No disponible | 0,5681 | Apache 2.0 | No disponible |

## Limitaciones y advertencias

- Rendimiento degradado en habla real: en LiveKit eot-bench, el AUC cae a 0,7299 (frente a 0,7838 del profesor) y en el umbral tau85 solo acierta el 0,5253 de los finales de turno reales. Se recomienda un temporizador de respaldo de 2.500 ms de silencio.
- Es un estudiante de Smart Turn v3.2: no puede superar la calidad de las etiquetas de su profesor.
- La mayor parte de su conjunto de test es habla sintetica; el conjunto de test oficial es parcialmente in-sample para las decisiones de diseno (aunque nunca para los pesos).
- Idiomas debiles: vietnamita (0,7749), marathi (0,7907) y bengali (0,7950). Solo entrenado en ingles y frances.
- Su sucesor s6-ear3-nano fallo su puerta pre-registrada, por lo que este modelo sigue siendo la opcion recomendada por el autor.
- La demo en navegador solo fue verificada en Chrome el 17/11/2026; Safari y el microfono dentro del frame de Hugging Face no fueron comprobados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de los datos de entrenamiento de Smart Turn v3.2 cuyas licencias deben verificarse por separado.
- No es un modelo generativo: no puede usarse para texto, codigo, razonamiento ni ninguna tarea fuera de la clasificacion de audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxgfr/s6-ear2-nano
- Space de demo: https://huggingface.co/spaces/maxgfr/s6-ear2-nano
- Pagina Listen (demo con microfono): https://maxgfr.github.io/skycmd/ear/
- Repositorio de codigo: https://github.com/maxgfr/skycmd
- Informe tecnico: https://maxgfr.github.io/skycmd/paper/
- Pre-registro: https://github.com/maxgfr/skycmd/blob/main/docs/s6-ear2-prereg.md
- Resultados de benchmarks: https://github.com/maxgfr/skycmd/blob/main/BENCH.md#s6-ear2-nano-s6-ear-v2-an-end-of-turn-student-of-smart-turn-pre-registered-gate-passed
- Informe de puerta: https://github.com/maxgfr/skycmd/blob/main/runs/s6-ear2-nano/GATE.md
- Pagina de resultados: https://maxgfr.github.io/skycmd/results/#s6-ear2-nano-passed
- Space con todos los demos: https://huggingface.co/spaces/maxgfr/skycmd
- Modelo profesor Smart Turn v3.2: https://huggingface.co/pipecat-ai/smart-turn-v3
- Dataset de evaluacion LiveKit eot-bench: https://huggingface.co/datasets/livekit/eot-bench-data
- Modelo sucesor s6-ear3-nano: https://huggingface.co/maxgfr/s6-ear3-nano
- Modelo predecesor s6-ear-nano: https://huggingface.co/maxgfr/s6-ear-nano
