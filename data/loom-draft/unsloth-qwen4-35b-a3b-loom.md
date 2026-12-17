# loom-draft/unsloth-Qwen4-35B-A3B-loom

## Resumen

`loom-draft/unsloth-Qwen4-35B-A3B-loom` es un paquete de despliegue para el runtime Loom de AMD, no un modelo entrenado desde cero. Empaqueta el checkpoint GGUF `unsloth/Qwen4-35B-A3B-GGUF` (cuantizacion `UD-Q4_K_XL`, dos ficheros) en forma de programas `.loom` y una tarjeta `model.json`, generados con la herramienta `loom-port` (commit `c78994a957`) contra ROCm/hrx-system `4804a0259e`. El objetivo es ejecutar el modelo Qwen4 de 35B parametros totales con arquitectura MoE (A3B, unos 3B activos) sobre GPUs AMD, en concreto el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete es relevante porque demuestra el flujo de portado de GGUF a un backend nativo ROCm sin pasar por llama.cpp, exponiendo una API compatible con OpenAI (`/v1/chat/completions`) con 40.960 tokens de contexto por peticion y 4.096 tokens maximos de salida. Sin embargo, es un borrador de runtime: la propia model card advierte que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y que las mediciones de rendimiento y las puertas de correccion no se han vuelto a medir.

Se trata, por tanto, de un artefacto experimental orientado a validar la cadena de herramientas Loom sobre hardware AMD, con licencia MIT heredada del modelo base, y no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4, 35B totales / A3B activos); arquitectura interna exacta no disponible |
| Parametros totales | 35B (segun nomenclatura del checkpoint) |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (unsloth Dynamic 4-bit) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `weights.loom`; tokenizer en `tokenizer.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Backend | Loom (ROCm/hrx-system), GPU AMD gfx1151 (Strix Halo) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si hubo fases de RLHF, DPO o RL con verificacion. Tampoco se documenta la arquitectura interna (atencion, normalizacion, numero de capas o expertos) mas alla de la nomenclatura del checkpoint.

Lo diferencial de este paquete no es el entrenamiento sino el portado: `loom-port` genera kernels y programas `.loom` a partir del GGUF sin modificar los pesos, y `loom-fetch` verifica por sha256 los ficheros fuente (`unsloth/Qwen4-35B-A3B-GGUF` @ `3260a77`). El runtime usa un pool de memoria fijo (`--pool_backing=fixed`) y espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`), ajuste con el que se midieron los datos de rendimiento de la tarjeta. La decodificacion especulativa no aplica en este paquete.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI.
- Razonamiento y modo "thinking": estado no determinado en la tabla de caracteristicas del paquete.
- Tool calling / function calling: estado no determinado; existe una puerta de correccion `agent` para bucles multi-turno con herramientas, pero sin medicion registrada.
- Razonamiento multi-paso con esfuerzo de razonamiento: estado no determinado.
- Capacidades multilingues: no disponibles en la informacion del paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no aplica.
- Muestreo (temperature, top_k, seed, penalizaciones): estado no determinado; hay puerta `sampling` sin medicion.
- Contexto largo: hasta 40.960 tokens por peticion, con una sola peticion concurrente.

## Casos de uso

- Evaluacion de la cadena de herramientas Loom: ejecutar el paquete en un Strix Halo para validar que `loom-port` genera kernels correctos frente a la referencia de llama.cpp, usando las puertas `golden`, `compare` y `kl` de `loom-benchmark`.
- Prototipado de asistentes conversacionales locales en hardware AMD: servir `/v1/chat/completions` con 40.960 tokens de contexto permite mantener conversaciones largas en una maquina de escritorio con GPU integrada, sin depender de la nube.
- Investigacion sobre portabilidad GGUF a backends ROCm nativos: comparar latencia y fidelidad numerica de Loom frente a llama.cpp sobre el mismo checkpoint `UD-Q4_K_XL`.
- Procesamiento de documentos de hasta ~32k tokens en local: la puerta `golden` contempla documentos de 1k a 32k tokens, por lo que el caso de resumen o extraccion sobre textos largos es el escenario de prueba previsto.
- Integracion en pipelines de agentes (experimental): el paquete incluye puertas `agent` y `agent_think_off` para bucles de tool calling multi-turno, utiles para validar renderizado exacto de prompts e historial antes de adoptar el runtime.
- Benchmarking de cuantizacion dinamica unsloth: medir el impacto de `UD-Q4_K_XL` en calidad y velocidad sobre un MoE de 35B en GPU AMD, comparando con otras cuantizaciones del mismo checkpoint.
- Desarrollo de aplicaciones con Lemonade: una vez que una version de `hrx-loom` incluya el commit requerido, `lemonade pull loom-draft/unsloth-Qwen4-35B-A3B-loom` permite distribuir el modelo como paquete instalable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Un MoE de 35B en Q4_K_XL ocupa del orden de 20 GB de pesos, pero el paquete no publica cifras de memoria del pool.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- GPU recomendadas: solo se menciona gfx1151; no hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en Strix Halo con memoria unificada; no hay confirmacion para otras consumer.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`, aunque la version publicada no sirve este paquete y hay que compilar desde el commit `c78994a957` de `loom-port` con Bazel) y Lemonade (`lemonade pull`), tambien pendiente de una release compatible. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp estan pendientes de repetir.
- Ajustes de ejecucion documentados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen4-35B-A3B-loom` | 35B MoE (3B activos) | 40.960 tokens | `.loom` sobre Loom (ROCm) | MIT | Borrador, sin mediciones |
| `unsloth/Qwen4-35B-A3B-GGUF` | 35B MoE (3B activos) | no disponible | GGUF, ejecutable en llama.cpp | MIT (heredada) | Modelo base publicado |
| Qwen4-35B-A3B (upstream) | 35B MoE (3B activos) | no disponible | safetensors / varios | no disponible | Modelo original |

La comparativa se limita al propio modelo base y su version GGUF, ya que la informacion disponible no incluye otros modelos de la misma categoria con datos verificables de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Borrador de runtime: la model card advierte que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correccion: ninguna de las doce puertas de correccion tiene medicion registrada; no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: los resultados en Strix Halo estan pendientes de repetir.
- Concurrencia limitada a una peticion simultanea, lo que descarta cargas de servidor multi-cliente.
- Limite de salida de 4.096 tokens por peticion, insuficiente para generaciones largas.
- Entrada de imagen no soportada por Loom aunque el modelo upstream si la tenga.
- Tool calling, razonamiento y muestreo marcados como "not determined": no se debe asumir su funcionamiento en produccion.
- Riesgo de alucinacion: no hay evaluacion publicada de fidelidad ni de sesgos para este paquete.
- Idiomas soportados no disponibles en la informacion del paquete.
- Licencia MIT: permite uso comercial, pero el paquete hereda las condiciones del checkpoint base; conviene verificar la licencia del modelo Qwen4 upstream antes de desplegar.
- Dependencia de hardware concreto: solo se documenta gfx1151 (Strix Halo); no hay soporte confirmado para otras GPU AMD o NVIDIA.
- Fecha de creacion del paquete: 2026-12-17, con 0 descargas y 0 likes en el momento de la consulta; es un artefacto sin adopcion publica.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen4-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio de loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
