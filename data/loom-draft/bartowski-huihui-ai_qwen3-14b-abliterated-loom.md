# loom-draft/bartowski-huihui-ai_Qwen3-14B-abliterated-loom

## Resumen

`loom-draft/bartowski-huihui-ai_Qwen3-14B-abliterated-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `huihui-ai_Qwen3-14B-abliterated-Q4_K_M.gguf` del repositorio `bartowski/huihui-ai_Qwen3-14B-abliterated-GGUF`. El modelo subyacente es una variante "abliterated" de Qwen3-14B, es decir, un ajuste que elimina las direcciones de rechazo del modelo original para reducir las negativas a peticiones sensibles. El paquete lo publica el usuario `loom-draft` y esta pensado para ejecutarse sobre GPUs AMD mediante el runtime ROCm/hrx-system y la herramienta `loom-serve`.

El interes de esta publicacion no es el modelo en si, sino el formato de despliegue: Loom compila el GGUF a programas especificos para el hardware (en este caso, AMD Strix Halo, gfx1151) con el generador `loom-port`, sin intervencion de un LLM en el proceso. El paquete esta marcado como "draft runtime": las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo, y hay que compilar `loom-serve` desde un commit concreto de `loom-port`.

El repositorio tiene 0 descargas, 0 likes y un tamano de 0.0 GB en el momento de la consulta, y todas las mediciones de rendimiento y las puertas de correccion aparecen como "not yet re-measured". Se trata, por tanto, de un artefacto experimental de validacion temprana, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-14B, modelo base); empaquetado como programas Loom generados para AMD gfx1151 |
| Parametros totales | 14B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa `weights.loom` derivado de ese checkpoint |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y formato Loom (`program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `model.json`) |
| Concurrencia | 1 peticion concurrente |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-14B, un transformer denso de 14.000 millones de parametros desarrollado por Alibaba Qwen. Sobre el se aplica la tecnica de "abliteration" de huihui-ai, que consiste en identificar y restar las direcciones de activacion asociadas al rechazo en las capas del modelo, de modo que el modelo deja de negarse a responder a ciertos prompts. Bartowski publica el checkpoint resultante en GGUF cuantizado a Q4_K_M.

El paquete Loom no modifica los pesos: la tarjeta indica explicitamente que se genera a partir del GGUF "unmodified". Lo que hace `loom-port` es compilar el grafo de computo del checkpoint a programas `.loom` especificos para la arquitectura AMD gfx1151 (Strix Halo), junto con un `model.json` que describe el preset de ejecucion. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, ni si hubo etapas de RLHF o DPO en el modelo original o en el ajuste abliterated.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Capacidad de razonamiento y modo "thinking": la tarjeta marca estas filas como "? not determined", es decir, no verificado en este paquete.
- Tool calling: marcado como "? not determined" en la tarjeta; no hay evidencia registrada en este paquete.
- Decodificacion especulativa: marcada como "not applicable" en este paquete.
- Entrada de imagen y audio: "not applicable".
- Muestreo (temperature, top_k, seed, penalizaciones): "? not determined".
- Multilingue: no disponible; no se declaran idiomas soportados.

## Casos de uso

- Evaluacion de runtime Loom sobre AMD Strix Halo: el paquete sirve para probar el compilador `loom-port` y el servidor `loom-serve` en hardware gfx1151 con un modelo de 14B cuantizado a Q4_K_M, midiendo latencia y correccion frente a llama.cpp.
- Desarrollo de pipelines de inferencia local en GPUs AMD: integracion via API OpenAI-style en aplicaciones que ya hablan el protocolo de chat completions, sustituyendo el endpoint por `http://127.0.0.1:8080/v1/chat/completions`.
- Experimentacion con modelos "abliterated" en entornos de investigacion: el checkpoint permite estudiar el efecto de la eliminacion de direcciones de rechazo en tareas de generacion abierta, con la advertencia de que el paquete no ha superado las puertas de correccion.
- Generacion de texto de contexto largo en local: con 40.960 tokens de ventana, es util para resumir o analizar documentos extensos en una maquina con GPU AMD integrada de gran capacidad de memoria unificada.
- Prototipado de asistentes conversacionales de un solo usuario: la concurrencia de 1 peticion y el limite de 4.096 tokens de salida lo hacen adecuado para demos y pruebas de concepto, no para servicio multi-usuario.
- Banco de pruebas de cuantizacion Q4_K_M: comparar la calidad de salida del GGUF Q4_K_M servido por Loom frente a llama.cpp sobre las mismas entradas, usando las puertas `golden` y `compare` descritas en la tarjeta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica que las mediciones de rendimiento en Strix Halo (gfx1151) "are not yet re-measured" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 14B, lo que en la practica ronda los 8-9 GB de pesos, mas overhead de contexto y pool de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la tarjeta.
- GPU recomendadas: no disponible; el paquete esta generado especificamente para gfx1151 y no se declara compatibilidad con otras arquitecturas.
- Cabe en GPU consumer: si, en Strix Halo con memoria unificada; no se declara soporte para RTX 4090, A100 ni H100 en este paquete.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade una vez que una version de hrx-loom incluya esa revision. Las versiones publicadas hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia.
- Ajustes de ejecucion: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponible; no se han re-medido en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bartowski-huihui-ai_Qwen3-14B-abliterated-loom` | 14B | 40.960 tokens | Loom (programas `.loom`) | MIT | Publicado, runtime draft, 0 descargas |
| `bartowski/huihui-ai_Qwen3-14B-abliterated-GGUF` | 14B | no disponible en esta ficha | GGUF (Q4_K_M y otras) | MIT | Publicado en Hugging Face, checkpoint de origen |
| Qwen3-14B (original) | 14B | no disponible en esta ficha | safetensors, GGUF | licencia Qwen | Publicado por Alibaba Qwen |

La comparativa se limita a estos tres porque la informacion proporcionada no incluye datos de rendimiento de ninguno de ellos en este hardware.

## Limitaciones y advertencias

- Runtime en estado draft: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin evidencia de correccion: todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, `logits`, `decision`, entre otras) aparecen como "not yet re-measured"; no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: no hay latencia ni throughput medidos en Strix Halo para este paquete.
- Modelo "abliterated": la eliminacion de direcciones de rechazo reduce las negativas del modelo a peticiones sensibles, lo que incrementa el riesgo de generar contenido inapropiado o danino; debe usarse con controles adicionales en produccion.
- Riesgo de alucinacion: no se ha evaluado en este paquete; el modelo base Qwen3-14B puede alucinar y no hay datos de benchmarks en la informacion disponible.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta uso como servicio multi-usuario.
- Limite de 4.096 tokens de salida por peticion (preset `max_tokens`).
- Idiomas soportados: no disponibles; no se declara cobertura multilingue.
- Licencia MIT declarada en la tarjeta, pero el modelo base Qwen3-14B tiene su propia licencia Qwen que puede imponer condiciones adicionales al uso comercial; conviene revisarla antes de desplegar.
- Compatibilidad de hardware restringida a AMD gfx1151 (Strix Halo); no se declara soporte para otras GPUs.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el 2026-12-17; tamano de repo 0.0 GB en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-huihui-ai_Qwen3-14B-abliterated-loom
- Checkpoint GGUF de origen: https://huggingface.co/bartowski/huihui-ai_Qwen3-14B-abliterated-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit concreto de loom-port: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
