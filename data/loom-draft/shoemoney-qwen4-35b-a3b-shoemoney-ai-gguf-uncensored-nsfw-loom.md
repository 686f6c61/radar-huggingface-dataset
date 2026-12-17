# loom-draft/shoemoney-qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw-loom

## Resumen

`loom-draft/shoemoney-qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw-loom` es un paquete de ejecucion en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF `Qwen4-35B-A3B-Q4_K_M.gguf` del modelo `shoemoney/qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw`. No es un modelo nuevo ni un fine-tune adicional: los pesos son los del checkpoint original, sin modificar, y lo que aporta este repositorio es la traduccion de esos pesos a un runtime especifico de AMD (hrx-system / Loom) orientado a GPUs integradas Strix Halo (gfx1151).

El modelo subyacente es un Qwen4 de 35.000 millones de parametros totales con arquitectura MoE de 3.000 millones de parametros activos (denominacion A3B), cuantizado en Q4_K_M y con una ventana de contexto configurada de 40.960 tokens por peticion segun la tarjeta. La relevancia de este paquete es de infraestructura mas que de modelado: permite servir un MoE de 35B en hardware AMD de consumo mediante un runtime distinto de llama.cpp, con API compatible con OpenAI.

El estado del repositorio es claramente experimental: 0 descargas, 0 likes, publicado el 17 de diciembre de 2026, y la propia tarjeta advierte de que se trata de un "draft runtime" que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir, y de que las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la denominacion A3B del checkpoint base; detalles de capas no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom incluye `weights.loom` generado a partir de ese GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Qwen4-35B-A3B-Q4_K_M.gguf`); empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |
| Version de esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es un transformer con mezcla de expertos: 35B parametros totales con 3B activos por token, lo que en inferencia se traduce en un coste computacional cercano al de un modelo denso de 3B pero con la capacidad de representacion de un 35B. El checkpoint esta cuantizado en Q4_K_M, un esquema de cuantizacion de 4 bits con mezcla de escalas que reduce el peso en memoria aproximadamente a un cuarto del de los pesos en fp16.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF, DPO o similar. El sufijo "uncensored-nsfw" del nombre indica que el checkpoint ha sido ajustado para eliminar o relajar los filtros de contenido, pero no se documenta la metodologia de ese ajuste en la informacion proporcionada.

La innovacion tecnica de este repositorio no esta en el modelo sino en el empaquetado: `loom-port` genera, sin intervencion de un LLM en el bucle, programas `.loom` y un fichero `weights.loom` a partir del GGUF original, junto con `tokenizer.json`, `llm_config.json` e `info.json`. El runtime Loom expone una API compatible con OpenAI y soporta opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). La decodificacion especulativa no es aplicable en este paquete.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y modo "thinking": estado no determinado en la tarjeta (`?`), aunque el checkpoint base Qwen4 lo soporta.
- Tool calling / function calling: estado no determinado (`?`); existe una puerta de correccion `agent` y `agent_think_off` para bucles multi-turno, pero sin resultados registrados.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no aplicable.
- Sampling: estado no determinado; hay puerta `sampling` para temperature, top_k, seed y penalizaciones, sin resultados.
- Multilingue: no disponible (no se declaran idiomas).
- Concurrencia: 1 peticion simultanea.
- Contexto: hasta 40.960 tokens por peticion.

## Casos de uso

- Servir un MoE de 35B en un equipo AMD Strix Halo: el paquete permite ejecutar el checkpoint Q4_K_M en una GPU integrada Ryzen AI Max+ 395 mediante `loom-serve`, con API compatible con OpenAI, sin depender de llama.cpp.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/shoemoney-qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw-loom` esta pensado para desplegar el modelo desde el gestor de modelos de Lemonade, una vez que la version publicada de hrx-loom incluya la revision necesaria.
- Prototipado de agentes conversacionales en local: con 40.960 tokens de contexto y 4.096 de salida maxima, el modelo puede mantener conversaciones largas y generar respuestas extensas en un entorno de escritorio sin GPU dedicada de gran VRAM.
- Evaluacion de runtimes alternativos: el repositorio incluye puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) para comparar token a token la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF, lo que lo hace util como banco de pruebas de fidelidad numerica.
- Generacion de contenido sin filtros: el checkpoint base esta ajustado como "uncensored-nsfw", por lo que el caso de uso declarado por el autor es la generacion de texto sin las restricciones de contenido habituales; debe evaluarse con cuidado por el riesgo legal y reputacional.
- Inferencia de bajo coste computacional por token: al activar solo 3B de los 35B parametros, el modelo es adecuado para entornos donde el ancho de banda de memoria y la potencia de computo son limitados, como un mini-PC con Strix Halo.
- Experimentacion con cuantizacion Q4_K_M: permite medir la perdida de calidad de la cuantizacion de 4 bits frente a una ejecucion en f32 del mismo GGUF mediante la puerta `kl`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Tampoco hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, un GGUF Q4_K_M de 35B ocupa del orden de 20 GB de pesos, mas la cache KV para 40.960 tokens, que debe presupuestarse aparte.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- GPU recomendadas: no se documentan alternativas NVIDIA ni AMD discretas; el paquete esta generado para el backend ROCm/hrx-system y el dispositivo `amdgpu://`.
- Cabe en GPU de consumo: si, en el sentido de que el objetivo es una GPU integrada de gama alta con memoria unificada; no hay datos para RTX 4090 u otras consumer discretas.
- Opciones de despliegue: `loom-serve` (con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`), `loom-fetch` para descargar el paquete, y Lemonade como gestor. Requiere compilar `loom-serve` desde el commit `c78994a957` de loom-port hasta que hrx-loom publique una version con esa revision.
- Latencia y throughput: no disponibles; la tarjeta no incluye cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / runtime | Estado |
|---|---|---|---|---|---|---|
| Este paquete (Qwen4-35B-A3B Q4_K_M en Loom) | 35B | 3B | 40.960 | MIT | `.loom` / loom-serve | Draft, 0 descargas |
| Checkpoint base `shoemoney/qwen4-35b-a3b-...-uncensored-nsfw` | 35B | 3B | no disponible | MIT | GGUF | Origen del paquete |
| Mismo GGUF en llama.cpp | 35B | 3B | no disponible | MIT | GGUF / llama.cpp | Referencia de correccion usada por la tarjeta |

No se dispone de datos de rendimiento del paquete ni de modelos comparables de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a formato, runtime y estado de publicacion.

## Limitaciones y advertencias

- Runtime en borrador: la tarjeta advierte de que hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde un commit concreto de loom-port.
- Sin evidencia de correccion: ninguna de las puertas (`golden`, `compare`, `kl`, `agent`, `sampling`, etc.) tiene ejecucion registrada, por lo que no hay garantia publicada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay cifras de latencia ni throughput en Strix Halo.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor con trafico paralelo.
- Sin soporte de vision en Loom, aunque el modelo upstream si la tiene.
- Tool calling y modo thinking sin determinar: no se puede asumir que funcionen en produccion.
- Contexto de 40.960 tokens por peticion y salida maxima de 4.096 tokens, ambos fijados por el preset.
- Contenido NSFW y "uncensored": el ajuste del checkpoint elimina filtros de contenido, con el riesgo legal y reputacional que implica su despliegue, especialmente en jurisdicciones con obligaciones de moderacion.
- Licencia MIT: permite uso comercial, pero el aviso de contenido para adultos (`not-for-all-audiences`) y la ausencia de evaluaciones de seguridad deben tenerse en cuenta antes de exponerlo a usuarios finales.
- Sesgos conocidos: no disponibles; no se documenta ninguna evaluacion de sesgo.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks de fidelidad factual.
- Idiomas soportados: no disponibles, por lo que no se garantiza un comportamiento multilingue correcto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/shoemoney-qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw-loom
- Checkpoint base: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (gestor de modelos): https://lemonade-server.ai/docs/guide/install/
