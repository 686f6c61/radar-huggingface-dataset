# loom-draft/ornith-ai-Ornith-1.0-35B-loom

## Resumen

`loom-draft/ornith-ai-Ornith-1.0-35B-loom` es un paquete de despliegue para AMD Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ornith-ai/Ornith-1.0-35B-GGUF` (concretamente el fichero `ornith-1.0-35b-Q4_K_M.gguf`). Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (commit `40c6eb6cf9`), sin intervención de un LLM en el bucle de generación. No es un modelo nuevo: es un empaquetado de inferencia que traduce el grafo del modelo a programas Loom ejecutables sobre GPU AMD mediante el runtime `hrx-system`.

El interés inmediato es de infraestructura más que de modelado: permite servir un modelo de 35B cuantizado en Q4_K_M sobre hardware AMD (el objetivo declarado es Strix Halo, `gfx1151`, es decir, Ryzen AI Max+ 395) con una API compatible con OpenAI (`/v1/chat/completions`). Es un runtime en estado de borrador: la versión publicada de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo, y hay que compilar `loom-serve` desde el mismo commit de `loom-port`.

La información disponible sobre el modelo subyacente (arquitectura, entrenamiento, benchmarks) no está incluida en esta ficha: la model card del paquete Loom solo describe el empaquetado, los comandos de ejecución y las puertas de corrección, y estas últimas aparecen sin medir. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente Ornith-1.0-35B; el paquete Loom no la describe) |
| Parametros totales | 35B (segun el nombre del checkpoint; no confirmado en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa ese checkpoint |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`ornith-1.0-35b-Q4_K_M.gguf`); empaquetado como programas `.loom` + `weights.loom` + `tokenizer.json` + `llm_config.json` |
| Modelo base | ornith-ai/Ornith-1.0-35B-GGUF (revision `383064f`) |
| Runtime | Loom / `hrx-loom` sobre ROCm (`hrx-system`), backend AMD |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` en `127.0.0.1:8080` |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura del modelo Ornith-1.0-35B ni su proceso de entrenamiento: no hay datos de tipo de transformer, número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Lo único inferible del nombre y del checkpoint es que se trata de un modelo de 35.000 millones de parámetros distribuido en GGUF y cuantizado en Q4_K_M.

Lo que sí describe la tarjeta es la arquitectura del *paquete*: `loom-port` genera, a partir de `llm_config.json` y del grafo del GGUF, un conjunto de programas `.loom` (`program/*.loom`) más `weights.loom`, que `loom-serve` ejecuta sobre GPU AMD. El paquete fija el pool de memoria con `--pool_backing=fixed` (reserva adelantada en lugar de crecimiento elástico) y recomienda `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU, que es la configuración usada en las mediciones de rendimiento de la tarjeta. La tarjeta declara que la decodificación especulativa no aplica y que el "reasoning effort" no aplica; el soporte de tool calling, razonamiento/thinking y muestreo figura como "not determined".

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición y salida máxima de 4.096 tokens.
- Concurrencia de una sola petición simultánea.
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / thinking: estado "not determined"; la tarjeta menciona que el modelo upstream tiene entrada de imagen, pero Loom no la soporta.
- Entrada de imagen: no soportada por Loom (el modelo upstream sí la tiene, según la tarjeta).
- Entrada/salida de audio: no aplica.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Decodificación especulativa: no aplica en este paquete.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servir un modelo de 35B en hardware AMD de consumo alto (Strix Halo / Ryzen AI Max+ 395): el paquete está pensado para ejecutar el GGUF Q4_K_M sobre `gfx1151` con `loom-serve`, lo que permite tener un modelo grande en una máquina con memoria unificada sin GPU NVIDIA.
- Integración con Lemonade: `lemonade pull loom-draft/ornith-ai-Ornith-1.0-35B-loom` descarga el paquete y lo expone como endpoint local; útil para entornos de desarrollo que ya usan Lemonade como gestor de modelos locales (con la salvedad de que la versión publicada aún no puede servirlo).
- Sustitución de llama.cpp en pipelines de evaluación: el paquete incluye puertas de corrección (`golden`, `compare`, `kl`, `logits`) que comparan token a token contra la referencia de llama.cpp sobre el mismo GGUF, por lo que encaja en flujos de validación de runtimes alternativos.
- Asistente local con contexto largo: los 40.960 tokens por petición permiten procesar documentos de decenas de miles de tokens (la tarjeta menciona pruebas con documentos de 1k a 32k tokens) en una sola pasada, sin troceado agresivo.
- Prototipado de agentes multi-turno: la tarjeta define una puerta `agent` para bucles de tool calling con reutilización de historial; aunque el estado es "not determined", el paquete está preparado para ese escenario una vez se midan las puertas.
- Evaluación de cuantización Q4_K_M en producción: al fijar la cuantización y el preset (`max_tokens` 4.096, contexto 40.960), sirve para medir el compromiso calidad/latencia de Q4_K_M en un modelo de 35B sobre una única GPU AMD.
- Despliegue en estaciones de trabajo con ROCm: el runtime `hrx-system` y `loom-serve` permiten levantar el endpoint en localhost (`127.0.0.1:8080`) sin dependencias de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo en la información disponible. La tarjeta del paquete Loom tampoco incluye mediciones de rendimiento: la sección "Performance vs llama.cpp" para Strix Halo (gfx1151) indica explícitamente que los resultados "not yet re-measured", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Una puerta sin ejecución registrada no aporta evidencia.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible en la información proporcionada. El checkpoint es de 35B en Q4_K_M, pero la tarjeta no publica el consumo de memoria del preset.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (`gfx1151`), con memoria unificada; el paquete está etiquetado con `strix-halo`.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que se apoya en ROCm/`hrx-system` y en el dispositivo `amdgpu://`.
- Cabe en GPU de consumo: sí, en el sentido de que el objetivo es un APU de consumo alto con memoria unificada; no hay datos de consumo ni de rendimiento para confirmarlo.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete, y Lemonade (todavía no compatible con esta revisión). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp no se han vuelto a medir.

## Comparativa con modelos similares

No hay datos suficientes para comparar el modelo subyacente con alternativas de la misma categoría: la información disponible no incluye arquitectura, contexto del modelo original, benchmarks ni detalles de entrenamiento de Ornith-1.0-35B. A nivel de empaquetado, la única comparación explícita en la tarjeta es frente a llama.cpp sobre el mismo GGUF, y esa comparación está pendiente de medición.

| Aspecto | Ornith-1.0-35B (paquete Loom) | llama.cpp sobre el mismo GGUF |
|---|---|---|
| Formato | Programas `.loom` + `weights.loom` | GGUF directo |
| Backend | ROCm / `hrx-system` (AMD) | CPU y múltiples backends |
| API | `/v1/chat/completions` estilo OpenAI | Servidor propio de llama.cpp |
| Contexto del preset | 40.960 tokens | no disponible |
| Rendimiento comparado | no medido ("not yet re-measured") | referencia |
| Estado | borrador (requiere compilar `loom-serve`) | estable |

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `40c6eb6cf9` contra `hrx-system` `4804a0259e`; `hrx-loom` 0.3.0 publicado y Lemonade no pueden servirlos todavía. Hay que compilar `loom-serve` desde ese commit.
- Ninguna puerta de corrección tiene medición registrada en Strix Halo: no hay evidencia publicada de que la salida coincida con la referencia de llama.cpp, ni de que el muestreo, el tool calling o la consistencia concurrente funcionen como se especifica.
- Concurrencia limitada a una petición simultánea, lo que descarta cargas de producción con varios usuarios concurrentes.
- La entrada de imagen del modelo upstream no está soportada por Loom.
- Tool calling, razonamiento/thinking y muestreo figuran como "not determined": no deben asumirse en producción.
- Licencia MIT según las etiquetas del repositorio; no se detallan restricciones adicionales, pero la licencia del modelo base debe verificarse en `ornith-ai/Ornith-1.0-35B-GGUF`.
- Repositorio sin descargas ni likes y de 0.0 GB en el momento de la consulta: el paquete puede estar incompleto o recién creado.
- No hay datos de sesgos, alucinación ni cobertura lingüística del modelo subyacente.
- La tarjeta no documenta el modelo en sí: cualquier decisión sobre calidad debe basarse en la documentación de `ornith-ai/Ornith-1.0-35B-GGUF`.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-draft/ornith-ai-Ornith-1.0-35B-loom
- Modelo base (GGUF): https://huggingface.co/ornith-ai/Ornith-1.0-35B-GGUF
- Generador `loom-port` (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
