# loom-draft/bartowski-Qwen2.5-1.5B-Instruct-loom

## Resumen

`loom-draft/bartowski-Qwen2.5-1.5B-Instruct-loom` es un paquete de despliegue para el runtime AMD Loom (proyecto `hrx-system` de ROCm) que empaqueta el checkpoint GGUF `Qwen2.5-1.5B-Instruct-Q4_K_M.gguf` de bartowski, sin modificar los pesos del modelo. Lo publica el usuario `loom-draft` y su proposito no es ofrecer un modelo nuevo, sino un formato ejecutable (`.loom` y una tarjeta `model.json`) generado con la herramienta `loom-port` para GPUs AMD concretas: Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).

El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer denso de 1.500 millones de parametros de la familia Qwen2.5 de Alibaba, ajustado para instrucciones y con una ventana de contexto nativa de 32.768 tokens (ampliable a 131.072 en la familia Qwen2.5). La relevancia de esta ficha es doble: por un lado documenta un modelo pequeno y ligero util para inferencia local; por otro, ilustra un ecosistema emergente de empaquetado de GGUF para hardware AMD via ROCm, con mediciones de rendimiento frente a llama.cpp ROCm.

El estado del paquete es experimental: la model card lo marca explicitamente como "draft runtime", generado contra una revision concreta de `hrx-system` (`4804a0259e`) con backports de `loom-port`, y advierte de que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde ese commit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5, decoder-only) |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (nativo en Qwen2.5; la familia soporta hasta 131.072 con RoPE scaling) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete); el GGUF base de bartowski ofrece otras cuantizaciones |
| Idiomas soportados | no disponible en la informacion proporcionada (Qwen2.5 declara soporte multilingue amplio, pero la ficha no lo detalla) |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` para el runtime Loom |
| Modelo base | bartowski/Qwen2.5-1.5B-Instruct-GGUF |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 16 GB (RX 9070 XT, RX 9070) |
| Runtime | hrx-loom 0.3.0 / loom-serve (build desde loom-port `40c6eb6cf9`) |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen2.5-1.5B-Instruct, es un transformer decoder-only denso de 1.500 millones de parametros con atencion por causalidad estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings atados. Pertenece a la generacion Qwen2.5 de Alibaba, entrenada sobre un corpus de varios billones de tokens (la familia Qwen2.5 declara hasta 18 billones de tokens en el modelo de 72B; para el 1.5B la cifra exacta no esta disponible en la informacion proporcionada) y posteriormente ajustada con tecnicas de alineacion tipo RLHF/DPO para seguir instrucciones. No se dispone en esta ficha de detalles adicionales sobre la composicion del dataset ni sobre innovaciones tecnicas especificas del checkpoint.

La capa que anade este paquete es el runtime Loom: `loom-port` traduce el GGUF a programas `.loom` y una tarjeta `model.json`, con presets de memoria para cada GPU objetivo (`chat` para Strix Halo, `chat-16gb` para gfx1201). El servidor `loom-serve` expone una API compatible con OpenAI (`/v1/chat/completions`) y permite ajustar el comportamiento de memoria mediante parametros como `--pool_backing=fixed`, `--memory_bytes`, `--state_slab_bytes` y `--weight_slab_bytes`, ademas de `completion_spin_ns` para espera activa de finalizaciones de GPU. El paquete no incluye cabecera MTP ni drafter de decodificacion especulativa para este modelo.

## Capacidades

- Generacion de texto en modo chat e instrucciones, con plantilla de chat de Qwen2.5-Instruct.
- Razonamiento basico y respuesta a preguntas en un modelo de 1.5B, adecuado para tareas acotadas.
- Generacion de codigo y matematicas a nivel basico-intermedio, limitado por el tamano del modelo.
- Soporte multilingue heredado de Qwen2.5 (la lista concreta de idiomas no esta disponible en esta ficha).
- Servido mediante API compatible con OpenAI (`/v1/chat/completions`), lo que facilita integracion con clientes existentes.
- Ejecucion local en GPU AMD via ROCm/Loom, sin dependencia de CUDA.
- No dispone de vision, audio, tool calling nativo documentado ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Asistente local de bajo consumo en un Ryzen AI Max+ 395: el modelo cabe holgadamente en la memoria unificada del SoC y Loom reporta 157,9 tok/s de decodificacion en prompt corto, lo que permite un chatbot interactivo en el propio equipo sin GPU dedicada.
- Clasificacion y etiquetado de texto por lotes: con 1.5B parametros y Q4_K_M, se pueden procesar miles de documentos en una RX 9070 XT de 16 GB usando el preset `chat-16gb`, con prefill de miles de tokens por segundo.
- Generacion de respuestas en un pipeline RAG ligero: la ventana de 32k tokens permite incluir varios fragmentos recuperados como contexto, aunque el modelo puede degradar en contextos muy largos a 1.5B.
- Prototipado de agentes y automatizacion de tareas simples: al exponer una API compatible con OpenAI, se puede conectar a frameworks de orquestacion para tareas de extraccion, resumen o reformateo.
- Servidor de desarrollo para aplicaciones que luego escalaran a modelos mayores: el mismo endpoint `/v1/chat/completions` permite sustituir el modelo por uno mayor sin cambiar el codigo cliente.
- Evaluacion de rendimiento y portabilidad en hardware AMD: el paquete incluye mediciones frente a llama.cpp ROCm, por lo que sirve como banco de pruebas para comparar runtimes en Strix Halo y gfx1201.
- Educacion y experimentacion con cuantizacion GGUF en ROCm: permite estudiar el flujo `loom-port` -> `.loom` -> `loom-serve` con un modelo pequeno y licencia MIT.

## Benchmarks y rendimiento

La model card no incluye benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Si incluye mediciones de throughput del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1408` en Strix Halo (gfx1151), a 85 W de limite de potencia, con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 157,9 | -1 % |
| Decode tok/s, contexto 2k | 142,7 | -5 % |
| Decode tok/s, contexto 32k | 72,0 | -21 % |
| Prefill tok/s, documento 1k | 3887,4 | -33 % |
| Prefill tok/s, documento 2k | 2943,6 | -45 % |
| Prefill tok/s, documento 8k | 1326,3 | -70 % |
| Prefill tok/s, documento 16k | 726,2 | -81 % |
| Prefill tok/s, documento 32k | 379,2 | -86 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia resumida: comparacion contra llama.cpp ROCm con `-ngl 99 -cram 0 -c 65536 -np 1`, sin barrido de ajuste en ninguno de los dos motores, mediana de 6 sesiones, medicion el 2026-12-15 en runners AMD DevLab Dispatch Strix Halo. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Los datos de la seccion de Radeon gfx1201 16 GB aparecen truncados en la model card y no estan disponibles en esta ficha.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M de 1.5B ocupa aproximadamente 1 GB de pesos; el preset `chat-16gb` de Loom configura un presupuesto de memoria de 15.000.000.000 bytes (unos 14 GB) para la RX 9070 XT / RX 9070, con slabs de estado de 4 MiB y de pesos de 64 MiB.
- GPUs objetivo declaradas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada) y AMD Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- Cabe en GPU de consumo: si, en las Radeon gfx1201 citadas; el modelo es lo bastante pequeno para caber en GPUs de 8 GB o menos, aunque los presets publicados solo cubren los dos perfiles AMD mencionados.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde loom-port `40c6eb6cf9`), Lemonade (`lemonade pull loom-draft/bartowski-Qwen2.5-1.5B-Instruct-loom`, con la advertencia de que las versiones publicadas todavia no sirven estos programas), y como alternativa el GGUF base con llama.cpp ROCm o Vulkan.
- Latencia y throughput: en Strix Halo, 157,9 tok/s de decodificacion en prompt corto y 3887,4 tok/s de prefill con documento de 1k tokens; el rendimiento cae a 72,0 tok/s de decode y 379,2 tok/s de prefill con contexto de 32k.
- Nota de compilacion: hasta que una release de hrx-loom incluya la revision `4804a0259e`, hay que compilar `loom-serve` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de loom-port.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (bartowski GGUF) | 1.5B | 32k nativo | MIT (familia Qwen2.5) | GGUF en Hugging Face, ampliamente soportado por llama.cpp, Ollama y vLLM |
| Qwen2.5-1.5B-Instruct-loom (este paquete) | 1.5B | 32k nativo | MIT | `.loom` + `model.json`, solo runtime Loom en GPUs AMD gfx1151 / gfx1201 |
| Llama 3.2 1B Instruct | 1.23B | 128k | Llama 3.2 Community License | safetensors y GGUF; soporte amplio en llama.cpp y Ollama |
| Gemma 3 1B | 1B | 32k | Gemma Terms of Use | safetensors y GGUF; soporte en llama.cpp y Ollama |

La diferencia clave de este paquete no es el modelo (identico al GGUF base de bartowski) sino el runtime: ofrece un camino de despliegue especifico para ROCm/Loom con mediciones propias, a cambio de una disponibilidad mucho mas restringida y de un estado experimental.

## Limitaciones y advertencias

- Estado experimental: la model card lo etiqueta como "draft runtime"; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo sin compilar `loom-serve` desde un commit concreto de loom-port.
- Dependencia de hardware muy especifica: los presets incluidos solo cubren Strix Halo (gfx1151) y Radeon gfx1201 de 16 GB; no hay garantia de funcionamiento en otras GPUs AMD ni en NVIDIA.
- Tamano reducido: con 1.5B parametros y cuantizacion Q4_K_M, el riesgo de alucinacion es alto en tareas de conocimiento factual, matematicas complejas y razonamiento multi-paso.
- Contexto largo degradado: aunque la ventana nativa es de 32k tokens, el rendimiento cae notablemente a 32k (72 tok/s de decode, 379 tok/s de prefill) y la calidad del modelo a 1.5B se resiente con contextos muy extensos.
- Idiomas no documentados en esta ficha: la lista concreta de idiomas soportados no esta disponible; aunque Qwen2.5 declara multilingue, conviene validar el idioma objetivo antes de produccion.
- Sin tool calling ni modo de razonamiento documentados en este paquete; si se necesitan, habria que implementarlos en la capa de aplicacion.
- Licencia MIT en el paquete, pero conviene verificar los terminos del modelo base Qwen2.5-1.5B-Instruct y del GGUF de bartowski antes de uso comercial.
- Sin benchmarks academicos publicados en la informacion disponible: no se pueden comparar capacidades de razonamiento o codigo con otros modelos a partir de esta ficha.
- Los resultados de rendimiento en gfx1201 estan truncados en la model card; solo hay datos completos para Strix Halo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen2.5-1.5B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen2.5-1.5B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/49471504321
