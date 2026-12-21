# loom-draft/huihui-ai-Huihui-Qwen3.6-35B-A3B-abliterated-MTP-loom

## Resumen

`loom-draft/huihui-ai-Huihui-Qwen3.6-35B-A3B-abliterated-MTP-loom` es un paquete de inferencia en formato `.loom` (programas Loom y una tarjeta `model.json`) generado a partir del checkpoint GGUF `huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated-MTP-GGUF` en cuantizacion Q8_0. Lo publica el usuario `loom-draft` y su proposito no es entrenar un modelo nuevo, sino portar un GGUF ya existente al runtime Loom para GPUs AMD, en concreto los SoC Strix Halo (APU con memoria unificada). El paquete se genera con la herramienta `loom-port`, sin intervencion de un LLM en el proceso.

El modelo subyacente es un Qwen3.6 de 35B de parametros totales y 3B activos (arquitectura Mixture of Experts, segun la nomenclatura A3B), en una variante "abliterated" que elimina los mecanismos de rechazo del modelo original y con soporte de MTP (multi-token prediction) en el nombre del checkpoint. El interes practico de esta ficha esta en el runtime y en el rendimiento medido sobre Strix Halo: es un ejemplo de despliegue local de un MoE de 35B en hardware AMD de consumo/workstation, con cifras de decodificacion de 55,7 tok/s y prefill de hasta 1553 tok/s en documentos de 8k.

El estado es de borrador ("draft runtime"): las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia, y es necesario compilar `loom-serve` desde un commit concreto de `loom-port`. Ademas, las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia, lo que lo hace inadecuado para produccion sin validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de Qwen3.6; el paquete `.loom` es un port del GGUF, no un cambio de arquitectura |
| Parametros totales | 35B (segun el nombre del checkpoint) |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tabla de features del paquete) |
| Tipos de cuantizacion | Q8_0 (checkpoint GGUF de origen); el paquete `.loom` sirve el preset incluido |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF Q8_0 de origen, empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Modelo base | `huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated-MTP-GGUF` |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Descargas / likes | 79 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-17 / 2026-12-20 |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es un transformer de tipo Mixture of Experts con 35B de parametros totales y 3B activos por token, segun la nomenclatura del checkpoint. El sufijo "abliterated" indica que la variante de `huihui-ai` ha sido modificada para eliminar los comportamientos de rechazo del modelo original, tipicamente mediante intervencion sobre direcciones de activacion o pesos en las capas de salida. El sufijo "MTP" hace referencia a multi-token prediction, aunque la model card del paquete Loom aclara que el GGUF servido no incluye cabeza MTP y que no hay drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible ("n/a").

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo original. Respecto al paquete `.loom`, la innovacion tecnica relevante es el propio runtime: programas generados por `loom-port` (commit `85a695125d`) contra `ROCm/hrx-system` (`cffb8e5e85`), con backports de runtime, que compilan kernels especificos para la GPU AMD objetivo. El paquete expone dos parametros de despliegue destacados: `completion_spin_ns=4294967295`, que activa espera activa en las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo, y es el ajuste usado en las mediciones de rendimiento), y `--pool_backing=fixed`, que reserva el pool de memoria del preset por adelantado en lugar de crecimiento elastico.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y modo "thinking": no determinado en el paquete (la model card marca "not determined"); el modelo base Qwen3.6 lo soporta, pero el port Loom no lo ha verificado.
- Tool calling / function calling: no determinado.
- Agentes y razonamiento multi-paso: no determinado; con 1 peticion concurrente y 4.096 tokens de salida maxima, el margen para bucles de agente es limitado.
- Capacidades multilingues: no disponibles en los metadatos; el modelo base Qwen3.6 es multilingue, pero el paquete no lo declara.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Contexto de 40.960 tokens por peticion, con una sola peticion concurrente.
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF y sin drafter publicado).

## Casos de uso

- Asistente conversacional local en workstation AMD Strix Halo: el paquete esta optimizado para este SoC y ofrece 55,7 tok/s de decodificacion en contexto corto y 54,1 tok/s a 2k de contexto, suficiente para interaccion en tiempo real en un equipo de escritorio sin GPU dedicada de datacenter.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 1141,6 tok/s en documentos de 32k, es viable resumir o extraer informacion de informes extensos en una sola pasada, sin fragmentar en trozos.
- Analisis de codigo y generacion asistida en un entorno air-gapped: la licencia MIT y el despliegue local permiten integrarlo en entornos sin acceso a internet; el modelo base Qwen3.6 rinde bien en codigo, aunque el tool calling no esta verificado en este port.
- Prototipado de pipelines de agentes con 4 flujos en paralelo: la model card incluye una fila de benchmark para 4 streams, lo que indica que el runtime contempla concurrencia agregada aunque el preset limite a 1 peticion concurrente; util para evaluar escalado antes de pasar a hardware mayor.
- Evaluacion de runtimes alternativos a llama.cpp en AMD: el paquete sirve como banco de pruebas reproducible (mismo GGUF, mismos prompts, mismo runner DevLab) para comparar Loom frente a `llamacpp-rocm/b1412`, con margenes medidos de +8 % en decodificacion corta y +16 % en prefill de 2k.
- Experimentacion con modelos "abliterated" en investigacion de seguridad: la variante sin rechazos permite estudiar comportamientos del modelo sin las capas de negativa, en un entorno controlado y con registro local.
- Servicio de chat interno de baja concurrencia: con 1 peticion concurrente y 4.096 tokens de salida, encaja en equipos pequenos o uso individual, no en atencion al cliente con muchos usuarios simultaneos.

## Benchmarks y rendimiento

Mediciones del autor sobre AMD DevLab Dispatch Strix Halo (runner X2-LA05-S01-D02, limite de potencia de 85 W), Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412`, mismo GGUF y mismos prompts. Valores como mediana de 3 sesiones; Loom cronometrado por el cliente, llama.cpp por su servidor.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 55,7 | +8 % | no calculado |
| Decode tok/s, contexto 2k | 54,1 | +4 % | no calculado |
| Decode tok/s, contexto 32k | no medido | no medido | no calculado |
| Prefill tok/s, documento 1k | 1294,8 | +0 % | no calculado |
| Prefill tok/s, documento 2k | 1534,7 | +16 % | no calculado |
| Prefill tok/s, documento 8k | 1553,4 | +12 % | no calculado |
| Prefill tok/s, documento 16k | 1373,2 | +8 % | no calculado |
| Prefill tok/s, documento 32k | 1141,6 | +3 % | no calculado |
| 4 streams, decode agregado tok/s | no medido | no medido | no calculado |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

Notas de metodologia: sin drafting en ninguna de las dos partes (no hay cabeza MTP en el GGUF ni drafter publicado); cada motor se carga una sola vez para las filas de un flujo; argumentos de llama.cpp: `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; medicion del 2026-12-20 con `hrx-loom` `loom-serve` de `loom-port 85a695125d` y `hrx-system cffb8e5`; fuente: DevLab Dispatch run 50564490079. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (APU con memoria unificada); el paquete esta generado especificamente para esta plataforma y no se declara soporte para NVIDIA u otras GPUs.
- VRAM/memoria: no disponible de forma explicita; un GGUF Q8_0 de 35B ocupa del orden de 35 GB de pesos, mas overhead de contexto y pool, por lo que encaja en la memoria unificada de Strix Halo pero no en GPUs de consumo con 24 GB.
- GPU recomendadas: Strix Halo (DevLab Dispatch runner X2-LA05-S01-D02 usado en las mediciones, a 85 W). No se documentan otras.
- Cabe en GPU de consumo: no en tarjetas discretas de 16-24 GB por tamano del checkpoint Q8_0; si en equipos con Strix Halo y memoria unificada suficiente.
- Opciones de despliegue: `loom-serve` (compilado desde `loom-port` commit `85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descarga, Lemonade (`lemonade pull`) aunque la version publicada 0.3.0 aun no sirve estos programas. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: 55,7 tok/s de decode en contexto corto y 54,1 tok/s a 2k; prefill entre 1141,6 y 1553,4 tok/s segun longitud del documento (8k es el maximo medido).
- Concurrencia: 1 peticion concurrente en el preset; la fila de 4 streams no se midio.
- Ajustes relevantes: `completion_spin_ns=4294967295` (espera activa, usada en las mediciones) y `--pool_backing=fixed` (pool de memoria reservado por adelantado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/...Qwen3.6-35B-A3B-abliterated-MTP-loom` (este) | 35B totales / 3B activos | 40.960 tokens | 55,7 tok/s decode, 1553 tok/s prefill (Strix Halo) | MIT | Paquete `.loom`, runtime en borrador |
| `huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated-MTP-GGUF` | 35B totales / 3B activos | no disponible en la informacion | no disponible | MIT (heredada) | GGUF Q8_0, ejecutable con llama.cpp |
| Qwen3.6-35B-A3B (modelo original) | 35B totales / 3B activos | no disponible en la informacion | no disponible | no disponible en la informacion | Pesos originales del autor |
| llama.cpp ROCm `b1412` sobre el mismo GGUF | 35B totales / 3B activos | 65.536 configurado (`-c 65536`) | Base de comparacion: Loom +8 % en decode corto y +16 % en prefill 2k | MIT | Runtime generico, multiplataforma |

La comparativa de rendimiento solo es valida frente a llama.cpp ROCm sobre el mismo GGUF y la misma GPU; no hay datos de calidad (benchmarks academicos) para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Puertas de correctitud sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantia de que la salida coincida token a token con la referencia de llama.cpp ni de que las probabilidades se aproximen al calculo exacto del modelo.
- Modelo "abliterated": la eliminacion de los mecanismos de rechazo incrementa el riesgo de generar contenido danino, sesgado o inapropiado; requiere filtros y politicas de uso en cualquier despliegue.
- Riesgo de alucinacion: inherente a un modelo de lenguaje de 35B; no hay evaluaciones de fidelidad publicadas para esta variante.
- Idiomas: no declarados en los metadatos del paquete; no se puede asumir soporte multilingue verificado en este port.
- Capacidades no verificadas: tool calling, modo de razonamiento y muestreo figuran como "not determined"; no deben asumirse en produccion.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream la tenga.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado, por lo que no se puede aprovechar el sufijo MTP del nombre.
- Concurrencia limitada a 1 peticion y 4.096 tokens de salida maxima en el preset; insuficiente para servicios con muchos usuarios simultaneos o respuestas muy largas.
- Dependencia de hardware: solo se ha validado en AMD Strix Halo; no hay datos para otras GPUs.
- Licencia MIT: permisiva para uso comercial, pero el modelo base y la variante abliterated pueden tener condiciones adicionales no reflejadas en los metadatos del paquete; conviene revisar la licencia del checkpoint original.
- Repositorio de 0,0 GB segun metadatos, lo que sugiere que los pesos no estan alojados en este repo o que el tamano informado no es fiable; verificar antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/huihui-ai-Huihui-Qwen3.6-35B-A3B-abliterated-MTP-loom
- Modelo base GGUF: https://huggingface.co/huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated-MTP-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50564490079
