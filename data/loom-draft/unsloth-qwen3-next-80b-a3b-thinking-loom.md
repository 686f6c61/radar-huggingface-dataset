# loom-draft/unsloth-Qwen3-Next-80B-A3B-Thinking-loom

## Resumen

Este repositorio no contiene un modelo de lenguaje nuevo, sino un paquete de ejecución para el runtime AMD Loom: un conjunto de programas `.loom` y una tarjeta `model.json` que permiten servir el checkpoint GGUF `Qwen3-Next-80B-A3B-Thinking-UD-Q4_K_XL.gguf` de Unsloth sobre GPUs AMD (en concreto Strix Halo, gfx1151). Lo publica el usuario `loom-draft` y está generado con la herramienta `loom-port` (commit `c78994a957`), sin ningún LLM en el bucle de generación.

El modelo subyacente es Qwen3-Next-80B-A3B-Thinking, un transformer de tipo mixture-of-experts con 80.000 millones de parámetros totales y unos 3.000 millones activos por token, en su variante Thinking (orientada a razonamiento). El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con 40.960 tokens de contexto por petición, 1 petición concurrente y un máximo de 4.096 tokens de salida según el preset.

Su relevancia es de infraestructura más que de modelado: permite ejecutar un MoE de 80B en cuantización Q4_K_XL sobre hardware AMD de consumo profesional (Ryzen AI Max+ 395), algo que hasta ahora dependía de llama.cpp. No obstante, la model card advierte explícitamente de que es un runtime en borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo y las mediciones de rendimiento y las puertas de corrección no se han vuelto a medir.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (modelo base Qwen3-Next-80B-A3B-Thinking) |
| Parametros totales | 80.000 millones (según nomenclatura del checkpoint base) |
| Parametros activos | 3.000 millones (según nomenclatura del checkpoint base) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (única incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como `weights.loom` y programas `.loom`) |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: toma el GGUF `Qwen3-Next-80B-A3B-Thinking-UD-Q4_K_XL.gguf` del repositorio `unsloth/Qwen3-Next-80B-A3B-Thinking-GGUF` (revisión `6e6e89e`) y lo traduce a programas Loom mediante `loom-port` en el commit `c78994a957`, compilado contra ROCm/hrx-system `4804a0259e` con backports del runtime. Los artefactos generados son `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json`, `REPORT.md` y `model.json` con su fichero de bloqueo `model.json.lock` (verificación sha256 en `loom-fetch`).

No se dispone de información sobre datos de entrenamiento, composición del dataset, número de tokens, ni si el modelo base empleó RLHF o DPO; esos datos corresponden a la model card de Qwen y no aparecen en la información proporcionada. Como innovaciones técnicas del paquete destacan la compilación directa de kernels para gfx1151, el uso de `completion_spin_ns=4294967295` para espera activa de finalizaciones en GPU y `--pool_backing=fixed` para reservar el pool de memoria de forma fija en lugar de crecimiento elástico. La decodificación especulativa y el razonamiento con esfuerzo variable figuran como "no aplicable" en la tabla de funcionalidades.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento (variante Thinking del modelo base): la model card marca el soporte de razonamiento/pensamiento como "no determinado", aunque el checkpoint de origen es la variante Thinking.
- Tool calling / function calling: estado "no determinado" en la tarjeta.
- Capacidades de agente y razonamiento multi-paso: no verificadas; la puerta `agent` de corrección figura como no re-medida.
- Capacidades multilingües: no disponible.
- Visión y audio: no aplicable (el paquete no incluye proyector de imagen ni entrada/salida de audio).
- Muestreo configurable (temperature, top_k, semilla, min_p, penalizaciones): estado "no determinado".
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI en `http://127.0.0.1:8080/v1/chat/completions` y consumirlo desde clientes que ya hablan el protocolo de OpenAI, sin necesidad de reescribir integraciones.
- Evaluación de runtimes alternativos a llama.cpp en hardware ROCm: útil para equipos que quieren comparar latencia, consumo de memoria y fidelidad numérica de Loom frente a llama.cpp sobre el mismo GGUF, usando las puertas `golden`, `compare` y `kl` descritas en la tarjeta.
- Procesamiento de documentos largos de hasta 40.960 tokens: el límite de contexto por petición permite resumir, extraer información o responder preguntas sobre contratos, informes o expedientes que quepan en esa ventana, con un máximo de 4.096 tokens de salida.
- Asistente de razonamiento en estación de trabajo local: al ser la variante Thinking y ejecutarse en un equipo de escritorio con Ryzen AI Max+ 395, encaja en escenarios de análisis técnico o depuración de problemas donde no se quiere enviar datos a la nube.
- Prototipado de pipelines de agentes: aunque el soporte de tool calling está sin determinar, la API expone el formato de mensajes de OpenAI, lo que permite probar bucles multi-turno y validar el comportamiento antes de comprometerse con el runtime (la puerta `agent` está pendiente de re-medición).
- Investigación en cuantización Q4_K_XL: el paquete sirve como referencia reproducible para estudiar el impacto de la cuantización UD-Q4_K_XL en un MoE de 80B con 3B activos, comparando log-probs frente a una ejecución f32 del mismo GGUF (puerta `kl`).
- Integración en Lemonade: la tarjeta documenta `lemonade pull loom-draft/unsloth-Qwen3-Next-80B-A3B-Thinking-loom` como vía de despliegue, si bien advierte de que las versiones actuales de Lemonade todavía no pueden servir estos programas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como no re-medidas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es un MoE de 80B en Q4_K_XL, por lo que el peso en memoria es del orden de decenas de gigabytes, aunque la tarjeta no publica la cifra.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el paquete está generado específicamente para esa arquitectura.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que depende de ROCm/hrx-system y del dispositivo `amdgpu://`.
- Consumo en GPU de consumo: el hardware de referencia es un APU de AMD con memoria unificada; no hay datos para GPUs de consumo NVIDIA.
- Despliegue: `loom-serve` (instalable con `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete y Lemonade como cliente. Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones de rendimiento no se han re-medido.
- Límites operativos del preset: 40.960 tokens de contexto, 4.096 tokens de salida máxima, 1 petición concurrente.

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom + Qwen3-Next-80B-A3B-Thinking Q4_K_XL) | llama.cpp con el mismo GGUF | Qwen3-Next-80B-A3B-Thinking (checkpoint original) |
|---|---|---|---|
| Parámetros | 80B totales / 3B activos | 80B totales / 3B activos | 80B totales / 3B activos |
| Contexto | 40.960 tokens por petición | no disponible en la información | no disponible en la información |
| Formato | Programas `.loom` + `weights.loom` | GGUF | Pesos originales (no disponible) |
| Licencia | MIT | MIT (modelo base) | MIT (según la tarjeta) |
| Hardware | AMD Strix Halo (gfx1151) | CPU/GPU múltiple | no disponible |
| Estado | Runtime en borrador, puertas sin re-medir | Referencia de comparación | Checkpoint de origen |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de `loom-port` `c78994a957` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como no re-medidas, por lo que no hay garantía publicada de equivalencia con llama.cpp.
- Sin mediciones de rendimiento: los resultados frente a llama.cpp en Strix Halo no se han vuelto a medir.
- Funcionalidades sin determinar: tool calling, razonamiento/pensamiento y muestreo aparecen como "no determinado"; no se debe asumir su funcionamiento en producción.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens, lo que restringe escenarios de alto tráfico o respuestas muy largas.
- Sin soporte de visión ni audio (no aplicable en este paquete).
- Dependencia de hardware concreto: el paquete está generado para AMD gfx1151; no hay información de funcionamiento en otras GPU.
- Idiomas soportados no disponibles: no se puede verificar el comportamiento multilingüe del modelo base a partir de esta tarjeta.
- Riesgo de alucinación y sesgos: no hay información específica en la tarjeta; son riesgos inherentes al modelo base Qwen3-Next y no se han evaluado aquí.
- Licencia MIT declarada en la tarjeta del paquete; conviene verificar las condiciones del checkpoint base de Qwen antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-Next-80B-A3B-Thinking-loom
- Checkpoint base en Hugging Face: https://huggingface.co/unsloth/Qwen3-Next-80B-A3B-Thinking-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
