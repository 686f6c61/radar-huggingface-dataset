# loom-draft/Muyuxiao-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

`loom-draft/Muyuxiao-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` es un paquete de despliegue en formato Loom (`.loom`) generado por `loom-port` a partir del checkpoint GGUF `Muyuxiao/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` (fichero `RVN-Q4_K_M.gguf`). No es un modelo entrenado desde cero ni un fine-tune nuevo: es un artefacto de compilación que traduce los pesos GGUF existentes a programas Loom ejecutables sobre el stack `hrx-system` de ROCm, orientados a GPUs AMD (en concreto Strix Halo, gfx1151).

El paquete expone un servidor compatible con la API de OpenAI (`/v1/chat/completions`) mediante `loom-serve`, con un límite de 40.960 tokens de contexto por petición, 1 petición concurrente y un máximo de 4.096 tokens de salida definido en el preset. El modelo subyacente es una variante "abliterated" y "uncensored" de la familia Qwen de 27B, es decir, con las capas de rechazo suavizadas o eliminadas mediante edición de pesos.

Su relevancia es acotada y experimental: el propio autor lo marca como *draft runtime*, generado contra una revisión concreta de `hrx-system` (`4804a0259e`) con backports de `loom-port`, y advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo. Además, el repositorio ocupa 0,0 GB, no tiene descargas ni likes y las mediciones de rendimiento y las puertas de corrección no están re-medidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen; detalles concretos no disponibles) |
| Parametros totales | 27B (según el nombre del checkpoint base; no verificado en la información) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (fichero `RVN-Q4_K_M.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| Runtime | `loom-serve` (hrx-loom / Lemonade), GPU AMD (amdgpu) |
| API | OpenAI-style `/v1/chat/completions` |
| Modelo base | Muyuxiao/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al checkpoint base `Muyuxiao/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF`, de la familia Qwen y ~27B parámetros según su denominación. No se dispone de información sobre número de capas, dimensión de atención, tipo de atención (estándar, GQA, lineal), ni sobre el proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). El sufijo "Heretic-Abliterated-Uncensored" indica que se han aplicado técnicas de *abliteration*, un procedimiento de edición de pesos que proyecta fuera las direcciones de activación asociadas al rechazo, reduciendo la tendencia del modelo a negarse a responder.

Este repositorio no reentrena ni modifica los pesos: `loom-port` (commit `40c6eb6cf9`) genera programas Loom a partir del GGUF y produce un `model.json` con los metadatos. La innovación técnica del paquete es de infraestructura, no de modelado: compilación de kernels Loom para gfx1151, gestión de memoria con `--pool_backing=fixed` (pool comprometido por adelantado) y espera activa de finalizaciones de GPU mediante `completion_spin_ns=4294967295`, ajuste con el que se midieron (o se pretendían medir) los resultados de rendimiento. No hay decodificación especulativa: la tabla de características la marca como "not applicable".

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI.
- Ventana de contexto de 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Tool calling / function calling: estado "not determined" en la model card; existe una puerta de corrección `agent` y `agent_think_off` para bucles de tool calling, pero sin mediciones registradas.
- Modo razonamiento / thinking y *reasoning effort*: estado "not determined".
- Muestreo configurable (temperature, top_k, seed, min_p, penalizaciones): estado "not determined".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene (la puerta `vision` existe pero no está medida).
- Entrada/salida de audio: no aplicable.
- Multilingüismo: no disponible; no se documentan idiomas soportados.

## Casos de uso

- Chat local en hardware AMD Strix Halo: el paquete está diseñado explícitamente para gfx1151 (Ryzen AI Max+ 395), de modo que un equipo con esa APU puede servir el modelo con pesos Q4_K_M dentro de la memoria unificada, sin GPU NVIDIA.
- Asistente de documentos largos: con 40.960 tokens de contexto por petición se pueden resumir, extraer datos o responder preguntas sobre informes extensos en una sola pasada, siempre que la salida no supere 4.096 tokens.
- Evaluación de modelos sin censura para investigación: el checkpoint base "abliterated" permite estudiar el comportamiento de modelos con las capas de rechazo suavizadas en tareas de análisis de contenido sensible, red teaming o estudios de sesgo, usando la API local.
- Integración en pipelines con interfaz OpenAI: al exponer `/v1/chat/completions`, cualquier cliente compatible (SDKs de OpenAI, frameworks de orquestación) puede apuntar a `http://127.0.0.1:8080` sin cambios de código, útil para prototipos de aplicaciones de chat.
- Banco de pruebas de runtime Loom: el paquete sirve para validar la generación de programas Loom por `loom-port` frente a la referencia de llama.cpp (puertas `golden`, `compare`, `kl`, `sampling`), aunque actualmente sin mediciones registradas.
- Despliegue de un solo usuario en entorno de desarrollo: con concurrencia 1, encaja en escenarios de asistente personal o CLI donde no se necesita servir a varios usuarios simultáneos.
- Experimentación con cuantización Q4_K_M en AMD: permite comparar la calidad Q4_K_M del GGUF original frente a la ejecución con llama.cpp en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los resultados para Strix Halo "not yet re-measured" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM/memoria estimada: con pesos Q4_K_M de un modelo de ~27B, el peso ronda los 15-17 GB; el contexto de 40.960 tokens añade varios GB de caché KV, por lo que conviene disponer de al menos ~24-32 GB de memoria unificada o VRAM. Estimación orientativa, no publicada en la model card.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), que es el hardware para el que se generó el paquete (`--device=amdgpu://`).
- GPU NVIDIA: no es el objetivo del paquete; no hay datos sobre compatibilidad con CUDA.
- Consumer GPU: no cabe en GPUs de 8-12 GB; en 16 GB sería muy ajustado y no está documentado.
- Despliegue: `lemonade pull loom-draft/Muyuxiao-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom`, o directamente `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` y `loom-serve`. Alternativamente, compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con Bazel. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp no se han re-medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/Muyuxiao-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom | ~27B (según nombre) | 40.960 tokens | Loom (`.loom`) sobre AMD | MIT | Draft runtime; sin mediciones |
| Muyuxiao/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF | ~27B | No disponible | GGUF (llama.cpp y afines) | MIT (según el paquete) | Checkpoint de origen, ejecutable en llama.cpp |
| Familia Qwen3 27B/32B estándar | ~27-32B | No disponible en esta búsqueda | GGUF, safetensors | Según variante | Referencia de la familia; sin datos concretos verificados aquí |

La comparativa se limita al checkpoint de origen y a la familia Qwen; no se dispone de datos verificados de benchmarks ni de contexto de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Estado *draft*: los programas se generaron con `loom-port` `40c6eb6cf9` contra `hrx-system` `4804a0259e`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavía. Hay que compilar `loom-serve` desde ese commit o usar el paquete con la versión correspondiente.
- Sin evidencia de corrección: ninguna de las 12 puertas de corrección tiene mediciones registradas para Strix Halo; no hay garantía de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: la comparativa frente a llama.cpp no está re-medida.
- Modelo "uncensored/abliterated": la edición de pesos para reducir rechazos aumenta el riesgo de generar contenido dañino, sesgado o inapropiado; no es apto para producción orientada al público sin filtros adicionales.
- Riesgo de alucinación: no evaluado; los modelos de la familia Qwen pueden inventar hechos, y la ausencia de benchmarks impide cuantificarlo.
- Capacidades no verificadas: tool calling, modo thinking, *reasoning effort* y muestreo figuran como "not determined"; no deben asumirse en producción.
- Visión no soportada por Loom aunque el modelo upstream la tenga.
- Concurrencia limitada a 1 petición y salida máxima de 4.096 tokens: restringe cargas multi-usuario y respuestas muy largas.
- Idiomas no documentados: no se puede garantizar calidad multilingüe.
- Licencia MIT declarada en el paquete, pero conviene verificar la licencia del checkpoint base antes de uso comercial, dado que el modelo upstream es una variante editada de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/Muyuxiao-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Checkpoint base: https://huggingface.co/Muyuxiao/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
