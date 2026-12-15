# loom-draft/lmstudio-community-Qwen3.6-35B-A3B-loom

## Resumen

`loom-draft/lmstudio-community-Qwen3.6-35B-A3B-loom` es un paquete de despliegue para el runtime Loom (AMD ROCm) generado a partir del checkpoint GGUF `Qwen3.6-35B-A3B-Q4_K_M.gguf` de `lmstudio-community/Qwen3.6-35B-A3B-GGUF`. No es un modelo nuevo: es una conversión de un GGUF existente a un formato propietario de Loom (`.loom` programs más un `model.json`) mediante la herramienta `loom-port`, sin intervención de un LLM en el proceso de generación. El modelo subyacente es Qwen3.6-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura del checkpoint.

El interés de este repositorio es acotado: sirve para ejecutar el checkpoint Qwen3.6-35B-A3B en GPUs AMD con arquitectura gfx1151 (Ryzen AI Max+ 395 "Strix Halo") a través de `loom-serve` o Lemonade. La model card advierte explícitamente de que se trata de un runtime en borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavía, y es necesario compilar `loom-serve` desde un commit concreto de `loom-port`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB, lo que sugiere que los artefactos podrían no estar materializados o que el paquete es mínimo.

La licencia declarada es MIT, heredada del checkpoint base. Las capacidades de inferencia están limitadas por el runtime: 40.960 tokens de contexto por petición, 1 petición concurrente, 4.096 tokens máximos de salida y sin soporte de entrada de imagen, aunque el modelo upstream sí la tenga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), según nomenclatura del checkpoint base Qwen3.6-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 40.960 tokens por petición (límite impuesto por el preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` para Loom |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD gfx1151 (Ryzen AI Max+ 395 "Strix Halo") |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.6-35B-A3B, un transformer con arquitectura Mixture of Experts: 35.000 millones de parámetros totales con 3.000 millones activos por token. Esta configuración permite un coste computacional por token comparable al de un modelo denso de 3B, manteniendo la capacidad de representación de un modelo de 35B. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento.

El paquete Loom en sí no modifica los pesos: `loom-port` genera programas `.loom` y un `model.json` a partir del GGUF `Qwen3.6-35B-A3B-Q4_K_M.gguf` (commit `68a3485` del repositorio `lmstudio-community/Qwen3.6-35B-A3B-GGUF`). La generación se hizo con `loom-port` en el commit `40c6eb6cf9`, compilado contra `ROCm/hrx-system` en el commit `4804a0259e` con backports del runtime. No hay innovaciones de decodificación especulativa ni de atención lineal: la model card indica explícitamente "not applicable" para speculative decoding y reasoning effort.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, suficiente para documentos de 1k-32k tokens según los gates de corrección descritos.
- Tool calling: estado "not determined" en la model card; no hay evidencia registrada de que funcione.
- Razonamiento / thinking: estado "not determined"; no hay evidencia registrada.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no aplicable.
- Sampling: estado "not determined"; no hay evidencia registrada de que temperature, top_k, seed, min_p o penalizaciones funcionen según especificación.
- Concurrencia: 1 petición concurrente.
- Multilingüismo: no disponible (no se declaran idiomas soportados).

## Casos de uso

- Inferencia local en AMD Strix Halo: el paquete está diseñado para ejecutar Qwen3.6-35B-A3B en GPUs gfx1151 (Ryzen AI Max+ 395) mediante `loom-serve` o Lemonade, aprovechando la arquitectura MoE para reducir el coste por token en hardware de consumo con memoria unificada.
- Evaluación de runtime Loom: útil para desarrolladores que quieran probar el runtime Loom frente a llama.cpp en el mismo GGUF, comparando tokens greedy y log-probs top-5 mediante los gates `golden` y `compare`.
- Servidor local de chat con API OpenAI: `loom-serve` expone `/v1/chat/completions`, de modo que se puede integrar en clientes que hablen el protocolo OpenAI sin adaptadores adicionales.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición, se pueden pasar documentos de hasta ~32k tokens para resumen o extracción, aunque el rendimiento no está re-medido en Strix Halo.
- Experimentación con cuantización Q4_K_M: el checkpoint de origen es Q4_K_M, lo que permite evaluar la calidad de esta cuantización en tareas de chat corto y documentos de 1k-32k tokens.
- Integración con Lemonade: el flujo `lemonade pull loom-draft/lmstudio-community-Qwen3.6-35B-A3B-loom` está documentado, aunque la model card advierte de que las versiones publicadas de Lemonade aún no pueden servir estos programas.
- Benchmarking de kernels generados: los gates `kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling` y `logits` permiten validar los kernels generados por `loom-port` contra implementaciones de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados para este paquete "are not yet re-measured" en Strix Halo (gfx1151), y todos los gates de corrección aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El checkpoint es Q4_K_M de un modelo MoE de 35B totales / 3B activos, pero no se declara el consumo de memoria del paquete Loom.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- GPU recomendadas: no disponible; el paquete está orientado a AMD gfx1151 y no se mencionan otras.
- Cabe en consumer GPU: no disponible; Strix Halo es un APU con memoria unificada, no una GPU discreta de consumo.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de `loom-port`) y Lemonade (con la advertencia de que las versiones publicadas aún no sirven estos programas). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: no disponibles; la model card indica que los resultados para este paquete no se han re-medido.
- Concurrencia: 1 petición concurrente.
- Configuración de memoria: `--pool_backing=fixed` compromete el pool de memoria por adelantado; `completion_spin_ns=4294967295` activa espera activa para completaciones de GPU (consume CPU mientras hay trabajo en GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `loom-draft/lmstudio-community-Qwen3.6-35B-A3B-loom` | 35B totales / 3B activos (MoE) | 40.960 tokens (preset Loom) | MIT | Repo Loom, 0 descargas | Runtime en borrador; gates sin re-medir |
| `lmstudio-community/Qwen3.6-35B-A3B-GGUF` | 35B totales / 3B activos (MoE) | no disponible | MIT (heredada) | GGUF estándar | Checkpoint de origen, cuantización Q4_K_M |
| Qwen3.6-35B-A3B (upstream) | 35B totales / 3B activos (MoE) | no disponible | MIT | Repositorio Qwen | Modelo original; soporta imagen según la model card |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Gates de corrección sin evidencia: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo. Un gate sin ejecución registrada no muestra evidencia.
- Tool calling, razonamiento/thinking y sampling: estado "not determined"; no hay evidencia de que funcionen correctamente.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream sí la tenga.
- Concurrencia limitada a 1 petición concurrente, lo que impide servir cargas multi-usuario.
- Contexto limitado a 40.960 tokens por petición por el preset de Loom, no por el modelo.
- Salida máxima de 4.096 tokens por el preset `max_tokens`.
- Idiomas soportados no declarados; no se puede asumir multilingüismo sin verificación.
- Sesgos y riesgo de alucinación: no se documentan en la información proporcionada; al ser un modelo de 35B en cuantización Q4_K_M, se espera degradación respecto a precisión completa, pero no hay mediciones.
- Tamaño de repo 0,0 GB y 0 descargas: los artefactos podrían no estar materializados o el paquete es mínimo; conviene verificar antes de depender de él en producción.
- Licencia MIT heredada del checkpoint base; no se declaran restricciones adicionales específicas del paquete Loom.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Qwen3.6-35B-A3B-loom
- Checkpoint base GGUF: https://huggingface.co/lmstudio-community/Qwen3.6-35B-A3B-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- loom-port (commit de generación): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
