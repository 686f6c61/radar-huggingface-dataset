# loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-14B-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado a partir del checkpoint GGUF cuantizado `DeepSeek-R1-Distill-Qwen-14B-Q4_K_M.gguf` publicado por bartowski. El paquete ha sido producido por el usuario `loom-draft` mediante la herramienta `loom-port`, que traduce el GGUF original a programas Loom ejecutables sobre el runtime ROCm `hrx-system`. El modelo subyacente es DeepSeek-R1-Distill-Qwen-14B, un destilado de DeepSeek-R1 sobre la base Qwen2.5-14B, orientado a razonamiento paso a paso y generacion de codigo.

La relevancia de este paquete es de infraestructura, no de modelado: permite ejecutar el checkpoint en GPUs AMD, en concreto la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), a traves de una API compatible con OpenAI. Se trata de un borrador experimental: la propia model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas, y que las mediciones de rendimiento y las puertas de correccion en Strix Halo aun no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (destilado de DeepSeek-R1 sobre Qwen2.5-14B; no disponible el detalle de capas y atencion en la informacion proporcionada) |
| Parametros totales | 14B (heredados del checkpoint base DeepSeek-R1-Distill-Qwen-14B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete; el repo base de bartowski ofrece mas variantes GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas Loom (`.loom`, `weights.loom`) con `model.json`, `tokenizer.json` y `llm_config.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 14.000 millones de parametros resultante del proceso de destilacion de DeepSeek-R1 sobre Qwen2.5-14B: se entrena al modelo pequeno con trazas de razonamiento generadas por el modelo grande, de modo que aprende a producir cadenas de pensamiento antes de la respuesta final. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el destilado.

El paquete Loom en si no modifica los pesos: `loom-port` (commit `c78994a957`) genera programas a partir del GGUF sin intervencion de un LLM en el bucle, compilados contra `hrx-system` (`4804a0259e`) con backports del runtime. La model card indica que las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, entre otras) no se han vuelto a medir en Strix Halo, por lo que no hay evidencia registrada de equivalencia numerica frente a llama.cpp en esta plataforma.

## Capacidades

- Generacion de texto y razonamiento paso a paso (el modelo base es un destilado de R1; la model card del paquete Loom marca "reasoning / thinking" como no aplicable en la capa de runtime, es decir, no hay gestion explicita de esfuerzo de razonamiento).
- Generacion de codigo y matematicas, heredadas del checkpoint DeepSeek-R1-Distill-Qwen-14B.
- API compatible con OpenAI (`/v1/chat/completions`) servida por `loom-serve`.
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia: 1 peticion simultanea.
- Tool calling / function calling: no soportado en este paquete (marcado "not applicable").
- Decodificacion especulativa: no soportada.
- Entrada de imagen y audio: no soportadas.
- Muestreo (temperature, top_k, seed): estado "no determinado" en la model card.

## Casos de uso

- Inferencia local en APUs AMD Strix Halo: ejecutar un modelo de 14B cuantizado a Q4_K_M en una Ryzen AI Max+ 395 mediante `loom-serve` y consumirlo con un cliente compatible con OpenAI, sin depender de CUDA.
- Prototipado de razonamiento en local: usar el modelo para resolver problemas matematicos o de logica con cadenas de pensamiento, aprovechando el contexto de 40.960 tokens para incluir documentos largos de hasta 32k en la peticion.
- Asistencia de programacion en un unico turno: generar funciones o explicar codigo con prompts de hasta 40k tokens; al no haber tool calling ni concurrencia, es adecuado para uso interactivo individual y no para pipelines automatizados.
- Evaluacion de la cadena de herramientas Loom: el paquete sirve como banco de pruebas para medir las puertas de correccion (`golden`, `compare`, `kl`, `sampling`) frente a llama.cpp sobre el mismo GGUF en gfx1151.
- Analisis de documentos largos en local: resumen o extraccion sobre textos de 1k-32k tokens (el rango que la model card cita para las pruebas de comparacion con llama.cpp).
- Desarrollo de kernels y runtime ROCm: los ficheros `program/*.loom` y el `REPORT.md` permiten reproducir las mediciones y validar cambios en `hrx-system` antes de publicar una version estable de `hrx-loom`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion aparecen sin ejecucion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 14B ocupa del orden de 9 GB de pesos, mas el pool de memoria del runtime (la model card recomienda `--pool_backing=fixed`, que reserva el pool por adelantado).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con `--device=amdgpu://`.
- Otras GPU: no disponible; el paquete esta generado para el backend ROCm `hrx-system` y no se mencionan NVIDIA ni otras arquitecturas.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"` o compilado desde el commit de `loom-port` con Bazel), `loom-fetch` para descargar el paquete, y Lemonade (`lemonade pull loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-14B-loom`), aunque la model card advierte de que Lemonade y `hrx-loom` 0.3.0 todavia no pueden servir estos programas.
- Latencia y throughput: no disponibles (sin mediciones registradas).
- Ajuste recomendado: `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU; la model card indica que sus mediciones usan ese valor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-14B-loom` | 14B | 40.960 tokens (por peticion) | Loom (`.loom`) | MIT | Publicado como borrador; requiere `loom-serve` compilado desde un commit concreto |
| `bartowski/DeepSeek-R1-Distill-Qwen-14B-GGUF` | 14B | no disponible en la informacion proporcionada | GGUF (multiple cuantizacion) | MIT | Publicado y estable; ejecutable con llama.cpp y derivados |
| `deepseek-ai/DeepSeek-R1-Distill-Qwen-14B` | 14B | no disponible en la informacion proporcionada | safetensors | MIT | Publicado por el autor original del modelo |

La diferencia entre las tres entradas no es de pesos ni de capacidad, sino de formato y runtime: el paquete Loom es una traduccion del GGUF de bartowski para el backend ROCm de AMD, con soporte experimental y sin mediciones de rendimiento publicadas.

## Limitaciones y advertencias

- Estado de borrador: la model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correccion: ninguna puerta (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `agent`, etc.) tiene ejecucion registrada en Strix Halo.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput frente a llama.cpp.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens.
- Sin tool calling, sin decodificacion especulativa y sin entrada multimodal en este paquete.
- El estado del muestreo (temperature, top_k, seed) figura como "no determinado".
- Riesgo de alucinacion: inherente a los modelos de 14B destilados de R1; la informacion proporcionada no incluye evaluaciones de fidelidad.
- Sesgos e idiomas: no se documentan sesgos conocidos ni la lista de idiomas soportados.
- Licencia MIT: permite uso comercial, pero el paquete depende de `hrx-system` y `loom-port`, cuya licencia no se detalla en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado en la misma fecha, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-14B-loom
- Checkpoint base GGUF: https://huggingface.co/bartowski/DeepSeek-R1-Distill-Qwen-14B-GGUF
- Runtime ROCm `hrx-system`: https://github.com/ROCm/hrx-system
- Generador `loom-port` (commit citado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
