# loom-draft/0bserverx-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

`loom-draft/0bserverx-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` es un paquete de despliegue para AMD Loom (un runtime de inferencia sobre ROCm/hrx-system) que empaqueta el checkpoint GGUF `0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF`, en concreto su variante `RVN-Q4_K_M.gguf`. No es un modelo nuevo ni un ajuste fino: es una conversión de formato generada con la herramienta `loom-port` (sin LLM en el bucle) que traduce el GGUF a programas `.loom` y un `model.json` consumibles por `loom-serve` y Lemonade. El autor del repositorio es `loom-draft`, con licencia MIT y fecha de creación 15 de diciembre de 2026.

El interés es fundamentalmente de infraestructura: permite ejecutar un modelo de la familia Qwen3.8 de 27.000 millones de parámetros cuantizado a Q4_K_M sobre GPUs AMD con backend ROCm, con una API compatible con OpenAI (`/v1/chat/completions`). La model card advierte de que se trata de un runtime en borrador (`loom-port 40c6eb6cf9`, construido contra `ROCm/hrx-system 4804a0259e`) y que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavía no pueden servirlo sin recompilar `loom-serve`.

El modelo subyacente se presenta como una versión "abliterated" y "uncensored" de Qwen3.8-27B, es decir, con las capas de rechazo atenuadas mediante técnicas de edición de pesos. El repositorio tiene 0 descargas, 0 likes y un tamaño de 0,0 GB en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8); detalles de capas y atención no disponibles |
| Parametros totales | ~27B (según el nombre del checkpoint base); no confirmado en la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (RVN-Q4_K_M.gguf); otras variantes no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| Backend | AMD Loom sobre ROCm/hrx-system (gfx1151, Strix Halo) |
| API | Compatible con OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo subyacente: solo indica que es un checkpoint GGUF de la familia Qwen3.8-27B, en cuantización Q4_K_M, y que el paquete Loom se genera con `loom-port` a partir de ese GGUF sin modificar. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. El sufijo "Heretic-Abliterated-Uncensored" del nombre sugiere una edición de pesos orientada a reducir los comportamientos de rechazo, pero el procedimiento concreto no está descrito en la model card proporcionada.

La innovación técnica relevante de este repositorio no está en el modelo sino en el runtime: los pesos GGUF se traducen a programas `.loom` ejecutables por `loom-serve`, con soporte de `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). La decodificación especulativa figura como "no aplicable" en la tabla de características.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, con un máximo de 4.096 tokens de salida.
- Soporte de tool calling: marcado como "not determined" en la model card; no hay evidencia registrada.
- Razonamiento / modo thinking: marcado como "not determined"; no hay evidencia registrada.
- Esfuerzo de razonamiento (reasoning effort): "not determined".
- Entrada de imagen: no soportada por Loom, aunque el modelo original sí la tiene según la model card.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperatura, top_k, semilla, penalizaciones): "not determined".
- Capacidades multilingües: no disponibles.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo (gfx1151): el paquete está pensado para ejecutar un modelo de ~27B en cuantización Q4_K_M sobre el APU Ryzen AI Max+ 395, aprovechando la memoria unificada y el backend ROCm. Es el escenario principal y el único documentado explícitamente.
- Servidor de chat compatible con OpenAI en local: `loom-serve` expone `/v1/chat/completions`, de modo que clientes y SDKs que hablan el protocolo de OpenAI pueden apuntar a `http://127.0.0.1:8080` sin cambios de código.
- Integración con Lemonade: el flujo `lemonade pull loom-draft/...` permite gestionar el paquete desde el gestor de modelos de Lemonade, útil para entornos de escritorio con GPU AMD.
- Evaluación comparativa de runtimes: el paquete incluye puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, `agent`, etc.) diseñadas para comparar Loom contra llama.cpp sobre el mismo GGUF, lo que lo hace adecuado para validar la fidelidad numérica de un backend ROCm.
- Procesamiento de documentos largos de hasta ~40k tokens: el contexto de 40.960 tokens permite resumir o extraer información de documentos extensos en una sola petición, siempre que se acepte el límite de 4.096 tokens de salida y la ausencia de concurrencia.
- Experimentación con modelos sin filtros de rechazo: el checkpoint base "abliterated/uncensored" puede usarse en investigación sobre comportamiento de modelos editados, con las advertencias de seguridad correspondientes.
- Reproducción de entornos de desarrollo en macOS o Linux con GPU AMD: al distribuirse como programas `.loom` con hashes fijados en `model.json.lock`, `loom-fetch` verifica la integridad de los ficheros fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" para este paquete, y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Una puerta sin ejecución registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Para un modelo de ~27B en Q4_K_M, la estimación habitual ronda los 16-18 GB de pesos, más overhead de contexto y KV cache; el dato no está confirmado por el autor.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada; es la única plataforma mencionada.
- GPU NVIDIA: no soportada por este paquete (backend ROCm/hrx-system).
- Compatibilidad con GPU de consumo: no confirmada; el paquete está orientado a APUs AMD con memoria unificada grande.
- Despliegue: `loom-serve` (incluido en `hrx-loom`), Lemonade (`lemonade pull`) y, en su defecto, compilación manual con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port`.
- Concurrencia: 1 petición simultánea.
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/0bserverx-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` | ~27B | 40.960 | `.loom` (desde GGUF Q4_K_M) | MIT | Runtime Loom sobre ROCm; gates sin medir |
| `0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` | ~27B | no disponible | GGUF (Q4_K_M y otras) | no disponible | Checkpoint base; ejecutable con llama.cpp |
| Qwen3.8-27B original | ~27B | no disponible | safetensors / GGUF | no disponible | Modelo de referencia sin edición de pesos |
| llama.cpp como backend alternativo | — | — | GGUF | MIT | Referencia de corrección usada por las puertas de Loom |

La comparativa se limita a la información disponible; no se han encontrado datos de benchmarks que permitan contrastar rendimiento entre estas opciones.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port 40c6eb6cf9` contra `ROCm/hrx-system 4804a0259e`; las versiones publicadas `hrx-loom 0.3.0` y Lemonade no pueden servirlos todavía sin recompilar `loom-serve`.
- Sin evidencia de corrección: todas las puertas de la tabla de corrección figuran como "not yet re-measured"; no hay garantía verificada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en Strix Halo para este paquete.
- Funcionalidades sin determinar: tool calling, modo thinking, esfuerzo de razonamiento y muestreo están marcados como "not determined".
- Visión no soportada: el modelo original acepta imágenes, pero Loom no; la entrada de imagen está deshabilitada en este paquete.
- Concurrencia limitada a una petición; no apto para cargas de producción con múltiples usuarios simultáneos.
- El checkpoint base es "uncensored/abliterated": cabe esperar una menor tendencia al rechazo de peticiones dañinas, con los riesgos de seguridad y cumplimiento que ello implica en producción.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint base no aparece en la información proporcionada; conviene verificarla antes de uso comercial.
- Idiomas soportados no documentados.
- Sesgos conocidos y riesgo de alucinación: no documentados en la model card; son los propios del modelo base Qwen3.8-27B, no evaluados aquí.
- Los resultados de búsqueda web devueltos corresponden a productos no relacionados (Loom como grabador de pantalla y marca de ropa), por lo que no aportan información técnica sobre este modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/0bserverx-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Checkpoint base GGUF: https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
