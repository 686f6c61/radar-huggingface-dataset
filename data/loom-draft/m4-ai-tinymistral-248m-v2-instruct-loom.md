# loom-draft/M4-ai-TinyMistral-248M-v2-Instruct-loom

## Resumen

Este repositorio no contiene un modelo entrenado de nuevo, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente por la herramienta `loom-port` a partir del checkpoint GGUF `TinyMistral-248M-v2-Instruct.Q4_K_M.gguf` de M4-ai. El modelo subyacente es TinyMistral-248M-v2-Instruct, un transformer de aproximadamente 248 millones de parámetros derivado de la familia Mistral y ajustado para instrucciones, distribuido bajo licencia MIT.

La relevancia de este paquete es de infraestructura, no de capacidad del modelo: permite ejecutar el GGUF sin modificar sobre GPUs AMD mediante el runtime hrx-loom (ROCm), con una API compatible con OpenAI en `/v1/chat/completions`. El paquete está etiquetado como "draft runtime": requiere compilar `loom-serve` desde un commit concreto de `loom-port` (85a695125d) contra ROCm/hrx-system (cffb8e5e85), porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo.

El modelo es de tamaño muy reducido (248M), adecuado para pruebas de runtime, prototipado ligero y validación de pipelines, no para tareas de razonamiento complejo o producción de alta calidad. El paquete declara 32.768 tokens de contexto por petición y 4.096 tokens máximos de salida, con una sola petición concurrente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mistral (familia TinyMistral); detalles de capas y cabezas no disponibles |
| Parametros totales | ~248M (según el nombre del checkpoint base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens por petición (según la tarjeta del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles en este paquete |
| Idiomas soportados | No disponible (la tarjeta no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas Loom (`program/*.loom`, `weights.loom`) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| Runtime | hrx-loom / loom-serve sobre ROCm (AMD), con Lemonade como cliente |

## Arquitectura y entrenamiento

El modelo subyacente es TinyMistral-248M-v2-Instruct, un transformer decoder-only de la familia Mistral con aproximadamente 248 millones de parámetros, ajustado para instrucciones. La información disponible no detalla el número de capas, cabezas de atención, dimensión de embedding, tamaño de vocabulario ni la composición del dataset de entrenamiento o si se aplicó RLHF/DPO; estos datos deben consultarse en la tarjeta del checkpoint base M4-ai/TinyMistral-248M-v2-Instruct-GGUF.

El paquete Loom en sí no entrena ni modifica pesos: `loom-port` genera programas `.loom` (kernels y grafo de ejecución) a partir del GGUF Q4_K_M y del `llm_config.json`, sin intervención de un LLM en el bucle de generación. Incluye `tokenizer.json`, `model.json` con hashes sha256 de los ficheros fuente, `info.json` con mediciones y evidencia de gates, y `REPORT.md` con el procedimiento de medición. La decodificación especulativa no aplica en este paquete.

## Capacidades

- Generación de texto conversacional en formato chat (API OpenAI-style `/v1/chat/completions`).
- Ajuste para instrucciones (variante Instruct del checkpoint base).
- Contexto de hasta 32.768 tokens por petición y hasta 4.096 tokens de salida.
- Tool calling: estado "not determined" en la tarjeta (no verificado).
- Razonamiento / modo thinking: estado "not determined" (no verificado).
- Razonamiento multi-paso o agentes: estado "not determined"; existe un gate `agent` definido pero sin medición registrada.
- Entrada de imagen: no aplica.
- Entrada/salida de audio: no aplica.
- Multilingüismo: no declarado en la tarjeta.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined" (gate `sampling` sin medir).

## Casos de uso

- Validación de kernels y del runtime Loom en GPUs AMD: el paquete sirve como banco de pruebas para ejecutar los gates de corrección (`golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) frente a la referencia de llama.cpp sobre el mismo GGUF.
- Prototipado de integraciones con la API OpenAI-compatible: permite desarrollar clientes que llamen a `/v1/chat/completions` contra `loom-serve` sin depender de modelos grandes, usando el preset de 32.768 tokens de contexto.
- Pruebas de despliegue en Strix Halo (gfx1151): el paquete está orientado a AMD Ryzen AI Max+ 395 y permite medir latencia y throughput en esa plataforma una vez re-medidos los resultados (actualmente sin re-medir).
- Generación de texto ligera en entornos con recursos muy limitados: con 248M parámetros en Q4_K_M, el modelo cabe en cualquier GPU con unos pocos cientos de MB de VRAM, útil para demos y tests de humo.
- Evaluación de la cadena Lemonade + hrx-loom: permite probar `lemonade pull` y el flujo `loom-fetch`/`loom-serve` de extremo a extremo con un modelo pequeño y rápido de cargar.
- Comparación de fidelidad numérica frente a llama.cpp: los gates `kl` y `logits` comparan las probabilidades de Loom con la matemática exacta del modelo (ejecución f32 del mismo GGUF), lo que convierte este paquete en un caso de estudio para validar implementaciones de cuantización Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

En cuanto a rendimiento del runtime, la tarjeta indica que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir todavía", y todos los gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay cifras de latencia ni throughput publicadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 248M parámetros en Q4_K_M el peso ronda unos 150-200 MB, más overhead de contexto y pool de memoria del runtime.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) según la tarjeta; el runtime es ROCm/hrx-loom, por lo que el soporte es para GPUs AMD.
- GPU consumer: por tamaño, cabría en GPUs AMD con ROCm; no se declara compatibilidad con NVIDIA ni con GPUs consumer concretas.
- Opciones de despliegue: `loom-serve` (compilado desde el commit 85a695125d de loom-port con Bazel), Lemonade (`lemonade pull loom-draft/M4-ai-TinyMistral-248M-v2-Instruct-loom`), y `loom-fetch` para descargar el paquete desde Hugging Face.
- Ajustes de ejecución recomendados en la tarjeta: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de completions en GPU) y `--pool_backing=fixed` (pool de memoria fijo).
- Latencia y throughput: no disponibles (sin mediciones registradas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| TinyMistral-248M-v2-Instruct (Loom, este paquete) | ~248M | 32.768 | MIT | Loom sobre ROCm/hrx-loom | Draft runtime, gates sin re-medir |
| M4-ai/TinyMistral-248M-v2-Instruct-GGUF | ~248M | No disponible en la info | MIT (heredada) | GGUF (llama.cpp) | Checkpoint base sin modificar |
| Locutusque/TinyMistral-248M-v2-Instruct | ~248M | No disponible | No disponible | Transformers / GGUF | Modelo referenciado en el ejemplo de petición de la tarjeta |
| Modelos de ~250M comparables (p. ej. variantes TinyLlama/SmolLM) | ~250M-360M | No disponible | Variable | GGUF / Transformers | No se dispone de datos de benchmarks en la información proporcionada |

No hay datos de rendimiento comparativo en la información disponible; la comparación se limita a parámetros, contexto declarado, licencia y formato de despliegue.

## Limitaciones y advertencias

- El paquete está marcado como "draft runtime": hrx-loom 0.3.0 y Lemonade no pueden servirlo todavía; es necesario compilar `loom-serve` desde el commit 85a695125d de loom-port.
- Todos los gates de corrección figuran como "not yet re-measured": no hay evidencia registrada de fidelidad numérica frente a llama.cpp en esta versión.
- Tool calling, razonamiento/thinking, effort de razonamiento y muestreo están marcados como "not determined": no deben asumirse en producción.
- Concurrencia limitada a 1 petición; no apto para cargas con múltiples usuarios simultáneos.
- Modelo de 248M parámetros: capacidad de razonamiento, código y matemáticas muy limitada; riesgo alto de alucinación y de respuestas incoherentes en tareas complejas.
- Idiomas soportados no declarados; no hay garantía de calidad multilingüe.
- Licencia MIT: permite uso comercial, pero el modelo base y sus derivados deben verificarse en la tarjeta de M4-ai por si hubiera condiciones adicionales.
- Dependencia de ROCm/AMD: no se declara soporte para GPUs NVIDIA ni para CPU.
- El tamaño del repositorio aparece como 0.0 GB en los metadatos de Hugging Face, lo que puede indicar que los ficheros de pesos no están incluidos o que los metadatos no se han actualizado.

## Enlaces

- Paquete Loom en Hugging Face: https://huggingface.co/loom-draft/M4-ai-TinyMistral-248M-v2-Instruct-loom
- Checkpoint base GGUF: https://huggingface.co/M4-ai/TinyMistral-248M-v2-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Repositorio loom-port (commit referenciado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
