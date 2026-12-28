# alesha-pro/Looped-Qwen3.8-Flash-Next

## Resumen

Looped-Qwen3.8-Flash-Next es un adaptador de profundidad recurrente publicado por el usuario alesha-pro sobre el modelo base Qwen/Qwen3.8-Flash-Next, un transformer MoE de 125B parametros totales con 6B activos y 51,2B de parametros PLE (embeddings posicionales/locales, segun la nomenclatura del autor). El adaptador anade un bucle de capas recurrente que permite ejecutar pasadas adicionales sobre las mismas capas del modelo congelado, de modo que la profundidad efectiva pasa de 32 a 64 capas con dos pasadas (T=2) y puede conmutarse en tiempo de ejecucion entre T=1, T=2 y T=3.

La relevancia practica del proyecto radica en su coste: el overlay pesa 268 MB en FP32 (70,2M de parametros, el 0,056% del modelo base) y no modifica ni un solo peso del checkpoint original, por lo que puede activarse y desactivarse con una bandera del motor de inferencia. Se distribuye junto al motor Tundra v0.1.0, un servidor de inferencia orientado a GPUs Ampere que carga el adaptador directamente desde safetensors.

El modelo esta pensado para despliegues en GPU de consumo (24 GB) combinando cuantizaciones GGUF IQ3_S con decodificacion especulativa DFlash2, y para despliegues de centro de datos en FP8 con vLLM 0.34+.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con adaptador de profundidad recurrente (looped transformer, recurrent depth) sobre Qwen3.8-Flash-Next |
| Parametros totales | 125B en el modelo base; adaptador de 70,2M (268 MB en FP32) |
| Parametros activos | 6B en el modelo base (MoE 125B-A6B), mas 51,2B de parametros PLE |
| Longitud de contexto | 8192 tokens por defecto en el perfil de Tundra; ampliable con `--max-context` (ejemplo documentado: 32768); evaluacion realizada a 64k |
| Tipos de cuantizacion | GGUF IQ3_S, IQ2_XS, IQ3_XXS, Q2_0 (kit GSQ-RCO); UD-IQ4_XS de Unsloth; FP8 en el modelo base |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (ckpt_final.safetensors + ckpt_final.json) para el adaptador; GGUF y FP8 para los pesos base |

## Arquitectura y entrenamiento

El adaptador implementa una arquitectura de profundidad recurrente: en lugar de apilar mas capas, el modelo reaplica el mismo bloque de capas del transformer base un numero configurable de veces. Con T=1 se obtiene el modelo original; con T=2 se ejecutan 64 capas efectivas; con T=3, 96. El adaptador es un overlay de 70,2M de parametros que se inyecta sobre el modelo congelado mediante la bandera `--looped-adapter` del motor Tundra, sin reescribir los shards ISTA-DASLab del checkpoint original. El autor lo describe como el primer adaptador publico de profundidad recurrente entrenado sobre Qwen3.8-Flash-Next.

El kit asociado incluye un vector de proyeccion de rechazo (`Huihui-Qwen3.8-Flash-Next-refusal-direction-r.gguf`, 480 KB) que la version abliterada aplica en tiempo de ejecucion como proyeccion ortogonal por capa, `h -= s (h·r) r`, tras las capas 1 a 47 con s=1,0. El motor Tundra v0.1.0 es un servidor de inferencia con backend CUDA 12.8 optimizado para sm_86 (Ampere) e incluye decodificacion especulativa DFlash2 y soporte de cuantizaciones GSQ-RCO. Los detalles sobre el dataset de entrenamiento del adaptador, el numero de tokens y la composicion de los datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva y razonamiento de varios pasos, con profundidad de calculo ajustable por peticion (`loop_passes`: 1 para modo directo, 2 por defecto con el adaptador).
- Generacion y comprension de codigo, con resultados reportados en LiveCodeBench v6.
- Capacidades multimodales: el kit incluye un proyector de vision (`mmproj-Qwen3.8-Flash-Next-BF16.gguf`), por lo que el modelo base acepta entrada de imagen.
- Servidor compatible con la API OpenAI (`/v1`) a traves de `tundra serve`, lo que permite tool calling y function calling en la medida en que los soporte el modelo base (no detallado en la informacion disponible).
- Variante abliterada disponible: el vector de rechazo se puede activar o desactivar en tiempo de ejecucion sin tocar los pesos.
- Contexto ampliable hasta 64k tokens en el despliegue de centro de datos; 8k por defecto en GPU de consumo, ampliable con `--max-context`.
- Conmutacion de profundidad en caliente del modelo, sin recargar pesos.

## Casos de uso

- Razonamiento complejo en GPU de consumo: usar T=2 (64 capas efectivas) sobre un unico RTX 3090 de 24 GB con cuantizacion IQ3_S y decodificacion especulativa DFlash2 para elevar la calidad del modelo base sin adquirir hardware de centro de datos.
- Despliegue de centro de datos en FP8: servir el modelo base FP8 con vLLM 0.34+ sobre H200 para inferencia de codigo a 64k de contexto, donde el autor reporta 85,7% en LiveCodeBench v6 con un 34,2% menos de tokens.
- Asistentes de programacion en entornos de integracion continua: el servidor expone `/v1`, de modo que un pipeline puede invocar al modelo para revision de codigo o generacion de tests, conmutando a T=1 en tareas rapidas para reducir latencia.
- Investigacion sobre profundidad recurrente: el adaptador permite experimentar con T=1, 2 y 3 sobre un modelo congelado de 125B sin reentrenarlo, aislando el efecto del bucle en la calidad de generacion.
- Evaluacion comparativa con y sin alineacion: la variante abliterada con `--cvec` permite medir el impacto de la proyeccion de rechazo en tareas sensibles manteniendo el mismo checkpoint.
- Procesamiento multimodal local: combinando el proyector de vision y el adaptador en un unico servidor Tundra, se pueden describir imagenes y razonar sobre ellas en hardware de 24 GB.
- Despliegue de bajo coste con cuantizacion agresiva: las variantes IQ2_XS y Q2_0 permiten ejecutar el modelo en configuraciones de VRAM muy limitada sacrificando precision, util en prototipado rural.

## Benchmarks y rendimiento

| Benchmark / metrica | Resultado | Condiciones |
|---|---|---|
| LiveCodeBench v6 | 85,7% | Evaluacion a 64k de contexto sobre el modelo base |
| Reduccion de tokens | -34,2% | Respecto a la linea base sin decodificacion especulativa |
| Throughput DFlash2 | 92,1 tok/s | RTX 3090, cuantizacion UD-IQ4_XS |
| Acierto DFlash2 | 88,5% | RTX 3090, cuantizacion UD-IQ4_XS |
| Eval emparejada a 64k | Reportada en el repositorio del autor; cifras concretas no disponibles | T=2 con adaptador |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: con cuantizacion IQ3_S de 125B-A6B (activos 6B) se necesita un componente de ~24 GB de GPU mas RAM del sistema para offloading parcial, segun el propio autor del kit; la variante UD-IQ4_XS se uso en un RTX 3090 de 24 GB.
- GPU recomendadas: RTX 3090 (medicion principal del autor), RTX A6000 (misma arquitectura sm_86); H200 para el despliegue FP8 con vLLM 0.34+.
- Compatibilidad con GPU de consumo: si, el flujo documentado por el autor esta orientado a 24 GB de VRAM; no se documentan pruebas en tarjetas de 12-16 GB.
- Sistema operativo y software: Tundra v0.1.0 `flash_next` solo esta compilado para Linux x86_64 (Ubuntu 22.04+, glibc 2.34+, CUDA 12.8, Python 3.10+). En Windows 10/11 es necesario compilar desde fuentes con `-DSTRATA_GEOMETRY=flash_next`.
- Opciones de despliegue: Tundra v0.1.0 (recomendado, con `--looped-adapter` y `--cvec`), vLLM 0.34+ para FP8 en centro de datos; el adaptador no se carga en llama.cpp u Ollama segun la informacion disponible.
- Latencia y throughput: 92,1 tok/s con DFlash2 en RTX 3090 segun el autor. Latencia por token no desglosada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen3.8-Flash-Next | 125B totales, 6B activos + adaptador 70,2M | 8k por defecto, hasta 64k | 85,7% LiveCodeBench v6, 92,1 tok/s en RTX 3090 | MIT | HF + repo Tundra |
| Qwen3.8-Flash-Next (base) | 125B totales, 6B activos + 51,2B PLE | 64k (despliegue datacenter) | Base de referencia del evalu | No disponible | Qwen/Qwen3.8-Flash-Next en HF |
| Qwen3.8-Flash-Next-FP8 | 125B totales, 6B activos | 64k | Inferencia FP8 con vLLM 0.34+ | No disponible | Qwen/Qwen3.8-Flash-Next-FP8 |
| Qwen3.8-Flash-Next-abliterated-GSQ-RCO-Strata-GGUF | 125B totales, 6B activos | 8k por defecto | Cuantizaciones IQ3_S/IQ2_XS/Q2_0 + proyector de vision | MIT | HF |
| Youssofal/Qwen3.8-Flash-Next-MTPLX-Optimized-Speed | 125B totales, 6B activos | 64k | Optimizado para velocidad en datacenter | No disponible | HF |

La informacion disponible no describe modelos de profundidad recurrente comparables de otros autores.

## Limitaciones y advertencias

- Sesgos y alineacion: la variante abliterada elimina la proyeccion de rechazo por diseno, por lo que puede producir contenido que el modelo base filtraria. Es responsabilidad del operador aplicar sus propias salvaguardas.
- Riesgo de alucinacion: no se aportan mediciones de tasas de alucinacion ni de calibracion; el efecto del bucle recurrente sobre la veracidad no esta documentado.
- Idioma: no se declaran idiomas soportados. Sin embargo, debe verificarse la calidad en castellano antes de un despliegue en produccion.
- Contexto por defecto limitado a 8192 tokens en GPU de consumo; ampliarlo con `--max-context` no esta validado por el autor para todos los valores.
- Licencia MIT: permisiva, sin restricciones de uso comercial explicitas. No obstante, los pesos base de Qwen tienen su propia licencia, que debe revisarse por separado.
- Plataforma: Tundra v0.1.0 `flash_next` requiere Linux x86_64 y CUDA 12.8; no hay binario Windows publicado en v0.1.0.
- Estado experimental: el repositorio tiene 0 descargas en el momento de la consulta; el adaptador debe considerarse experimental y validarse antes de un uso en produccion.
- El adaptador no se puede activar en motores distintos de Tundra segun la documentacion disponible.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio Tundra: https://github.com/alesha-pro/Tundra
- Release Tundra v0.1.0: https://github.com/alesha-pro/Tundra/releases/tag/v0.1.0
- Kit uncensored GSQ-RCO GGUF: https://huggingface.co/alesha-pro/Qwen3.8-Flash-Next-abliterated-GSQ-RCO-Strata-GGUF
- Modelo base FP8: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Modelo base GGUF de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Variante optimizada para velocidad en datacenter: https://huggingface.co/Youssofal/Qwen3.8-Flash-Next-MTPLX-Optimized-Speed
