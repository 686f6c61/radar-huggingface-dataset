# loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-14B-loom

## Resumen

`loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-14B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `unsloth/DeepSeek-R1-Distill-Qwen-14B-GGUF` en cuantizacion Q4_K_M. Lo publica el usuario `loom-draft` y no contiene pesos nuevos: es una envoltura de compilacion e inferencia para el runtime Loom de ROCm/hrx-system, orientada a GPUs AMD (en particular Strix Halo, gfx1151).

El modelo subyacente es DeepSeek-R1-Distill-Qwen-14B, un destilado de razonamiento de DeepSeek-R1 sobre la base Qwen2.5-14B, con 14.800 millones de parametros y una ventana de contexto configurada en esta tarjeta en 40.960 tokens por peticion. Su interes practico es permitir ejecutar ese modelo de razonamiento en hardware AMD de consumo o semi-profesional mediante un runtime alternativo a llama.cpp, con API compatible con OpenAI.

La publicacion es un borrador (draft): el runtime requerido no esta incluido en la version publicada de hrx-loom 0.3.0 ni en Lemonade, y las mediciones de rendimiento y las puertas de correccion no se han vuelto a medir en Strix Halo. Debe tratarse como material experimental de evaluacion, no como despliegue listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-14B, destilado de DeepSeek-R1); no disponible el detalle fino en la informacion proporcionada |
| Parametros totales | 14B (14.800 millones, segun el nombre del checkpoint base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Runtime | hrx-loom / loom-serve sobre ROCm (amdgpu), build concreta de loom-port `85a695125d` |
| Tamano del repo | 0,0 GB (sin pesos en el repositorio; se obtienen via `loom-fetch`) |

## Arquitectura y entrenamiento

El checkpoint base es DeepSeek-R1-Distill-Qwen-14B: un modelo denso de 14B construido destilando capacidades de razonamiento de DeepSeek-R1 sobre Qwen2.5-14B. La informacion proporcionada no incluye el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO; esos datos deben consultarse en la documentacion del modelo original de DeepSeek.

La aportacion de este repositorio no es de modelado sino de compilacion: `loom-port` (commit `85a695125d`) genera, sin intervencion de un LLM en el bucle, programas Loom a partir del GGUF Q4_K_M sin modificar. La tarjeta declara explicitamente que tool calling, modo de razonamiento, esfuerzo de razonamiento, decodificacion especulativa y entrada de imagen o audio no son aplicables en este paquete. El muestreo figura como "no determinado". La ejecucion usa `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y resolucion de problemas heredados del destilado de DeepSeek-R1, con contexto de hasta 40.960 tokens por peticion.
- Generacion de codigo y matematicas: capacidades propias del checkpoint base, aunque no se documentan pruebas en esta tarjeta.
- Tool calling / function calling: no aplicable segun la tarjeta (puerta `agent` sin medicion).
- Agentes y razonamiento multi-paso: no soportado explicitamente en este paquete; la puerta `agent` no tiene evidencia registrada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio y modo thinking: no aplicables segun la tarjeta.
- Concurrencia limitada a una peticion simultanea.

## Casos de uso

- Evaluacion de runtime Loom en AMD: probar el rendimiento y la correccion de hrx-loom frente a llama.cpp sobre el mismo GGUF Q4_K_M en GPUs gfx1151 (Strix Halo), usando las puertas `golden`, `compare` y `kl` de loom-benchmark.
- Asistente local de razonamiento en un equipo con Ryzen AI Max+ 395: servir el modelo con `loom-serve` y consumirlo desde una interfaz compatible con OpenAI, aprovechando el contexto de 40.960 tokens para documentos tecnicos extensos.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, permite cambiar el endpoint de una aplicacion existente sin reescribir el cliente, util en entornos de desarrollo con hardware AMD.
- Analisis de documentos largos de hasta 1k-32k tokens: la tarjeta cita pruebas de correccion con documentos de ese rango, adecuadas para resumenes y preguntas sobre textos extensos.
- Generacion de codigo asistida en local: el checkpoint destilado de R1 esta orientado a tareas de razonamiento y codigo; el limite de 4.096 tokens de salida condiciona respuestas largas a trocear la peticion.
- Banco de pruebas de compiladores de grafos: comparar la fidelidad numerica de Loom (puerta `kl`, distribuciones de siguiente palabra frente a una ejecucion f32) con la referencia de llama.cpp en un modelo denso de 14B.
- Despliegue experimental en Lemonade: `lemonade pull` permite descargar el paquete, aunque la tarjeta advierte de que la version publicada de Lemonade aun no puede servirlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que ninguna de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Para un modelo de 14B en Q4_K_M, el peso ronda los 8-9 GB, a los que hay que sumar la cache KV para 40.960 tokens y el pool de memoria fijo que impone `--pool_backing=fixed`; la tarjeta no publica cifras medidas.
- GPU objetivo: AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) segun los tags `strix-halo` y `amdgpu`. No se mencionan otras GPU.
- Compatibilidad con GPU de consumo: no confirmada; el runtime depende de ROCm y de una build concreta de hrx-loom.
- Despliegue: `loom-serve` (con `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), o Lemonade (`lemonade pull`). La tarjeta advierte de que hrx-loom 0.3.0 y Lemonade publicados no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo estan pendientes de repetir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-14B-loom` | 14B | 40.960 tokens | Loom (hrx-loom, ROCm) | MIT | Borrador, sin mediciones |
| `unsloth/DeepSeek-R1-Distill-Qwen-14B-GGUF` | 14B | no disponible en la informacion | GGUF (llama.cpp y derivados) | MIT | Checkpoint de origen, publico |
| DeepSeek-R1-Distill-Qwen-14B (original) | 14B | no disponible en la informacion | safetensors / Transformers | MIT | Modelo de referencia |
| llama.cpp como runtime alternativo | no aplica | no disponible | GGUF | MIT | Referencia de correccion citada en la tarjeta |

La comparativa relevante no es de modelos sino de runtimes: este paquete ofrece el mismo GGUF que llama.cpp pero compilado a programas Loom para ROCm, con la ventaja potencial de integracion nativa en AMD y la desventaja de un ecosistema inmaduro y sin datos de rendimiento publicados.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de una revision de loom-port (`85a695125d`) que no esta incluida en hrx-loom 0.3.0 ni en Lemonade; sin compilar `loom-serve` desde ese commit, el paquete no se puede servir.
- Ausencia total de evidencia de correccion: ninguna puerta de loom-benchmark tiene medicion registrada en Strix Halo; no hay garantia publicada de que la salida coincida con llama.cpp.
- Sin datos de rendimiento: no se han publicado cifras de latencia ni throughput.
- Concurrencia de una sola peticion y salida maxima de 4.096 tokens: insuficiente para cargas de produccion con multiples usuarios o respuestas muy largas.
- Tool calling, modo thinking y decodificacion especulativa no estan soportados en este paquete, lo que limita su uso en agentes.
- Riesgo de alucinacion: inherente al checkpoint base; no hay evaluaciones publicadas en esta tarjeta.
- Sesgos e idiomas: no se documenta la composicion del entrenamiento ni los idiomas soportados.
- Dependencia de hardware AMD con ROCm: no hay soporte declarado para NVIDIA ni para CPU.
- Licencia MIT en el paquete y en el checkpoint base; conviene verificar las condiciones del modelo original de DeepSeek y de Qwen2.5 antes de uso comercial.
- Los resultados de busqueda web proporcionados no guardan relacion con este modelo (corresponden a Loom, la herramienta de grabacion de video, y a la marca de ropa Loom); no se han usado como fuente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-14B-loom
- Checkpoint GGUF de origen: https://huggingface.co/unsloth/DeepSeek-R1-Distill-Qwen-14B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit citado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server: https://lemonade-server.ai/docs/guide/install/
