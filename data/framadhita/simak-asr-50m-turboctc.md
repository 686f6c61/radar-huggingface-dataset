# framadhita/simak-asr-50m-turboctc

## Resumen

SimakASR-TurboCTC-50m es un modelo de reconocimiento automático del habla (ASR) en indonesio, desarrollado por el usuario framadhita, adaptado de la arquitectura Granite 5.0 TurboCTC. Su rasgo principal es que está disenado para transcripcion en streaming: en lugar de procesar el audio completo de forma offline, emplea una arquitectura hibrida causal por chunks que permite emitir texto de forma incremental con latencia acotada y memoria constante.

El modelo cuenta con 50.866.304 parametros y ha sido entrenado exclusivamente con voz en indonesio procedente de GigaSpeech 2 y Mozilla Common Voice 17.0. Su tamano reducido y su diseno causal lo orientan a inferencia en CPU, dispositivos edge y GPUs modestas, lo que resulta relevante para aplicaciones de transcripcion en tiempo real en entornos con recursos limitados. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer causal hibrido por chunks (adaptado de Granite 5.0 TurboCTC) |
| Parametros totales | 50.866.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 15 chunks pasados + 1 chunk actual = 128 frames (10,24 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer con 10 capas, dimension oculta de 512 (8 cabezas de atencion de 64 dimensiones) y expansion FFN de 2x. Las dos primeras capas aplican subsampling temporal 2x cada una, reduciendo la tasa de 50 Hz a 12,5 Hz. La atencion es hibrida: bidireccional dentro de cada chunk y causal entre chunks, con una cache KV acotada a 15 chunks de contexto pasado. Cada capa de convolucion depthwise usa relleno solo a la izquierda y una cache rodante de frontera para ser estrictamente causal. El frontend acustico tambien se hace causal (STFT con relleno izquierdo, suelo dinamico acumulado, CMVN acumulativo y deltas causales).

El entrenamiento se realizo exclusivamente con datos de habla indonesia de GigaSpeech 2 y Mozilla Common Voice 17.0. El chunk de streaming es de 8 frames de salida a 12,5 Hz (640 ms) y la decodificacion CTC es greedy y con estado, recordando solo el ultimo token emitido. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en indonesio en modo streaming con latencia de chunk de 640 ms.
- Transcripcion incremental con memoria constante y cache de contexto acotada (10,24 s).
- Decodificacion CTC greedy con estado entre chunks.
- Inferencia en CPU, dispositivos edge y GPU individual.
- No se dispone de informacion sobre tool calling, agentes, vision, audio adicional ni modo de razonamiento.

## Casos de uso

- Transcripcion en tiempo real de llamadas o reuniones en indonesio: el modelo emite subpalabras tras cada chunk de 640 ms, adecuado para subtitulado en vivo con latencia baja.
- Asistentes de voz en dispositivos edge: sus 50,8 M de parametros y el diseno causal permiten ejecucion en CPU o hardware embebido sin GPU dedicada.
- Atencion al cliente automatizada en indonesio: la cache de contexto de 10,24 s permite mantener coherencia en conversaciones multi-turno cortas.
- Subtitulado de video en directo: la naturaleza streaming y la memoria constante evitan el crecimiento de recursos en transmisiones largas.
- Procesamiento por lotes de audios cortos en servidores modestos: el modelo cabe en una sola GPU consumer o incluso en CPU para volumenes moderados.
- Integracion en pipelines de transcripcion de bajo coste: la licencia Apache 2.0 facilita su uso comercial y su despliegue en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 50,8 M de parametros en safetensors, el peso en fp32 ronda los 200 MB y en fp16 unos 100 MB.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer y en CPU; el autor indica que esta pensado para CPU, edge y GPU individual.
- Opciones de despliegue: no se listan explicitamente; el modelo usa custom_code y safetensors, por lo que requiere cargar codigo personalizado. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia de chunk de 640 ms (8 frames de salida a 12,5 Hz); throughput no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SimakASR-TurboCTC-50m | 50,8 M | 10,24 s (cache) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente en indonesio; no se garantiza rendimiento en otros idiomas.
- El contexto de atencion esta limitado a 15 chunks pasados (10,24 s), lo que puede degradar la coherencia en dependencias de largo alcance.
- Riesgo de alucinacion y errores de transcripcion en audio ruidoso o con acentos no representados en GigaSpeech 2 y Common Voice.
- Requiere codigo personalizado (custom_code) para su carga; no es un modelo estandar de transformers sin configuracion adicional.
- No se han publicado benchmarks que permitan validar su precision frente a alternativas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (Common Voice y GigaSpeech 2) para usos concretos.

## Enlaces

- Hugging Face: https://huggingface.co/framadhita/simak-asr-50m-turboctc
- Paper de referencia (Granite 5.0 TurboCTC): https://arxiv.org/abs/2609.20104
- Dataset GigaSpeech 2: https://huggingface.co/datasets/speechcolab/gigaspeech2
- Dataset Mozilla Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
