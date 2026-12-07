# Mochgolf/Qwen4-35B-A3B-W4A16-AutoRound-G128-INT8PLE-BF16MTP-SGLang

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen, con 35.000 millones de parametros totales de los cuales aproximadamente 3.000 millones estan activos por token. Esta ficha concreta no es el modelo original, sino una exportacion experimental cuantizada creada por el usuario Mochgolf: aplica AutoRound W4A16 con grupo de 128 y empaquetado GPTQ a las proyecciones de los expertos, almacena las 128 tablas de embeddings PLE en INT8 con una escala por fila y mantiene los pesos MTP en BF16. El resultado es un checkpoint de 42,66 GiB distribuido en ocho shards de Safetensors.

El checkpoint esta disenado exclusivamente para servirse con una version fijada de SGLang y un plugin propio (QSA HiSparse), no para Transformers estandar ni para vLLM. Su interes practico es que permite ejecutar un modelo MoE de 35B con contexto de 262.144 tokens en dos RTX 4090, con decodificacion especulativa EAGLE y cache KV en FP8. Es, por tanto, material de evaluacion para infraestructura de inferencia, no un modelo de proposito general listo para produccion.

La relevancia de esta exportacion radica en que documenta con detalle una receta de cuantizacion y un perfil de servido reproducibles, incluyendo pruebas de humo con latencias medidas. No obstante, el autor no publica resultados de benchmarks de calidad, y el modelo base Qwen4-35B-A3B no aparece identificado con ficha publica verificable en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (ruta SGLang `Qwen4ExpForConditionalGeneration`), con atencion lineal y estado SSM/Mamba, MTP y embeddings PLE |
| Parametros totales | 29.080.658.067 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | aproximadamente 3.000 millones (segun la denominacion A3B del modelo base) |
| Longitud de contexto | 262.144 tokens (configurado en el perfil de servido) |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones) AutoRound con grupo 128 y empaquetado GPTQ en expertos; INT8 con escala por fila en embeddings PLE; BF16 en pesos MTP; KV cache FP8 E4M3 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (8 shards, 45.809.634.352 bytes / 42,66 GiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con componentes hibridos: el perfil de servido activa un backend de atencion lineal en Triton y parametros Mamba/SSM en float32, lo que indica capas de estado recurrente combinadas con atencion. El modelo incorpora prediccion multi-token (MTP) mediante un modulo especulativo EAGLE, y dispone de 128 tablas de embeddings PLE (probablemente "per-layer embeddings") que en esta exportacion se almacenan en INT8 con una unica escala por fila y se pueden descargar a memoria de host con `--ple-offload-embedding`.

El entrenamiento original del modelo base no se detalla en la informacion disponible: no se especifican numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es el proceso de cuantizacion: AutoRound 0.15.1 con una muestra de calibracion de `NeelNanda/pile-10k`, cuantizacion simetrica W4A16 de grupo 128 sobre las proyecciones de los expertos, y copia directa de los pesos MTP en BF16 desde la exportacion oficial. El tokenizer y el codigo del procesador se conservan sin cambios respecto al modelo base (commit `849378c8db0d`).

## Capacidades

- Generacion de texto autoregresiva con contexto largo: el perfil validado soporta 262.144 tokens y la prueba de humo procesa 128.345 tokens de entrada.
- Razonamiento y respuesta conversacional multi-turno, con parser de razonamiento `qwen3` configurado en el servidor.
- Function calling y tool calling automatico: parser `qwen3_coder`, validado con 2 de 2 casos y tres objetos JSON de argumentos correctos.
- Ejecucion de funciones Python locales cuyos resultados se incorporan a la respuesta final.
- Decodificacion especulativa EAGLE con borrador MTP, que acelera la generacion en el perfil de dos GPUs.
- Capacidades multimodales: la ruta `Qwen4ExpForConditionalGeneration` sugiere soporte de imagen y video, pero el autor indica explicitamente que imagen y video no estan cubiertos por las pruebas de release.
- Capacidades multilingues: no disponible.
- Modo thinking: no confirmado en la informacion disponible, aunque el parser de razonamiento qwen3 apunta a que el modelo base lo soporta.

## Casos de uso

- Evaluacion de infraestructura de inferencia: el checkpoint sirve para validar la pila SGLang mas QSA HiSparse con un modelo MoE cuantizado, comparando latencias y consumo de VRAM entre revisiones. Es su proposito declarado.
- Servicio de chat con contexto muy largo en hardware de consumo: con 262.144 tokens de ventana y KV cache FP8, permite resumir o consultar documentos de mas de 100.000 tokens en dos RTX 4090, como demuestra la prueba de 128K.
- Agentes con tool calling: el parser `qwen3_coder` y la validacion de function calling automatico lo hacen adecuado para prototipos de agentes que encadenan llamadas a funciones Python y APIs.
- Procesamiento por lotes de documentos largos: con `--max-running-requests 2` y chunked prefill de 2048, encaja en pipelines de extraccion o clasificacion sobre corpus extensos donde el throughput no es critico.
- Investigacion sobre cuantizacion: la receta AutoRound W4A16 G128 con PLE en INT8 y MTP en BF16 es un caso de estudio reproducible para medir el impacto de la cuantizacion mixta en calidad y velocidad.
- Despliegue interno de bajo presupuesto: al caber en dos GPUs consumer con un pico de 20.391 MiB por tarjeta, es viable para entornos de desarrollo y pruebas internas sin acceso a A100/H100.
- Pruebas de decodificacion especulativa: el par target+draft en el mismo directorio permite experimentar con EAGLE y medir la ganancia de tokens por segundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta pruebas de humo de servido:

| Prueba | Resultado |
|---|---|
| Texto HTTP con dos tarjetas, perfil indicado | 128.345 tokens de entrada renderizados, 834 tokens generados, parada natural, 12/12 filas sinteticas correctas |
| Latencia de streaming (misma peticion) | 9,29 s hasta el primer token visible; 163,31 tokens/s en decodificacion |
| Function calling automatico en entradas cortas | 2/2 casos; los tres objetos JSON de argumentos coinciden; funciones Python ejecutadas |
| Memoria por tarjeta (pico, NVML a 50 ms) | 20.391 MiB en cada RTX 4090 de 49.140 MiB |
| Prueba offline en una tarjeta (SGLang v0.5.22) | Recuperacion sintetica de 131.072 tokens completada con runtime anterior |

## Requisitos de hardware

- VRAM estimada: el perfil medido usa dos RTX 4090 con 49.140 MiB cada una y un pico de 20.391 MiB por tarjeta, con los embeddings PLE en memoria de host. El repo ocupa 42,66 GiB, por lo que la carga requiere al menos esa cantidad repartida entre dispositivos y host.
- GPUs recomendadas: dos RTX 4090 es la configuracion validada (`--tp-size 2`). No se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU consumer: si, en dos RTX 4090 con el perfil exacto del autor. Una sola tarjeta solo se valido en modo offline con una version anterior de SGLang.
- Opciones de despliegue: exclusivamente SGLang en el commit `582168dd7c38` con el plugin QSA HiSparse en el commit `ba5507a83934`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el autor advierte que Transformers estandar y vLLM no estan cubiertos.
- Dependencias fijadas: Torch 2.14.1, sglang-kernel 0.4.10, FlashInfer 0.7.2, Triton 3.8.0, Transformers 5.19.0, OpenAI SDK 2.8.0, driver NVIDIA 595.84.
- Latencia y throughput: 9,29 s de TTFT (incluye HTTP local y tokenizacion) y 163,31 tokens/s en decodificacion con decodificacion especulativa y cache de prefijos desactivada.
- Nota operativa: el primer arranque compila kernels CUDA y puede tardar; el launcher usa un timeout de 1200 s.

## Comparativa con modelos similares

No se dispone de datos verificables del modelo base Qwen4-35B-A3B ni de alternativas comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A modo estructural:

| Modelo | Parametros | Contexto | Licencia | Formato de despliegue |
|---|---|---|---|---|
| Esta exportacion (Qwen4-35B-A3B W4A16) | 29,08B totales, ~3B activos | 262.144 | Apache 2.0 | Safetensors + SGLang/QSA HiSparse |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos (segun nombre) | no disponible | Apache 2.0 | Safetensors |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint experimental: el propio autor lo etiqueta como experimental y solo valida un perfil de servido concreto; cualquier desviacion de versiones puede romper la carga.
- Sin benchmarks de calidad: no hay evidencia publicada de que la cuantizacion W4A16 G128 preserve el rendimiento del modelo base en tareas de razonamiento, codigo o matematicas.
- Cobertura de pruebas limitada: imagen, video, tool use a 128K, peticiones mas largas que la medida y runtimes alternativos quedan explicitamente fuera de las pruebas de release.
- Dependencia de codigo de terceros: requiere el plugin `qsa-hisparse` de un repositorio personal y un commit concreto de SGLang; el soporte a largo plazo no esta garantizado.
- Concurrencia muy baja: el perfil validado limita a 2 peticiones simultaneas (`--max-running-requests 2`), insuficiente para produccion con trafico real.
- Cache de prefijos desactivada (`--disable-radix-cache`), lo que penaliza cargas repetitivas con prompts compartidos.
- Idiomas no declarados: se desconoce el soporte multilingue real de esta exportacion.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser una cuantizacion de 4 bits, puede amplificar errores del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue practico exige hardware y software especificos que condicionan su viabilidad.
- El numero de parametros de safetensors (29,08B) no coincide con el nombre comercial (35B); conviene verificar la configuracion antes de dimensionar infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mochgolf/Qwen4-35B-A3B-W4A16-AutoRound-G128-INT8PLE-BF16MTP-SGLang
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Commit de SGLang requerido: https://github.com/sgl-project/sglang/commit/582168dd7c3821198c92766f0319b9e1c8c17bd3
- Plugin QSA HiSparse: https://github.com/mochgolf/qsa-hisparse/commit/ba5507a8393423c16597a41dd9c92bffef1e18a1
- Instrucciones del launcher: https://github.com/mochgolf/qsa-hisparse/tree/ba5507a8393423c16597a41dd9c92bffef1e18a1
- Dataset de calibracion: https://huggingface.co/datasets/NeelNanda/pile-10k
