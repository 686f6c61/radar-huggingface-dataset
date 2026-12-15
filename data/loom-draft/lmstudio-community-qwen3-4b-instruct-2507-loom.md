# loom-draft/lmstudio-community-Qwen3-4B-Instruct-2507-loom

## Resumen

Este repositorio no contiene un modelo entrenado de forma independiente, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwen3-4B-Instruct-2507-Q4_K_M.gguf` de `lmstudio-community/Qwen3-4B-Instruct-2507-GGUF`. Lo publica el usuario `loom-draft` y su propósito es permitir ejecutar el modelo Qwen3-4B-Instruct-2507 cuantizado en Q4_K_M sobre GPUs AMD mediante el runtime Loom (`hrx-loom` / `loom-serve`), orientado específicamente a hardware Strix Halo (gfx1151).

El paquete se genera con la herramienta `loom-port` (commit `40c6eb6cf9`), compilada contra `ROCm/hrx-system` (`4804a0259e`) con backports del propio runtime. Se trata de un borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo, por lo que es necesario compilar `loom-serve` desde el mismo commit de `loom-port`. El repositorio tiene 0 descargas, 0 likes y un tamaño de 0.0 GB, lo que sugiere que los pesos no están alojados aquí (se obtienen del repositorio base vía `loom-fetch`).

La relevancia es de infraestructura más que de modelado: demuestra la portabilidad de un GGUF estándar de Qwen3-4B a un runtime alternativo para GPUs AMD, con una API compatible con OpenAI y un conjunto de puertas de corrección (gates) definidas pero aún sin medir en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B-Instruct-2507); no se detalla en la información disponible |
| Parametros totales | 4B (según el nombre del modelo base; no confirmado en la ficha) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) y programas `.loom` + `weights.loom` (paquete Loom) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna ni sobre el proceso de entrenamiento en la documentación disponible. El paquete es una conversión de despliegue: toma el GGUF `Qwen3-4B-Instruct-2507-Q4_K_M.gguf` (commit `4edb920` del repositorio `lmstudio-community/Qwen3-4B-Instruct-2507-GGUF`) y genera, mediante `loom-port`, programas `.loom` que implementan el grafo de inferencia para el runtime Loom sobre AMD.

La generación se realizó sin un LLM en el bucle ("the generator alone, no LLM in the loop"), es decir, es una traducción automática del grafo y los kernels, no un ajuste fino. El paquete incluye `model.json` y `model.json.lock` con hashes SHA-256 de los ficheros fuente verificados por `loom-fetch`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodología de medición. La tarjeta declara el esquema `loom-card/3` y un generador de tarjeta con identificador `7742274`.

## Capacidades

- Generación de texto mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición.
- Salida máxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 petición simultánea.
- Tool calling: estado "not determined" (no determinado).
- Razonamiento / modo thinking: estado "not determined".
- Esfuerzo de razonamiento: no aplicable.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete está pensado para ejecutar Qwen3-4B-Instruct-2507 en el APU Ryzen AI Max+ 395 (gfx1151) mediante `loom-serve`, aprovechando el backend ROCm/hrx-system en lugar de llama.cpp.
- Servicio compatible con OpenAI en local: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, se puede conectar cualquier cliente que hable el protocolo OpenAI (SDKs de Python, Node, etc.) sin adaptadores adicionales.
- Evaluación de runtimes alternativos: útil para comparar el rendimiento y la fidelidad numérica de Loom frente a llama.cpp sobre el mismo GGUF, usando las puertas `golden`, `compare` y `kl` definidas en la tarjeta.
- Integración con Lemonade: el flujo `lemonade pull loom-draft/lmstudio-community-Qwen3-4B-Instruct-2507-loom` permite gestionar el paquete desde el gestor de modelos de Lemonade, aunque la tarjeta advierte de que la versión publicada aún no lo sirve.
- Pruebas de portabilidad de GGUF a nuevos backends: sirve como caso de estudio de cómo `loom-port` traduce un checkpoint cuantizado Q4_K_M a programas `.loom` verificables con hashes.
- Desarrollo de pipelines de inferencia con contexto largo: los 40.960 tokens por petición permiten procesar documentos de hasta ~32k tokens (el rango que cubren las puertas `golden` y `kl`), útil para resumen y QA sobre documentos extensos.
- Banco de pruebas de corrección numérica: las puertas `kernel_tests`, `logits`, `sampling` y `decision` están diseñadas para validar que la implementación Loom reproduce fielmente la matemática del modelo frente a una ejecución f32 de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados para Strix Halo (gfx1151) "not yet re-measured" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay comparativa numérica frente a llama.cpp en este paquete.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El checkpoint es Q4_K_M de un modelo de 4B, pero la tarjeta no publica cifras de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la sección de rendimiento de la tarjeta.
- Compatibilidad con GPU consumer: no disponible; el paquete está orientado a AMD vía ROCm/hrx-system y no se menciona soporte para NVIDIA ni para GPUs consumer discretas.
- Despliegue: `loom-serve` (compilado desde `loom-port` commit `40c6eb6cf9`), `loom-fetch` para descargar el paquete, y Lemonade como gestor (aunque la versión publicada aún no sirve estos programas). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Opciones de ejecución recomendadas en la tarjeta: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de completaciones en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elástico).
- Latencia y throughput: no disponibles; la tarjeta indica que las mediciones de rendimiento en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime objetivo | Estado |
|---|---|---|---|---|---|---|
| Este paquete (Qwen3-4B-Instruct-2507 Q4_K_M para Loom) | 4B (según nombre) | 40.960 tokens | GGUF + `.loom` | MIT | Loom / hrx-loom sobre AMD | Borrador, gates sin medir |
| Qwen3-4B-Instruct-2507-GGUF (lmstudio-community) | 4B (según nombre) | no disponible en esta ficha | GGUF | MIT (heredada) | llama.cpp y derivados | Checkpoint base publicado |
| Qwen3-4B-Instruct-2507 (original) | 4B (según nombre) | no disponible en esta ficha | safetensors (probable) | MIT (heredada) | Transformers, vLLM, etc. | Modelo de referencia |

La comparativa se limita a variantes del mismo modelo base porque la información proporcionada no incluye otros modelos de la misma categoría con datos verificables. No se dispone de cifras de rendimiento comparativas.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de un commit concreto de `loom-port` (`40c6eb6cf9`) y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Puertas de corrección sin medir: todas las gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", por lo que no hay evidencia registrada de corrección numérica ni de paridad con llama.cpp.
- Rendimiento no medido: la sección de rendimiento frente a llama.cpp en Strix Halo está vacía ("not yet re-measured").
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo figuran como "not determined"; no se debe asumir su funcionamiento en producción.
- Concurrencia limitada a 1 petición simultánea, lo que restringe su uso en servicios con múltiples usuarios.
- Salida máxima de 4.096 tokens por petición (preset `max_tokens`), aunque el contexto de entrada sea de 40.960 tokens.
- Idiomas soportados no disponibles en la ficha; no se puede confirmar cobertura multilingüe sin consultar la documentación del modelo base.
- Sesgos y riesgo de alucinación: no se documentan en la información disponible; deben evaluarse a partir del modelo base Qwen3-4B-Instruct-2507.
- Licencia MIT declarada en la tarjeta, pero conviene verificar la licencia del checkpoint base y de las dependencias del runtime (`hrx-loom`, `ROCm/hrx-system`) antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0.0 GB: los pesos no están alojados aquí y se obtienen del repositorio base mediante `loom-fetch`, lo que introduce una dependencia externa.
- La tarjeta advierte de que un gate sin ejecución registrada "shows no evidence"; no debe interpretarse la ausencia de fallos como aprobación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Qwen3-4B-Instruct-2507-loom
- Checkpoint base: https://huggingface.co/lmstudio-community/Qwen3-4B-Instruct-2507-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Nota: las búsquedas web devolvieron resultados de Loom (loom.com, loom.fr), que no guardan relación con este runtime de inferencia y se descartan.
