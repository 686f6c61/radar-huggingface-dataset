# JGrhino/Qwen4-35B-A3B-TJ-Mix3-Math-MLX

## Resumen

Qwen4-35B-A3B-TJ-Mix3-Math-MLX es un checkpoint experimental de generacion de texto publicado por el usuario JGrhino (equipo teamJupiter) sobre el modelo base Qwen/Qwen4-35B-A3B-FP8. Se trata de una cuantizacion mixta en formato MLX destinada a Apple Silicon, con expertos en 3 bits, una tabla N-gram en 2 bits y excepciones en mayor precision, orientada a reducir huella de memoria y acelerar la decodificacion en hardware Apple.

El modelo deriva de una arquitectura MoE (mixture of experts) de Qwen4 con 35B de parametros totales y 3B activos segun la nomenclatura del checkpoint base, aunque el autor no publica el desglose de parametros activos en esta ficha. El repositorio ocupa 21,3 GB repartidos en 57 ficheros safetensors (20.784.572.313 bytes, 2.930 tensores indexados) e incluye pesos opcionales de Multi-Token Prediction (MTP v2) de una capa y un binario precompilado para macOS arm64.

Su relevancia radica en ser una variante afinada para matematicas (ajuste de escalas y sesgos de down-projection en la capa 39) con decodificacion especulativa MTP integrada, pensada para ejecucion local en equipos Apple Silicon con memoria unificada. Es un modelo experimental de evaluacion interna, no un lanzamiento estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con MTP v2 opcional de 1 capa |
| Parametros totales | 35B (segun nomenclatura del checkpoint base; no verificado) |
| Parametros activos | 3B (segun nomenclatura del checkpoint base; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: expertos 3 bits, tabla N-gram 2 bits, excepciones en mayor precision; MTP con switch_mlp 4 bits (gs=64) y gate/shared_expert 8 bits (gs=64) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (convencion de nombres MLX), 57 ficheros, 20.784.572.313 bytes |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen4-35B-A3B-FP8, un modelo MoE de Qwen4, y aplica cuantizacion de precision mixta junto con destilacion y calibracion matematica. La configuracion registra tamanos de grupo y anchos de bits individuales: los expertos se cuantizan a 3 bits, la tabla N-gram a 2 bits y determinadas capas mantienen mayor precision. El ajuste final de matematicas modifica las escalas y sesgos de down-projection de los expertos de la capa 39, ya fusionado en el checkpoint y sin necesidad de una pasada adicional de inferencia.

El repositorio incluye ademas pesos MTP v2 de una capa (`mtp.safetensors`, 484,9 MB, 78 tensores) y una shortlist de `lm_head` de 49.152 tokens (`mtp_shortlist.safetensors`, 56,8 MB) para drafting rapido. La decodificacion especulativa MTP se activa automaticamente cuando `mtp.safetensors` esta presente. El pipeline de entrenamiento propietario de teamJupiter, los kernels y los assets de decodificacion especulativa originales no se distribuyen. El autor verifico nombres y formas de tensores de las 40 capas contra mlx-lm 0.32.3, pero no ha verificado una generacion completa estandar con MLX-LM en esta release.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation).
- Razonamiento y resolucion de problemas matematicos, con calibracion especifica en la capa 39 y evaluacion en GSM8K.
- Generacion de codigo (se reportan pruebas con prompts de codigo en el benchmark interno M6).
- Decodificacion especulativa mediante MTP v2 de una capa, con aceleraciones de hasta 1,57x en el prompt MATH.
- Ejecucion local en Apple Silicon mediante MLX-LM o mediante el binario propietario Zig+Metal de sovereignLLM.
- Servidor HTTP compatible con OpenAI en el binario incluido (`--serve 8080`).
- Soporte multilingue: no disponible (la model card incluye texto en coreano, pero no se declara lista de idiomas).
- Tool calling / function calling: no disponible.
- Capacidades de agente o vision/audio: no disponible.

## Casos de uso

- Evaluacion de cuantizacion en Apple Silicon: comparar la variante 3 bits mixta frente a cuantizaciones comunitarias de 4 bits en terminos de memoria y velocidad de decodificacion en equipos con memoria unificada.
- Razonamiento matematico local: resolver problemas aritmeticos y de tipo GSM8K en un portatil o Mac Studio sin depender de la nube, aprovechando la calibracion matematica del checkpoint.
- Generacion de codigo asistida en local: usar el modelo como backend de autocompletado o chat de codigo mediante MLX-LM o el servidor HTTP compatible con OpenAI incluido.
- Prototipado de decodificacion especulativa: probar MTP v2 de una capa con `k=1` y `k=2` para medir aceleraciones en prompts de codigo y matematicas (hasta 1,44x y 1,57x reportados).
- Integracion en pipelines de investigacion: validar nombres y formas de tensores, integridad SHA256 y compatibilidad con versiones de MLX-LM antes de adoptar el checkpoint.
- Despliegue en entornos air-gapped: el binario Zig+Metal sin Python permite servir el modelo en macOS arm64 sin dependencias de Python, util en entornos restringidos.
- Benchmarking interno de cuantizacion: reproducir las comparativas M6 (prefill, decode, aciertos en GSM8K) frente a cuantizaciones comunitarias de 4 bits.

## Benchmarks y rendimiento

Resultados internos M6 del autor sobre 100 preguntas GSM8K emparejadas, con limite de generacion de 192 tokens y ejecutados con el harness de teamJupiter (no predicen el rendimiento de MLX-LM estandar):

| Metrica | TJ-Mix3-Math | MLX 4-bit comunitario |
|---|---:|---:|
| Pesos de texto (tensores equivalentes) | 20,78 GB | 31,24 GB |
| Prefill (tokens/s) | 360,63 | 330,37 |
| Decode incluyendo primer token (tokens/s) | 84,54 | 78,24 |
| Decode excluyendo primer token (tokens/s) | 83,53 | 77,32 |
| Respuestas finales correctas | 92/100 | 96/100 |

Aceleracion con MTP v2 (128 tokens greedy, 3/3 bit-exactos):

| Prompt | Baseline (sin MTP) | MTP v2 (k=1 / k=2) | Aceleracion |
|---|---:|---:|---:|
| KO_NPU | 69,4 tok/s | 77,9 / 73,8 tok/s | 1,12x (k=1) |
| CODE | 70,0 tok/s | 101,1 tok/s (k=2) | 1,44x |
| MATH | 70,2 tok/s | 110,1 tok/s (k=2) | 1,57x |

Kernel X-ray en M6: MTP B=1 = 0,732 ms; Verify B=2 = 16,026 ms; B=3 = 19,300 ms; B=4 = 24,729 ms (sin register spill). Dos muestras posteriores con vocabularios de draft revisados dieron 89 vs 90 y 82 vs 71 aciertos; el autor advierte que estas muestras pequenas no establecen paridad de precision ni constituyen una puntuacion completa de GSM8K.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 21,3 GB en disco; el autor indica que el tamano de fichero no predice el pico de memoria en ejecucion y recomienda reservar memoria extra para contexto, caches y asignaciones temporales.
- Hardware objetivo: Apple Silicon (macOS arm64) con memoria unificada suficiente; no se especifica el minimo exacto.
- GPUs NVIDIA: no soportadas por el formato MLX; el binario incluido es exclusivamente macOS arm64.
- Opciones de despliegue: MLX-LM (version compatible con Qwen4), binario Zig+Metal de sovereignLLM (chat interactivo o servidor HTTP OpenAI-compatible en puerto 8080). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill 360,63 tok/s y decode 84,54 tok/s en M6 segun el harness del autor; con MTP v2 hasta 110,1 tok/s en MATH. No hay datos para otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento M6 (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TJ-Mix3-Math-MLX | 35B totales / 3B activos (no verificado) | no disponible | 92/100 | Apache 2.0 | Hugging Face, MLX |
| MLX 4-bit comunitario (Qwen4-35B-A3B) | 35B totales / 3B activos (no verificado) | no disponible | 96/100 | Apache 2.0 (base) | Hugging Face, MLX |
| Qwen4-35B-A3B-OmniQ3-MLX (JGrhino) | 35B totales / 3B activos (no verificado) | no disponible | no disponible | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-FP8 (base) | 35B totales / 3B activos (no verificado) | no disponible | no disponible | Apache 2.0 | Hugging Face |

La variante TJ-Mix3-Math reduce el peso en ~33,5% frente a la cuantizacion 4-bit comunitaria (20,78 GB vs 31,24 GB) con mayor velocidad de prefill y decode, a costa de 4 aciertos menos en la muestra de 100 preguntas GSM8K.

## Limitaciones y advertencias

- Modelo experimental de evaluacion interna (M6), no un lanzamiento estable; los resultados son de muestras pequenas y no establecen paridad de precision.
- El pipeline de entrenamiento, los kernels y los assets de decodificacion especulativa propietarios de teamJupiter no se distribuyen.
- Solo generacion de texto; sin soporte declarado de vision, audio, tool calling ni agentes.
- Lista de idiomas no disponible; el comportamiento multilingue no esta documentado.
- No se ha verificado una generacion completa estandar con MLX-LM en esta release; el autor recomienda validar antes de usar en produccion.
- El tamano de fichero no predice el pico de memoria en ejecucion; requiere memoria unificada adicional para contexto y caches.
- Binario incluido exclusivamente para macOS arm64; no hay soporte para Linux ni NVIDIA.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las condiciones de Qwen4 deben respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/JGrhino/Qwen4-35B-A3B-TJ-Mix3-Math-MLX
- Release anterior OmniQ3-MLX: https://huggingface.co/JGrhino/Qwen4-35B-A3B-OmniQ3-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio sovereignLLM: https://github.com/companyjupiter/sovereignLLM
- Integridad SHA256: https://huggingface.co/JGrhino/Qwen4-35B-A3B-TJ-Mix3-Math-MLX/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/JGrhino/Qwen4-35B-A3B-TJ-Mix3-Math-MLX/blob/main/LICENSE
