# loom-draft/huihui-ai-Huihui-Qwen3.6-35B-A3B-abliterated-MTP-loom

## Resumen

`loom-draft/huihui-ai-Huihui-Qwen3.6-35B-A3B-abliterated-MTP-loom` es un paquete de inferencia en formato Loom (`.loom` y `model.json`) generado con `loom-port` a partir del checkpoint GGUF `huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated-MTP-GGUF` (cuantizacion Q8_0). No se trata de un modelo entrenado desde cero, sino de una portabilidad del checkpoint original a un runtime alternativo orientado a GPUs AMD (en concreto, Strix Halo / gfx1151). El modelo subyacente es un Qwen3.6 de 35B parametros totales con arquitectura MoE (A3B indica unos 3B parametros activos) y que ha sido sometido a una tecnica de "abliteration" (eliminacion de rechazos) por huihui-ai.

Su relevancia practica es limitada pero especifica: permite ejecutar el checkpoint Q8_0 en el runtime Loom sobre hardware AMD integrado sin depender de llama.cpp, con una API compatible con OpenAI. Es un paquete de borrador (draft) publicado por `loom-draft`, sin descargas ni likes, y con el runtime en estado experimental: la propia model card advierte de que la version publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia sin recompilar `loom-serve` desde un commit concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) heredada de Qwen3.6; detalles internos no disponibles |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | Aproximadamente 3B (segun nombre del modelo) |
| Longitud de contexto | 40.960 tokens por peticion (segun el paquete Loom) |
| Tipos de cuantizacion | Q8_0 (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como `.loom` (`program/*.loom`, `weights.loom`) |

## Arquitectura y entrenamiento

El modelo base es un Qwen3.6 de 35B con arquitectura Mixture of Experts y aproximadamente 3B parametros activos por token, segun la nomenclatura "A3B" del identificador. La variante "abliterated" proviene de huihui-ai, un autor conocido por aplicar tecnicas de abliteration (modificacion de pesos para reducir los rechazos del modelo) sobre checkpoints existentes. El sufijo "MTP" hace referencia a Multi-Token Prediction, una tecnica de decodificacion especulativa integrada en el modelo original.

Esta publicacion concreta no es un entrenamiento nuevo: es una portabilidad generada automaticamente con `loom-port` (commit `c78994a957`) contra `ROCm/hrx-system` (commit `4804a0259e`). No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en chat multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y maximo de 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la tiene.
- Entrada/salida de audio: no aplicable.
- Sampling: estado "no determinado".
- Decodificacion especulativa: no aplicable en este paquete.

## Casos de uso

- Asistente conversacional local en un equipo con AMD Ryzen AI Max+ 395 (Strix Halo): el paquete Loom permite servir el modelo Q8_0 con API OpenAI-compatible, util para prototipos de chat en local sin GPU dedicada.
- Evaluacion de inferencia en hardware AMD integrado: sirve como banco de pruebas para comparar el rendimiento de Loom frente a llama.cpp sobre el mismo GGUF, aunque las mediciones de esta publicacion aun no se han repetido.
- Generacion de texto con contexto largo (hasta 40.960 tokens): adecuado para resumir documentos extensos o mantener conversaciones con historial amplio en entornos de una sola peticion.
- Integracion en pipelines de desarrollo con cliente OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un SDK estandar al endpoint local para pruebas de integracion.
- Investigacion sobre modelos "abliterated": permite experimentar con las respuestas sin rechazos del checkpoint huihui-ai en un runtime alternativo, comparando comportamiento con llama.cpp.
- Base para portar checkpoints GGUF a Loom: el repositorio incluye `model.json`, `tokenizer.json`, `llm_config.json` e `info.json`, utiles como referencia para generar paquetes propios con `loom-port`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card.
- VRAM estimada: no disponible en la informacion proporcionada; con 35B parametros en Q8_0 serian necesarios del orden de 35-40 GB de memoria, aunque no se confirma en la ficha.
- GPU recomendadas: no disponible; el paquete esta orientado a AMD gfx1151 via ROCm/hrx-system.
- Compatibilidad con GPU consumer: no confirmada; el runtime Loom se describe para AMD Loom / Strix Halo.
- Opciones de despliegue: `lemonade pull loom-draft/huihui-ai-Huihui-Qwen3.6-35B-A3B-abliterated-MTP-loom` o `loom-fetch` + `loom-serve` (con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`).
- Latencia y throughput: no disponibles; las mediciones estan pendientes de repetir.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni comparativas con otros modelos de la misma categoria. Como referencia estructural, el propio checkpoint base `huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated-MTP-GGUF` sirve como alternativa directa (mismo modelo, formato GGUF para llama.cpp), pero no hay datos comparativos publicados en la informacion disponible.

## Limitaciones y advertencias

- Runtime en estado de borrador: la model card advierte de que `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete sin recompilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correccion: todas las puertas de calidad (`golden`, `compare`, `kl`, `agent`, `sampling`, etc.) figuran como no re-medidas en Strix Halo.
- Capacidades sin determinar: tool calling, razonamiento/thinking y sampling no estan verificados.
- Sin soporte de imagen: Loom no soporta entrada de imagen aunque el modelo original si la tenga.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens.
- Modelo "abliterated": la eliminacion de rechazos puede incrementar la probabilidad de respuestas inapropiadas o sesgadas; requiere filtros adicionales en produccion.
- Riesgo de alucinacion no evaluado en esta publicacion.
- Idiomas soportados no disponibles.
- Licencia MIT declarada, pero el uso comercial del runtime Loom en estado draft no esta garantizado por la documentacion proporcionada.
- Repositorio con 0 descargas y 0 likes; sin evidencia de uso en comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/huihui-ai-Huihui-Qwen3.6-35B-A3B-abliterated-MTP-loom
- Checkpoint base GGUF: https://huggingface.co/huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated-MTP-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port referenciado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
