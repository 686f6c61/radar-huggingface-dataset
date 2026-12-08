# loom-fun/ggml-org-Laguna-XS-2.1-loom

## Resumen

Laguna-XS-2.1-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `Laguna-XS-2.1-Q4_K_M.gguf` del repositorio `ggml-org/Laguna-XS-2.1-GGUF`. Lo publica el usuario `loom-fun` y esta orientado especificamente a dos aceleradores AMD: el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la GPU Radeon AI PRO R9700 (gfx1201, 32 GB). El modelo subyacente pertenece a la familia Laguna-XS-2.1 de poolside, distribuida originalmente en formato GGUF por ggml-org.

El paquete no reentrena ni modifica los pesos: empaqueta el GGUF Q4_K_M con presets de memoria, comandos de servicio y utilidades de `loom-serve` para exprimir el hardware AMD objetivo. Incorpora decodificacion especulativa mediante un drafter DFlash (`dev7a/Laguna-XS-2.1-DFlash-GGUF`, cuantizacion Q8_0) y ofrece metricas comparativas frente a llama.cpp ROCm y Vulkan sobre el mismo runner.

Su relevancia es practica: demuestra un stack de inferencia alternativo a llama.cpp sobre ROCm para hardware AMD de consumo y workstation, con cifras de decodificacion de 42,6 tok/s en contexto corto y 16,4 tok/s a 32k tokens en Strix Halo, y una ventana nativa de 262.144 tokens (limitada a 24.576 tokens por peticion en el preset de la R9700).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Laguna-XS-2.1; pesos en GGUF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; preset R9700 limitado a 24.576 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (checkpoint empaquetado); drafter DFlash en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Laguna-XS-2.1 en la documentacion proporcionada: no se detalla si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de parametros, tokens de entrenamiento o tecnicas de alineacion (RLHF/DPO). El paquete distribuido es una capa de despliegue sobre el GGUF original de ggml-org, sin modificacion de pesos.

La innovacion tecnica del paquete reside en el runtime: `loom-serve` con `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva anticipada del pool de memoria). Ademas integra decodificacion especulativa con un drafter DFlash Q8_0, con profundidad de borrador 3 en Loom (frente a `--spec-draft-n-max 15` en llama.cpp). La tasa de tokens aceptados del borrador medida es del 6 %, lo que limita la ganancia real de la decodificacion especulativa en este hardware.

## Capacidades

- Generacion de texto conversacional multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional, controlable con `chat_template_kwargs.enable_thinking` (desactivado en el ejemplo de la model card; se corresponde con etiquetas think).
- Procesamiento de contextos largos: ventana nativa de 262.144 tokens, con prefill medido de hasta 32k tokens.
- Servicio concurrente: soporte de multiples streams (4 peticiones paralelas medidas).
- Decodificacion especulativa con drafter DFlash para reducir latencia de decodificacion.
- Despliegue en hardware AMD via ROCm (Strix Halo gfx1151 y Radeon AI PRO R9700 gfx1201).
- Integracion con Lemonade (`lemonade pull`) y con el ecosistema Loom (`loom-fetch`, `loom-serve`).
- Capacidades de codigo, matematicas, vision o tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo AMD: el paquete permite servir el modelo con `loom-serve` sobre una R9700 o un APU Strix Halo, gestionando conversaciones multi-turno con contexto de hasta 24.576 tokens por peticion en la R9700, sin depender de GPUs NVIDIA ni de servicios en la nube.
- Procesamiento de documentos largos: con 262.144 tokens de contexto nativo y prefill medido de 1.481,7 tok/s a 32k tokens en Strix Halo, es adecuado para resumir o extraer informacion de contratos, informes o codebases extensos en una sola pasada.
- Despliegue en hardware de consumo de gama alta: el APU Ryzen AI Max+ 395 permite ejecutar el modelo Q4_K_M de forma local con 42,6 tok/s en contexto corto, util para prototipado y demos sin GPU dedicada.
- Servicio multiusuario ligero: con 4 streams concurrentes y 168,4 tok/s agregados en Strix Halo (un 11 % por encima del mejor llama.cpp medido), puede atender pequenos equipos o entornos de desarrollo compartidos.
- Evaluacion de stacks de inferencia alternativos: sirve como banco de pruebas reproducible para comparar Loom frente a llama.cpp ROCm y Vulkan sobre el mismo GGUF y el mismo runner, con metodologia documentada y enlaces a las ejecuciones de CI.
- Integracion en pipelines con API OpenAI: al exponer `/v1/chat/completions`, se puede conectar a clientes y frameworks existentes (SDKs de OpenAI, orquestadores de agentes) apuntando a `127.0.0.1:8080` sin cambios de codigo.
- Experimentacion con decodificacion especulativa: el paquete incluye el drafter DFlash y permite medir el impacto de la profundidad de borrador y la tasa de aceptacion (6 % medido) en latencia real.

## Benchmarks y rendimiento

Rendimiento medido en Strix Halo (gfx1151) frente a llama.cpp ROCm b1374 y Vulkan b12211, mismo GGUF y mismos prompts:

| Metrica | Loom (tok/s) | % del roofline |
|---|---|---|
| Decode, prompt corto | 42,6 | 64 % |
| Decode, contexto 2k | 33,2 | 58 % |
| Decode, contexto 32k | 16,4 | 27 % |
| Prefill, documento 1k | 1.931,1 | 26 % |
| Prefill, documento 2k | 2.083,8 | 29 % |
| Prefill, documento 8k | 2.198,7 | 35 % |
| Prefill, documento 16k | 1.784,7 | 34 % |
| Prefill, documento 32k | 1.481,7 | 37 % |
| 4 streams, decode agregado | 168,4 (+11 % vs mejor llama.cpp) | 46 % |
| Tokens de borrador aceptados (especulativa) | 6 % | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son de rendimiento de inferencia, no de capacidad del modelo.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM).
- VRAM estimada: no disponible con precision; el preset de la R9700 reserva un pool de memoria fijo que limita el contexto por peticion a 24.576 tokens sobre 32 GB.
- GPUs NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que depende de ROCm y del runtime Loom.
- Cabe en GPU de consumo: si, en el APU Strix Halo (memoria unificada) y en la R9700 de 32 GB.
- Opciones de despliegue: `loom-serve` (runtime propio, instalacion via `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-fun/ggml-org-Laguna-XS-2.1-loom`).
- Throughput: 42,6 tok/s en decode corto y 168,4 tok/s agregados con 4 streams en Strix Halo; prefill de hasta 2.198,7 tok/s en documentos de 8k.
- Limitacion conocida: el drafter DFlash no carga en llama.cpp b1374 (ROCm) ni b12211 (Vulkan), por lo que la comparativa con especulativa solo es valida en Loom.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Laguna-XS-2.1-loom (este paquete) | no disponible | 262.144 nativos | MIT | Hugging Face, via Loom/Lemonade | Optimizado para AMD Strix Halo y R9700 |
| ggml-org/Laguna-XS-2.1-GGUF (base) | no disponible | 262.144 | no disponible | Hugging Face | Mismo GGUF sin presets de despliegue |
| llama.cpp ROCm b1374 / Vulkan b12211 | n/a (runtime) | configurable | MIT | GitHub | Alternativa de inferencia; sin soporte del drafter DFlash en estas builds |

No se dispone de datos de benchmarks de calidad ni de especificaciones de parametros que permitan una comparativa mas amplia con modelos de la misma categoria.

## Limitaciones y advertencias

- La informacion disponible no detalla sesgos conocidos, composicion del dataset ni idiomas soportados; no se puede evaluar su comportamiento multilingue ni su alineacion.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones de fidelidad publicadas en la informacion disponible.
- El contexto por peticion en la R9700 queda limitado a 24.576 tokens por el preset de memoria, muy por debajo de los 262.144 nativos.
- La decodificacion especulativa aporta poco en este hardware: solo el 6 % de los tokens borrador se aceptan.
- Dependencia fuerte del ecosistema Loom y de ROCm; no es portable a CUDA ni a llama.cpp con las mismas prestaciones.
- Las mediciones comparativas se hicieron en sesiones distintas (llama.cpp el 2026-11-13, Loom el 2026-12-01) y con runners distintos, por lo que los margenes deben tomarse con cautela; los margenes dentro de +-3 % se consideran empate.
- Licencia MIT declarada para el paquete; conviene verificar la licencia del modelo base Laguna-XS-2.1 antes de uso comercial, ya que no se detalla en la informacion disponible.
- El paquete tiene 96 descargas y 0 likes, lo que indica adopcion temprana y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun/ggml-org-Laguna-XS-2.1-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Laguna-XS-2.1-GGUF
- Drafter DFlash: https://huggingface.co/dev7a/Laguna-XS-2.1-DFlash-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion CI de llama.cpp (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/43390795404/job/131769975620
- Ejecucion CI de Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/46729632964
