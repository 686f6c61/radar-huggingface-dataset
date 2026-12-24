# loom-draft/noctrex-Huihui-Qwen3-VL-4B-Instruct-abliterated-loom

## Resumen

Noctrex-Huihui-Qwen3-VL-4B-Instruct-abliterated-loom es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF no modificado `noctrex/Huihui-Qwen3-VL-4B-Instruct-abliterated-GGUF` (concretamente `Huihui-Qwen3-VL-4B-Instruct-abliterated-Q4_K_M.gguf`). Lo publica el usuario loom-draft y su objetivo es portar ese GGUF a la pila de inferencia Loom de AMD (ROCm/hrx-system) para hardware Strix Halo.

El modelo subyacente es un derivado abliterado de Qwen3-VL-4B-Instruct, es decir, un modelo multimodal de 4 mil millones de parámetros, con capacidades de visión en su variante original, al que se le ha aplicado un procedimiento de abliteración para reducir los rechazos. El paquete se distribuye bajo licencia MIT y expone una API compatible con OpenAI (`/v1/chat/completions`).

Es relevante porque documenta un estado inicial de port a Loom en hardware gfx1151 (Ryzen AI Max+ 395), pero con advertencias importantes: los programas se generan con un runtime en borrador, las mediciones de rendimiento todavía no se han repetido y la entrada de imagen no está soportada por Loom aunque el modelo original sí la tenga. Aun así, el repositorio figura con 0 descargas, 0 likes y un tamaño de 0.0 GB, lo que sugiere que el paquete puede estar vacío o incompleto en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) segun el modelo base; detalles exactos no disponibles en la informacion proporcionada |
| Parametros totales | 4B (segun el nombre del checkpoint base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (configurado en el preset Loom) |
| Tipos de cuantizacion | Q4_K_M en el GGUF de origen; cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y paquete Loom (`program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`) |

## Arquitectura y entrenamiento

No se dispone de detalles de la arquitectura interna, los datos de entrenamiento ni el procedimiento de RLHF/DPO en la informacion proporcionada. El nombre indica que se trata de un modelo de la familia Qwen3-VL en variante Instruct de 4B, al que se ha aplicado abliteracion (una tecnica de edicion de pesos orientada a eliminar direcciones de representacion asociadas a rechazos). El paquete Loom no modifica el GGUF: genera programas kernels `.loom` a partir de `llm_config.json` con la herramienta `loom-port` (sin LLM en el bucle) y los ejecuta mediante `loom-serve`.

En el plano de la pila de ejecucion, destaca que los programas se generaron con `loom-port` commit `85a695125d`, compilados contra ROCm/hrx-system `cffb8e5e85` con backports del runtime. La tarjeta advierte que las versiones publicadas `hrx-loom 0.3.0` y Lemonade aun no pueden servir estos programas, por lo que es necesario compilar `loom-serve` desde ese mismo commit con Bazel. El paquete usa espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria fija (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto y conversacion en formato chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, con hasta 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- `tool calling`: estado "no determinado" en la tarjeta; no hay evidencia registrada.
- Razonamiento o modo thinking: no aplicable segun la tarjeta del paquete Loom; las etiquetas think del modelo base no se soportan en esta configuracion.
- Entrada de imagen: no soportada por Loom en esta version, aunque el modelo base Qwen3-VL-4B-Instruct si la soporta.
- Audio: no aplica.
- Decodificacion especulativa: no aplica en el paquete.
- Multilingue: no disponible (los idiomas del modelo no se listan).

## Casos de uso

- Asistente conversacional local en hardware AMD Strix Halo: el modelo puede servir respuestas de chat de un solo turno o multi-turno con hasta 40.960 tokens de contexto, util en entornos sin GPU NVIDIA y con dependencia de la pila ROCm.
- Clasificacion o extraccion de texto en local: la API OpenAI-compatible permite integrar el modelo en scripts existentes sin cambiar el cliente; adecuado si se prioriza la privacidad y la ejecucion on-device.
- Prototipado de aplicaciones de chat con Qwen3-VL: usar el paquete como banco de pruebas para evaluar la factibilidad de un flujo conversacional de 4B antes de adoptar un runtime Loom estable.
- Experimentacion en investigacion de modelos abliterados: el paquete facilita ejecutar un derivado abliterado de Qwen3-VL bajo Loom para estudiar el efecto de la abliteracion sobre salidas en chat, si bien la entrada de imagen no esta disponible en esta via.
- Pruebas de inferencia con contexto largo: con 40.960 tokens por peticion puede servir para validar el comportamiento de Loom en documentos de varios miles de tokens, como tambien mencionan las puertas de correccion con documentos de 1k a 32k tokens.
- Generacion de codigo en local: al tratarse de un derivado de Qwen3-VL-Instruct, presumiblemente conserva capacidades de codigo del modelo base; no obstante, la tarjeta no publica benchmarks y no hay evidencia registrada de tool calling, por lo que su idoneidad para pipelines de CI/CD no esta verificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La tarjeta del paquete incluye puertas de correccion de `loom-benchmark` (kernel_tests, golden, compare, kl, vision, consistency, spec, agent, agent_think_off, sampling, logits, decision) pero para Strix Halo todas figuran como "not yet re-measured". No hay mediciones de throughput ni latencia re-medidas para este paquete.

## Requisitos de hardware

- Hardware objetivo principal: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- GPU compatibles: pila ROCm (hrx-system); no se documenta soporte para NVIDIA ni Apple Silicon en la informacion disponible.
- VRAM estimada: no disponible en la tarjeta; un Q4_K_M de un modelo de 4B suele quedar por debajo de 4 GB de pesos, pero no hay mediciones publicadas para este paquete.
- Ejecucion con `loom-serve` (compilado desde el commit indicado) o via Lemonade (`lemonade pull ...`), con la advertencia de que la version publicada `hrx-loom 0.3.0` no sirve todavia estos programas.
- Latencia y throughput: no disponibles; las mediciones para este paquete "not yet re-measured".
- Ajustes relevantes de ejecucion: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| noctrex-Huihui-Qwen3-VL-4B-Instruct-abliterated-loom (este) | 4B | 40.960 tokens | No en Loom (si en el base) | MIT | Paquete Loom, 0 descargas, runtime en borrador |
| noctrex/Huihui-Qwen3-VL-4B-Instruct-abliterated-GGUF | 4B | No disponible | Si (segun nombre) | MIT (segun el paquete) | GGUF, modelo base de este paquete |
| Qwen3-VL-4B-Instruct (modelo original) | 4B | No disponible en la informacion | Si | No disponible en la informacion | Modelo original del que deriva el abliterado |

No se dispone de datos de rendimiento para comparar; la principal diferencia documentada con el GGUF de origen es el runtime (Loom frente a llama.cpp) y la ausencia de entrada de imagen en el port.

## Limitaciones y advertencias

- Paquete en estado de borrador: los programas requieren un `loom-serve` compilado desde `loom-port` `85a695125d`; las releases publicadas de `hrx-loom` (0.3.0) y Lemonade no pueden ejecutarlos todavia.
- Sin mediciones para Strix Halo: rendimiento, latencia y puertas de correccion figuran como no re-medidos.
- La entrada de imagen no esta soportada en el paquete Loom aunque el modelo base Qwen3-VL si la tiene; no se puede usar para tareas de vision a traves de esta ruta.
- Tool calling no determinado; modo thinking, razonamiento y decodificacion especulativa no aplicables en esta configuracion.
- El procedimiento de abliteracion puede alterar la calidad, la coherencia y las politicas de seguridad del modelo original; no hay evaluaciones publicadas sobre el efecto en este modelo.
- Riesgo de alucinacion habitual en modelos de 4B sin benchmarks publicados para esta configuracion.
- Idiomas soportados no disponibles en la informacion; no se garantiza cobertura multilingue.
- El repositorio muestra 0.0 GB de tamano y 0 descargas, lo que sugiere que los archivos pueden no estar completos; conviene verificar los archivos antes de desplegar.
- Licencia MIT declarada en la tarjeta del paquete; no se ha verificado la licencia del modelo base ni las obligaciones heredadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/noctrex-Huihui-Qwen3-VL-4B-Instruct-abliterated-loom
- Checkpoint GGUF de origen: https://huggingface.co/noctrex/Huihui-Qwen3-VL-4B-Instruct-abliterated-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Nota: en la busqueda web solo aparecio un enlace no relacionado (un video de YouTube sobre cambiar el PIN de una tarjeta); no se han encontrado otros enlaces relevantes al modelo.
