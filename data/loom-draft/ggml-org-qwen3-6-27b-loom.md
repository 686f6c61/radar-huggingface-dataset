# loom-draft/ggml-org-Qwen3.6-27B-loom

## Resumen

Este repositorio no contiene un modelo entrenado, sino un paquete de despliegue Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `ggml-org/Qwen3.6-27B-GGUF`, en su cuantizacion Q4_K_M. El autor, `loom-draft`, empaqueta el modelo base Qwen3.6-27B de 27.000 millones de parametros para ejecutarlo sobre la pila de runtime Loom de ROCm/hrx-system, orientada a GPUs AMD y, en concreto, a los runners Strix Halo (APU con memoria unificada).

La relevancia del paquete es de infraestructura, no de modelado: ofrece una ruta de inferencia alternativa a llama.cpp en hardware AMD, con un benchmark propio frente a `llamacpp-rocm/b1412` sobre el mismo GGUF y las mismas prompts. Segun esas mediciones, Loom iguala el decode de llama.cpp (11,5 tok/s en prompt corto, 11,3 tok/s a 2k de contexto) y mejora el prefill entre un 19 % y un 46 % en documentos de 1k a 16k tokens, aunque pierde un 4 % en decode a 32k y un 9 % en prefill a 32k.

Se trata de un runtime en estado de borrador: los programas se generaron contra una revision concreta de `hrx-system` y no los sirven todavia las versiones publicadas de `hrx-loom` 0.3.0 ni Lemonade, por lo que exige compilar `loom-serve` desde el mismo commit de `loom-port`. El repositorio tiene un tamano de 0,0 GB y 41 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base Qwen3.6-27B; el paquete solo aporta kernels y runtime) |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Modelo base | ggml-org/Qwen3.6-27B-GGUF |
| Pipeline declarado | image-text-to-text (en Loom la entrada de imagen no esta soportada) |
| Concurrencia | 1 peticion concurrente |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no define arquitectura ni entrenamiento propios: envuelve el GGUF `Qwen3.6-27B-Q4_K_M.gguf` de `ggml-org` sin modificarlo y genera, mediante `loom-port` (commit `85a695125d`), un conjunto de programas `.loom` con kernels compilados para el runtime `hrx-system` (commit `cffb8e5e85`). La generacion se hizo con el generador solo, sin LLM en el bucle, segun indica la model card.

El detalle tecnico diferencial esta en el runtime: `loom-serve` expone un servidor compatible con la API de chat de OpenAI, con opciones de espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`, que consume CPU mientras hay trabajo en vuelo) y de reserva fija del pool de memoria (`--pool_backing=fixed`, que compromete el pool por adelantado en lugar de crecer de forma elastica). No hay decodificacion especulativa activa: el paquete no usa todavia el drafter `dflash` clasificado, y las filas de speculative decoding figuran como no aplicables.

## Capacidades

- Generacion de texto y chat multi-turno a traves de `/v1/chat/completions` con esquema OpenAI.
- Contexto de hasta 40.960 tokens por peticion, con una sola peticion concurrente.
- Salida limitada a 4.096 tokens por defecto en el preset.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Esfuerzo de razonamiento: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no aplicable.
- Muestreo: no determinado.
- Decodificacion especulativa: no aplicable en esta version.
- Capacidades multilingues: no disponibles en la informacion del repositorio.

## Casos de uso

- Inferencia local en APUs AMD Strix Halo: el paquete esta calibrado para runners DevLab Dispatch con limite de 85 W, donde entrega 11,5 tok/s de decode en prompt corto y 509,1 tok/s de prefill en documentos de 1k tokens, lo que permite usar un modelo de 27B en memoria unificada sin GPU discreta.
- Procesamiento de documentos largos: el prefill de 473,7 tok/s a 8k y 416,5 tok/s a 16k, con contexto de 40.960 tokens, lo hace adecuado para resumir o extraer informacion de contratos, informes o expedientes que caben en una sola ventana.
- Sustitucion de llama.cpp en pipelines ROCm existentes: al servir el mismo GGUF con la misma API OpenAI, se puede cambiar de motor sin tocar el cliente y ganar hasta un 46 % en prefill a 1k y un 41 % a 2k.
- Experimentacion con el ecosistema Loom: util para desarrolladores que quieran validar `loom-port`, `loom-fetch` y `loom-serve` con un modelo de referencia antes de portar otros checkpoints.
- Evaluacion comparativa de motores en AMD: el paquete incluye datos de roofline sin calcular y metodologia documentada (mediana de 3 sesiones, comparacion contra ROCm y Vulkan), lo que sirve de base para reproducir benchmarks de inferencia en hardware AMD.
- Despliegue en Lemonade: la ruta documentada `lemonade pull loom-draft/ggml-org-Qwen3.6-27B-loom` integra el paquete en un servidor local con interfaz unificada, aunque con la advertencia de que las versiones publicadas aun no pueden servirlo.
- Chat interactivo de un solo usuario: con concurrencia de 1 peticion y 4.096 tokens de salida, encaja en escenarios de asistente personal o pruebas de concepto, no en servicios multi-cliente.

## Benchmarks y rendimiento

Mediciones del autor sobre AMD DevLab Dispatch Strix Halo (runner X2-LA03-S03-D07, limite de 85 W, Linux), comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF y las mismas prompts. Valores en tokens por segundo; margen calculado como (Loom / mejor llama.cpp - 1) x 100.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 11,5 | +1 % |
| Decode, contexto 2k | 11,3 | +0 % |
| Decode, contexto 32k | 9,7 | -4 % |
| Prefill, documento 1k | 509,1 | +46 % |
| Prefill, documento 2k | 507,5 | +41 % |
| Prefill, documento 8k | 473,7 | +30 % |
| Prefill, documento 16k | 416,5 | +19 % |
| Prefill, documento 32k | 294,5 | -9 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia declarada: mediana de 3 sesiones (cada sesion, mediana de sus muestras; 4 muestras para decode_2k y una para el resto); sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen dentro de +-3 % considerado empate; roofline no calculada. Los datos brutos y las fuentes de medicion estan en `info.json` del repositorio.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint es Q4_K_M de un modelo de 27B, por lo que el peso ronda los 16-17 GB, cantidad que debe caber en la memoria unificada del Strix Halo junto con el pool fijo que reserva `--pool_backing=fixed` y la cache KV para hasta 40.960 tokens.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), validado en runners AMD DevLab Dispatch a 85 W.
- GPU discreta: no hay datos para A100, H100 ni RTX 4090; el runtime es ROCm/hrx-system y el paquete esta orientado a AMD.
- Cabe en GPU de consumo: si, en el sentido de que Strix Halo es hardware de consumo con memoria unificada; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port` mientras no haya release de `hrx-loom` con esa revision), `loom-fetch` para descarga, y Lemonade como cliente (con la limitacion de version indicada). No se documenta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: 11,5 tok/s de decode en prompt corto, 9,7 tok/s a 32k de contexto, y entre 294,5 y 509,1 tok/s de prefill segun longitud del documento.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Aspecto | Este paquete (Qwen3.6-27B Q4_K_M en Loom) | ggml-org/Qwen3.6-27B-GGUF en llama.cpp ROCm | ggml-org/Qwen3.6-27B-GGUF en llama.cpp Vulkan |
|---|---|---|---|
| Parametros | 27B | 27B | 27B |
| Contexto | 40.960 tokens por peticion | 65.536 configurado en el benchmark (`-c 65536`) | 65.536 configurado en el benchmark |
| Decode, prompt corto | 11,5 tok/s | referencia (+-3 % de empate) | referencia |
| Prefill 1k | 509,1 tok/s (+46 %) | referencia | referencia |
| Licencia | MIT | MIT (heredada) | MIT (heredada) |
| Formato | `.loom` + `model.json` sobre GGUF | GGUF | GGUF |
| Madurez | Borrador, requiere build propio | Release estable | Release estable |

No se dispone de datos de comparacion frente a otros modelos de 27B en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra `hrx-system` `cffb8e5e85` y `hrx-loom` 0.3.0 ni Lemonade pueden servirlos; es obligatorio compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Sin evidencia de correccion: las cuatro puertas de calidad (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la model card, por lo que no hay validacion publicada frente a la implementacion de referencia de llama.cpp.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens por defecto: no apto para servicios multi-cliente sin cambios en el preset.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream la tenga y el pipeline declarado sea image-text-to-text.
- Tool calling, modo thinking y muestreo sin determinar: no deben asumirse en produccion.
- Decodificacion especulativa no aplicable en esta version, lo que limita el techo de decode.
- Roofline no calculada, de modo que no hay margen teorico documentado frente al limite de ancho de banda.
- El paquete no incluye informacion sobre sesgos, idiomas o riesgos de alucinacion del modelo base; esas advertencias deben consultarse en la ficha de Qwen3.6-27B.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del checkpoint base y de las dependencias de ROCm/hrx-system.
- Tamano del repositorio de 0,0 GB y 41 descargas: los pesos se descargan del repositorio base, no estan alojados aqui.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen3.6-27B-loom
- Modelo base (GGUF): https://huggingface.co/ggml-org/Qwen3.6-27B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark (DevLab Dispatch run 50561239334): https://github.com/loom-fun/loom-port/actions/runs/50561239334
- Datos brutos de rendimiento: `info.json` en el repositorio
