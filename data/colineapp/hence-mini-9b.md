# ColineApp/hence-mini-9b

## Resumen

Hence-mini 9B es un modelo de autocompletado para escritura y codigo desarrollado por Coline (coline.app), destilado a partir de Hence 1 (27B) y afinado sobre Qwen/Qwen3.5-9B. Su proposito no es la generacion conversacional generica, sino predecir la siguiente edicion del usuario: completar codigo, sugerir la proxima modificacion en un fichero y autocompletar texto en documentos, notas, mensajes, tareas y calendario. Incluye una "puerta" de confianza (gate) que decide si merece la pena mostrar una sugerencia, lo que lo distingue de los modelos de autocompletado convencionales.

El modelo tiene 9.653.104.368 parametros (9,65B), resultado de fusionar una LoRA de rango 128 en las capas de texto del modelo base. Se distribuye en bf16 (~19 GB), GGUF Q8_0 (9,79 GB) y Q4_K_M (5,83 GB), ademas de builds MLX de 8 y 4 bits (5,06 GB el de 4 bits), lo que permite ejecucion local en hardware de consumo. La licencia es Apache-2.0, con pesos, tokenizador, puertas y cliente de referencia incluidos.

Es relevante porque ocupa un nicho poco cubierto: autocompletado de baja latencia y alta precision con capacidad de "callar" cuando no hay nada que sugerir (98,9% de silencio en casos sin sugerencia valida, frente al 21,9% del base sin afinar). Su tamano y velocidad (primer token en 0,11 s en pulsaciones posteriores sobre una A100) lo hacen apto para integrarse en editores e IDEs, aunque queda por debajo de Hence 1 y de algunos rivales en varios benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B, con LoRA rank-128 fusionada en capas de texto) |
| Parametros totales | 9.653.104.368 (9,65B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, GGUF Q8_0, GGUF Q4_K_M, MLX 8 bits, MLX 4 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (Apache-2.0) y se obtiene mediante una LoRA de rango 128 fusionada en las capas de texto, seguida de destilacion desde Hence 1 (27B). No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset. La model card menciona que incorpora una "confidence gate" (gate.json) que decide si se muestra una sugerencia, y que existen puertas separadas para los builds GGUF y MLX, con reglas distintas segun la superficie (por ejemplo, la puerta de notas se activa en el 4B y se desactiva en el 9B y en Hence 1).

La innovacion principal es el enfoque de autocompletado con next-edit prediction y fill-in-the-middle, orientado a baja latencia: en una A100, el primer token aparece en 0,11 s en pulsaciones posteriores y una edicion completa tarda unos 0,38 s. El modelo se distribuye con cliente de referencia para llama.cpp (local_reference.py) y soporta endpoints compatibles.

## Capacidades

- Autocompletado de codigo (code completion) en editores e IDEs.
- Prediccion de la siguiente edicion (next-edit prediction) en ficheros de codigo.
- Fill-in-the-middle (FIM) para completar huecos en codigo.
- Autocompletado de escritura en documentos, notas, mensajes, tareas y calendario.
- Puerta de confianza que decide si mostrar o no una sugerencia (98,9% de silencio cuando no procede).
- Generacion de texto y conversacion (pipeline text-generation, conversational).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: next-edit, FIM, gate de confianza, builds MLX y GGUF para ejecucion local.

## Casos de uso

- Autocompletado en IDE: el modelo predice la siguiente edicion en ficheros de codigo con latencia de 0,38 s por edicion en A100, adecuado para integracion en editores que necesitan respuestas subsegundo.
- Completado de lineas y bloques de codigo: mediante FIM, rellena huecos en funciones o fragmentos incompletos, util en asistentes de programacion embebidos.
- Asistencia de escritura en documentos: sugiere continuaciones en docs y notas con una tasa de aceptacion del 58,0% en docs cuando se muestra la sugerencia.
- Redaccion de mensajes y correos: autocompleta mensajes con 53,4% de sugerencias mantenidas, apropiado para clientes de correo y mensajeria.
- Gestion de tareas y calendario: sugiere entradas de tareas (56,6% mantenidas) y eventos de calendario (61,8% mantenidas), util en apps de productividad.
- Despliegue local en portatil: el build GGUF Q4_K_M (5,83 GB) o MLX 4 bits (5,06 GB) permite ejecutar el modelo en hardware de consumo sin conexion, con cliente de referencia para llama.cpp.
- Filtrado de sugerencias en produccion: la puerta de confianza reduce el ruido mostrando sugerencias solo cuando hay alta probabilidad de aceptacion, lo que mejora la experiencia en asistentes integrados.

## Benchmarks y rendimiento

Datos publicados en la model card (los modelos Hence se muestran con sus puertas activadas salvo en SAFIM y Real-FIM-Eval, que requieren respuesta en todos los casos):

| Test | Hence-mini 9B | Hence-mini 4B | Hence 1 (27B) | Zeta 2.1 (8B) | Sweep v2 (7B) | Instinct (7B) | GitHub Copilot | Qwen2.5-Coder (32B) | Qwen3.5-9B (base) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Instinct: rated good (4 o 5 / 5) | 44,1% | 43,5% | 47,9% | 29,3% | 23,8% | 38,2% | 21,5% | – | 26,3% |
| Instinct: exact match | 23,9% | 25,0% | 27,1% | 8,6% | 5,7% | 20,9% | 5,2% | – | 9,6% |
| CUHK next-edit: exact match | 33,7% | 29,6% | 51,0% | 26,0% | 18,4% | 0,0%* | 28,1% | – | 20,9% |
| Zed eval set: pass rate (de 32) | 65,6% | 59,4% | 62,5% | 84,4% | 71,9% | 40,6%* | 59,4% | – | 56,3% |
| SAFIM: tests passed (raw, sin gate) | 57,7% | 52,0% | 69,8% | 51,3% | – | – | 51,3% | 72,8% | – |
| Code, kept when shown | 65,5% | 64,4% | 69,0% | – | – | – | – | – | 16,4% |
| Docs, kept when shown | 58,0% | 52,9% | 55,8% | – | – | – | – | – | 16,8% |
| Notes, kept when shown | 31,0% | 53,0% | 34,4% | – | – | – | – | – | 18,7% |
| Messages, kept when shown | 53,4% | 52,0% | 59,5% | – | – | – | – | – | 21,8% |
| Tasks, kept when shown | 56,6% | 55,0% | 66,8% | – | – | – | – | – | 23,4% |
| Calendar, kept when shown | 61,8% | 47,8% | 74,9% | – | – | – | – | – | 16,5% |
| Stays quiet when nothing should be suggested | 98,9% | 99,2% | 99,2% | – | – | – | – | – | 21,9% |

Notas de la model card: * Instinct con prompts construidos por Coline; CUHK encaja mal con su region editable de 7 lineas. † GitHub Copilot sobre una muestra de 2.710 casos. La tasa de mostrado de Hence-mini 9B es del 69,2% de los casos donde se desea una sugerencia (Hence-mini 4B 63,1%, Hence 1 74,5%). Sin gate, la tasa de mantenimiento global seria del 38,5% para el 9B, 34,6% para el 4B y 43,0% para Hence 1.

## Requisitos de hardware

- VRAM estimada: ~19 GB en bf16, ~9,79 GB en GGUF Q8_0, ~5,83 GB en GGUF Q4_K_M, ~5,06 GB en MLX 4 bits.
- GPU recomendadas: A100 para las cifras de latencia publicadas (primer token 0,11 s, edicion completa 0,38 s); H100 y RTX 4090 como alternativas no verificadas en la informacion disponible.
- Cabe en GPU de consumo: si, con los builds Q4_K_M (~5,83 GB) o MLX 4 bits (~5,06 GB); el bf16 requiere GPUs de mayor memoria.
- Opciones de despliegue: transformers, llama.cpp (con cliente de referencia local_reference.py), MLX, y endpoints compatibles.
- Latencia y throughput: primer token en 0,11 s en pulsaciones posteriores y edicion completa en ~0,38 s sobre A100; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Next-edit (CUHK) | Code completion (SAFIM) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Hence-mini 9B | 9,65B | no disponible | 33,7% | 57,7% | Apache-2.0 | Hugging Face (safetensors, GGUF, MLX) |
| Hence-mini 4B | ~4B | no disponible | 29,6% | 52,0% | Apache-2.0 | Hugging Face |
| Zeta 2.1 | 8B | no disponible | 26,0% | 51,3% | no disponible | no disponible |
| Sweep v2 | 7B | no disponible | 18,4% | – | no disponible | no disponible |
| Instinct | 7B | no disponible | 0,0% (con prompts propios) | – | no disponible | no disponible |

Frente a Hence 1 (27B), el 9B rinde aproximadamente al 80% en las pruebas del autor, con un tercio del tamano y el triple de velocidad. Frente a Zeta 2.1 (8B) lidera en CUHK e Instinct, pero pierde en el conjunto de evaluacion de Zed (65,6% frente a 84,4%).

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- No es un modelo conversacional generalista: esta optimizado para autocompletado y next-edit, no para razonamiento abierto ni agentes.
- Riesgo de alucinacion en sugerencias de codigo y texto; la puerta de confianza mitiga pero no elimina el problema.
- Rendimiento inferior a Hence 1 (27B) en todos los benchmarks publicados y a Zeta 2.1 en el conjunto de Zed.
- La tasa de mostrado del 69,2% implica que en un 30,8% de los casos donde se desea sugerencia no se muestra.
- No se dispone de informacion sobre sesgos, contexto maximo ni restricciones adicionales de la licencia Apache-2.0 para uso comercial (la licencia permite uso comercial con atribucion).
- Los benchmarks son los reportados por el autor con su propio harness y formato de prompt; la comparacion con rivales puede no ser directamente reproducible.
- Las cifras de latencia se midieron en A100; el rendimiento en GPU de consumo no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ColineApp/hence-mini-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo del que se destila: https://huggingface.co/ColineApp/hence-1
- Hermano menor: https://huggingface.co/ColineApp/hence-mini-4b
- Web del producto: https://coline.app/hence
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
