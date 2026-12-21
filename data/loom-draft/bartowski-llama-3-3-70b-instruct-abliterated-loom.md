# loom-draft/bartowski-Llama-3.3-70B-Instruct-abliterated-loom

## Resumen

Este repositorio no contiene un modelo nuevo en sentido estricto, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado por la herramienta loom-port a partir del checkpoint GGUF `Llama-3.3-70B-Instruct-abliterated-Q4_K_M.gguf` de bartowski. El modelo subyacente es Llama 3.3 70B Instruct, la variante de 70.000 millones de parametros de Meta, en su version "abliterated" (sin la capa de rechazo) producida por huihui-ai y cuantizada a Q4_K_M por bartowski.

El objetivo del paquete es ejecutar ese checkpoint GGUF sobre GPUs AMD mediante el runtime hrx-loom, en concreto en el sistema AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). Incluye programas Loom generados automaticamente, tokenizador, configuracion y una tarjeta `model.json` con las mediciones y versiones empleadas.

Es relevante ahora porque muestra el estado incipiente del ecosistema Loom para acelerar modelos abiertos en hardware AMD integrado, aunque el propio autor lo etiqueta como "draft runtime": las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir en Strix Halo y requiere compilar `loom-serve` desde un commit concreto de loom-port.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.3 70B Instruct, segun el modelo base) |
| Parametros totales | 70.000 millones (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa ese checkpoint |
| Idiomas soportados | no disponible |
| Licencia | MIT (declarada en el paquete; el modelo base Llama 3.3 tiene su propia licencia comunitaria) |
| Formato de pesos | GGUF de origen; programas `.loom` y `weights.loom` en el paquete |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica pesos: toma el GGUF `Llama-3.3-70B-Instruct-abliterated-Q4_K_M.gguf` de bartowski (a su vez derivado de la version abliterated de huihui-ai sobre Llama 3.3 70B Instruct de Meta) y genera con loom-port un conjunto de programas `.loom` que implementan la inferencia sobre el runtime hrx-loom. La generacion se hizo con loom-port commit `85a695125d`, compilado contra ROCm/hrx-system `cffb8e5e85` con backports del propio loom-port; no hubo LLM en el bucle de generacion.

La arquitectura subyacente es la de Llama 3.3 70B Instruct: transformer denso con atencion por grupos (GQA), entrenado por Meta con datos de instrucciones y preferencias; la variante abliterated elimina la direccion de rechazo del modelo para reducir las negativas. No se proporcionan en la informacion disponible datos sobre tokens de entrenamiento, composicion del dataset ni detalles de RLHF/DPO especificos de esta variante.

## Capacidades

- Generacion de texto conversacional en formato chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y codigo heredados del modelo base Llama 3.3 70B Instruct.
- Contexto de hasta 40.960 tokens por peticion (segun la tarjeta del paquete).
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia: 1 peticion concurrente.
- Tool calling: no determinado en la tarjeta.
- Razonamiento o modo thinking: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen o audio: no aplicable.
- Multilingue: no disponible en la informacion del paquete.

## Casos de uso

- Evaluacion de inferencia de modelos grandes en hardware AMD integrado: usar el paquete para medir latencia y throughput de un 70B cuantizado a Q4_K_M en Strix Halo con hrx-loom frente a llama.cpp, una vez re-medidas las puertas.
- Prototipado de asistentes conversacionales locales: desplegar el modelo con `loom-serve` y consumirlo desde un cliente OpenAI-compatible para pruebas de chat multi-turno con contexto de hasta 40k tokens.
- Investigacion sobre modelos abliterated: analizar el comportamiento de la variante sin rechazo de huihui-ai en tareas de generacion libre, comparando respuestas con la version Instruct original.
- Generacion de codigo asistida en local: aprovechar las capacidades de Llama 3.3 70B Instruct para autocompletado y explicacion de codigo en un flujo de desarrollo sin salida a la nube, siempre que el rendimiento medido sea aceptable.
- Integracion con Lemonade como backend de chat: usar `lemonade pull` para incorporar el paquete al servidor local y exponer el modelo a aplicaciones de escritorio.
- Banco de pruebas de portabilidad de kernels: emplear las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, etc.) para validar la fidelidad de los kernels generados frente a llama.cpp en el mismo GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica que las mediciones de rendimiento en Strix Halo (gfx1151) "not yet re-measured" y que las puertas de correccion figuran como no re-medidas; no hay cifras de MMLU, HumanEval, GSM8K ni de latencia/throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion; un 70B en Q4_K_M ronda aproximadamente 40 GB de pesos, pero la tarjeta no publica cifra medida.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con backend ROCm/hrx-system.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado para el runtime Loom sobre AMD.
- Despliegue: `loom-serve` (requiere compilar desde el commit `85a695125d` de loom-port hasta que hrx-loom lo incluya) o Lemonade con `lemonade pull loom-draft/bartowski-Llama-3.3-70B-Instruct-abliterated-loom`.
- Ajustes recomendados en la tarjeta: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles (no re-medidos en Strix Halo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/bartowski-Llama-3.3-70B-Instruct-abliterated-loom | 70B (Q4_K_M) | 40.960 tokens | Loom (`.loom`) | MIT (paquete) | Hugging Face |
| bartowski/Llama-3.3-70B-Instruct-abliterated-GGUF | 70B | no disponible en esta ficha | GGUF | segun bartowski / huihui-ai | Hugging Face |
| huihui-ai/Llama-3.3-70B-Instruct-abliterated | 70B | no disponible en esta ficha | safetensors (modelo original) | segun huihui-ai | Hugging Face |
| Llama-3.3-70B-Instruct (Meta) | 70B | 128k tokens (segun Meta) | safetensors / GGUF | Llama 3.3 Community License | Hugging Face / Meta |

## Limitaciones y advertencias

- Runtime en estado draft: la tarjeta advierte que la version publicada de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas; hay que compilar `loom-serve` desde el commit indicado.
- Rendimiento y correccion sin verificar: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo.
- Tool calling y muestreo: marcados como "not determined" en la tarjeta.
- Concurrencia limitada a 1 peticion concurrente, lo que restringe su uso en produccion con multiples usuarios.
- Modelo abliterated: la eliminacion del rechazo puede aumentar la probabilidad de respuestas inapropiadas o daninas; conviene filtrar y supervisar en cualquier despliegue.
- Riesgo de alucinacion: inherente a modelos de 70B cuantizados a 4 bits; la cuantizacion Q4_K_M puede degradar ligeramente la precision respecto a pesos en f32/bf16.
- Licencia: el paquete declara MIT, pero el modelo base Llama 3.3 de Meta tiene su propia licencia comunitaria con condiciones de uso; conviene revisar ambas antes de uso comercial.
- Idiomas soportados no documentados en la informacion del paquete; hereda los del modelo base, pero sin garantia explicita.
- Repositorio vacio en cuanto a tamano (0.0 GB) en la informacion disponible, lo que sugiere que los pesos o programas pueden no estar subidos o se descargan aparte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Llama-3.3-70B-Instruct-abliterated-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Llama-3.3-70B-Instruct-abliterated-GGUF
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
