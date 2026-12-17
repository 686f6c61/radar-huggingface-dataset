# loom-draft/Qwen-Qwen3-VL-30B-A3B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen3-VL-30B-A3B-Instruct-loom` es un paquete de despliegue para el runtime AMD Loom (proyecto hrx-system/ROCm) que empaqueta el checkpoint GGUF `Qwen3VL-30B-A3B-Instruct-Q4_K_M.gguf`, derivado del modelo multimodal Qwen3-VL-30B-A3B-Instruct de Qwen (Alibaba). No es un modelo nuevo ni un fine-tune: es una conversión de formato que genera programas `.loom` y una tarjeta `model.json` a partir del GGUF original sin modificarlo, mediante la herramienta `loom-port` (sin LLM en el bucle).

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 30B de parámetros totales y 3B activos, orientado a tareas de visión-lenguaje (VL). Este paquete concreto está pensado para ejecutarse en GPUs AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) a través de Loom y Lemonade, con una ventana de contexto de 40.960 tokens por petición y un máximo de 4.096 tokens de salida.

Su relevancia es de nicho: permite ejecutar en hardware AMD integrado un modelo multimodal MoE de 30B en cuantización Q4_K_M mediante un runtime alternativo a llama.cpp. No obstante, el propio autor lo etiqueta como "draft runtime": los programas generados no son servibles por la versión publicada de hrx-loom 0.3.0 ni por Lemonade sin recompilar `loom-serve` desde un commit concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (visión-lenguaje), según modelo base Qwen3-VL |
| Parametros totales | 30B (30B-A3B, según nombre del modelo base) |
| Parametros activos | 3B (A3B, según nombre del modelo base) |
| Longitud de contexto | 40.960 tokens por petición (configuración del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint origen) empaquetado como programas `.loom` + `weights.loom` |
| Concurrencia | 1 petición concurrente |
| Max output tokens | 4.096 (preset `max_tokens`) |
| Entrada de imagen | No soportada en Loom (el modelo upstream sí la soporta) |
| Tool calling | No determinado |
| Sampling | No determinado |
| Decodificación especulativa | No aplicable |
| Reasoning / thinking | No aplicable |
| Audio | No aplicable |

## Arquitectura y entrenamiento

El paquete no aporta información sobre el entrenamiento del modelo base. Por el nombre y la referencia al checkpoint `Qwen/Qwen3-VL-30B-A3B-Instruct-GGUF`, se trata de un transformer de mezcla de expertos (MoE) con 30B parámetros totales y 3B activos, con capacidades de visión-lenguaje en el modelo original. La arquitectura interna, el número de tokens de entrenamiento, la composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada.

La innovación técnica de este repositorio no está en el modelo sino en el pipeline de portado: `loom-port` (commit `c78994a957`) genera programas `.loom` y kernels a partir del GGUF sin intervención de un LLM, compilados contra ROCm/hrx-system (`4804a0259e`) con backports del runtime. El paquete incluye un conjunto de gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) que comparan la salida de Loom frente a llama.cpp con el mismo GGUF; todas las celdas de Strix Halo figuran como "not yet re-measured", por lo que no hay evidencia registrada de corrección en esta tarjeta.

## Capacidades

- Generación de texto por API compatible con OpenAI (`/v1/chat/completions`).
- Capacidad multimodal de imagen: no soportada en Loom (el modelo upstream sí la tiene); el gate `vision` existe pero no está medido.
- Tool calling / function calling: estado "not determined"; existe un gate `agent` para bucles multi-turno con llamadas a herramientas, no medido.
- Razonamiento / modo thinking: no aplicable en este paquete.
- Decodificación especulativa: no aplicable.
- Sampling (temperature, top_k, seed, penalizaciones): no determinado; gate `sampling` no medido.
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Audio: no aplicable.

## Casos de uso

- Inferencia local en Strix Halo: ejecutar un modelo MoE de 30B en cuantización Q4_K_M sobre un AMD Ryzen AI Max+ 395 mediante `loom-serve` y el endpoint `/v1/chat/completions`, útil para prototipos en hardware AMD integrado sin GPU discreta.
- Integración con Lemonade: desplegar el paquete con `lemonade pull loom-draft/Qwen-Qwen3-VL-30B-A3B-Instruct-loom` como backend de chat local, una vez compilado `loom-serve` desde el commit indicado.
- Evaluación de runtimes alternativos: usar los gates de corrección (`golden`, `kl`, `compare`) para comparar la fidelidad de Loom frente a llama.cpp sobre el mismo GGUF en tareas de generación de texto.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición, resumir o analizar documentos extensos en un único turno, siempre que no se requiera concurrencia.
- Benchmarking de cuantización Q4_K_M: medir latencia y throughput de un MoE 30B-A3B en gfx1151 frente a otras configuraciones de cuantización del mismo modelo base.
- Desarrollo de pipelines de portado: servir como ejemplo reproducible de `loom-port` para portar otros checkpoints GGUF a Loom y generar sus tarjetas `model.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todos los gates de corrección aparecen sin medición registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un MoE de 30B en Q4_K_M ronda los 17-18 GB de pesos, pero la tarjeta no publica la cifra.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; es el único dispositivo referenciado en la tarjeta.
- GPU consumer: no hay datos para NVIDIA ni para GPUs AMD discretas; el paquete está construido contra ROCm/hrx-system y usa `--device=amdgpu://`.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `c78994a957` de loom-port) y Lemonade; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Opciones de ejecución: `--pool_backing=fixed` para reservar el pool de memoria por adelantado y `completion_spin_ns=4294967295` para espera activa de completaciones GPU (consume CPU mientras hay trabajo en GPU).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/Qwen-Qwen3-VL-30B-A3B-Instruct-loom | 30B totales / 3B activos | 40.960 tokens (preset Loom) | `.loom` + GGUF Q4_K_M | MIT | Paquete draft; requiere `loom-serve` recompilado |
| Qwen/Qwen3-VL-30B-A3B-Instruct-GGUF | 30B totales / 3B activos | no disponible | GGUF | MIT (según este paquete) | Checkpoint upstream, ejecutable con llama.cpp |
| Qwen/Qwen3-VL-30B-A3B-Instruct | 30B totales / 3B activos | no disponible | safetensors (presumible) | MIT (según este paquete) | Modelo original con visión habilitada |

La comparativa se limita al propio modelo base porque la información proporcionada no incluye otros modelos de la misma categoría con datos verificables. La diferencia clave frente al GGUF upstream es el runtime (Loom frente a llama.cpp) y la pérdida de la entrada de imagen en Loom.

## Limitaciones y advertencias

- Runtime en estado draft: los programas generados no funcionan con hrx-loom 0.3.0 publicado ni con Lemonade sin recompilar `loom-serve` desde el commit `c78994a957` de loom-port.
- Sin evidencia de corrección: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) están sin medir en Strix Halo; no hay garantía publicada de que la salida coincida con llama.cpp.
- Visión deshabilitada: aunque el modelo base es multimodal, Loom no soporta entrada de imagen en este paquete.
- Tool calling y sampling sin determinar: no se recomienda su uso en producción para agentes o pipelines que dependan de function calling o de parámetros de muestreo específicos.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens.
- Sin datos de rendimiento: no hay latencia ni throughput medidos en la versión actual.
- Sesgos y alucinaciones: no hay información específica en la tarjeta; aplican los riesgos habituales del modelo base Qwen3-VL.
- Licencia MIT declarada en la tarjeta, pero conviene verificar la licencia del checkpoint upstream antes de uso comercial.
- Tamaño del repositorio de 0,0 GB y 0 descargas: el paquete es reciente y no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-VL-30B-A3B-Instruct-loom
- Modelo base (GGUF): https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct-GGUF
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
