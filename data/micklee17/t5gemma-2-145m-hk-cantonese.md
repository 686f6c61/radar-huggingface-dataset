# micklee17/t5gemma-2-145m-hk-cantonese

## Resumen

t5gemma-2-145m-hk-cantonese es un modelo seq2seq especializado en traduccion de chino estandar (mandarin escrito) a cantonés coloquial de Hong Kong, desarrollado por el usuario micklee17 como destilacion del modelo t5gemma-2-270m-hk-cantonese, a su vez derivado de google/t5gemma-2-270m-270m. Resuelve la conversion de escrito a hablado en yue: transforma frases formales en chino tradicional en cantonés coloquial, con soporte de romanizacion y de conversacion cotidiana.

La arquitectura es T5Gemma2ForConditionalGeneration asimetrica con 18 capas de encoder y 6 de decoder, 145,3 millones de parametros, vocabulario podado de 262.144 a 18.048 tokens y una torre de vision eliminada. El modelo se distribuye en safetensors en BF16 y en ONNX FP16, lo que permite ejecucion en navegador mediante onnxruntime-web con WASM SIMD de un hilo.

Es relevante porque combina precision mejorada respecto al modelo profesor (96,0% frente a 88,0% en eval_mini segun un juez externo) con un tamano que cabe en GPU de consumo y se ejecuta en movil y navegador, lo que lo hace adecuado para aplicaciones de edge AI en cantonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma2ForConditionalGeneration, encoder-decoder asimetrico (18 capas encoder / 6 decoder), hidden_size 640, 4 cabezas de atencion, 1 cabeza KV, head_dim 256, sliding_window 512 |
| Parametros totales | 145.319.808 (145,3 M); 11,6 M de embeddings y 133,8 M de cuerpo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana deslizante de 512 en atencion); el encoder de la evaluacion maneja conversaciones cortas de texto |
| Tipos de cuantizacion | BF16 (safetensors), FP16 (ONNX); no se documentan INT8, INT4 ni GGUF |
| Idiomas soportados | zh, yue (cantonés de Hong Kong, chino tradicional; cantonés coloquial) |
| Licencia | gemma |
| Formato de pesos | safetensors (BF16, 277,2 MB) y ONNX (encoder FP16 217,5 MiB, decoder FP16 108,0 MiB) |

## Arquitectura y entrenamiento

El modelo es una destilacion de conocimiento del profesor micklee17/t5gemma-2-270m-hk-cantonese sobre la base google/t5gemma-2-270m-270m. Emplea una combinacion de perdida 0.5*CE + 0.5*KL con temperatura 2,0, y obtiene una perdida de validacion completa de 0,53040 frente a 0,56325 del profesor. La arquitectura mantiene el esquema asimetrico T5Gemma2 con 18 capas de encoder y 6 de decoder, frente a las 18/18 del profesor, lo que reduce parametros y latencia.

El vocabulario se reduce de forma sin perdida mediante poda BPE de 262.144 a 18.048 tokens (10.348 merges, con respaldo de bytes UTF-8) y se elimina la torre de vision del modelo original. La model card menciona conocimiento de etiquetas think para el juez externo usado en la evaluacion, pero el modelo es de traduccion, no de razonamiento. No se informa del numero de tokens de entrenamiento ni de la composicion del dataset. Se menciona una prueba de humo de DPO de 40 pares y 5 pasos sobre A800 que tarda 8,7 segundos (1,56x frente al profesor).

## Capacidades

- Traduccion de chino escrito (mandarin) a cantonés coloquial de Hong Kong, con salida en chino tradicional.
- Conversion de escrito a hablado: transforma registro formal en expresiones orales propias del cantonés.
- Generacion de texto seq2seq con control de repeticion (no_repeat_ngram_size) y decodificacion determinista.
- Ejecucion en navegador mediante onnxruntime-web y WASM SIMD de un hilo, y en movil.
- Ejecucion en edge AI: el encoder precalcula cross-K/V para decodificacion con cache KV de un paso.
- No se documentan tool calling, function calling, capacidades de agentes, vision, audio ni modos de razonamiento multi-paso.

## Casos de uso

- Aplicacion web de romanizacion y traduccion a cantonés: mediante onnxruntime-web y WASM SIMD de un hilo el modelo responde en 215 ms en escritorio (12,7 ms/token) y 298 ms en un Android de gama alta, lo que permite integrarlo en un navegador sin servidor.
- Subtitulacion y doblaje de contenido en mandarin a cantonés: converti el texto escrito en guion hablado con vocabulario coloquial y giros locales, adecuado para contenido de entretenimiento y medios.
- Sistemas de atencion al cliente en cantonés: reescribir respuestas formales de un chatbot en lenguaje oral cantonés que suene natural a usuarios de Hong Kong.
- Reescritura por lotes de textos cortos: procesamiento en servidor de frases de tiendas, menus, anuncios o mensajes de aplicaciones para adaptar el registro al cantonés hablado.
- Integracion en aplicaciones moviles sin conexion: el checkpoint ONNX ocupa 325,5 MiB en FP16 y se ejecuta con onnxruntime, adecuado para apps Android sin acceso a la nube.
- Traduccion automatica asistida en editores o formularios: uso como componente seq2seq en pipelines de traduccion que requieren salida cantonés coloquial a partir de chino estandar.
- Evaluacion e investigacion de destilacion de modelos multilingues: referencia reproducible de destilacion con 18/6 capas, poda de vocabulario y comparativa publicada frente al profesor.

## Benchmarks y rendimiento

Resultados publicados en la model card del modelo:

| Metrica | t5gemma-2-145m-hk-cantonese (v1.0.0) | 270m baseline (v1.0.0) |
|---|---|---|
| eval_mini exact / chrF++ / neg | 28,0% / 65,76 / 100,0% | 24,0% / 65,19 / 100,0% |
| Test(1000) chrF++ / inv112 chrF++ / neg | 60,90 / 56,14 / 96,5% | 55,74 / 51,69 / 96,5% |
| Simplified leak / G2P fail / polarity flip | 0 / 0 / 0 | 0 / 1 / 1 |
| Juez DeepSeek-V4.1-Flash-1214 Q8_0 en eval_mini | 96,0% (4,34/5) | 88,0% (4,16/5) |
| Juez DeepSeek-V4.1-Flash-1214 Q8_0 en inv112 | 72,32% (3,79/5) | 63,39% (3,46/5) |
| A/B ciego vs 270m (eval_mini / inv112) | 3W/1L/21T / 26W/9L/56T | linea base |
| Paridad BF16 vs ONNX FP16 (eval_mini, 65) | 65/65 | — |

Comparativa de la familia publicada por el autor:

| Modelo | Capas (E/D) | Parametros | ONNX | eval_mini | inv112 | WASM escritorio | WASM Android |
|---|---|---:|---|---:|---:|---:|---:|
| t5gemma-2-100m-hk-cantonese | 12/4 | 100,7M | FP16, 239,1 MiB | 94,0% (4,32/5) | 65,18% (3,60/5) | 159 ms | 188 ms |
| t5gemma-2-145m-hk-cantonese | 18/6 | 145,3M | FP16, 325,5 MiB | 96,0% (4,34/5) | 72,32% (3,79/5) | 215 ms | 298 ms |
| t5gemma-2-270m-hk-cantonese | 18/18 | 212,2M | INT4, 153,3 MiB | 88,0% (4,16/5) | 63,39% (3,46/5) | 2.507 ms | 4.452 ms |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 277,2 MB en BF16 (safetensors); 325,5 MiB en ONNX FP16 (encoder 217,5 MiB + decoder 108,0 MiB); el modelo cabe comodamente en cualquier GPU de consumo con 2 GB o mas.
- GPU recomendadas: no se documentan; cualquier GPU NVIDIA con BF16 o FP16 es suficiente, y en CPU se ejecuta con onnxruntime y con transformers en modo eager.
- Cabe en GPU consumer: si, incluidas GTX/RTX de gama baja y GPUs integradas; tambien en dispositivos moviles compatibles con onnxruntime.
- Opciones de despliegue: transformers (BF16), onnxruntime, onnxruntime-web con WASM SIMD para navegador y movil. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 215 ms por decodificacion completa en escritorio (12,7 ms/token) y 298 ms en Android de gama alta (16,2 ms/token) en WASM SIMD de un hilo; la prueba de DPO sobre A800 no mide inferencia en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | eval_mini (juez) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| t5gemma-2-145m-hk-cantonese | 145,3M | no disponible | 96,0% (4,34/5) | gemma | Hugging Face, ONNX, transformers |
| t5gemma-2-100m-hk-cantonese | 100,7M | no disponible | 94,0% (4,32/5) | gemma | Hugging Face, ONNX |
| t5gemma-2-270m-hk-cantonese | 212,2M | no disponible | 88,0% (4,16/5) | gemma | Hugging Face, ONNX INT4 |
| google/t5gemma-2-270m-270m | no disponible | no disponible | no disponible | gemma | Hugging Face |

## Limitaciones y advertencias

- Es un modelo de traduccion de frases cortas: no se documenta ventana de contexto larga (la atencion usa sliding_window de 512) y la comparativa se basa en eval_mini e inv112, no en textos largos.
- El modelo no incluye torre de vision; no es multimodal.
- Riesgo de alucinacion presente como en cualquier seq2seq traductor; la model card reporta 96,5% de negaciones correctas en Test(1000), es decir, un 3,5% de errores de este tipo.
- La evaluacion de exactitud depende de un juez externo (DeepSeek-V4.1-Flash-1214 Q8_0), lo que introduce dependencia del evaluador.
- La licencia es gemma, que impone restricciones de uso comercial y requisitos de atribucion; debe revisarse antes de desplegar en produccion.
- El uso de idioma es limitado a zh y yue; no se garantiza calidad en otros dialectos del chino ni en inglés.
- No se han publicado datos de entrenamiento, sesgos ni evaluaciones de seguridad.
- La liberacion es v1.0.0 y el repositorio tiene 0 descargas, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micklee17/t5gemma-2-145m-hk-cantonese
- Modelo base (profesor): https://huggingface.co/micklee17/t5gemma-2-270m-hk-cantonese
- Modelo base (Google): https://huggingface.co/google/t5gemma-2-270m-270m
- Hermano de la familia: https://huggingface.co/micklee17/t5gemma-2-100m-hk-cantonese
- Demo en vivo: https://micklee17.github.io/cantonese-transliteration-app/
- Repositorio GitHub: https://github.com/micklee17/cantonese-transliteration-app
