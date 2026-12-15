# loom-draft/lmstudio-community-gemma-4-31B-it-QAT-loom

## Resumen

`loom-draft/lmstudio-community-gemma-4-31B-it-QAT-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `lmstudio-community/gemma-4-31B-it-QAT-GGUF` (concretamente `gemma-4-31B-it-QAT-Q4_0.gguf`). No es un modelo entrenado desde cero: es una conversión de un GGUF ya cuantizado a un formato ejecutable por el runtime Loom, orientado a GPUs AMD (en la documentación se cita Strix Halo, gfx1151).

El paquete está publicado por el usuario `loom-draft` y generado con la herramienta `loom-port` (commit `40c6eb6cf9`), compilada contra `ROCm/hrx-system` (`4804a0259e`) con backports de runtime. La tarjeta advierte explícitamente de que se trata de un runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavía, por lo que hay que compilar `loom-serve` desde el mismo commit de `loom-port`.

El interés práctico es acotado pero claro: permite ejecutar un Gemma de 31B cuantizado en Q4_0 sobre hardware AMD con una API compatible con OpenAI (`/v1/chat/completions`), con 40.960 tokens de contexto por petición y un máximo de 4.096 tokens de salida. El repositorio tiene 0 descargas, 0 likes y un tamaño de 0,0 GB en el momento de la consulta, lo que sugiere un artefacto de borrador sin validación pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del checkpoint base Gemma 4 31B; no se detalla en la tarjeta) |
| Parametros totales | 31B (según el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_0 (checkpoint GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) convertido a programas `.loom` y `weights.loom` |
| Máximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| Runtime | Loom (`loom-serve`), backend AMDGPU (ROCm/hrx-system) |
| API | Compatible con OpenAI: `/v1/chat/completions` |

## Arquitectura y entrenamiento

La tarjeta no describe la arquitectura interna del modelo ni su proceso de entrenamiento: el paquete es una conversión de formato, no un entrenamiento. Lo que sí se documenta es el pipeline de generación: `loom-port` (commit `40c6eb6cf9`) traduce el GGUF `gemma-4-31B-it-QAT-Q4_0.gguf` a programas `.loom` y un fichero `weights.loom`, junto con `tokenizer.json` y `llm_config.json`. La generación se hizo "the generator alone, no LLM in the loop", es decir, sin intervención de un modelo en el proceso de portado.

El checkpoint de origen es un modelo Gemma 4 31B instruction-tuned con QAT (quantization-aware training) y cuantización Q4_0. La tarjeta del paquete Loom no aporta datos sobre número de tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones técnicas del modelo base; toda esa información correspondería a la documentación de Google y de `lmstudio-community`, no incluida aquí. El runtime Loom sí declara algunas características de ejecución: `completion_spin_ns=4294967295` para espera activa de completions en GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, adecuado para documentos largos y conversaciones multi-turno extensas.
- Tool calling / function calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / thinking: estado "not determined"; el campo "reasoning effort" figura como "not applicable".
- Decodificación especulativa: "not applicable" en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Muestreo (temperature, top_k, seed): estado "not determined".
- Capacidades multilingües: no disponibles en la información proporcionada.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Asistente conversacional local sobre GPU AMD: el paquete expone `/v1/chat/completions` con 40.960 tokens de contexto, por lo que puede usarse como backend de un chat privado en una máquina con Strix Halo sin depender de la nube.
- Procesamiento de documentos largos: con 40.960 tokens de ventana se pueden resumir o extraer información de informes, contratos o transcripciones que no cabrían en modelos de 8k-16k de contexto.
- Integración en pipelines con cliente OpenAI: al ser compatible con la API de OpenAI, cualquier SDK existente (openai-python, LiteLLM, etc.) puede apuntar a `http://127.0.0.1:8080` cambiando la base URL.
- Prototipado de agentes en local: aunque el tool calling está "not determined", la API permite probar bucles multi-turno y evaluar el comportamiento antes de pasar a producción.
- Evaluación comparativa de runtimes: el paquete incluye `REPORT.md` y `info.json` con las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`), útil para comparar Loom frente a llama.cpp sobre el mismo GGUF.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su redistribución interna, siempre que se respeten las condiciones del modelo base.
- Banco de pruebas para portar modelos a Loom: al ser un paquete generado automáticamente con `loom-port`, sirve como referencia para validar el generador en otros checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la tarjeta. Como referencia orientativa, un modelo de 31B en Q4_0 ocupa del orden de 17-19 GB de pesos, más overhead de contexto y KV cache; el dato no está confirmado en la información proporcionada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), única plataforma mencionada en la documentación.
- Cabe en GPU de consumo: no disponible; la tarjeta solo cita Strix Halo, que es una APU con memoria unificada, no una GPU discreta de consumo.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade mediante `lemonade pull loom-draft/lmstudio-community-gemma-4-31B-it-QAT-loom` (con la advertencia de que las versiones publicadas aún no sirven estos programas).
- Latencia y throughput: no disponibles; las mediciones "are not yet re-measured".
- Flags relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/lmstudio-community-gemma-4-31B-it-QAT-loom` | 31B | 40.960 | Loom (`.loom`) | MIT | Runtime borrador, solo AMDGPU/Strix Halo documentado, 1 petición concurrente |
| `lmstudio-community/gemma-4-31B-it-QAT-GGUF` | 31B | no disponible | GGUF (Q4_0) | MIT (según el paquete) | Checkpoint de origen; ejecutable con llama.cpp/LM Studio |
| Gemma 4 31B it (upstream) | 31B | no disponible | safetensors (no confirmado) | no disponible | Modelo base; la tarjeta indica que soporta imagen y audio, que Loom no soporta |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `40c6eb6cf9` contra `ROCm/hrx-system` `4804a0259e`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavía. Hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: todas las puertas (`golden`, `compare`, `kl`, `agent`, `sampling`, etc.) figuran como "not yet re-measured". No hay garantía documentada de que la salida coincida con la referencia de llama.cpp.
- Tool calling y razonamiento sin determinar: el estado es "not determined", por lo que no se recomienda asumir soporte en producción.
- Modalidades recortadas: la entrada de imagen y el audio, presentes en el modelo upstream, no están soportadas por Loom.
- Concurrencia limitada a 1 petición simultánea, lo que descarta escenarios de alta concurrencia.
- Contexto efectivo de 40.960 tokens por petición y salida máxima de 4.096 tokens (preset `max_tokens`).
- Sin datos de idiomas soportados ni de sesgos conocidos en la información proporcionada.
- Riesgo de alucinación: no evaluado en este paquete; no hay benchmarks ni puertas de calidad registradas.
- Licencia MIT declarada en la tarjeta del paquete, pero las condiciones del modelo base (Gemma) deben verificarse en la documentación de Google antes de uso comercial.
- Repositorio sin tracción: 0 descargas, 0 likes y tamaño de 0,0 GB en el momento de la consulta; conviene verificar la integridad de los ficheros antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-4-31B-it-QAT-loom
- Checkpoint base: https://huggingface.co/lmstudio-community/gemma-4-31B-it-QAT-GGUF
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
