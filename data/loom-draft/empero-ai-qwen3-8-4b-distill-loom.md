# loom-draft/empero-ai-Qwen3.8-4B-Distill-loom

## Resumen

`loom-draft/empero-ai-Qwen3.8-4B-Distill-loom` es un paquete de despliegue para el motor AMD Loom, no un modelo entrenado desde cero. Empaqueta el checkpoint GGUF sin modificar `empero-ai/Qwen3.8-4B-Distill-GGUF` (fichero `Qwen3.8-4B-Q4_K_M.gguf`) como programas `.loom` y una tarjeta `model.json`, generados con la herramienta `loom-port` sin intervencion de un LLM en el proceso. El modelo subyacente es un Qwen3.8 de 4.000 millones de parametros en cuantizacion Q4_K_M, destilado por el autor `empero-ai`.

Su relevancia es de infraestructura, no de capacidad del modelo: demuestra que un GGUF de Qwen3.8-4B puede servirse en aceleradores AMD Strix Halo (APUs con memoria unificada) mediante un runtime alternativo a llama.cpp, con mejoras medidas de hasta un 64 % en prefill y del 2-3 % en decode en prompts cortos y contextos de 2k-32k tokens. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con 40.960 tokens de contexto por peticion, 4.096 tokens maximos de salida y una sola peticion concurrente.

Es un artefacto en estado de borrador (draft runtime): requiere una compilacion concreta de `loom-serve` y no funciona con las versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade. Las compuertas de correccion (kernel tests, golden, compare, KL) figuran sin evidencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8; el paquete es un artefacto de despliegue Loom, no una arquitectura propia) |
| Parametros totales | 4B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite de la preset de Loom); 65.536 en la configuracion de llama.cpp usada en el benchmark |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Modelo base | `empero-ai/Qwen3.8-4B-Distill-GGUF` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento: la model card del paquete no describe capas, atencion, datos de preentrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Solo se indica que el checkpoint es un Qwen3.8-4B-Distill en cuantizacion Q4_K_M y que el paquete Loom se genero con `loom-port` (commit `85a695125d`) contra `ROCm/hrx-system` (commit `cffb8e5e85`), sin LLM en el bucle.

La innovacion tecnica del artefacto es el propio runtime: Loom compila el grafo del modelo a programas `.loom` especificos para el dispositivo, con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). El paquete no incluye cabeza MTP ni drafter, por lo que la decodificacion especulativa no aplica en estas mediciones.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion, con hasta 4.096 tokens de salida.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card (no se confirma soporte de etiquetas think).
- Razonamiento multi-paso y uso como agente: no determinado.
- Capacidades multilingues: no disponible.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la soporta.
- Entrada/salida de audio: no aplica.
- Parametros de muestreo: no determinado.
- Decodificacion especulativa: no aplica (sin cabeza MTP ni drafter publicado para este modelo).
- Concurrencia: una unica peticion simultanea.

## Casos de uso

- Servicio de chat local en hardware AMD Strix Halo: el paquete permite levantar un endpoint `/v1/chat/completions` en una APU con memoria unificada, util para prototipos de asistente conversacional sin GPU dedicada, con 40.960 tokens de contexto.
- Procesamiento de documentos largos en local: el rendimiento de prefill medido (2.788 tok/s con 1k tokens, 2.038 tok/s con 16k) lo hace adecuado para resumir o extraer informacion de documentos de decenas de miles de tokens en una sola maquina.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas reproducible para medir Loom frente a llama.cpp ROCm con el mismo GGUF y los mismos prompts, con datos de margen por metrica.
- Generacion de codigo en entornos de desarrollo integrados: el modelo base Qwen3.8-4B es de proposito general y cabe en memoria unificada, aunque el soporte de tool calling no esta confirmado, por lo que la integracion en pipelines de CI/CD requeriria validacion previa.
- Asistente de bajo consumo energetico: las mediciones se hicieron con un limite de 85 W, escenario tipico de portatiles y mini-PC con Strix Halo, adecuado para asistencia offline.
- Investigacion sobre portabilidad de GGUF a aceleradores AMD: el repositorio documenta el flujo completo (`loom-fetch`, `loom-serve`, build con Bazel) para replicar el despliegue en otros equipos.
- Base para fine-tuning posterior: al ser un checkpoint GGUF con licencia MIT, puede servir de punto de partida para adaptaciones siempre que se respete la licencia del modelo base.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S04-D06), limite de 85 W, Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts. Margen frente al mejor llama.cpp (ROCm o Vulkan):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 69,7 | +2 % |
| Decode tok/s, contexto 2k | 67,0 | +3 % |
| Decode tok/s, contexto 32k | 50,3 | +2 % |
| Prefill tok/s, documento 1k | 2.788,0 | +64 % |
| Prefill tok/s, documento 2k | 2.835,0 | +56 % |
| Prefill tok/s, documento 8k | 2.578,6 | +40 % |
| Prefill tok/s, documento 16k | 2.038,1 | +19 % |
| Prefill tok/s, documento 32k | 1.393,6 | -6 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Metodologia: mediana de 3 sesiones por metrica (cada sesion, mediana de sus muestras: 4 muestras para `decode_2k`, una muestra para el resto); 4 streams con drafting desactivado en ambos motores; margen = (Loom / max(ROCm, Vulkan) - 1) × 100 %. Un margen dentro de ±3 % se considera empate. Loom se midio con espera activa; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion del 2026-12-19. Roofline no calculado.

No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita; el checkpoint es un 4B en Q4_K_M, lo que en la practica ronda 2,5-3 GB de pesos, pero la model card no publica cifras de consumo de memoria.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), unico dispositivo validado en las mediciones.
- GPU recomendadas: no se documentan otras; el runtime depende de ROCm/hrx-system.
- Cabe en GPU de consumo: si, en equipos con Strix Halo; no hay datos para GPUs NVIDIA o AMD discretas.
- Despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port` con Bazel) o Lemonade (`lemonade pull loom-draft/empero-ai-Qwen3.8-4B-Distill-loom`), con la advertencia de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas.
- Latencia y throughput: 69,7 tok/s de decode con prompt corto, 67,0 tok/s con 2k de contexto, 50,3 tok/s con 32k; prefill entre 1.393,6 y 2.835,0 tok/s segun longitud del documento.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/empero-ai-Qwen3.8-4B-Distill-loom | 4B | 40.960 (preset Loom) | 69,7 tok/s decode, 2.835 tok/s prefill (Strix Halo, Q4_K_M) | MIT | Hugging Face, runtime en borrador |
| empero-ai/Qwen3.8-4B-Distill-GGUF (modelo base) | 4B | no disponible | no disponible | MIT (segun este paquete) | Hugging Face |
| llama.cpp ROCm b1412 sobre el mismo GGUF | 4B | 65.536 en la config del benchmark | Inferior en prefill (hasta -64 %) y 2-3 % inferior en decode | MIT | Ampliamente disponible |

No se dispone de datos de otros modelos de 4B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` `85a695125d` y requieren compilar `loom-serve` desde ese commit; `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia.
- Correccion no verificada: las compuertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay garantia de que la salida coincida con la referencia de llama.cpp.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto.
- Concurrencia limitada a una peticion: no apto para servidores con carga paralela sin escalado horizontal.
- Tool calling, modo thinking y muestreo no determinados: no deben asumirse en produccion sin pruebas.
- Vision no soportada por Loom aunque el modelo original la tenga.
- Unico hardware validado: AMD Strix Halo; no hay datos para otras GPUs.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la model card; al ser un modelo destilado de 4B, cabe esperar las limitaciones tipicas de ese tamano, pero no hay evaluacion publicada.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base `empero-ai/Qwen3.8-4B-Distill-GGUF` de forma independiente.
- Repo de 0,0 GB en metadatos: el peso real del paquete no queda reflejado en la ficha de Hugging Face.
- Sin datos de calidad: no hay benchmarks de MMLU, HumanEval ni GSM8K que respalden el rendimiento cognitivo del modelo.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/empero-ai-Qwen3.8-4B-Distill-loom
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-4B-Distill-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50553235963
