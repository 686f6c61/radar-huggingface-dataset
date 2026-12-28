# BombyxNetwork/Qwen3.5-0.8B-bombyx

## Resumen

Qwen3.5-0.8B-bombyx es un paquete de pesos cuantizados en int7 del modelo base Qwen/Qwen3.5-0.8B, publicado por BombyxNetwork para su runtime Bombyx PoUW (proof of useful work) orientado a dispositivos Apple con memoria unificada (iOS y macOS). El modelo mantiene la arquitectura original de Qwen3.5-0.8B (24 capas de transformer, 150 proyecciones lineales en total) pero sustituye las matrices de pesos por cuantizacion simetrica per-row de 7 bits en formato binario compacto `.bxm` de 964,7 MiB.

El objetivo es ejecutar inferencia de texto en el borde (iPhone, Mac) con aceleracion Metal y sin copias de memoria intermedias, con verificacion criptografica de integridad (SHA-256) y un "mine-on-prefill" que permite contribuir a la red PoUW de Bombyx durante la fase de prefill. La relevancia actual es que demuestra un empaquetado de inferencia reproducible y verificable bit a bit frente a una referencia CPU int32, algo poco habitual en modelos cuantizados distribuidos.

Las mediciones publicadas por el autor reportan 28,4-32,3 tokens/s en iPhone 14 Pro (A16) y 153,3-176,8 tokens/s en Apple M4 Max, con un consumo de memoria de aproximadamente 1 GiB. El modelo hereda la licencia Apache-2.0 del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 24 capas (arquitectura del base Qwen/Qwen3.5-0.8B), 150 proyecciones lineales |
| Parametros totales | 0,8 B (nominal del base Qwen/Qwen3.5-0.8B; el pack int7 ocupa 964,7 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens de entrada; 512 tokens de salida maximos (limites de la gateway Bombyx) |
| Tipos de cuantizacion | int7 simetrico per-row (rango [-63, 63]) con escalas fp32 por fila; embeddings en fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.bxm` (binario Bombyx), tokenizer.json, manifest.json; no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El pack es una cuantizacion del modelo base Qwen/Qwen3.5-0.8B fijado a la revision upstream `2fc06364715b967f1860aea9cf38778875588b17`. No se ha entrenado un modelo nuevo: se han cuantizado todas las proyecciones lineales de las 24 capas de transformer (150 capas/proyecciones en total) a int7 simetrico por fila, con escalas fp32 por fila, y se han mantenido los token embeddings en fp16. El resultado se empaqueta en un unico binario `.bxm` de 964,7 MiB pensado para ejecucion zero-copy sobre memoria unificada de Metal, con perfiles de kernel `pouw-int7-all-profile4` (`w8a8-int7-pouw-all`).

La innovacion tecnica principal es el esquema "mine-on-prefill": durante la fase de prefill con `m >= 74` tokens el runtime ejecuta un calculo PoUW que el autor describe como bit-exact frente a una referencia int32 en CPU, verificado en las 7 formas de matriz del modelo (`6144x1024`, `2048x1024`, `1024x2048`, `4096x1024`, `512x1024`, `3584x1024`, `1024x3584`) tanto en `m=1` como en `m=74`. La gateway asociada define una tarifa de 0,001 BOMX por 1k tokens de entrada y 0,004 BOMX por 1k tokens de salida, con limites de 8.192 tokens de entrada, 512 de salida y 64 lineas por lote. No se detallan en la informacion disponible los datos de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Ejecucion en dispositivos Apple con Metal: iOS (iPhone 14 Pro y similares) y macOS (Apple Silicon, M4 Max medido).
- Inferencia con verificacion de integridad SHA-256 de los ficheros descargados.
- Participacion en PoUW (proof of useful work) durante el prefill con `m >= 74` y resultado bit-exacto frente a la referencia int32 en CPU.
- Compatibilidad con el runtime Bombyx Mobile (iOS) y el worker Bombyx Provider (`ghcr.io/bombyxnetwork/bombyx-worker:cuda`).
- Capacidades de razonamiento, codigo o tool calling: no disponibles en la informacion del pack (dependen del base Qwen/Qwen3.5-0.8B y no se documentan aqui).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente de texto en iOS sin conexion: el pack se instala desde la pestana AI de Bombyx Mobile, se verifica el SHA-256 y se carga en memoria Metal en aproximadamente 1,12 s en iPhone 14 Pro, ofreciendo 28-32 tok/s para respuestas cortas de hasta 512 tokens de salida.
- Autocompletado o redaccion en macOS: en Apple M4 Max el pack se carga en menos de 0,4 s y genera a 153-177 tok/s con unos 1 GiB de memoria, adecuado para prototipos de asistencia local con ventana de 8.192 tokens.
- Prototipado de agentes locales con presupuesto de memoria ajustado: al ocupar en torno a 1 GiB, cabe en dispositivos con memoria unificada limitada y permite iterar rapidamente sobre prompts con `m <= 8.192` sin infraestructura de servidor.
- Proveedor PoUW en la red Bombyx: el worker CUDA publicado como `ghcr.io/bombyxnetwork/bombyx-worker:cuda` permite servir el modelo y minar durante el prefill, cobrando 0,001 BOMX/1k tokens de entrada y 0,004 BOMX/1k de salida.
- Evaluacion de tecnicas de cuantizacion int7: el pack sirve como referencia reproducible porque el autor afirma coincidencia bit a bit con la referencia int32 en las 7 formas de matriz para `m=1` y `m=74`.
- Integracion en pipelines de CI de verificación de artefactos: el manifiesto (`manifest.json`) y los hashes SHA-256 permiten automatizar la comprobacion de integridad de pesos antes de desplegar en dispositivos de campo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se aportan mediciones de rendimiento del runtime:

| Dispositivo | Runtime | Tiempo de carga | Memoria pico | Velocidad de decodificacion | Mine-on-Prefill (`m >= 74`) |
|---|---|---:|---:|---:|---|
| iPhone 14 Pro (A16) | Bombyx Metal (single command buffer) | 1,12 s | 1.023 MiB | 28,4-32,3 tok/s | PoUW int7 bit-exact (termica nominal) |
| Apple M4 Max | Bombyx Metal | < 0,4 s | ~1,0 GiB | 153,3-176,8 tok/s | PoUW int7 bit-exact |

Verificacion numerica: las 7 formas de matriz (`6144x1024`, `2048x1024`, `1024x2048`, `4096x1024`, `512x1024`, `3584x1024`, `1024x3584`) en `m=1` y `m=74` coinciden bit a bit con la referencia int32 en CPU.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 1.023 MiB de pico en iPhone 14 Pro y ~1 GiB en Apple M4 Max, segun las mediciones del autor para el binario `.bxm` de 964,7 MiB.
- GPU soportadas de forma documentada: Apple A16 (iPhone 14 Pro) y Apple M4 Max via Metal. Para el worker provisto por Bombyx se ofrece una imagen CUDA (`ghcr.io/bombyxnetwork/bombyx-worker:cuda`), pero no se publican GPUs CUDA concretas validadas.
- Cabe en GPU de consumo: si, en el sentido de memoria necesaria (~1 GiB), pero el runtime documentado es Metal en Apple Silicon; no se documenta soporte para GPUs de consumo NVIDIA (RTX 4090, etc.).
- Opciones de despliegue: Bombyx Mobile (iOS, pestana AI, descarga y verifica SHA-256), Bombyx Provider Worker via Docker (`docker pull ghcr.io/bombyxnetwork/bombyx-worker:cuda`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con el formato `.bxm`.
- Latencia y throughput medidos: 28,4-32,3 tok/s en iPhone 14 Pro; 153,3-176,8 tok/s en Apple M4 Max; tiempo de carga 1,12 s y < 0,4 s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| BombyxNetwork/Qwen3.5-0.8B-bombyx | 0,8 B | 8.192 in / 512 out (gateway Bombyx) | int7 per-row, embeddings fp16 | Apache-2.0 | Hugging Face + Bombyx Mobile + worker CUDA | Runtime `.bxm` con Metal y PoUW |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B | no disponible en esta ficha | pesos originales (no cuantizados en este pack) | Apache-2.0 | Hugging Face | Base fijada a revision `2fc06364715b967f1860aea9cf38778875588b17` |
| Alternativas de 0,8 B cuantizadas a int4 (GGUF) | 0,8 B | no disponible | int4 (GGUF) | depende del base | llama.cpp, Ollama | No disponibles datos concretos en esta busqueda |

No se dispone de otros modelos comparables documentados en la informacion proporcionada; no se han publicado datos de benchmarks para realizar una comparacion de rendimiento numerica.

## Limitaciones y advertencias

- El pack no documenta los idiomas soportados; la ficha no puede confirmar cobertura multilingue distinta de la del base Qwen/Qwen3.5-0.8B.
- La ventana efectiva esta restringida por la gateway Bombyx a 8.192 tokens de entrada, 512 tokens de salida y 64 lineas por lote, muy por debajo de otros despliegues del mismo base.
- Es una cuantizacion int7 con escalas fp32 por fila: la verificacion bit-exacta es frente a una referencia int32 de la propia red, no frente al modelo fp16 original, por lo que puede haber deriva numerica respecto al base.
- No se documenta soporte para tool calling, function calling, agentes ni vision en este pack; estas capacidades, si existen, dependen del modelo base y no estan verificadas aqui.
- El formato `.bxm` y el runtime son especificos del ecosistema Bombyx: no hay exportacion documentada a GGUF, safetensors, vLLM, llama.cpp ni Ollama, lo que limita la portabilidad.
- El esquema PoUW y la gateway con precios en BOMX implican dependencia de una red y de una pasarela propietarias; no se detalla en la informacion disponible el mecanismo de gobernanza ni la garantia de disponibilidad.
- Riesgo de alucinacion: no se aportan evaluaciones de calidad del base ni del pack cuantizado; en un modelo de 0,8 B es esperable una tasa de alucinacion superior a modelos mayores.
- Licencia Apache-2.0 del base: uso comercial permitido con atribucion, pero conviene revisar los terminos del runtime y de la gateway Bombyx, que son componentes distintos de los pesos.
- El repo registra 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-28; se trata de un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BombyxNetwork/Qwen3.5-0.8B-bombyx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Documentacion de Bombyx: https://docs.bombyx.network
- Imagen del worker CUDA: ghcr.io/bombyxnetwork/bombyx-worker:cuda
