# kartikangiras/cue-turn

## Resumen

Cue-turn es un modelo de deteccion de fin de turno (end-of-turn detection) para agentes de voz, desarrollado por el usuario kartikangiras y publicado en Hugging Face. Su funcion es decidir, a partir de los ultimos 8 segundos de audio a 16 kHz, si una persona ha terminado de hablar o simplemente esta haciendo una pausa, lo que permite a un agente de voz responder en el momento adecuado sin interrumpir ni alargar la conversacion.

Tecnicamente es un modelo de destilacion de Smart Turn v3.2 de Pipecat (un encoder Whisper-Tiny de 8,7 MB), entrenado con 10 de los 83 shards de los datos abiertos de Smart Turn. Se distribuye en tres tamanos —64 KB, 256 KB y 1 MB de pesos int8— y puede ejecutarse en C99 sin malloc, en WebAssembly o en NumPy puro. Su relevancia radica en que permite deteccion de fin de turno en microcontroladores y entornos con recursos muy limitados, algo inedito en esta categoria.

Es importante subrayar que no es un sustituto directo de Smart Turn: pierde entre 11,2 y 12,7 puntos de precision global, pero lo hace con 138 veces menos bytes en el caso de 64 KB y 13 veces mas rapido (3,7 ms frente a 48,4 ms por decision en un hilo de CPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional pequena (detalles de capas no disponibles; formato de pesos CUE1 con convoluciones int8 y cabeza lineal) |
| Parametros totales | 62.792 bytes (cue-64kb), 254.335 bytes (cue-256kb), 993.985 bytes (cue-1mb) en int8 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 8 segundos de audio a 16 kHz (128.000 muestras), con relleno de ceros al principio |
| Tipos de cuantizacion | int8 (con una escala float32 y sesgo por canal de salida; batch-norm plegada). Formatos CUE1, npz en `models/`, arreglos C en `c_export/cue_model.h` y WebAssembly |
| Idiomas soportados | No disponibles de forma explicita; el conjunto de evaluacion cubre 23 idiomas |
| Licencia | BSD 2-Clause |
| Formato de pesos | Blob CUE1 (cabecera de 36 bytes + registros de convolucion + pesos int8), npz, arreglos C y WebAssembly |

## Arquitectura y entrenamiento

Cue-turn es un modelo destilado del encoder Whisper-Tiny de Smart Turn v3.2 de Pipecat. La arquitectura concreta interna no se detalla en la model card, pero los pesos se almacenan en el formato CUE1: una cabecera de 36 bytes, un registro de 36 bytes por convolucion, pesos int8 con escala y sesgo float32 por canal (batch-norm plegada), normalizacion de entrada y una cabeza lineal. El modelo procesa la ultima ventana de 8 segundos de audio a 16 kHz y devuelve una probabilidad (logit/probabilidad) de que el turno haya terminado. Se ofrecen tres tamanos: 62.792 bytes (cue-64kb), 254.335 bytes (cue-256kb) y 993.985 bytes (cue-1mb).

El entrenamiento se realizo mediante destilacion a partir de Smart Turn v3.2, usando 10 de los 83 shards de los datos de entrenamiento abiertos de Pipecat (`pipecat-ai/smart-turn-data-v3.2-train`). La evaluacion se hizo sobre las 31.527 clips del conjunto de test (`pipecat-ai/smart-turn-data-v3.2-test`), que cubren 23 idiomas. Para cada tamano se publica el seed con mejor precision en held-out. No se especifica si hubo RLHF/DPO; no hay datos detallados sobre el numero exacto de tokens de audio ni la composicion del dataset.

## Capacidades

- Clasificacion binaria de fin de turno: devuelve la probabilidad de que el hablante haya terminado (umbral de Pipecat P > 0,5).
- Procesamiento de audio a 16 kHz mono, usando los ultimos 8 segundos (128.000 muestras), con relleno de ceros al principio.
- Ejecucion en C99 sin asignacion dinamica de memoria (sin malloc), util para microcontroladores.
- Ejecucion en navegador mediante un modulo WebAssembly de 11 KB (`cue.wasm`).
- Inferencia en Python con solo NumPy (`cue_infer.py`), con verificacion SHA-256 de los pesos.
- Soporte para tres tamanos de modelo intercambiables segun recursos disponibles.
- Integracion directa con Pipecat (pipeline de agentes de voz).
- Multiples idiomas a evaluar (23 idiomas cubiertos por el conjunto de test), aunque no se garantiza soporte activo por idioma.
- No soporta tool calling, generacion de texto, vision ni agentes; es estrictamente un clasificador de audio.

## Casos de uso

- Agentes de voz en tiempo real: el modelo decide cuando el usuario ha terminado de hablar, permitiendo al agente responder sin interrumpir ni alargar la conversacion, gracias a su inferencia de 3,7 ms en un hilo de CPU.
- Asistentes telefonico con presupuesto de computo minimo: al ejecutarse en C99 sin malloc y en 64 KB, puede integrarse en sistemas embebidos o gateways de telefono sin GPU.
- Microcontroladores y dispositivos IoT con audio: su tamano de 62 KB permite desplegar deteccion de fin de turno en hardware con RAM y flash muy limitados.
- Aplicaciones Web con microfono (navegador): el modulo WebAssembly de 11 KB permite ejecutar la deteccion en el cliente sin envio de audio a servidor, reduciendo latencia y cumplimiento de privacidad.
- Integracion en pipelines de Pipecat: sirve como VAD/turn detector complementario con un umbral de pausa de 200 ms definido por Pipecat.
- Prototipado rapido con NumPy: los desarrolladores pueden validar el comportamiento de los tres tamanos en scripts Python sin dependencias pesadas, usando `cue_infer.py`.
- Sistemas de atencion al cliente con presupuesto estricto de latencia: la decision en 3,7–6,9 ms (frente a 48,4 ms de Smart Turn) reduce la latencia del ciclo de respuesta.

## Benchmarks y rendimiento

Resultados sobre las 31.527 clips del conjunto de test de Pipecat (23 idiomas), precision con el umbral P > 0,5. Intervalos de confianza al 95% por bootstrap sobre clips.

| Modelo | Pesos | Precision global (IC 95%) | Diferencia vs Smart Turn (IC 95%) | Voz humana | Voz sintetica | Dice "fin" antes de tiempo | Pasa por alto un fin | Decision (1 hilo Xeon 2,1 GHz) |
|---|---|---|---|---|---|---|---|---|
| Smart Turn v3.2 (profesor) | 8.679.182 B (ONNX) | 92,58% [92,29; 92,86] | — | 94,01% | 92,25% | 4,83% | 2,59% | 48,4 ms |
| cue-1mb | 993.985 B | 81,40% [81,01; 81,76] | -11,18 [-11,56; -10,81] | 79,01% | 81,95% | 9,77% | 8,83% | 6,9 ms |
| cue-256kb | 254.335 B | 80,55% [80,16; 80,94] | -12,04 [-12,44; -11,63] | 76,93% | 81,37% | 11,26% | 8,20% | 4,2 ms |
| cue-64kb | 62.792 B | 79,85% [79,45; 80,24] | -12,73 [-13,14; -12,34] | 76,58% | 80,60% | 12,88% | 7,27% | 3,7 ms |
| Responder en cada pausa | 0 | 49,79% [49,24; 50,33] | -42,79 [-43,39; -42,16] | 49,38% | 49,89% | 50,21% | 0,00% | — |

Las filas de estudiantes promedian dos seeds de entrenamiento. Ademas, el `cue_infer.py` NumPy iguala a los estudiantes de PyTorch con una diferencia maxima de 5e-6 en logit en 20 clips de test, y la version WebAssembly iguala hasta 6,7e-6 en logit. El `cue_infer.py` tarda unos 5 ms por decision en un hilo de CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo corre en CPU con 64 KB a 1 MB de pesos int8.
- GPU recomendadas: no es necesario GPU; puede correr en cualquier CPU moderna. Funciona en Intel Xeon 2,1 GHz (un hilo) con 3,7–6,9 ms por decision.
- Cabe en consumer GPU y en microcontroladores: si, disenado para microcontroladores y entornos embebidos; requiere menos de 1 MB de pesos.
- Opciones de despliegue: C99 (`cue.c`/`cue.h`, gcc -std=c99 -O2), WebAssembly (`cue.wasm` de 11 KB + `js/cue-engine.js`), Python con NumPy (`cue_infer.py`), y compilacion directa con arreglos C en `c_export/cue_model.h`.
- Latencia y throughput estimados: 3,7 ms (cue-64kb), 4,2 ms (cue-256kb), 6,9 ms (cue-1mb) por decision en un hilo de Intel Xeon 2,1 GHz; ~5 ms en NumPy en el mismo entorno. Throughput no especificado.

## Comparativa con modelos similares

| Modelo | Parametros/pesos | Contexto | Precision global test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smart Turn v3.2 (Pipecat) | 8.679.182 B (ONNX), Whisper-Tiny encoder | 8 s audio 16 kHz | 92,58% | No disponible en la informacion proporcionada | Referencia publica en HF (`pipecat-ai/smart-turn-v3`) |
| cue-1mb | 993.985 B | 8 s audio 16 kHz | 81,40% | BSD 2-Clause | HF `kartikangiras/cue-turn` |
| cue-256kb | 254.335 B | 8 s audio 16 kHz | 80,55% | BSD 2-Clause | HF `kartikangiras/cue-turn` |
| cue-64kb | 62.792 B | 8 s audio 16 kHz | 79,85% | BSD 2-Clause | HF `kartikangiras/cue-turn` |
| Regla "responder en cada pausa" (baseline) | 0 | — | 49,79% | — | N/A |

No se han proporcionado otros modelos comparables aparte de Smart Turn v3.2 y la regla baseline.

## Limitaciones y advertencias

- No es un sustituto directo de Smart Turn: pierde entre 11,2 y 12,7 puntos de precision global en el conjunto de test. No se debe usar donde se requiera paridad con Smart Turn.
- Peor rendimiento en voz humana: precision de 76,58% (cue-64kb) frente a 94,01% de Smart Turn; los modelos estan mas optimizados para voz sintetica (80,60% vs 92,25%).
- Tendencia a decir "fin" antes de tiempo: 12,88% de clips con cue-64kb frente a 4,83% con Smart Turn (riesgo de interrumpir al usuario). cue-1mb reduce este sesgo a 9,77%.
- Pasa por alto fin de turno con mas frecuencia: 7,27% (cue-64kb) frente a 2,59% (Smart Turn), lo que puede alargar la conversacion.
- Ventana de contexto limitada a 8 segundos; audios fuera de esa ventana se truncate/rellenan con ceros al inicio.
- No disponible informacion sobre sesgos idiomaticos especificos, aunque la evaluacion cubre 23 idiomas.
- Licencia BSD 2-Clause: permite uso comercial y modificacion con la condicion de mantener el aviso de copyright y la clausula de no respaldo; revisar obligaciones de redistribucion en producto final.
- Riesgo de degradacion en dominios de audio fuera de la distribucion de entrenamiento (no se especifica composicion del dataset; solo se usaron 10 de 83 shards).
- La salida es solo una probabilidad; requiere un umbral operativo (Pipecat usa 0,5) que puede necesitar ajuste por caso de uso.
- El modelo no incluye deteccion de actividad de voz (VAD); hay que integrarlo con un VAD externo para dispararlo tras pausas (Pipecat usa 200 ms de silencio).
- Requiere audio mono a 16 kHz como entrada; otras frecuencias/canales requieren remuestreo previo.

## Enlaces

- Hugging Face: https://huggingface.co/kartikangiras/cue-turn
- Space de demo (WebAssembly): https://huggingface.co/spaces/kartikangiras/cue-turn
- Archivos del Space: https://huggingface.co/spaces/kartikangiras/cue-turn/tree/main
- Dataset de entrenamiento: https://huggingface.co/datasets/pipecat-ai/smart-turn-data-v3.2-train
- Dataset de test: https://huggingface.co/datasets/pipecat-ai/smart-turn-data-v3.2-test
- Modelo profesor Smart Turn v3: https://huggingface.co/pipecat-ai/smart-turn-v3
- Inferencia NumPy: https://huggingface.co/kartikangiras/cue-turn/resolve/main/cue_infer.py
