# loom-draft/MaziyarPanahi-Qwen3-14B-loom

## Resumen

`loom-draft/MaziyarPanahi-Qwen3-14B-loom` es un paquete de ejecucion para AMD Loom (`.loom` programs y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `MaziyarPanahi/Qwen3-14B-GGUF`, concretamente el fichero `Qwen3-14B.Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (solo el generador, sin LLM en el bucle) contra ROCm/hrx-system. No es un modelo nuevo: es un empaquetado de inferencia para el runtime Loom orientado a GPU AMD, con enfasis en Strix Halo (gfx1151).

El modelo subyacente es Qwen3-14B en cuantizacion Q4_K_M, un transformer denso de 14.000 millones de parametros con soporte de modo de razonamiento y ventana de contexto configurada en 40.960 tokens por peticion en este preset. El interes practico esta en la capa de ejecucion: expone una API compatible con OpenAI (`/v1/chat/completions`) y permite servir el GGUF sobre ROCm sin depender de llama.cpp, aunque el paquete se marca explicitamente como runtime en borrador.

Es relevante ahora porque documenta el estado incipiente del ecosistema Loom sobre hardware AMD (Strix Halo) y porque sus propias metricas de rendimiento y de correccion frente a llama.cpp aun no se han vuelto a medir, lo que lo convierte en un artefacto de evaluacion mas que en un despliegue listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-14B, modelo base) |
| Parametros totales | 14.000 millones (heredados de Qwen3-14B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Modelo base | `MaziyarPanahi/Qwen3-14B-GGUF` @ `421b77e` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El paquete no aporta entrenamiento propio: reutiliza el checkpoint GGUF `Qwen3-14B.Q4_K_M.gguf` de `MaziyarPanahi/Qwen3-14B-GGUF` sin modificarlo. La arquitectura corresponde a Qwen3-14B, un transformer denso de la familia Qwen3, con soporte de modo de razonamiento y etiquetas think segun la model card del paquete. Los datos concretos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica esta en la capa Loom: `loom-port` genera programas `.loom` especificos para el modelo y una configuracion (`llm_config.json`) a partir de los cuales se compilan kernels ejecutados sobre ROCm/hrx-system. El paquete fija `--pool_backing=fixed` (memoria reservada por adelantado) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU), que son los ajustes usados en las mediciones de la tarjeta. Se indica que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas: hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI.
- Modo de razonamiento: la tarjeta marca "reasoning / thinking" como "not determined" (no determinado); el modelo base Qwen3-14B lo soporta, pero el paquete no lo ha verificado.
- Tool calling / function calling: marcado como "not determined" (no determinado) en la tarjeta.
- Razonamiento multi-paso y agentes: existe una puerta de correccion `agent` y `agent_think_off` para bucles de tool calling, pero sin medicion registrada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no aplicables (marcados como "not applicable" en la tarjeta).
- Decodificacion especulativa: no aplicable en este paquete.
- Muestreo (`temperature`, `top_k`, `seed`, penalizaciones): estado "not determined" (no determinado).
- Limite de contexto de 40.960 tokens por peticion y 4.096 tokens de salida por defecto.

## Casos de uso

- Servicio local de chat sobre GPU AMD: desplegar `loom-serve` en un equipo con Strix Halo y exponer `/v1/chat/completions` para integrar Qwen3-14B en una aplicacion interna sin salir del entorno local, aprovechando la ventana de 40.960 tokens por peticion.
- Evaluacion del runtime Loom frente a llama.cpp: usar el paquete como banco de pruebas para ejecutar las puertas de correccion (`golden`, `compare`, `kl`, `sampling`) sobre el mismo GGUF y comparar la salida token a token con la referencia de llama.cpp.
- Sustitucion por `lemonade pull`: integrar el paquete en el flujo de Lemonade (`lemonade pull loom-draft/MaziyarPanahi-Qwen3-14B-loom`) para pruebas de concepto de despliegue gestionado en hardware AMD, teniendo en cuenta que la version publicada aun no sirve estos programas.
- Prototipado de asistentes con contexto largo: el preset admite hasta 40.960 tokens por peticion, adecuado para resumir documentos extensos o mantener historiales largos en una unica peticion, con la limitacion de una sola peticion concurrente.
- Desarrollo de kernels y backends ROCm: los ficheros `program/*.loom`, `weights.loom` y `info.json` sirven como material de referencia para quien construye o depura generadores de kernels para gfx1151.
- Validacion de cuantizacion Q4_K_M: al fijar el checkpoint exacto (`421b77e`) y la cuantizacion, el paquete permite reproducir mediciones de calidad y latencia de Q4_K_M en un entorno controlado.
- Pruebas de regresion de inferencia: las puertas `consistency`, `logits` y `decision` estan disenadas para verificar que peticiones concurrentes, la lectura de logits en host y las respuestas de decision coinciden con la referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured" (aun no se han vuelto a medir), y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Una puerta sin ejecucion registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 14.000 millones de parametros, por lo que el peso en memoria ronda el orden de 8-9 GB solo en pesos, mas KV cache para hasta 40.960 tokens.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma referenciada en la tarjeta.
- GPU recomendadas: no disponibles; el paquete depende de ROCm/hrx-system y no documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado; Strix Halo es un SoC con memoria unificada, no una GPU de escritorio discreta.
- Despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port`), `loom-fetch` para descargar el modelo, y Lemonade como cliente (con la salvedad de que la version publicada aun no sirve estos programas).
- Ajustes de ejecucion: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; no hay mediciones publicadas en la tarjeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/MaziyarPanahi-Qwen3-14B-loom` | 14.000 M | 40.960 tokens (preset) | GGUF empaquetado en `.loom` | MIT | Paquete Loom, runtime en borrador |
| `MaziyarPanahi/Qwen3-14B-GGUF` | 14.000 M | no disponible en la ficha | GGUF | MIT (heredada) | Checkpoint GGUF estandar, ejecutable con llama.cpp |
| Qwen3-14B (original) | 14.000 M | no disponible en la ficha | safetensors / GGUF | MIT (heredada) | Modelo base publico |

La comparativa se limita al mismo modelo en distintos empaquetados: el paquete Loom no cambia pesos ni arquitectura, solo el runtime y la API. No se dispone de datos de rendimiento para comparar frente a llama.cpp ni frente a otros modelos de 14.000 millones.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de `loom-port` `c78994a957` y requieren compilar `loom-serve` desde ese commit; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos.
- Sin evidencia de correccion: todas las puertas de correccion figuran como no re-medidas, por lo que no hay garantia documentada de equivalencia con llama.cpp.
- Rendimiento sin medir: no hay datos de latencia ni throughput en Strix Halo.
- Concurrencia limitada a una peticion simultanea, lo que restringe su uso en servicios con carga.
- Tool calling, razonamiento y muestreo marcados como "not determined": no se ha verificado su funcionamiento en este paquete.
- Sin soporte de vision, audio ni decodificacion especulativa.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado en la tarjeta; aplica el comportamiento estandar del modelo base Qwen3-14B.
- Licencia MIT declarada en el paquete; conviene verificar las condiciones del checkpoint base antes de uso comercial.
- El repositorio ocupa 0.0 GB segun Hugging Face, lo que sugiere que los pesos no estan alojados en el propio repo y se resuelven via `loom-fetch`.
- Los resultados de busqueda web obtenidos corresponden a productos no relacionados (Loom de grabacion de pantalla, Loom de moda), por lo que no aportan informacion tecnica sobre este modelo.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-Qwen3-14B-loom
- Modelo base GGUF: https://huggingface.co/MaziyarPanahi/Qwen3-14B-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
