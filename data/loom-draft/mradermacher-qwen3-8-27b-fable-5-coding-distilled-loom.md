# loom-draft/mradermacher-Qwen3.8-27B-Fable-5-Coding-Distilled-loom

## Resumen

`loom-draft/mradermacher-Qwen3.8-27B-Fable-5-Coding-Distilled-loom` es un paquete de despliegue para AMD Loom, no un modelo entrenado desde cero. Empaqueta el checkpoint GGUF Q4_K_M de `mradermacher/Qwen3.8-27B-Fable-5-Coding-Distilled-GGUF` en forma de programas `.loom` y una tarjeta `model.json`, generados con la herramienta `loom-port` (sin intervención de un LLM en el proceso) contra el runtime ROCm/hrx-system.

El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) y está orientado a GPUs AMD, en concreto Strix Halo (gfx1151, Ryzen AI Max+ 395), con una ventana de contexto declarada de 40.960 tokens por petición, concurrencia de 1 petición y un máximo de 4.096 tokens de salida según el preset. Su relevancia ahora es logística más que algorítmica: permite ejecutar un modelo de la familia Qwen3.8 de 27B en hardware AMD integrado mediante el ecosistema Loom, aunque el propio autor lo califica como runtime en borrador.

El modelo subyacente es un Qwen3.8 de 27.000 millones de parámetros afinado para código y destilado (denominación "Fable-5-Coding-Distilled"), pero la información disponible sobre su arquitectura interna, datos de entrenamiento y benchmarks es muy escasa: la model card se centra en el empaquetado y en las puertas de verificación de Loom, no en las capacidades del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de la familia Qwen3.8, 27B; detalles de arquitectura no publicados en la información disponible) |
| Parametros totales | 27B (según el nombre del checkpoint base) |
| Parametros activos | No disponible |
| Longitud de contexto | 40.960 tokens por petición (límite del paquete Loom) |
| Tipos de cuantizacion | GGUF Q4_K_M (única variante empaquetada) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `weights.loom` + `tokenizer.json` + `llm_config.json`) |
| Salida máxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Decodificación especulativa | No aplicable |
| Entrada de imagen | No soportada en Loom (el modelo upstream sí la soporta) |
| Entrada/salida de audio | No aplicable |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base (tipo de transformer, número de capas, cabezas de atención, uso de MoE, etc.) ni sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo único deducible del nombre del checkpoint es que se trata de un modelo Qwen3.8 de 27B afinado para tareas de código y sometido a destilación ("Coding-Distilled").

La innovación técnica relevante de este paquete no está en el modelo sino en el runtime: `loom-port` genera programas `.loom` a partir del GGUF sin bucle de LLM, y `loom-serve` los ejecuta sobre ROCm/hrx-system. El paquete incluye un conjunto de puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida de Loom con la de llama.cpp sobre el mismo GGUF; en la versión publicada, ninguna de estas puertas tiene medición registrada para Strix Halo ("not yet re-measured").

## Capacidades

- Generación de texto y chat mediante API compatible con OpenAI.
- Afinado específico para código (según el nombre del checkpoint base "Coding-Distilled").
- Ventana de contexto de 40.960 tokens por petición.
- Salida máxima de 4.096 tokens por respuesta.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado".
- Reasoning effort: estado "no determinado".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la admite.
- Audio: no aplicable.
- Multilingüismo: no disponible.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Asistencia de código en local sobre hardware AMD: el modelo está afinado para código y el paquete permite ejecutarlo en Strix Halo (Ryzen AI Max+ 395) sin GPU dedicada, útil para entornos de desarrollo donde no se quiere enviar código a la nube.
- Autocompletado y generación de fragmentos en editores: con 40.960 tokens de contexto se puede incluir el archivo completo o varios archivos relevantes en la petición, y la API OpenAI permite integrarlo con clientes existentes (Continue, extensiones de VS Code, etc.).
- Prototipado de agentes de código de un solo paso: la API expone `/v1/chat/completions`, aunque el soporte de tool calling está sin determinar y la concurrencia es de 1, por lo que solo es adecuado para flujos secuenciales de prueba.
- Evaluación de la pila Loom frente a llama.cpp: el paquete incluye `REPORT.md` e `info.json` con el esquema de medición, y está pensado para ejecutar las puertas de corrección (`golden`, `compare`, `kl`, `agent`, etc.) sobre el mismo GGUF y comparar resultados.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su incorporación en productos internos, siempre que se respeten las condiciones del modelo base.
- Servicio de chat de propósito general en una estación de trabajo AMD: con 1 petición concurrente y 4.096 tokens de salida es viable para uso individual (resúmenes, explicaciones de código, redacción técnica), no para servicio multiusuario.
- Reproducción de inferencia determinista para auditoría: las puertas `golden` y `compare` están diseñadas para verificar coincidencia token a token con llama.cpp en modo greedy, lo que permite validar que el runtime no altera la salida del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que ninguna de las puertas de corrección tiene evidencia registrada para esa plataforma. Tampoco hay datos de MMLU, HumanEval, GSM8K ni similares para el modelo base en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Un GGUF Q4_K_M de 27B suele ocupar del orden de 16-17 GB de pesos, pero el paquete no publica la cifra exacta.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- GPU recomendadas: no disponible; el paquete está orientado a AMD ROCm/hrx-system y no menciona NVIDIA ni otras alternativas.
- Cabe en GPU de consumo: no hay confirmación para GPUs de consumo NVIDIA o AMD; el único hardware mencionado es Strix Halo.
- Opciones de despliegue:
  - Lemonade: `lemonade pull loom-draft/mradermacher-Qwen3.8-27B-Fable-5-Coding-Distilled-loom`.
  - `loom-serve` (hrx-loom 0.3.0 o build desde el commit `40c6eb6cf9` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).
  - `loom-fetch` para descargar el paquete desde Hugging Face.
  - No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Parámetros de ejecución recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo están pendientes de repetir.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/mradermacher-Qwen3.8-27B-Fable-5-Coding-Distilled-loom` | 27B | 40.960 tokens | `.loom` / Loom (AMD) | MIT | Paquete publicado, runtime en borrador |
| `mradermacher/Qwen3.8-27B-Fable-5-Coding-Distilled-GGUF` | 27B | No disponible | GGUF / llama.cpp y derivados | No disponible en la información | Checkpoint base del paquete |
| Otros modelos Qwen3.8 27B | 27B | No disponible | No disponible | No disponible | No disponible en la información |

La única comparación directa posible es con el checkpoint GGUF del que deriva: mismo modelo y cuantización Q4_K_M, pero el paquete Loom añade un runtime específico para AMD y una API OpenAI, a cambio de limitar la concurrencia a 1, fijar el contexto en 40.960 tokens y no soportar entrada de imagen. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Runtime en borrador: la model card advierte que los programas se generaron con un commit concreto de `loom-port` (`40c6eb6cf9`) y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: ninguna de las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene medición registrada en Strix Halo; no hay garantía publicada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: los resultados frente a llama.cpp en Strix Halo no se han vuelto a medir.
- Concurrencia limitada a 1 petición: no apto para servicio multiusuario sin capas adicionales de encolado.
- Contexto limitado a 40.960 tokens por petición y salida máxima de 4.096 tokens, por debajo de lo que el modelo base podría admitir.
- Tool calling, razonamiento y muestreo sin determinar: no se recomienda su uso en producción para agentes o flujos que dependan de function calling hasta verificarlo.
- Sin soporte de imagen en Loom aunque el modelo upstream sí la tenga.
- Idiomas soportados no disponibles: no se puede garantizar calidad en castellano ni en otros idiomas.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo afinado para código, su comportamiento fuera de ese dominio no está caracterizado.
- Licencia MIT del paquete, pero las condiciones del modelo base no están detalladas en la información proporcionada; conviene verificarlas antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, tamaño de repo 0.0 GB: el paquete es muy reciente y no tiene validación de la comunidad.
- Los resultados de búsqueda web obtenidos no son relevantes: corresponden a Loom (la herramienta de grabación de vídeo) y a la marca de ropa Loom, no al runtime AMD Loom.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3.8-27B-Fable-5-Coding-Distilled-loom
- Checkpoint base GGUF: https://huggingface.co/mradermacher/Qwen3.8-27B-Fable-5-Coding-Distilled-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
