# loom-draft/aimlapi-Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-loom

## Resumen

`loom-draft/aimlapi-Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-loom` es un paquete de despliegue para el runtime AMD Loom (ROCm/hrx-system), generado automaticamente por la herramienta `loom-port` a partir del checkpoint GGUF `aimlapi/Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-GGUF` (fichero `Qwen4-35B-A3B-Uncensored-1.8-IQ3_S-GSQ-head-pilot.gguf`). No es un modelo entrenado desde cero, sino una conversión del GGUF a programas Loom (`.loom`) mas una tarjeta `model.json`, orientada a ejecutar el modelo en GPUs AMD Strix Halo (gfx1151).

El modelo subyacente, segun la nomenclatura del identificador, es un Qwen4 de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, en una variante "uncensored/abliterated" y cuantizada en IQ3_S. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) con 40.960 tokens de contexto por peticion, 4.096 tokens maximos de salida y concurrencia de una sola peticion.

Su relevancia es limitada y experimental: es un "draft runtime" generado contra una revision concreta de ROCm/hrx-system que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir, y las mediciones de rendimiento y correctitud en Strix Halo no se han vuelto a medir tras la generacion. Tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador sugiere transformer MoE de la familia Qwen4) |
| Parametros totales | 35B (segun identificador; no confirmado en la model card) |
| Parametros activos | 3B (segun identificador; no confirmado en la model card) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | IQ3_S (checkpoint GGUF de origen); pesos convertidos a `weights.loom` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`program/*.loom`, `weights.loom`, `model.json`, `tokenizer.json`, `llm_config.json`); checkpoint de origen GGUF |
| Modelo base | aimlapi/Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-GGUF |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo subyacente. Lo unico documentado es el pipeline de conversion: `loom-port` (commit `c78994a957`) genera programas `.loom` y kernels a partir del GGUF sin intervencion de un LLM en el bucle, compilados contra ROCm/hrx-system (commit `4804a0259e`) con backports de runtime propios. El resultado son kernels generados especificamente para el checkpoint, con pruebas unitarias (`kernel_tests`), comparacion de tokens greedy y log-probs top-5 frente a llama.cpp (`golden`, `compare`), y una metrica de divergencia KL frente a una ejecucion f32 de referencia (`kl`).

Ninguno de esos gates tiene medicion registrada en Strix Halo: la tarjeta indica explicitamente "not yet re-measured" en todas las filas de correctitud y rendimiento. Tampoco hay datos de tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones tecnicas del modelo original. El sufijo "Uncensored-Abliterated" del identificador sugiere un ajuste destinado a eliminar rechazos de seguridad, pero no se aporta documentacion al respecto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI.
- Contexto de 40.960 tokens por peticion.
- Tool calling: estado "not determined" en la model card.
- Razonamiento / modo thinking: estado "not determined".
- Esfuerzo de razonamiento (reasoning effort): estado "not determined".
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la admite.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de la pila Loom en Strix Halo: el paquete sirve para probar la generacion de kernels de `loom-port` y el servidor `loom-serve` sobre una APU AMD Ryzen AI Max+ 395 (gfx1151), antes de que la funcionalidad llegue a una release estable de hrx-loom.
- Integracion en Lemonade: la tarjeta incluye el comando `lemonade pull` para desplegar el paquete en entornos que ya usan el servidor Lemonade, aunque la propia tarjeta advierte de que la version publicada aun no puede servirlo.
- Pruebas de compatibilidad con la API OpenAI: al exponer `/v1/chat/completions`, permite validar clientes y SDKs existentes contra un backend no estandar (ROCm/hrx) con peticiones `curl` simples.
- Desarrollo de benchmarks de correctitud: los gates `golden`, `compare`, `kl`, `sampling` y `agent` documentados en la tarjeta sirven como plantilla para medir fidelidad numerica frente a llama.cpp sobre el mismo GGUF.
- Experimentacion con modelos sin censura en local: la variante "Uncensored-Abliterated" puede interesar a investigadores que estudian comportamiento de rechazo, siempre que se asuman los riesgos de contenido no filtrado.
- Prototipado de chat de un solo usuario: con concurrencia de 1 y 4.096 tokens de salida, encaja en escenarios de asistente personal o pruebas de concepto interactivas, no en servicios multiusuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todos los gates de correctitud aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia medidos.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 35B parametros en IQ3_S, la huella de pesos ronda teoricamente los 15-18 GB, pero es una estimacion no confirmada por el autor.
- GPU objetivo documentada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Compatibilidad con NVIDIA u otras GPU: no documentada; el runtime es especifico de ROCm/hrx-system.
- Opciones de despliegue: `loom-serve` (requiere compilar desde el commit `c78994a957` de loom-port con Bazel) y Lemonade (aun no soporta este paquete).
- Ajustes recomendados por el autor: `completion_spin_ns=4294967295` (espera activa de finalizaciones GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos, y el paquete es especifico del runtime Loom para Strix Halo, por lo que no hay alternativas directamente equivalentes documentadas.

## Limitaciones y advertencias

- Es un "draft runtime": las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto de loom-port.
- Todas las mediciones de rendimiento y correctitud en Strix Halo estan pendientes ("not yet re-measured"); no hay evidencia registrada de que los kernels generados sean correctos.
- La variante "Uncensored-Abliterated" sugiere ausencia de filtros de seguridad; no hay documentacion sobre sesgos, contenido nocivo ni evaluaciones de alineacion.
- Concurrencia limitada a una peticion; no apto para cargas multiusuario.
- La entrada de imagen del modelo original no esta soportada en Loom.
- El estado de tool calling, razonamiento y muestreo es "not determined".
- Cuantizacion IQ3_S: perdida de precision esperable frente a pesos de mayor bit-depth; no hay evaluacion publicada del impacto.
- Licencia MIT declarada, pero se heredan las condiciones del checkpoint de origen, no detalladas en la informacion disponible.
- Sin descargas ni likes: paquete sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/aimlapi-Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-loom
- Modelo base GGUF: https://huggingface.co/aimlapi/Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
