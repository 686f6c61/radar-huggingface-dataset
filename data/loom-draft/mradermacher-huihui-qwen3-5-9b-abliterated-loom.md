# loom-draft/mradermacher-Huihui-Qwen3.5-9B-abliterated-loom

## Resumen

`loom-draft/mradermacher-Huihui-Qwen3.5-9B-abliterated-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF `mradermacher/Huihui-Qwen3.5-9B-abliterated-GGUF` (variante `Q4_K_M`). El modelo subyacente es un Qwen3.5-9B afinado y "abliterated" por Huihui-ai, orientado a eliminar los mecanismos de rechazo del modelo original. El paquete no modifica los pesos: aporta los kernels y la configuración necesarios para servir el GGUF sobre GPUs AMD mediante el runtime `hrx-system`/`loom-serve`.

El interés de esta publicación es de infraestructura más que de modelado: demuestra el flujo de portado de un GGUF a un runtime propio de AMD (ROCm), con soporte de API compatible con OpenAI (`/v1/chat/completions`), ventana de contexto de 40.960 tokens por petición y un límite de 4.096 tokens de salida. Es un artefacto en estado de borrador (runtime `40c6eb6cf9`, aún no incluido en `hrx-loom` 0.3.0 ni en Lemonade), con métricas de rendimiento y gates de corrección pendientes de re-medición en Strix Halo (gfx1151).

Las descargas y "likes" son cero, el repositorio pesa 0.0 GB y la licencia declarada es MIT. No hay información publicada sobre idiomas, pipeline ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B, pesos GGUF sin modificar; detalles internos no disponibles) |
| Parametros totales | 9B (según nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (único incluido en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como `weights.loom` + programas `.loom`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (gfx1151) vía ROCm/hrx-system |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: toma el GGUF `Huihui-Qwen3.5-9B-abliterated.Q4_K_M.gguf` y genera, con `loom-port` (commit `40c6eb6cf9`, sin LLM en el bucle), un conjunto de programas `.loom` y un `model.json` que describen el grafo de inferencia para el runtime `hrx-system` (revisión `4804a0259e`). La arquitectura subyacente es la de Qwen3.5-9B, un transformer denso de aproximadamente 9.000 millones de parámetros; la variante "abliterated" de Huihui-ai es un ajuste que suprime direcciones de activación asociadas al rechazo.

No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. El paquete declara que no aplica decodificación especulativa ni "reasoning effort", y que el soporte de tool calling, modo razonamiento y muestreo está marcado como "no determinado". La entrada de imagen no está soportada por Loom aunque el modelo original sí la tenga.

## Capacidades

- Generación de texto en formato chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Límite de 4.096 tokens de salida por petición (preset `max_tokens`).
- Concurrencia limitada a una petición simultánea.
- Tool calling / function calling: no determinado en la tarjeta del paquete.
- Modo razonamiento ("thinking"): no determinado; no aplica "reasoning effort".
- Decodificación especulativa: no aplica.
- Entrada de imagen: no soportada por Loom (el modelo upstream sí la soporta).
- Entrada/salida de audio: no aplica.
- Multilingüismo: no disponible.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, útil para prototipos en equipos con Ryzen AI Max+ 395 sin depender de CUDA.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición se pueden resumir o analizar informes, contratos o expedientes completos en una sola pasada, siempre que la salida quepa en 4.096 tokens.
- Evaluación de runtimes alternativos a llama.cpp: los gates de corrección (`golden`, `compare`, `kl`, `consistency`) permiten comparar token a token la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF.
- Investigación sobre modelos "abliterated": útil para estudiar el comportamiento de modelos sin mecanismos de rechazo en entornos controlados, con la advertencia de que la licencia MIT no exime de responsabilidad sobre el contenido generado.
- Asistente de código en local: el modelo base Qwen3.5-9B es adecuado para autocompletado y generación de fragmentos, aunque el soporte de tool calling en este paquete está sin determinar.
- Integración en pipelines de CI para pruebas de regresión de inferencia: los scripts `gates.sh` de loom-benchmark permiten verificar que una actualización del runtime no altera la salida greedy respecto a la referencia.
- Despliegue en un único equipo de desarrollo: al ser un Q4_K_M de 9B, cabe en la memoria unificada de un Strix Halo sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han re-medido todavía", y todos los gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible en la tarjeta. Como referencia orientativa, un GGUF Q4_K_M de 9B ocupa del orden de 5-6 GB de pesos, más la caché KV para 40.960 tokens, que puede añadir varios GB según el número de capas y cabezas; la cifra exacta no está publicada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), único hardware mencionado en la tarjeta.
- Compatibilidad con GPU de consumo: no confirmada; el paquete está generado contra ROCm/hrx-system y no se mencionan RTX 4090 ni otras GPU NVIDIA.
- Opciones de despliegue: `loom-serve` (instalación vía `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-draft/mradermacher-Huihui-Qwen3.5-9B-abliterated-loom`). La tarjeta advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aún no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de loom-port con Bazel.
- Ajustes de ejecución recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, usada en las mediciones de la tarjeta) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp están pendientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Este paquete (Huihui-Qwen3.5-9B-abliterated Q4_K_M, Loom) | 9B | 40.960 tokens | MIT | GGUF empaquetado en `.loom`, runtime hrx-loom/loom-serve | Borrador, métricas pendientes, solo AMD Strix Halo documentado |
| `mradermacher/Huihui-Qwen3.5-9B-abliterated-GGUF` | 9B | no disponible | MIT (heredada) | GGUF | Checkpoint de origen, sirve con llama.cpp y derivados |
| `huihui-ai/Huihui-Qwen3.5-9B-abliterated` | 9B | no disponible | no disponible | safetensors (upstream) | Modelo original abliterated; soporta imagen según la tarjeta de Loom |
| Qwen3.5-9B original | 9B | no disponible | no disponible | safetensors / GGUF | Modelo base sin abliterar; no se dispone de comparativa de rendimiento |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico de estas variantes.

## Limitaciones y advertencias

- Modelo "abliterated": se ha suprimido el mecanismo de rechazo, por lo que puede generar contenido sensible, dañino o inapropiado sin filtros; la licencia MIT no implica idoneidad para uso en producción orientado al público.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks que lo cuantifiquen.
- Contexto: 40.960 tokens por petición, pero solo 4.096 tokens de salida; las tareas que requieran respuestas más largas necesitan dividirse.
- Concurrencia: una sola petición simultánea; no apto para cargas con múltiples usuarios sin escalado horizontal.
- Estado de borrador: los programas provienen de loom-port `40c6eb6cf9`; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos todavía y hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: todos los gates de loom-benchmark figuran como no re-medidos; no hay garantía publicada de equivalencia con llama.cpp.
- Capacidades sin determinar: tool calling, modo razonamiento, muestreo y penalizaciones están marcados como "not determined".
- Entrada de imagen no soportada por Loom aunque el modelo upstream sí la tenga.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingüe concreto.
- Hardware: solo se documenta Strix Halo (gfx1151); no hay soporte declarado para GPU NVIDIA ni para CPU.
- Repositorio con 0 descargas y 0 "likes": no hay evidencia de uso en comunidad ni mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3.5-9B-abliterated-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Huihui-Qwen3.5-9B-abliterated-GGUF
- Modelo upstream (Huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
