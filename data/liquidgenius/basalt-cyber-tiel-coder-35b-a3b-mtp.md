# Liquidgenius/basalt-cyber-tiel-coder-35b-a3b-mtp

## Resumen

Basalt Cyber Tiel Coder 35B-A3B MTP es un paquete de inferencia en formato NVFP4 (`.basalt`) que empaqueta los pesos abliterated de Huihui Ornith-1.5-35B-A3B junto con la plantilla de chat Sharp v22.5.0 y una cabeza de predicción multi-token (MTP). Lo publica Liquidgenius y está pensado para ejecutarse en GPUs NVIDIA Blackwell, incluyendo las RTX 50-series y el DGX Spark con GB10. El modelo subyacente es un Mixture-of-Experts de 35B parámetros totales y 3B activos, derivado de la familia Ornith-1.5.

El interés del paquete no está en los pesos (que no se reentrenan) sino en la combinación de cuantización NVFP4 nativa, decodificación especulativa mediante MTP y una plantilla orientada a tareas de código y ciberseguridad. El autor reporta hasta 6,8× de velocidad frente a motores de propósito general en cargas seleccionadas sobre una RTX 5090, y un contexto nativo declarado de 262.144 tokens.

Es relevante ahora porque ofrece una vía práctica de servir un MoE de 35B en hardware consumer Blackwell con un único fichero, sin necesidad de convertir pesos ni montar un stack de serving complejo. La licencia es MIT para los pesos (según los metadatos del checkpoint de Huihui) y Apache-2.0 para la plantilla embebida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer), derivada de Qwen3.5-MoE según los tags |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 262.144 tokens nativos (sin YaRN) |
| Tipos de cuantizacion | NVFP4 (paquete `.basalt`); no se listan otras |
| Idiomas soportados | inglés, chino |
| Licencia | MIT (pesos); Apache-2.0 (plantilla Sharp embebida) |
| Formato de pesos | `.basalt` (NVFP4), 22.642.626.590 bytes |
| Cabeza MTP | Sí, incluida en el paquete |
| Sección de visión | Presente en el paquete, pero deshabilitada y sin probar |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts de 35B parámetros totales y 3B activos, identificado en los tags como `qwen35moe`. No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Los pesos provienen de Huihui Ornith-1.5-35B-A3B abliterated (revisión `7269f0953054d68b3cacbd9ad729921258732007`), a su vez derivado de Ornith-1.5-35B-A3B. La abliteration se aplicó al checkpoint de pesos, por lo que el comportamiento de rechazo puede diferir del modelo original.

La innovación técnica del paquete es la integración de tres piezas: cuantización NVFP4 para inferencia rápida en Blackwell, una cabeza MTP que propone varios tokens siguientes y los valida contra el modelo principal (decodificación especulativa, configurable con `--spec 8`), y la plantilla Sharp v22.5.0 que estructura instrucciones, turnos y llamadas a herramientas en un formato orientado a código. El paquete incluye tokenizer, plantilla, datos MTP y una sección de visión. La conversión se hizo con Basalt PR #1393 y el pack pasó la verificación de los 13 hashes de sección.

## Capacidades

- Generación de texto y código, con orientación declarada a flujos de programación y ciberseguridad.
- Llamada a herramientas (tool calling): se validó una llamada de solo lectura a través de OpenCode.
- Decodificación especulativa mediante cabeza MTP, con ventana de borrador configurable.
- Contexto largo: 262.144 tokens nativos, útil para repositorios y conversaciones extensas.
- Capacidades multilingües limitadas a inglés y chino.
- Sección de visión presente en el paquete pero deshabilitada y sin probar.
- Modo de razonamiento: no se documenta explícitamente en la información disponible.

## Casos de uso

- Asistencia de código en local: el MoE de 3B activos y la cuantización NVFP4 permiten servir el modelo en una RTX 50-series o DGX Spark, integrándolo en el editor o en un CLI para autocompletado y refactorización con contexto de repositorio de hasta 262K tokens.
- Revisión de seguridad de código: el modelo está orientado a ciberseguridad y puede analizar fragmentos sospechosos, señalar patrones de vulnerabilidad y proponer parches, siempre en un entorno controlado y sin ejecución automática.
- Agentes de codificación multi-paso: la cabeza MTP y la ventana de borrador reducen el número de pasos de decodificación, lo que acelera bucles de agente que encadenan lecturas de ficheros y ediciones.
- Servicio de chat técnico de baja latencia: con 93,7 tok/s en decodificación conversacional y 130,9 tok/s en salida estructurada sobre GB10, es viable para asistentes internos que responden en tiempo real.
- Procesado de documentación larga: el contexto nativo de 262K permite resumir o consultar manuales técnicos y bases de código completas sin trocear.
- Generación de salida estructurada: útil para producir JSON, parches o informes con formato fijo en pipelines de automatización, donde el rendimiento medido en salida estructurada es el más alto del conjunto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento medidos son de velocidad, con Basalt 0.7.3, KV int8 y una ejecución en frío por medición sobre un sistema GB10:

| Medición | Tokens por segundo |
|---|---:|
| Prefill, 16K | 5.818,6 |
| Prefill, 64K | 4.733,3 |
| Decodificación, conversación | 93,7 |
| Decodificación, salida estructurada | 130,9 |
| Decodificación, prosa | 91,5 |
| Decodificación, agregado | 119,5 |

El autor también cita hasta 6,8× de velocidad frente a motores de propósito general en una RTX 5090, pero esos resultados dependen del modelo, el prompt y el hardware. Las cifras de Cyber-Tiel (3–4× más rápido que un denso de 27B, 15 de 43 tareas de Cybench) pertenecen a su modelo y receta completos, no a este paquete, que no ha sido probado en esos benchmarks.

## Requisitos de hardware

- El paquete ocupa 22,6 GB, por lo que requiere al menos esa cantidad de VRAM más el espacio para KV cache; con contexto completo de 262K la demanda de memoria crece de forma notable.
- GPUs objetivo: NVIDIA Blackwell, incluyendo RTX 50-series y DGX Spark con GB10. Las mediciones publicadas se hicieron en GB10.
- No se garantiza funcionamiento en GPUs no Blackwell, ya que el formato NVFP4 depende de esa generación.
- Despliegue mediante el motor Basalt: `basalt serve ./Basalt-Cyber-Tiel-Coder-35B-A3B-MTP.basalt --kv int8 --spec 8 --max-context 262144`.
- Opciones alternativas como vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible; el formato `.basalt` es específico del motor Basalt.
- Latencia y throughput: ver la tabla de la sección anterior (93,7 tok/s en conversación, 119,5 tok/s agregado en GB10).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Basalt Cyber Tiel Coder 35B-A3B MTP | 35B totales / 3B activos | 262.144 | MIT (pesos) | `.basalt` NVFP4 | MTP, plantilla Sharp, solo Blackwell |
| Cyber-Tiel-Coder-35B-A3B-GGUF-MTP | 35B / 3B | no disponible | no disponible | GGUF | Mismo formato de chat; reporta resultados en Cybench |
| Huihui Ornith-1.5-35B-A3B abliterated | 35B / 3B | no disponible | no disponible | safetensors | Checkpoint de pesos original sin cuantizar |
| Ornith-1.5-35B-A3B | 35B / 3B | no disponible | no disponible | safetensors | Modelo base sin abliteration |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo ha sido abliterated: puede responder a peticiones que otros modelos rechazan. Debe ejecutarse en un entorno controlado y con acceso restringido a ejecución de código, ficheros e internet.
- Riesgo de alucinación no cuantificado; no hay benchmarks de calidad publicados para este paquete.
- La sección de visión está presente pero deshabilitada y sin probar; no debe asumirse soporte de imagen.
- Los flujos de escritura, shell y calidad de ejecución de código no han sido probados.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- El contexto de 500K con YaRN solo se midió en prefill sintético y no establece calidad ni soporte de serving más allá del contexto nativo.
- La licencia MIT se aplica a los pesos según los metadatos del checkpoint de Huihui; conviene revisar `THIRD_PARTY_NOTICES.md` y `LICENSES/` antes de uso comercial.
- Dependencia del motor Basalt y de hardware Blackwell: no hay portabilidad documentada a otros stacks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Liquidgenius/basalt-cyber-tiel-coder-35b-a3b-mtp
- Modelo base (Huihui Ornith abliterated): https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Modelo original Ornith-1.5: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Referencia de plantilla y diseño (Cyber-Tiel-Coder): https://huggingface.co/peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-GGUF-MTP
- Comparativa del motor Basalt: https://basaltllm.com/showcase/engine-comparison/
- Benchmarks de la comunidad Basalt: https://basaltllm.com/community/
- PR de conversión Basalt #1393: https://github.com/jesdga95/basalt/pull/1393
