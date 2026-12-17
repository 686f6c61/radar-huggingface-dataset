# loom-draft/OpenferenceLabs-Qwen4-35B-A3B-loom

## Resumen

OpenferenceLabs-Qwen4-35B-A3B-loom es un paquete de ejecucion para AMD Loom, no un modelo entrenado de cero. Lo publica el usuario loom-draft y empaqueta el checkpoint GGUF sin modificar `Qwen4-35B-A3B-Q4_K_M.gguf` de OpenferenceLabs, convirtiendolo en programas `.loom` y una tarjeta `model.json` mediante la herramienta loom-port (generacion puramente mecanica, sin LLM en el bucle).

El objetivo es servir el modelo Qwen4-35B-A3B (arquitectura MoE, 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura A3B) sobre GPUs AMD, en concreto el Ryzen AI Max+ 395 "Strix Halo" (gfx1151), exponiendo una API compatible con OpenAI en `/v1/chat/completions`. Es relevante porque demuestra la ruta de ejecucion de modelos GGUF de gran tamano en hardware AMD integrado mediante el stack hrx-loom, aunque se trata de un borrador de runtime con mediciones aun no repetidas.

El paquete fija un contexto de 40.960 tokens por peticion, un maximo de salida de 4.096 tokens y una concurrencia de 1 peticion. La licencia declarada es MIT y el formato de pesos es GGUF Q4_K_M empaquetado como programas Loom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) segun nomenclatura A3B; detalles internos no disponibles |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos, distribuido en GGUF cuantizado a Q4_K_M. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del paquete Loom no los documenta y remite al checkpoint original de OpenferenceLabs.

La innovacion tecnica de este paquete no esta en el modelo sino en el runtime: loom-port genera kernels y programas Loom a partir de la configuracion del GGUF (`llm_config.json`) y del tokenizer, sin modificar los pesos. El paquete se compila contra ROCm/hrx-system en un commit concreto y requiere `loom-serve` construido desde ese mismo commit; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia. No se aplica decodificacion especulativa (marcada como no aplicable).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion.
- Capacidad de razonamiento y modo thinking: no determinada en este paquete.
- Tool calling / function calling: no determinado.
- Agentes y razonamiento multi-paso: no determinado (existe una puerta de correccion `agent` y `agent_think_off`, pero sin medicion registrada).
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la tiene.
- Entrada/salida de audio: no aplicable.
- Multilingue: no disponible.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado.

## Casos de uso

- Asistente conversacional local en Strix Halo: el paquete expone `/v1/chat/completions` con 40.960 tokens de contexto, adecuado para un asistente personal que mantiene historial largo en una maquina AMD Ryzen AI Max+ 395 sin GPU dedicada.
- Prototipado de aplicaciones con API OpenAI: al ser compatible con el esquema de OpenAI, permite sustituir el endpoint en clientes existentes para pruebas de integracion en hardware AMD.
- Procesamiento de documentos largos: los 40.960 tokens de contexto permiten resumir o extraer informacion de documentos de decenas de miles de tokens en una sola peticion.
- Evaluacion de la ruta de ejecucion Loom: util para desarrolladores que quieran medir el rendimiento de hrx-loom frente a llama.cpp en gfx1151 antes de adoptarlo en produccion.
- Investigacion sobre MoE cuantizado en hardware integrado: permite estudiar el comportamiento de un MoE 35B/3B activos en Q4_K_M sobre memoria unificada de AMD.
- Servicio de un solo usuario en estacion de trabajo: con concurrencia de 1 y 4.096 tokens de salida, encaja en herramientas de linea de comandos o editores que lanzan una peticion cada vez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que ninguna de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene ejecucion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 35B ocupa aproximadamente 19-20 GB de pesos, mas overhead de contexto de 40.960 tokens.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- GPU dedicadas: no hay datos de compatibilidad con A100, H100 ni RTX 4090 en la informacion proporcionada.
- Cabe en GPU consumer: no confirmado; el paquete esta disenado para Strix Halo, no para GPUs NVIDIA.
- Despliegue: Lemonade (`lemonade pull loom-draft/OpenferenceLabs-Qwen4-35B-A3B-loom`) o `loom-serve` con `hrx-loom[hf]==0.3.0` y, mientras no se publique una release con el commit requerido, `loom-serve` compilado desde loom-port `c78994a957` con Bazel.
- Opciones de flags: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones GPU) y `--pool_backing=fixed` (pool de memoria fijo).
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp no se han repetido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OpenferenceLabs-Qwen4-35B-A3B-loom | 35B totales / 3B activos | 40.960 | MIT | Paquete Loom para Strix Halo | Borrador de runtime, sin mediciones |
| OpenferenceLabs/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | MIT (heredada) | GGUF estandar | Checkpoint base, ejecutable con llama.cpp |
| Qwen4-35B-A3B (modelo original) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Incluye vision; Loom no la soporta |

## Limitaciones y advertencias

- Es un borrador de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde un commit concreto.
- Ninguna puerta de correccion tiene medicion registrada; no hay evidencia publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion, lo que impide uso multiusuario.
- La entrada de imagen del modelo original no esta soportada en Loom.
- Tool calling, razonamiento y muestreo estan sin determinar.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del checkpoint base antes de uso comercial.
- El paquete depende de un commit no publicado de ROCm/hrx-system, lo que complica la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/OpenferenceLabs-Qwen4-35B-A3B-loom
- Checkpoint base: https://huggingface.co/OpenferenceLabs/Qwen4-35B-A3B-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
