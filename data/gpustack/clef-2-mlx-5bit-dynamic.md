# gpustack/Clef-2-MLX-5bit-dynamic

## Resumen
Clef-2-MLX-5bit-dynamic es una cuantizacion de precision mixta nativa para MLX del modelo Cloudflare/clef-2, creada por gpustack para ejecucion en Apple Silicon. Se trata de un modelo multimodal de tipo image-text-to-text, con arquitectura `qwen4_moe` segun las etiquetas del repositorio, orientado a inferencia de decision no autoregresiva (SystemOne) mas que a generacion de texto convencional.

La cuantizacion aplica empaquetado afin MLX con `group_size = 64` y metodo `rtn`, combinando capas en 5 bits y 8 bits segun el modulo, mientras preserva en BF16 la torre de vision y la cabeza de decision `joint_head.safetensors`. El resultado ocupa aproximadamente 37,59 GiB en 33 shards, con un tamano de repositorio de 40,4 GB, y esta pensado para usarse con el motor de inferencia Genie de gpustack.

Su relevancia es acotada pero especifica: ofrece un checkpoint cuantizado para Mac con Apple Silicon que conserva intacta la parte de vision y la cabeza de decision, algo relevante si se quiere ejecutar el modelo base en hardware de consumo con memoria unificada sin degradar los componentes criticos para la tarea de decision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4_moe` (según etiquetas); multimodal image-text-to-text con torre de vision y cabeza de decision `JointSchemaHead` |
| Parametros totales | No disponible (el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 5-bit dinamico mixto (`q5-dynamic`), empaquetado afin MLX `group_size = 64`, metodo `rtn`; modulos selectos en 8-bit (`Q8G64`); torre de vision, normas, routers MoE y `joint_head` en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 33 shards, cabeceras alineadas a 64 bytes) |

## Arquitectura y entrenamiento
El checkpoint deriva de Cloudflare/clef-2 y conserva su arquitectura `qwen4_moe`, etiquetada como multimodal y de tipo decision-model / SystemOne. La cuantizacion es de precision mixta dinamica: las proyecciones del backbone se cuantizan en 5 bits con `group_size = 64`, mientras que un conjunto de 526 overrides de modulo —entre ellos `lm_head`, `embed_tokens`, `input_mix_weight_down`, `input_mix_weight_up`, `in_proj_a` e `in_proj_b`— se mantienen en 8 bits (`Q8G64`).

Los componentes sensibles se preservan en BF16: la torre de vision (`vision_tower.*`), las normas, los routers MoE (`mlp.gate`), `A_log`, `dt_bias`, `conv1d` y la cabeza de decision `joint_head.safetensors` (`JointSchemaHead`, unos 208,25 MiB). El empaquetado usa safetensors con cabeceras alineadas a 64 bytes y sin claves de relleno virtual, con overrides de precision por modulo definidos en `config.json`. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades
- Inferencia de decision no autoregresiva mediante el endpoint `POST /v1/systemone`, con entrada de estado (`state`) y preguntas tipadas (por ejemplo, `type: noul`).
- Procesamiento multimodal image-text-to-text, con torre de vision preservada en BF16.
- Razonamiento estructurado orientado a decisiones y esquemas (`JointSchemaHead`).
- Ejecucion nativa en Apple Silicon mediante kernels Metal / Metal 4 a traves de Genie.
- Cache de prefijo coherente de 4 pistas y dimensionado automatico del contexto UMA en Genie.
- Generacion de texto conversacional segun la etiqueta `conversational` del repositorio.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso
- Sistemas de decision automatizada en local: el modelo evalua un estado JSON y responde preguntas tipadas mediante `/v1/systemone`, lo que permite integrar logica de decision en aplicaciones sin depender de la nube.
- Enrutamiento y clasificacion de entradas multimodales: al conservar la torre de vision en BF16, puede recibir imagenes y texto y emitir decisiones estructuradas para pipelines de moderacion o triaje.
- Prototipado en Mac con Apple Silicon: el checkpoint cuantizado a 5 bits cabe en memoria unificada de equipos de gama alta, lo que facilita probar el modelo base sin GPU dedicada.
- Agentes locales con verificacion de estado: el endpoint de decision permite consultar condiciones (`is_ready`, etc.) antes de ejecutar acciones en un flujo automatizado.
- Investigacion sobre cuantizacion mixta: sirve como referencia reproducible de un esquema `q5-dynamic` con overrides por modulo y preservacion selectiva en BF16.
- Despliegue de servicio local con Genie: `genie serve` o `genie start` exponen el modelo en `127.0.0.1:8000` con gestion de proceso, logs y parada, adecuado para entornos de desarrollo en macOS.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Almacenamiento: unos 37,59 GiB de pesos en 33 shards; repositorio de 40,4 GB.
- Memoria: el checkpoint esta disenado para memoria unificada de Apple Silicon; no se especifica VRAM ni RAM minima exacta.
- GPU: exclusivamente Apple Silicon (Mac con macOS 14.0+ compatible, macOS 26.0+ recomendado); no hay soporte indicado para GPU NVIDIA.
- No cabe en GPU de consumo NVIDIA segun la informacion disponible; el formato es MLX y no GGUF.
- Despliegue: motor Genie (`npm install -g --ignore-scripts @gpustack/genie`), con `genie serve`, `genie start`, `genie ps`, `genie logs -f` y `genie stop`. Requiere Node.js 18+.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpustack/Clef-2-MLX-5bit-dynamic | No disponible | No disponible | MLX safetensors 5-bit dinamico | Apache 2.0 | Hugging Face (0 descargas) |
| Cloudflare/clef-2 (base) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con modelos alternativos concretos de la misma categoria; la unica comparacion directa posible es con el modelo base Cloudflare/clef-2, del que este checkpoint es una cuantizacion.

## Limitaciones y advertencias
- El recuento de parametros del repositorio no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- El modelo esta orientado a inferencia de decision no autoregresiva; su uso como generador de texto general no esta documentado.
- La cuantizacion a 5 bits puede degradar la precision respecto al modelo base en tareas sensibles; los modulos criticos se preservan en BF16 precisamente para mitigarlo.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Cloudflare/clef-2.
- Requiere hardware Apple Silicon y el motor Genie; no es portable a entornos CUDA sin reconversion.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/gpustack/Clef-2-MLX-5bit-dynamic
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Motor Genie: https://github.com/gpustack/genie
