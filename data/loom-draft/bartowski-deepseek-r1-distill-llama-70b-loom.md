# loom-draft/bartowski-DeepSeek-R1-Distill-Llama-70B-loom

## Resumen

`loom-draft/bartowski-DeepSeek-R1-Distill-Llama-70B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente a partir del checkpoint GGUF sin modificar `bartowski/DeepSeek-R1-Distill-Llama-70B-GGUF`, en su variante Q4_K_M. El modelo subyacente es DeepSeek-R1-Distill-Llama-70B, una destilación de DeepSeek-R1 sobre la base de Llama-70B publicada por DeepSeek AI, orientada a razonamiento y generación de texto.

El paquete no es un modelo nuevo ni un fine-tuning: es una portabilidad del GGUF a la pila de ejecución Loom de AMD (ROCm/hrx-system), generada con la herramienta `loom-port` sin intervención de un LLM en el bucle. Su relevancia es de infraestructura: permite ejecutar un modelo de 70B cuantizado en Q4_K_M sobre hardware AMD con aceleración GPU, específicamente apuntando a Strix Halo (gfx1151), con una API compatible con OpenAI.

El estado del paquete es de borrador: los programas provienen de un commit concreto de `loom-port` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlos sin compilar `loom-serve` desde ese mismo commit. Además, las mediciones de rendimiento y las puertas de corrección para Strix Halo figuran como no re-medidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama-70B destilado de DeepSeek-R1), según el modelo base; detalles internos no disponibles en esta ficha |
| Parametros totales | ~70B (según el nombre del modelo base); cifra exacta no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite configurado en el preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` y `weights.loom`; incluye `tokenizer.json` y `llm_config.json` |

## Arquitectura y entrenamiento

El modelo subyacente, DeepSeek-R1-Distill-Llama-70B, es una destilación de DeepSeek-R1 sobre Llama-70B: DeepSeek genera trazas de razonamiento con su modelo R1 y las utiliza para entrenar (destilar) el modelo base Llama-70B. La arquitectura resultante es la de Llama-70B (transformer denso), con el comportamiento de razonamiento paso a paso aprendido de R1. Esta ficha no dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en la destilación.

El paquete Loom en sí no modifica los pesos: toma el GGUF Q4_K_M de `bartowski` y genera, mediante `loom-port`, kernels y programas `.loom` más una tarjeta `model.json` con los metadatos y las mediciones. El runtime objetivo es `hrx-loom` sobre ROCm, con opciones específicas como `completion_spin_ns=4294967295` (espera activa de finalizaciones GPU, que consume CPU mientras hay trabajo GPU en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria). La generación se hizo con `loom-port` commit `85a695125d`, compilado contra ROCm/hrx-system `cffb8e5e85`.

## Capacidades

Según la tabla de características de la model card:

- API de chat compatible con OpenAI: endpoint `/v1/chat/completions`.
- Generación de texto y razonamiento heredados del modelo base DeepSeek-R1-Distill-Llama-70B (destilado de R1).
- Contexto de 40.960 tokens por petición.
- Concurrencia: 1 petición concurrente.
- Máximo de tokens de salida: 4.096 (preset `max_tokens`).
- Tool calling: no aplicable en este paquete.
- Modo de razonamiento / thinking: no aplicable en este paquete (las capacidades de razonamiento del modelo base no se exponen como funcionalidad del runtime).
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): no determinado.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue de un 70B cuantizado en hardware AMD Strix Halo: el paquete está pensado para ejecutar el GGUF Q4_K_M sobre gfx1151 mediante `loom-serve` o Lemonade, aprovechando la GPU integrada de Ryzen AI Max+ 395. Es adecuado porque evita la conversión manual del GGUF a los programas Loom.
- Servicio local con API compatible con OpenAI: al exponer `/v1/chat/completions`, se puede conectar cualquier cliente que hable el protocolo de OpenAI (SDKs, frameworks de orquestación) apuntando a `http://127.0.0.1:8080`, sin adaptar el código de cliente.
- Sustitución de llama.cpp en entornos ROCm: el paquete incluye puertas de corrección (`golden`, `compare`, `kl`) diseñadas para comparar la salida de Loom contra una referencia de llama.cpp sobre el mismo GGUF; útil para equipos que quieren validar la paridad de un runtime alternativo antes de migrar.
- Evaluación de runtimes de inferencia en AMD: investigadores que comparan el rendimiento y la fidelidad numérica de Loom frente a llama.cpp en Strix Halo pueden usar este paquete como banco de pruebas con un modelo de 70B representativo.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por petición, el modelo puede resumir o analizar documentos extensos en una máquina de escritorio con GPU AMD, siempre que se acepte la concurrencia de una sola petición.
- Prototipado de razonamiento en local sin GPU NVIDIA: para desarrolladores con hardware AMD que quieren probar un modelo destilado de R1 de 70B sin depender de CUDA, este paquete ofrece una vía de despliegue con instrucciones reproducibles (`loom-fetch` + `loom-serve`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card indica explícitamente que las mediciones de rendimiento para Strix Halo (gfx1151) "no se han re-medido todavía", y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Sin evidencia registrada, no hay datos de throughput ni latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia general, un modelo de 70B en Q4_K_M ocupa del orden de 40 GB de pesos, pero la cifra exacta y el consumo del runtime Loom no están documentados en esta ficha.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la model card.
- Compatibilidad con GPU consumer: el paquete apunta a la GPU integrada de Strix Halo; no hay datos sobre otras GPU AMD ni sobre GPU NVIDIA.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/bartowski-DeepSeek-R1-Distill-Llama-70B-loom`) y `loom-fetch` para descargar el paquete. Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles (mediciones no re-medidas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/bartowski-DeepSeek-R1-Distill-Llama-70B-loom` | ~70B (Q4_K_M) | 40.960 tokens por petición | Loom (`hrx-loom`, ROCm) | MIT | Borrador, gates sin re-medir |
| `bartowski/DeepSeek-R1-Distill-Llama-70B-GGUF` | ~70B (varias cuantizaciones GGUF) | no disponible en esta ficha | GGUF / llama.cpp | MIT (según el paquete Loom) | Modelo base del paquete |
| `deepseek-ai/DeepSeek-R1-Distill-Llama-70B` | ~70B | no disponible en esta ficha | safetensors / transformers | MIT (según el paquete Loom) | Modelo original de DeepSeek |

La diferencia clave del paquete Loom frente al GGUF de `bartowski` y al modelo original de DeepSeek no es de capacidades del modelo, sino de runtime: Loom genera kernels y programas específicos para ROCm/AMD, mientras que el GGUF se ejecuta con llama.cpp y el modelo original con transformers o vLLM. No hay datos de rendimiento comparativo disponibles porque las mediciones de Strix Halo no se han re-medido.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port` commit `85a695125d`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavía y requieren compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: todas las puertas de corrección (`golden`, `compare`, `kl`, `sampling`, `agent`, etc.) figuran como no re-medidas para Strix Halo; no hay garantía documentada de paridad con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput.
- Concurrencia limitada a 1 petición concurrente, lo que restringe el uso en producción con múltiples usuarios.
- Límite de salida de 4.096 tokens por petición, que puede ser insuficiente para tareas de razonamiento extenso.
- Tool calling, modo thinking, decodificación especulativa, imagen y audio marcados como "no aplicable" en este paquete, aunque el modelo base pueda tener capacidades de razonamiento.
- Idiomas soportados no documentados.
- Riesgo de alucinación y sesgos del modelo base: no hay documentación específica en esta ficha; el modelo base es una destilación de DeepSeek-R1 y hereda sus limitaciones, pero no se detallan aquí.
- Licencia MIT declarada en la model card; conviene verificar las condiciones del modelo base de DeepSeek y de Llama antes de uso comercial, ya que la ficha no incluye esos términos.
- El paquete está orientado a AMD Strix Halo; no hay información sobre compatibilidad con otras GPU.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/bartowski-DeepSeek-R1-Distill-Llama-70B-loom
- Modelo base GGUF: https://huggingface.co/bartowski/DeepSeek-R1-Distill-Llama-70B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
