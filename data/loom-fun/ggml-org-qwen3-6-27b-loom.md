# loom-fun/ggml-org-Qwen3.6-27B-loom

## Resumen

Qwen3.6-27B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen3.6-27B-Q4_K_M.gguf` del repositorio `ggml-org/Qwen3.6-27B-GGUF`. Lo publica el usuario `loom-fun` y esta pensado especificamente para las GPU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB), generado con el flujo de trabajo `loom-skills` del ecosistema Loom (ROCm/hrx-system).

No se trata de un modelo nuevo ni de un fine-tune de pesos: los pesos son los del Qwen3.6-27B original en cuantizacion Q4_K_M. El valor anadido esta en el runtime: Loom incluye decodificacion especulativa con un modelo borrador DFlash (Qwen3.6-27B-DFlash-Q4_K_M) y presets de memoria ajustados por GPU, con mejoras declaradas de entre el 19 % y el 51 % frente a llama.cpp en las mismas condiciones de prueba.

El modelo base es multimodal (pipeline `image-text-to-text`), con 27 000 millones de parametros nominales y una ventana de contexto nativa de 262 144 tokens, aunque el preset para R9700 limita cada peticion a 69 632 tokens. La licencia del paquete es MIT. Es relevante para quien quiera servir un modelo de 27B en hardware AMD consumer o de estacion de trabajo sin recurrir a CUDA ni a llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.6-27B); el paquete es un runtime Loom sobre GGUF |
| Parametros totales | 27 000 millones (nominal, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262 144 tokens nativos; 69 632 tokens por peticion en el preset R9700 |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M), empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.6-27B, un transformer denso de la familia Qwen3.6 con capacidades multimodales (entrada de imagen y texto). El paquete no altera los pesos: distribuye el GGUF Q4_K_M tal cual y anade los artefactos de despliegue de Loom. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica del paquete es el motor de inferencia Loom sobre ROCm, que incorpora decodificacion especulativa con un modelo borrador DFlash independiente (profundidad de borrador 3, frente a `--spec-draft-n-max 15` en llama.cpp) y una espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). El preset usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elastica. En las pruebas declaradas, el 78 % de los tokens propuestos por el borrador fueron aceptados.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat compatible con la API OpenAI (`/v1/chat/completions`).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`).
- Modo thinking opcional, desactivable mediante `chat_template_kwargs.enable_thinking`.
- Contexto largo: hasta 262 144 tokens nativos y 69 632 tokens por peticion en el preset para R9700.
- Servicio concurrente: el paquete se ha medido con 4 streams en paralelo.
- Decodificacion especulativa integrada mediante modelo borrador DFlash.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente conversacional autoalojado en estacion de trabajo AMD: el paquete se sirve con `loom-serve` en una R9700 de 32 GB y expone una API compatible con OpenAI, lo que permite conectar clientes existentes sin cambios de codigo.
- Procesamiento de documentos largos en local: con 69 632 tokens por peticion en el preset R9700 y una velocidad de prefill de 473,9 tok/s a 32k en Strix Halo, es viable resumir o extraer informacion de contratos, informes o expedientes de decenas de miles de palabras.
- Analisis de imagenes en flujos internos: al ser un modelo `image-text-to-text`, puede describir capturas, diagramas o documentos escaneados dentro de un pipeline propio, sin enviar datos a terceros.
- Prototipado de aplicaciones sobre hardware AMD consumer: Strix Halo es un SoC integrado, y el paquete ofrece 22,8 tok/s de decodificacion en prompt corto, suficiente para desarrollo interactivo y pruebas de producto.
- Servicio multiinquilino ligero: los 43,6 tok/s agregados con 4 streams en Strix Halo permiten atender varias sesiones concurrentes en una sola maquina para equipos pequenos.
- Evaluacion comparativa de runtimes: el paquete incluye metodologia y resultados frente a llama.cpp ROCm y Vulkan, lo que lo hace util como referencia reproducible para medir motores de inferencia en AMD.
- Despliegue con modo thinking desactivado para tareas de baja latencia: la peticion de ejemplo del autor usa `enable_thinking: false`, adecuado para clasificacion, extraccion o respuestas directas.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), Loom frente al mejor llama.cpp (ROCm `llamacpp-rocm/b1374` y Vulkan `llamacpp-vulkan/b12211`):

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 22,8 | +44 % | 82 % |
| Decode tok/s, contexto 2k | 22,6 | +51 % | 77 % |
| Decode tok/s, contexto 32k | 19,7 | +46 % | 76 % |
| Prefill tok/s, documento 1k | 527,9 | +49 % | 59 % |
| Prefill tok/s, documento 2k | 538,9 | +47 % | 60 % |
| Prefill tok/s, documento 8k | 550,1 | +49 % | 63 % |
| Prefill tok/s, documento 16k | 523,6 | +49 % | 62 % |
| Prefill tok/s, documento 32k | 473,9 | +49 % | 60 % |
| 4 streams, decode agregado tok/s | 43,6 | +19 % | 88 % |
| Tokens del borrador aceptados (especulativa) | 78 % | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son de throughput, no de precision.

## Requisitos de hardware

- GPU soportadas explicitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- VRAM estimada: no disponible de forma explicita; el preset R9700 reserva el pool de memoria por adelantado (`--pool_backing=fixed`) y sirve hasta 69 632 tokens por peticion en una GPU de 32 GB. Un GGUF Q4_K_M de 27B ocupa del orden de 16-17 GB en pesos, aunque el autor no lo detalla.
- Cabe en GPU consumer AMD: si, en Strix Halo (memoria unificada) y en R9700. No se menciona soporte para GPU NVIDIA ni para otras Radeon consumer.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-fun/ggml-org-Qwen3.6-27B-loom`). No se documenta vLLM, TGI ni Ollama para este paquete.
- Modelo borrador adicional para decodificacion especulativa: `Anbeeld/Qwen3.6-27B-DFlash-GGUF` (`Qwen3.6-27B-DFlash-Q4_K_M.gguf`).
- Throughput: 22,8 tok/s de decode en prompt corto y 527,9 tok/s de prefill a 1k en Strix Halo; 43,6 tok/s agregados con 4 streams.
- Latencia: no se publican cifras de latencia por peticion (TTFT) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Motor / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.6-27B-loom (este paquete) | 27B | 262 144 nativos; 69 632 por peticion en R9700 | Loom sobre ROCm, GGUF Q4_K_M | MIT | Decodificacion especulativa DFlash; +19 % a +51 % frente a llama.cpp |
| ggml-org/Qwen3.6-27B-GGUF (modelo base) | 27B | 262 144 | GGUF generico para llama.cpp y otros | no disponible en la informacion | Mismos pesos; sin presets ni motor Loom |
| llama.cpp ROCm / Vulkan (motor de referencia) | n/a | configurable (65 536 o 147 456 en las pruebas) | llama.cpp | MIT (proyecto) | Referencia de comparacion del autor; sin ajuste fino de parametros |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete solo esta validado para dos GPU AMD concretas (Strix Halo gfx1151 y R9700 gfx1201); no hay garantia de funcionamiento en otras GPU, ni en NVIDIA.
- Las mediciones comparativas se hicieron en sesiones distintas (llama.cpp el 2026-11-13, Loom el 2026-12-02) sobre runners del mismo tipo pero no identicos, y llama.cpp no se re-midio para este paquete; el propio autor senala un ruido de +-3 % entre ejecuciones.
- La ventana efectiva por peticion en R9700 queda limitada a 69 632 tokens aunque el modelo soporte 262 144; planificar en consecuencia.
- Solo se distribuye cuantizacion Q4_K_M; no hay variantes de mayor o menor precision en el paquete.
- La decodificacion especulativa depende de un segundo modelo borrador alojado en otro repositorio; su disponibilidad y versionado son un punto de fallo externo.
- No hay informacion sobre sesgos, tasa de alucinacion ni calidad multilingue del modelo base en la informacion disponible.
- Licencia MIT para el paquete, pero conviene verificar la licencia del modelo base Qwen3.6-27B antes de uso comercial, ya que no se detalla en la informacion proporcionada.
- El modo thinking esta activado por defecto en la plantilla de chat; para latencia baja hay que desactivarlo explicitamente.
- El repositorio tiene un volumen muy bajo de adopcion (70 descargas, 0 likes), lo que reduce la validacion comunitaria.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun/ggml-org-Qwen3.6-27B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen3.6-27B-GGUF
- Modelo borrador DFlash: https://huggingface.co/Anbeeld/Qwen3.6-27B-DFlash-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch (Loom): https://github.com/loom-fun/loom-skills/actions/runs/46755151012
- Ejecucion de referencia DevLab Dispatch (llama.cpp): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300448
