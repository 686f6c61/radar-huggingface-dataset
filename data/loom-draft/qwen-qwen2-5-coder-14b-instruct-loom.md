# loom-draft/Qwen-Qwen2.5-Coder-14B-Instruct-loom

## Resumen

Qwen-Qwen2.5-Coder-14B-Instruct-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `qwen2.5-coder-14b-instruct-q4_k_m.gguf` de Qwen/Qwen2.5-Coder-14B-Instruct-GGUF. Lo publica el usuario loom-draft y se genera con la herramienta loom-port, sin intervencion de un LLM en el proceso. No es un modelo nuevo ni un fine-tuning: es una reempaquetado del checkpoint original para el runtime Loom de AMD.

El modelo subyacente es Qwen2.5-Coder-14B-Instruct, un modelo de 14 mil millones de parametros especializado en codigo, en cuantizacion Q4_K_M. El paquete esta orientado a aceleracion GPU AMD, concretamente a Strix Halo (gfx1151), mediante el runtime hrx-loom sobre ROCm. Su relevancia radica en ofrecer una via de ejecucion alternativa a llama.cpp para hardware AMD integrado, con API compatible con OpenAI.

El paquete se publica como borrador: los programas provienen de un commit concreto de loom-port y requieren compilar `loom-serve` desde ese mismo commit, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos. Las mediciones de rendimiento y las puertas de correccion en Strix Halo no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder, modelo base) |
| Parametros totales | 14B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en programas Loom (`program/*.loom`, `weights.loom`) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre la arquitectura ni el entrenamiento del modelo base. La tarjeta describe unicamente el proceso de empaquetado: los programas `.loom` se generan con loom-port (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`) con backports del runtime, a partir del checkpoint `qwen2.5-coder-14b-instruct-q4_k_m.gguf` (revision `d0a692e`). El modelo base es Qwen2.5-Coder-14B-Instruct, un transformer decoder-only de 14B parametros especializado en codigo; no se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica del paquete es el propio runtime Loom: programas generados para ejecutar el GGUF en GPU AMD con API compatible con OpenAI, con opciones de configuracion como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). El paquete incluye una bateria de puertas de correccion (kernel_tests, golden, compare, kl, vision, consistency, spec, agent, agent_think_off, sampling, logits, decision) frente a llama.cpp, aunque ninguna tiene medicion registrada en Strix Halo.

## Capacidades

- Generacion de texto y codigo (modelo base Qwen2.5-Coder-14B-Instruct).
- API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Contexto de 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia: 1 peticion concurrente.
- Tool calling: no determinado en la tarjeta.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado.
- Razonamiento o modo thinking: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen y audio: no aplicable.

## Casos de uso

- Asistente de codigo en local sobre hardware AMD: el modelo base Qwen2.5-Coder-14B-Instruct esta especializado en generacion y explicacion de codigo, y el paquete permite servirlo en GPU AMD (Strix Halo) con un endpoint compatible con OpenAI, sin depender de llama.cpp.
- Autocompletado y revision de codigo en IDE: con 40.960 tokens de contexto se pueden incluir varios ficheros y el historial de la conversacion para sugerencias contextualizadas.
- Generacion de tests y documentacion: el modelo base puede producir pruebas unitarias y comentarios a partir de fragmentos de codigo, integrable en pipelines de CI mediante la API HTTP.
- Prototipado de aplicaciones de chat: el endpoint `/v1/chat/completions` permite conectar clientes existentes compatibles con OpenAI sin cambios en el codigo del cliente.
- Evaluacion de runtimes alternativos: el paquete sirve para comparar el rendimiento y la correccion de Loom frente a llama.cpp en el mismo GGUF Q4_K_M, usando las puertas de correccion incluidas.
- Experimentacion con cuantizacion Q4_K_M en memoria unificada: al ser un GGUF de 14B en Q4_K_M, es adecuado para probar despliegues en equipos con memoria unificada (Strix Halo) donde no hay VRAM dedicada.
- Desarrollo de agentes de codigo (con reservas): el modelo base soporta tool calling, pero en este paquete la tarjeta marca el soporte como "no determinado" y la concurrencia esta limitada a 1 peticion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) no se han vuelto a medir, y que ninguna de las puertas de correccion tiene evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el checkpoint es un GGUF Q4_K_M de 14B, lo que situa el peso aproximado en torno a 9-10 GB, pero la tarjeta no lo confirma.
- GPU objetivo: AMD Strix Halo (gfx1151), Ryzen AI Max+ 395, mediante ROCm.
- GPU NVIDIA: no soportadas por este paquete (runtime especifico de AMD/ROCm).
- Despliegue: `loom-serve` (compilado desde el commit `85a695125d` de loom-port) o Lemonade (`lemonade pull loom-draft/Qwen-Qwen2.5-Coder-14B-Instruct-loom`), con la advertencia de que hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen-Qwen2.5-Coder-14B-Instruct-loom | 14B | 40.960 tokens | Loom (GGUF Q4_K_M) | MIT | Paquete para runtime Loom en AMD Strix Halo; borrador |
| Qwen/Qwen2.5-Coder-14B-Instruct-GGUF | 14B | no disponible en la informacion | GGUF | MIT | Checkpoint original; ejecutable con llama.cpp |
| Qwen2.5-Coder-14B-Instruct (safetensors) | 14B | no disponible en la informacion | safetensors | MIT | Pesos originales para vLLM/TGI |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de un commit concreto de loom-port y requieren compilar `loom-serve` desde ese commit; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia.
- Sin mediciones: ninguna puerta de correccion ni medicion de rendimiento en Strix Halo tiene evidencia registrada.
- Concurrencia limitada a 1 peticion concurrente.
- Tool calling y muestreo marcados como "no determinado" en la tarjeta.
- Salida maxima de 4.096 tokens por peticion.
- Solo GPU AMD (ROCm); no hay soporte documentado para NVIDIA.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-Coder tiene su propia licencia que conviene verificar en su repositorio.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; son los propios del modelo base Qwen2.5-Coder-14B-Instruct.
- Idiomas soportados: no disponible en la tarjeta.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen2.5-Coder-14B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
