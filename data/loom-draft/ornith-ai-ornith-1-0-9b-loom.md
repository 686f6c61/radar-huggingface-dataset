# loom-draft/ornith-ai-Ornith-1.0-9B-loom

## Resumen

Ornith-ai-Ornith-1.0-9B-loom es un paquete de despliegue en formato Loom (`.loom`) generado a partir del checkpoint GGUF original `ornith-ai/Ornith-1.0-9B-GGUF` (variante Q4_K_M), sin modificar los pesos. Lo publica el usuario `loom-draft` y su proposito no es entrenar un modelo nuevo, sino portar el checkpoint existente al runtime Loom de AMD (ROCm/hrx-system) para su ejecucion en hardware AMD, en concreto la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete incluye los programas `.loom` generados por la herramienta `loom-port`, una `model.json` con la ficha tecnica, el tokenizador, la configuracion `llm_config.json` y un `REPORT.md` con la metodologia de medida. El modelo subyacente es un LLM de 9.000 millones de parametros en cuantizacion Q4_K_M, con una ventana de contexto declarada de 40.960 tokens por peticion y una concurrencia maxima de 1 peticion simultanea.

Su relevancia es acotada pero concreta: permite servir un modelo de 9B en hardware AMD Strix Halo mediante una API compatible con OpenAI (`/v1/chat/completions`), con la advertencia de que se trata de un runtime en borrador. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo, y las medidas de rendimiento y las puertas de correccion aparecen como "no re-medidas" en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete envuelve un GGUF Q4_K_M de 9B; la arquitectura del modelo base no se detalla) |
| Parametros totales | 9B (segun el nombre del checkpoint `Ornith-1.0-9B`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) empaquetado como `.loom` (`program/*.loom`, `weights.loom`) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion simultanea |
| API | compatible con OpenAI `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Ornith-1.0-9B ni su proceso de entrenamiento: no hay datos sobre numero de tokens, composicion del dataset, uso de RLHF/DPO ni innovaciones como decodificacion especulativa o atencion lineal. Todo lo que se documenta es la capa de portabilidad: `loom-port` (commit `40c6eb6cf9`) genera programas `.loom` a partir del GGUF sin intervencion de un LLM en el bucle, compilados contra ROCm/hrx-system (commit `4804a0259e`) con backports del runtime.

La unica innovacion tecnica observable en el paquete es el propio runtime Loom: ejecucion de kernels generados sobre AMD GPU con un pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizacion de GPU (`completion_spin_ns=4294967295`), ajuste con el que se realizaron las medidas de rendimiento de la ficha original. El modelo base declara soporte de entrada de imagen, pero Loom no lo implementa en este paquete.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI.
- Ventana de contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones extensas.
- Salida maxima de 4.096 tokens por respuesta.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado".
- Esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom (el modelo base si la tiene, segun la ficha).
- Entrada/salida de audio: no aplicable.
- Muestreo (temperatura, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en un PC con Ryzen AI Max+ 395: el paquete se sirve con `loom-serve` o Lemonade y expone `/v1/chat/completions`, por lo que cualquier cliente compatible con OpenAI puede conectarse sin cambios de codigo.
- Analisis de documentos largos: la ventana de 40.960 tokens permite cargar informes, contratos o expedientes completos en una sola peticion, con la salvedad de que la salida se limita a 4.096 tokens.
- Prototipado de aplicaciones de IA en hardware AMD: al ser un runtime en borrador, es adecuado para entornos de desarrollo y validacion de integraciones, no para produccion con SLA.
- Evaluacion comparativa de runtimes: el paquete incluye puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) pensadas para comparar Loom frente a llama.cpp sobre el mismo GGUF.
- Inferencia de un solo usuario en escritorio: con concurrencia de 1 peticion, encaja en escenarios de uso personal o de estacion de trabajo donde no se requiere paralelismo.
- Base para portar otros checkpoints GGUF: el flujo `loom-port` + `loom-fetch` documentado sirve de plantilla reproducible para empaquetar otros modelos de 9B en formato Loom.
- Integracion en pipelines de CI para validar kernels: los tests unitarios de kernels generados (`kernel_tests`) permiten verificar la correccion numerica frente a implementaciones de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion aparecen como "no re-medidas". No hay cifras de latencia, throughput ni calidad.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Para un modelo de 9B en Q4_K_M, el peso de los pesos ronda los 5-6 GB, pero la ficha no lo confirma.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada.
- GPU de consumo: el hardware objetivo es una APU con memoria unificada, no una GPU discreta; no se documenta compatibilidad con RTX 4090, A100, H100 ni otras.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit de loom-port `40c6eb6cf9`), Lemonade (`lemonade pull loom-draft/ornith-ai-Ornith-1.0-9B-loom`) y `loom-fetch` para descarga. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles.
- Nota de despliegue: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit indicado con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo | Estado |
|---|---|---|---|---|---|---|
| ornith-ai-Ornith-1.0-9B-loom | 9B | 40.960 tokens | `.loom` (desde GGUF Q4_K_M) | MIT | AMD Strix Halo (gfx1151) | Runtime en borrador, medidas no re-medidas |
| ornith-ai/Ornith-1.0-9B-GGUF | 9B | no disponible | GGUF | no disponible | Generico (llama.cpp y similares) | Checkpoint de origen |
| llama.cpp sobre el mismo GGUF | 9B | no disponible | GGUF | MIT (herramienta) | CPU y GPU multiples | Referencia de correccion del paquete |

La comparativa se limita al propio checkpoint de origen y a llama.cpp como referencia, ya que la informacion disponible no identifica otros modelos de la misma categoria. No hay datos de rendimiento comparado.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `40c6eb6cf9` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como "no re-medidas"; una puerta sin ejecucion registrada no aporta evidencia.
- Sin datos de rendimiento: no hay medidas de latencia ni throughput en Strix Halo para este paquete.
- Concurrencia limitada a 1 peticion simultanea, lo que impide servir varios usuarios en paralelo.
- Salida maxima de 4.096 tokens, insuficiente para tareas que requieran respuestas muy largas.
- Sin soporte de imagen en Loom, aunque el modelo base si la tiene.
- Tool calling, razonamiento y muestreo sin determinar: no se puede asumir su funcionamiento en produccion.
- Idiomas soportados no disponibles: no hay garantia de calidad multilingue.
- Hardware restringido a AMD Strix Halo (gfx1151); no se documenta funcionamiento en otras GPU.
- Licencia MIT del paquete, pero la licencia y condiciones del checkpoint de origen no se detallan en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados en la ficha; deben asumirse los habituales de un LLM de 9B cuantizado en Q4_K_M.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ornith-ai-Ornith-1.0-9B-loom
- Checkpoint de origen: https://huggingface.co/ornith-ai/Ornith-1.0-9B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
