# loom-draft/unsloth-gemma-4-E2B-it-loom

## Resumen

`loom-draft/unsloth-gemma-4-E2B-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `gemma-4-E2B-it-UD-Q4_K_XL.gguf` de `unsloth/gemma-4-E2B-it-GGUF`, que a su vez deriva del modelo Gemma 4 E2B instruct de Google. Lo publica el usuario `loom-draft` y su proposito no es entrenar un modelo nuevo, sino portar el GGUF original a un runtime propietario de Loom orientado a GPUs AMD (en concreto Strix Halo, gfx1151) mediante la herramienta `loom-port`.

El modelo subyacente es un Gemma 4 de la variante E2B (instruct), con capacidades multimodales de imagen y audio segun la model card del paquete, aunque el runtime Loom todavia no las soporta. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), ventana de contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y concurrencia de una sola peticion.

Su relevancia es acotada: se trata de un borrador de runtime con muy poca traccion (35 descargas, 0 likes) y con todas las puertas de correccion sin re-medir, por lo que no es apto para produccion. Resulta util unicamente como referencia tecnica para quien experimente con el ecosistema Loom sobre hardware AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Gemma 4 E2B; arquitectura concreta no detallada en la informacion) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF de origen) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`.loom`, `weights.loom`) generado desde GGUF |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo Gemma 4 E2B subyacente en la informacion proporcionada. La model card del paquete Loom no describe la red, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Lo que si se documenta es el proceso de portado: el paquete se genera con `loom-port` (commit `c78994a957`) a partir del GGUF `gemma-4-E2B-it-UD-Q4_K_XL.gguf` de `unsloth/gemma-4-E2B-it-GGUF` (revision `0314792`), compilado contra `ROCm/hrx-system` (revision `4804a0259e`) con backports de runtime. El generador produce programas `.loom` y un `weights.loom`, junto con `tokenizer.json` y `llm_config.json`. Se indica explicitamente que el generador actua solo, sin LLM en el bucle. No se menciona decodificacion especulativa (marcada como no aplicable) ni effort de razonamiento (no aplicable).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, con hasta 4.096 tokens de salida.
- Capacidad multimodal de imagen y audio presente en el modelo original (Gemma 4 E2B), pero no soportada por el runtime Loom segun la tabla de features.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / thinking: estado "no determinado".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Concurrencia: limitada a una peticion simultanea.
- Idiomas: no disponible.

## Casos de uso

- Evaluacion de runtimes alternativos en AMD: usar el paquete para medir el rendimiento de `loom-serve` frente a llama.cpp sobre una GPU Strix Halo (gfx1151), comparando latencia y fidelidad de tokens.
- Pruebas de integracion con clientes compatibles con OpenAI: apuntar un cliente existente a `http://127.0.0.1:8080/v1/chat/completions` para validar el contrato de la API sin cambiar el codigo del cliente.
- Desarrollo de herramientas del ecosistema Loom: servir de ejemplo reproducible de como `loom-port` transforma un GGUF en programas `.loom` y un `model.json`, util para quien contribuya al proyecto.
- Prototipado de chat local en hardware AMD de escritorio: con 40.960 tokens de contexto y 4.096 de salida, permite conversaciones multi-turno largas en un equipo con Ryzen AI Max+ 395, siempre que se asuma el caracter de borrador.
- Validacion de cuantizacion UD-Q4_K_XL: comprobar como se comporta la cuantizacion dinamica de Unsloth al ejecutarse sobre el runtime Loom en lugar de llama.cpp.
- Banco de pruebas de correccion: ejecutar las puertas `golden`, `compare` y `kl` de `loom-benchmark` para generar evidencia de fidelidad frente a la referencia de llama.cpp, que actualmente no esta registrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) "no se han re-medido todavia", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) carecen de ejecucion registrada. La seccion "Performance vs llama.cpp" no contiene cifras.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El paquete parte de un GGUF cuantizado en UD-Q4_K_XL, pero no se indica el tamano de pesos ni el consumo de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada en la model card y en las etiquetas (`strix-halo`).
- Compatibilidad con GPU consumer NVIDIA: no disponible; el runtime Loom documentado aqui apunta a `amdgpu://`.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`) o Lemonade (`lemonade pull loom-draft/unsloth-gemma-4-E2B-it-loom`). Se advierte que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir aun estos programas y que es necesario compilar `loom-serve` desde el commit `c78994a957` con Bazel.
- Opciones de despliegue adicionales (vLLM, llama.cpp, Ollama, TGI): no disponibles para este paquete; llama.cpp se usa solo como referencia de correccion.
- Latencia y throughput: no disponibles. La model card menciona que las mediciones del paquete usan `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed`, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-gemma-4-E2B-it-loom` | No disponible | 40.960 tokens | Sin mediciones publicadas | MIT | Paquete Loom (borrador) |
| `unsloth/gemma-4-E2B-it-GGUF` | No disponible | No disponible | No disponible | No disponible | GGUF en Hugging Face |
| Gemma 4 E2B instruct (base) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar parametros, rendimiento o licencias de los modelos alternativos. La unica comparacion mencionada es frente a llama.cpp como referencia de correccion, sin cifras.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de una revision concreta de `loom-port` (`c78994a957`) y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos; hay que compilar `loom-serve` manualmente.
- Sin evidencia de correccion: ninguna de las puertas de `loom-benchmark` tiene ejecucion registrada para Strix Halo; no hay garantia de que las salidas coincidan con llama.cpp.
- Funcionalidades sin determinar: tool calling, razonamiento/thinking y muestreo figuran como "no determinado".
- Multimodalidad no operativa: imagen y audio estan presentes en el modelo original pero el runtime Loom no los soporta.
- Concurrencia limitada a una peticion, lo que impide servir cargas concurrentes.
- Idiomas no declarados en la informacion disponible.
- Licencia MIT declarada en el paquete, pero no se detallan restricciones adicionales del modelo base Gemma 4; conviene verificar la licencia del checkpoint original antes de uso comercial.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada.
- Traccion minima (35 descargas, 0 likes) y repo sin actualizaciones posteriores a diciembre de 2026; no hay comunidad que reporte incidencias.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-4-E2B-it-loom
- Checkpoint GGUF de origen: https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
