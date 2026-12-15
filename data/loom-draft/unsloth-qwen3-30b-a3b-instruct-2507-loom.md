# loom-draft/unsloth-Qwen3-30B-A3B-Instruct-2507-loom

## Resumen

`loom-draft/unsloth-Qwen3-30B-A3B-Instruct-2507-loom` es un paquete de ejecución en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen3-30B-A3B-Instruct-2507-GGUF`, concretamente la variante `Qwen3-30B-A3B-Instruct-2507-UD-Q4_K_XL.gguf`. El paquete lo publica el autor `loom-draft` mediante la herramienta `loom-port` (commit `40c6eb6cf9`), sin bucle de LLM en la generación, y está pensado para el runtime Loom de ROCm (`hrx-system`).

El modelo subyacente es Qwen3-30B-A3B-Instruct-2507, un transformer de mezcla de expertos (MoE) con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, ajustado para instrucciones. Este paquete no modifica los pesos: su valor está en traducir el GGUF a programas Loom ejecutables sobre GPUs AMD, en particular el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

Es relevante ahora porque abre la inferencia de un MoE de 30B en cuantización Q4 a un runtime alternativo a llama.cpp sobre hardware AMD integrado, con API compatible con OpenAI (`/v1/chat/completions`), aunque el propio autor advierte de que se trata de un runtime en borrador y de que las mediciones de rendimiento y las puertas de corrección aún no se han vuelto a medir para esta plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen3-30B-A3B-Instruct-2507); paquete de programas Loom generados |
| Parametros totales | 30B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base, MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite configurado en el preset Loom) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (checkpoint de origen); el paquete Loom usa pesos `weights.loom` derivados de ese GGUF |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y `weights.loom` + `program/*.loom` (paquete Loom) |

Otros datos del paquete: tamaño del repositorio 0,0 GB; salida máxima configurada de 4.096 tokens (`max_tokens` del preset); concurrencia de 1 petición simultánea; esquema de tarjeta `loom-card/3`; generador de tarjeta `7742274`.

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-30B-A3B-Instruct-2507, es un transformer de mezcla de expertos con 30B parámetros totales y unos 3B activos por token, en su versión Instruct de julio de 2025. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card original de Qwen y no están incluidos aquí.

El paquete Loom en sí no es un reentrenamiento: `loom-port` traduce el GGUF `Qwen3-30B-A3B-Instruct-2507-UD-Q4_K_XL.gguf` (checkpoint `eea7b2b` de `unsloth/Qwen3-30B-A3B-Instruct-2507-GGUF`) a programas `.loom` y pesos `weights.loom`, junto con `tokenizer.json` y `llm_config.json`. La generación se hizo con `loom-port` en el commit `40c6eb6cf9`, compilado contra ROCm/hrx-system `4804a0259e` con backports del runtime. El paquete incluye `model.json` y `model.json.lock` con los ficheros fuente fijados por sha256, que `loom-fetch` verifica.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida máxima de 4.096 tokens por respuesta según el preset.
- Tool calling: estado "no determinado" en la tarjeta del paquete.
- Razonamiento / modo thinking: estado "no determinado"; el campo "reasoning effort" figura como no aplicable.
- Decodificación especulativa: no aplicable en este paquete.
- Entrada de imagen y entrada/salida de audio: no aplicables.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local sobre Strix Halo: el paquete expone `/v1/chat/completions` y se puede consumir con `curl` o cualquier cliente compatible con OpenAI, lo que permite integrar un MoE de 30B en un equipo con APU AMD Ryzen AI Max+ 395 sin depender de llama.cpp.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición, es adecuado para resumir contratos, informes técnicos o transcripciones extensas en una sola pasada, siempre que la salida quepa en los 4.096 tokens configurados.
- Prototipado de agentes y pipelines de evaluación: la API HTTP estándar facilita conectar el modelo a frameworks de orquestación; conviene validar antes el soporte real de tool calling, que la tarjeta marca como no determinado.
- Inferencia privada en local: al ejecutarse con `loom-serve` sobre `amdgpu://`, los datos no salen del equipo, lo que encaja en escenarios con requisitos de confidencialidad (borradores legales, documentación interna).
- Evaluación comparativa de runtimes: el paquete está diseñado para medirse frente a llama.cpp con las puertas de corrección de `loom-benchmark` (`golden`, `compare`, `kl`, `sampling`, `agent`, etc.), por lo que sirve como banco de pruebas para validar la fidelidad numérica de Loom frente a la referencia.
- Despliegue con Lemonade: el flujo `lemonade pull loom-draft/unsloth-Qwen3-30B-A3B-Instruct-2507-loom` permite levantar el modelo desde un gestor de servidores locales, útil para demos y entornos de desarrollo en escritorio.
- Desarrollo de kernels y backends ROCm: al incluir `REPORT.md` con el método de medición y `info.json` con evidencias de las puertas, es un artefacto útil para quien trabaja en la pila hrx-system y quiere reproducir resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La tarjeta del paquete tampoco incluye mediciones de rendimiento para Strix Halo: indica explícitamente que "the results for this package are not yet re-measured", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia del checkpoint de origen, un GGUF Q4_K_XL de un MoE de 30B ocupa del orden de 17-19 GB en disco, pero el paquete no publica su huella en memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la tarjeta y las etiquetas (`strix-halo`).
- GPU recomendadas: no se listan otras; el runtime usa `--device=amdgpu://`, por lo que requiere GPUs AMD con ROCm.
- Compatibilidad con GPU de consumo: Strix Halo es un APU con memoria unificada; no hay datos sobre otras GPUs de consumo.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull`). La tarjeta advierte de que las versiones publicadas hrx-loom 0.3.0 y Lemonade aún no pueden servir estos programas: hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de ejecución relevantes: `--pool_backing=fixed` (reserva el pool de memoria por adelantado) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU; consume CPU mientras hay trabajo en GPU).
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp no se han vuelto a medir para este paquete.

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom) | unsloth/Qwen3-30B-A3B-Instruct-2507-GGUF | Ejecución con llama.cpp del mismo GGUF |
|---|---|---|---|
| Modelo base | Qwen3-30B-A3B-Instruct-2507 | Qwen3-30B-A3B-Instruct-2507 | Qwen3-30B-A3B-Instruct-2507 |
| Parámetros | 30B totales / ~3B activos | 30B totales / ~3B activos | 30B totales / ~3B activos |
| Contexto | 40.960 tokens por petición (preset Loom) | Según runtime | Según configuración |
| Formato | Programas `.loom` + `weights.loom` | GGUF (incluye UD-Q4_K_XL) | GGUF |
| Licencia | MIT | MIT (según el paquete) | MIT (según el paquete) |
| Runtime | hrx-loom / Lemonade (borrador) | Cualquiera compatible con GGUF | llama.cpp |
| Madurez | Borrador; puertas de corrección sin re-medir | Publicado por unsloth | Runtime ampliamente usado |
| Disponibilidad | 1 descarga, 0 likes; repo de 0,0 GB | Checkpoint de referencia | — |

No se dispone de datos de rendimiento comparativo entre Loom y llama.cpp para este paquete en Strix Halo, por lo que la comparativa se limita a formato, runtime y madurez.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de `loom-port` `40c6eb6cf9` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavía; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencias de corrección: todas las puertas de corrección figuran como "not yet re-measured"; no hay evidencia registrada de fidelidad numérica frente a llama.cpp ni de que el muestreo, el tool calling o el bucle de agentes funcionen como se especifica.
- Rendimiento desconocido: no hay mediciones de latencia ni throughput en Strix Halo para este paquete.
- Funcionalidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined"; no deben asumirse en producción sin validación previa.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens, lo que restringe escenarios de alto tráfico o respuestas muy largas.
- Dependencia de hardware AMD: el runtime usa `amdgpu://` y ROCm; no hay soporte documentado para NVIDIA ni para CPU.
- Licencia MIT: permisiva para uso comercial, pero el paquete no incluye información sobre los idiomas soportados ni sobre sesgos del modelo base.
- Riesgo de alucinación: no hay datos específicos en la información proporcionada; es una característica general de los modelos de lenguaje y debe mitigarse con validación en producción.
- Tamaño del repositorio de 0,0 GB y 1 descarga: el artefacto es muy reciente y poco validado por la comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-30B-A3B-Instruct-2507-loom
- Checkpoint de origen: https://huggingface.co/unsloth/Qwen3-30B-A3B-Instruct-2507-GGUF
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
