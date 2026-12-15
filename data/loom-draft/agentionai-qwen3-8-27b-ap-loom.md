# loom-draft/agentionai-Qwen3.8-27B-AP-loom

## Resumen

`loom-draft/agentionai-Qwen3.8-27B-AP-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `Qwen3.8-27B-AP-Q4_K_XL.gguf`, publicado por el usuario `loom-draft` y derivado del modelo base `agentionai/Qwen3.8-27B-AP-GGUF`. No se trata de un modelo nuevo ni de un fine-tune adicional: es una conversión del GGUF original a un runtime específico, Loom, orientado a GPUs AMD (en concreto, Strix Halo / gfx1151).

El paquete se generó con la herramienta `loom-port` (commit `40c6eb6cf9`), sin intervención de un LLM en el bucle de generación, y está pensado para servirse mediante `loom-serve` o Lemonade, exponiendo una API compatible con OpenAI en `/v1/chat/completions`. La tarjeta advierte de que se trata de un runtime en estado de borrador: la versión publicada de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir estos programas, por lo que es necesario compilar `loom-serve` desde el mismo commit de `loom-port`.

Su relevancia es acotada pero específica: permite ejecutar un modelo de aproximadamente 27B parámetros cuantizado en Q4_K_XL sobre hardware AMD Ryzen AI Max+ 395 (Strix Halo) con una ventana de contexto de 40.960 tokens por petición y una concurrencia de 1 petición simultánea. La licencia declarada es MIT. El repositorio tiene un tamaño de 0,0 GB y cero descargas en el momento de la consulta, y las mediciones de rendimiento y las puertas de corrección todavía no se han vuelto a medir en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base Qwen3.8-27B-AP; no se detalla en la informacion proporcionada) |
| Parametros totales | ~27B (segun el nombre del checkpoint base; no confirmado en la tarjeta) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (checkpoint `Qwen3.8-27B-AP-Q4_K_XL.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas Loom (`.loom`) y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Backend | `loom-serve` (hrx-loom) sobre AMD ROCm / gfx1151 |
| Version de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `Qwen3.8-27B-AP`: la tarjeta solo documenta el proceso de empaquetado. El checkpoint original es un GGUF cuantizado en Q4_K_XL de un modelo de la familia Qwen3.8 con aproximadamente 27B parametros, segun la nomenclatura del identificador. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas del modelo subyacente.

Lo que sí documenta la tarjeta es el pipeline de conversión: `loom-port` (commit `40c6eb6cf9`) genera los programas `.loom` a partir del GGUF sin modificar los pesos, compilados contra `ROCm/hrx-system` (commit `4804a0259e`) con backports de runtime propios de `loom-port`. El paquete incluye `model.json` y `model.json.lock` con los ficheros fuente fijados por SHA-256, `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodología de medición. El checkpoint fuente está fijado al commit `f44c863` de `agentionai/Qwen3.8-27B-AP-GGUF`.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida máxima de 4.096 tokens configurada en el preset.
- Tool calling: estado "no determinado" en la tabla de características de la tarjeta.
- Razonamiento / modo thinking: estado "no determinado"; la tarjeta menciona una puerta de corrección `agent_think_off` para el bucle de tool calling con thinking desactivado, pero sin resultados registrados.
- Esfuerzo de razonamiento (reasoning effort): estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene según la propia tarjeta.
- Entrada/salida de audio: no aplicable.
- Decodificación especulativa: no aplicable en este paquete.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponible.

## Casos de uso

- **Asistente conversacional local sobre Strix Halo**: el paquete está diseñado para ejecutarse en un AMD Ryzen AI Max+ 395 con `loom-serve` o Lemonade, ofreciendo una API compatible con OpenAI en `http://127.0.0.1:8080/v1/chat/completions`. Es adecuado para prototipos de chat local sin depender de la nube, siempre que se acepte la concurrencia de 1 petición.
- **Procesamiento de documentos largos**: la ventana de 40.960 tokens permite pasar informes, contratos o transcripciones extensas en una sola petición, con hasta 4.096 tokens de respuesta. Útil para resúmenes y extracción de información en local.
- **Evaluación de runtimes alternativos a llama.cpp**: la tarjeta incluye puertas de corrección (`golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) pensadas para comparar Loom frente a llama.cpp sobre el mismo GGUF. El paquete sirve como banco de pruebas para validar la fidelidad numérica del runtime en hardware AMD.
- **Integración en pipelines de desarrollo con Lemonade**: el comando `lemonade pull loom-draft/agentionai-Qwen3.8-27B-AP-loom` permite incorporar el modelo a un entorno Lemonade existente, aunque la tarjeta advierte de que la versión publicada de Lemonade todavía no puede servir estos programas y requiere compilar `loom-serve` desde el commit indicado.
- **Prototipado de agentes con tool calling**: la tarjeta contempla puertas `agent` y `agent_think_off` para bucles multi-turno de tool calling, pero el estado de tool calling figura como "no determinado", por lo que este caso de uso debe validarse antes de llevarlo a producción.
- **Investigación sobre cuantización Q4_K_XL en GPUs AMD**: el paquete permite medir latencia, throughput y fidelidad de logits de un modelo de ~27B en Q4_K_XL sobre gfx1151, comparando con las referencias de llama.cpp registradas sobre el mismo GGUF.
- **Despliegue en entornos con requisitos de licencia permisiva**: la licencia MIT del paquete facilita su integración en productos comerciales, sujeto a las condiciones del checkpoint base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explícitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita. El checkpoint es un Q4_K_XL de un modelo de ~27B parámetros; el paquete está orientado a memoria unificada de Strix Halo, no a VRAM discreta.
- **GPU objetivo**: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la sección de rendimiento de la tarjeta.
- **GPU recomendadas**: no se indican alternativas (A100, H100, RTX 4090, etc.) en la información proporcionada.
- **Compatibilidad con GPU de consumo**: el paquete está pensado para Strix Halo (APU con memoria unificada); no se documenta compatibilidad con GPUs de consumo discretas.
- **Opciones de despliegue**: `loom-serve` (hrx-loom) y Lemonade. La tarjeta advierte de que `hrx-loom` 0.3.0 publicado y Lemonade no pueden servir estos programas todavía; hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- **Opciones de ejecución**: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo; es la configuración usada en las mediciones de la tarjeta) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elástico).
- **Latencia y throughput**: no disponibles; no se han vuelto a medir en Strix Halo.
- **Concurrencia**: 1 petición simultánea.
- **Tamaño del repositorio**: 0,0 GB según Hugging Face.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del paquete ni de especificaciones detalladas del checkpoint base, por lo que no es posible establecer una comparativa cuantitativa fiable. La única comparación documentada en la tarjeta es metodológica: Loom se evalúa frente a llama.cpp sobre el mismo GGUF mediante las puertas `golden`, `compare` y `kl`, pero los resultados en Strix Halo están pendientes de medición.

| Modelo | Parametros | Contexto | Licencia | Formato | Estado de benchmarks |
|---|---|---|---|---|---|
| `loom-draft/agentionai-Qwen3.8-27B-AP-loom` | ~27B (según nombre) | 40.960 tokens | MIT | Loom (`.loom`) | No medidos |
| `agentionai/Qwen3.8-27B-AP-GGUF` (checkpoint base) | ~27B (según nombre) | no disponible | MIT (heredada) | GGUF | no disponible |
| llama.cpp sobre el mismo GGUF | ~27B | no disponible | MIT | GGUF | Referencia usada por las puertas de corrección, sin valores publicados |

## Limitaciones y advertencias

- **Runtime en estado de borrador**: los programas provienen de un commit concreto de `loom-port` (`40c6eb6cf9`) y requieren compilar `loom-serve` desde ese mismo commit; la versión publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavía.
- **Sin mediciones de rendimiento ni de corrección**: todas las puertas de corrección y la comparativa frente a llama.cpp en Strix Halo figuran como "not yet re-measured"; no hay evidencia registrada de fidelidad numérica ni de latencia.
- **Capacidades sin determinar**: tool calling, razonamiento/thinking, reasoning effort y muestreo figuran como "not determined" en la tabla de características.
- **Sin soporte de imagen**: Loom no soporta entrada de imagen, aunque el modelo upstream sí la tiene según la tarjeta.
- **Concurrencia limitada a 1 petición**: no apto para cargas con múltiples usuarios simultáneos sin escalado horizontal.
- **Salida máxima de 4.096 tokens**: límite del preset `max_tokens`, puede requerir ajuste para tareas de generación larga.
- **Dependencia de hardware específico**: orientado a AMD Strix Halo (gfx1151); no se documenta compatibilidad con otras GPUs.
- **Idiomas no especificados**: no se indica qué idiomas soporta el modelo.
- **Riesgo de alucinación y sesgos**: no disponible; no hay información sobre evaluación de sesgos ni de tasas de alucinación.
- **Licencia**: MIT declarada en el paquete; el checkpoint base también declara MIT, pero conviene verificar las condiciones del modelo original Qwen subyacente antes de uso comercial.
- **Repositorio sin actividad**: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un paquete experimental sin validación comunitaria.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/agentionai-Qwen3.8-27B-AP-loom
- Checkpoint base GGUF: https://huggingface.co/agentionai/Qwen3.8-27B-AP-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
