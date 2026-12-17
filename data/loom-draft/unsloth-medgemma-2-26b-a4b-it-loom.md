# loom-draft/unsloth-medgemma-2-26B-A4B-it-loom

## Resumen

`loom-draft/unsloth-medgemma-2-26B-A4B-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `medgemma-2-26B-A4B-it-UD-Q4_K_XL.gguf` de Unsloth, que a su vez deriva de MedGemma 2 26B-A4B-it de Google. No es un modelo nuevo: es un empaquetado de inferencia para la pila Loom sobre GPUs AMD (ROCm/hrx-system), orientado especificamente a Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos (la nomenclatura A4B), afinado para tareas medicas y de imagenes clinicas. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con 40.960 tokens de contexto por peticion y un maximo de 4.096 tokens de salida.

Su relevancia ahora es acotada pero tecnica: sirve como prueba de concepto de ejecutar un modelo medico de 26B en hardware AMD consumer de gama alta sin depender de CUDA. El autor lo marca explicitamente como "draft runtime": requiere compilar `loom-serve` desde un commit concreto de loom-port, y las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer MoE (26B totales, ~4B activos) |
| Parametros totales | 26B |
| Parametros activos | ~4B |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (4 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en Loom (`.loom`) + `tokenizer.json` + `llm_config.json` |

## Arquitectura y entrenamiento

El modelo base es MedGemma 2 26B-A4B-it de Google, un transformer de mezcla de expertos con 26B parametros totales y ~4B activos por token, afinado para el dominio medico (instruct). El paquete Loom no modifica los pesos: los carga desde el GGUF de Unsloth (`medgemma-2-26B-A4B-it-UD-Q4_K_XL.gguf`, commit `355d36e`) y genera kernels/programas `.loom` mediante `loom-port` (commit `c78994a957`) contra ROCm/hrx-system (`4804a0259e`).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, si hubo RLHF/DPO ni innovaciones tecnicas del modelo original en la informacion proporcionada. En el plano del empaquetado, las opciones destacadas son `--pool_backing=fixed` (reserva fija del pool de memoria) y `completion_spin_ns=4294967295` (espera activa de completions de GPU, que consume CPU mientras hay trabajo en vuelo).

## Capacidades

- Generacion de texto en chat multi-turno con ventana de 40.960 tokens por peticion.
- API compatible con OpenAI (`/v1/chat/completions`), con `max_tokens` de 4.096 en el preset.
- Concurrencia: 1 peticion simultanea.
- Tool calling: estado "no determinado" en la tarjeta del paquete.
- Razonamiento / modo thinking: estado "no determinado"; el paquete declara "reasoning effort" y decodificacion especulativa como no aplicables.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la soporta.
- Entrada/salida de audio: no determinado.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado.
- Multilingue: no disponible.

## Casos de uso

- Evaluacion de inferencia medica local en AMD: ejecutar el modelo en un Ryzen AI Max+ 395 para validar si la pila Loom produce salidas equivalentes a llama.cpp antes de adoptarla en un entorno clinico de pruebas.
- Prototipado de asistentes de documentacion clinica: con 40.960 tokens de contexto, el modelo puede procesar historiales y notas extensas en una sola peticion, siempre que se valide la exactitud de las salidas.
- Triaje o resumen de informes medicos en entornos aislados sin GPU NVIDIA: el paquete evita la dependencia de CUDA y permite desplegar en hardware AMD con ROCm.
- Banco de pruebas de portabilidad de modelos: usar el paquete como caso de estudio para comparar la fidelidad numerica de Loom frente a llama.cpp (gates `golden`, `compare`, `kl`), aunque actualmente no hay mediciones registradas.
- Integracion en pipelines de evaluacion con API OpenAI-compatible: clientes existentes pueden apuntar a `http://127.0.0.1:8080/v1/chat/completions` sin reescribir codigo, util para pruebas de regresion de prompts medicos.
- Investigacion sobre cuantizacion 4 bits en modelos MoE medicos: el checkpoint UD-Q4_K_XL permite medir la perdida de calidad frente a pesos de mayor precision en tareas de dominio clinico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La tarjeta del paquete indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con cuantizacion Q4_K_XL de un modelo de 26B se espera del orden de 14-16 GB de pesos, mas overhead del pool de memoria (que con `--pool_backing=fixed` se reserva por adelantado).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con ROCm.
- Compatibilidad con GPU NVIDIA o consumer CUDA: no disponible; el paquete esta generado para la pila ROCm/hrx-system.
- Despliegue: `loom-serve` (compilado desde el commit de loom-port indicado) o Lemonade (`lemonade pull loom-draft/unsloth-medgemma-2-26B-A4B-it-loom`), con la advertencia de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-medgemma-2-26B-A4B-it-loom` | 26B totales / ~4B activos | 40.960 tokens | MIT | Paquete Loom para AMD (draft runtime) | Sin benchmarks ni gates medidos |
| `unsloth/medgemma-2-26B-A4B-it-GGUF` | 26B totales / ~4B activos | no disponible en la informacion | MIT (segun este paquete) | GGUF para llama.cpp y derivados | Checkpoint fuente, cuantizacion UD-Q4_K_XL |
| MedGemma 2 26B-A4B-it (Google) | 26B totales / ~4B activos | no disponible en la informacion | no disponible en la informacion | Pesos originales | Incluye entrada de imagen, no soportada por Loom |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas requieren un `loom-serve` compilado desde el commit `c78994a957` de loom-port; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no los sirven todavia.
- Sin evidencia de correccion: ninguno de los gates de calidad (golden, compare, kl, consistency, sampling, agent, etc.) tiene mediciones registradas en Strix Halo.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput frente a llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento/thinking, audio y muestreo aparecen como "not determined".
- Sin soporte de imagen en Loom, pese a que el modelo original es multimodal.
- Concurrencia limitada a una peticion simultanea.
- Dominio medico: cualquier uso en contexto clinico requiere validacion independiente; no se han publicado evaluaciones de seguridad ni de sesgos en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Idiomas soportados: no disponibles.
- Licencia MIT declarada en el paquete, pero la licencia y condiciones del modelo base MedGemma no se detallan en la informacion proporcionada; conviene verificar antes de uso comercial.
- Repositorio sin descargas ni likes y con tamano de 0.0 GB en el momento de la consulta, lo que sugiere un paquete recien publicado y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-medgemma-2-26B-A4B-it-loom
- Checkpoint base (Unsloth): https://huggingface.co/unsloth/medgemma-2-26B-A4B-it-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
