# jchalrey/Qwen3.6-35B-A3B-LES-IQ3_S

## Resumen

Qwen3.6-35B-A3B-LES-IQ3_S es un reempaquetado en formato GGUF de 3 bits (UD-IQ3_S) del modelo Qwen3.6-35B-A3B, publicado por el usuario jchalrey. No es una nueva cuantizacion: los pesos son identicos byte a byte a los de `unsloth/Qwen3.6-35B-A3B-UD-IQ3_S`, pero reorganizados en un layout "LES" (layer-major expert) pensado para el fork de llama.cpp llamado Poentje, que implementa streaming de expertos MoE desde SSD. El objetivo es ejecutar un modelo MoE de 35B parametros en Macs con Apple Silicon y solo 16 GB de memoria unificada.

Ademas del archivo GGUF principal con la parte densa, el paquete separa los expertos enrutados por capa en ficheros binarios independientes, acompanados de un manifiesto con offsets y tamanos. El modelo base Qwen3.6-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos por token, lo que reduce drasticamente el computo por inferencia aunque el modelo completo no quepa en memoria. Con el streaming por SSD de Poentje, solo la parte activa reside en RAM y el resto se lee del disco.

La relevancia practica es que permite usar un modelo de calidad considerable en un Mac mini M4 de 16 GB con una velocidad medida de entre 34 y 38 tokens por segundo y un pico de memoria cableada de aproximadamente 10 GB para todo el sistema. La licencia Apache-2.0 del modelo original facilita el uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capa MTP/next-n |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 3 bits (unsloth UD-IQ3_S) |
| Idiomas soportados | No disponible en la informacion proporcionada (los benchmarks mencionan neerlandes e ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (kern-mtp.gguf) mas ficheros binarios por capa de expertos (`experts/layer_000.bin` a `layer_040.bin`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un Mixture-of-Experts: dispone de 35B parametros totales pero solo 3B se activan por token, repartidos entre expertos enrutados y un experto compartido. Incluye 41 capas de expertos (layer_000 a layer_040), atencion, router, embeddings y la cabeza de salida en la parte densa. La layer 40 corresponde a la capa MTP (multi-token prediction), tomada sin cambios de la variante UD-IQ4_XS de unsloth.

No se dispone de informacion en la model card sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Lo que si se detalla es el proceso de cuantizacion: unsloth produjo la cuantizacion UD-IQ3_S y jchalrey la reempaqueto sin modificar los pesos, separando los tensores de expertos en ficheros binarios con layout `layer_major_expert` y generando un manifiesto JSON con offsets y tamanos. Esa separacion es lo que habilita el streaming por SSD del fork Poentje.

## Capacidades

- Generacion de texto en neerlandes e ingles (los benchmarks se realizaron sobre conjuntos de preguntas en ambos idiomas).
- Razonamiento y comprension del lenguaje como modelo de chat de proposito general de la familia Qwen3.6.
- Decodificacion MTP (multi-token prediction) con configuracion por defecto MTP-3.
- Correccion y reescritura de textos (la card mide rendimiento en tareas de correccion de correos electronicos).
- Tareas de copia desde el prompt (n-gram matching), con mejora de velocidad al activar el modo n-gram.
- Endpoint compatible con OpenAI en `http://localhost:8099/v1` ofrecido por el servidor Poentje, lo que permite conectarlo a aplicaciones de chat y agentes.
- No se documentan capacidades concretas de vision, audio ni tool calling en la informacion proporcionada.

## Casos de uso

- Asistentes locales en Mac mini M4 de 16 GB: Poentje expone un endpoint OpenAI-compatible para conectar cualquier cliente de chat; el modelo cabe gracias al streaming por SSD, con unos 7,5 GB de la aplicacion y unos 10 GB de pico de memoria cableada para todo el sistema.
- Correccion y reescritura de correos electronicos: la card mide esta tarea y registra un aumento de velocidad de 38,1 a 44,9 tokens/s al activar n-gram, lo que lo hace adecuado para edicion de texto repetitiva en local.
- Automatizacion de escritura de texto generativo en neerlandes e ingles: los benchmarks medidos cubren 23 preguntas fijas en ambos idiomas a temperatura 0, con velocidad de 33,5 a 38,1 tokens/s.
- Prototipos de agentes locales sin GPU dedicada: al exponer un endpoint compatible con OpenAI, se puede probar en un Mac con 16 GB sin infraestructura cloud, con la limitacion de que la velocidad depende de la ventana de expertos y de la RAM libre.
- Evaluacion y comparacion de cuantizaciones: el paquete incluye los datos de perplejidad y KL divergence frente a bf16 (7,09 neerlandes / 7,07 ingles, +5,0 % y +7,4 % frente a bf16), utiles como referencia para otras cuantizaciones de 2 bits.
- Reproduccion de pruebas en entornos de desarrollo con hardware Apple Silicon: la documentacion de arranque (build con Metal, `hf download`, instancia de llama-server) permite levantar un entorno reproducible en macOS.

## Benchmarks y rendimiento

Rendimiento medido en Mac mini M4, 16 GB, diciembre de 2026, temperatura 0:

| Metrica | Valor |
|---|---|
| Velocidad por defecto (MTP-3), 23 preguntas | 33,5 a 33,6 tokens/s |
| Velocidad por defecto con clon nuevo | 34,8 a 38,1 tokens/s |
| Sin drafting -> MTP-3 (mismas 24 preguntas) | 27,0 -> 35,9 tokens/s |
| Correccion de correos, n-gram off -> on | 38,1 -> 44,9 y 37,3 -> 39,8 tokens/s |
| Copia desde prompt (11 tareas), n-gram off -> on | 35,3 -> 35,7 tokens/s |
| Copia desde prompt, match de 24 tokens off -> on | 35,2 -> 36,2 tokens/s |
| Lectura de prompt de 3.351 tokens | ~10 s |
| Pico de memoria cableada del sistema completo | 10,0 GB |
| Memoria de Poentje | 7,5 GB |
| Tamano en disco | 14 GB |

Calidad frente al bf16 original (perplejidad menor es mejor; medido el 28 de diciembre con llama.cpp sobre 10.200 tokens por idioma):

| Version | Perplejidad neerlandes | Perplejidad ingles | KL divergence neerlandes / ingles |
|---|---|---|---|
| bf16 original | 6,75 | 6,58 | 0 / 0 |
| UD-IQ3_S (este paquete) | 7,09 (+5,0 %) | 7,07 (+7,4 %) | 0,075 / 0,090 |
| unsloth UD-IQ2_XXS (2 bits) | 7,49 (+10,9 %) | 7,47 (+13,6 %) | 0,156 / 0,168 |
| ISTA-DASLab GSQ (2 bits) | 9,22 (+36,5 %) | 7,84 (+19,2 %) | 0,384 / 0,249 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: unos 7,5 GB para Poentje y un pico de 10,0 GB para todo el Mac con macOS incluido en los 16 GB medidos.
- GPU soportada: Apple Silicon con Metal; probado en Mac mini M4 de 16 GB.
- No cabe en GPU consumer tradicional (NVIDIA/AMD) en su configuracion original sin streaming: 35B parametros en una cuantizacion de 3 bits rondarian los 14 GB en disco, por encima de tarjetas de 12 GB, y no hay pruebas reportadas con llama.cpp fuera de Poentje.
- Opcion de despliegue: fork de llama.cpp Poentje con streaming SSD de expertos MoE, compilado con `-DGGML_METAL=ON` y objetivo `llama-server`.
- Latencia y throughput: 34 a 38 tokens/s por defecto con MTP-3; hasta 44,9 tokens/s con n-gram en tareas de correccion; unos 10 s para procesar un prompt de 3.351 tokens.
- Ajuste de velocidad: la ventana de expertos crece con la RAM libre (hasta el 80 % de la RAM libre), con 93 slots por capa el 31 de diciembre y unos 105 el 27 de diciembre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-LES-IQ3_S (este) | 35B totales / 3B activos | No disponible | Apache-2.0 | GGUF + binarios por capa, via Poentje | Streaming SSD en Mac 16 GB |
| Qwen/Qwen3.6-35B-A3B bf16 | 35B / 3B | No disponible | Apache-2.0 | Hugging Face safetensors | Referencia de calidad; no cabe en 16 GB |
| unsloth/Qwen3.6-35B-A3B-GGUF UD-IQ3_S | 35B / 3B | No disponible | Apache-2.0 | GGUF | Mismo cuantizado, sin repartir expertos por capa |
| unsloth UD-IQ2_XXS | 35B / 3B | No disponible | Apache-2.0 | GGUF | +10,9 % / +13,6 % perplejidad vs bf16 |
| ISTA-DASLab GSQ 2-bit | 35B / 3B | No disponible | No disponible | GGUF | +36,5 % / +19,2 % perplejidad vs bf16 |

## Limitaciones y advertencias

- Repositorio en estado "work in progress"; solo probado en Mac mini M4 de 16 GB.
- Requiere un fork especifico de llama.cpp (Poentje): no funciona en llama.cpp aguas arriba ni en Ollama o vLLM sin adaptar el layout por capa.
- La velocidad depende de la ventana de expertos, que cambia con la RAM libre; los resultados son de una o dos ejecuciones por configuracion, con un ruido estimado del 1 al 2 %.
- La calidad cae un 5,0 % en perplejidad neerlandes y un 7,4 % en ingles frente a bf16; es un trade-off consciente de cuantizacion de 3 bits.
- La model card no documenta idiomas oficiales ni longitud de contexto; los benchmarks mencionan neerlandes e ingles.
- No se documentan sesgos conocidos, riesgo de alucinacion ni restricciones adicionales de licencia mas alla de Apache-2.0.
- El prompt de 3.351 tokens tarda unos 10 s en procesarse, lo que limita cargas con prefijos muy largos.
- Puede haber un pico de 10,0 GB de memoria cableada en el sistema: en Mac de 16 GB conviene no ejecutar otros procesos pesados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jchalrey/Qwen3.6-35B-A3B-LES-IQ3_S
- Repositorio Poentje: https://github.com/9rada/POENTJE-MoE-streaming
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Cuantizacion de origen: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- Plantilla de chat oficial: `chat_template.jinja` incluida en el repositorio
