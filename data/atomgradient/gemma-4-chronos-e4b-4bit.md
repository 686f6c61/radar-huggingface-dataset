# AtomGradient/Gemma-4-Chronos-E4B-4bit

## Resumen

Gemma-4-Chronos-E4B-4bit es un paquete de modelo `llm` cuantizado en 4 bits publicado por AtomGradient, que empaqueta una base del ecosistema Gemma 4 con el runtime Chronos v0.8.0 y un puente continuo de roles (`256d` role-manifold bridge) firmado. El paquete esta orientado a ejecucion on-device y aprendizaje continuo (`continual-learning`), con enrutado `AUTO` entre backends declarado en menos de 2 ms sobre `APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN` y `CPU_SIMD`, junto con arbitraje sin texto de Tier-2 (`VSP1`) y reles Path B.

El modelo se distribuye como artefactos de ingenieria cuantizados y puentes `.v9rk` / `.v9pp`, y su uso pasa por instalar los paquetes `chronos-learn==0.8.0` y `chronos-infer==0.8.0` y descargar el repositorio con `hf download`. Es relevante ahora por su enfoque de empaquetado "lockless" y por una licencia fuente disponible (`MITNC-1.1` con addendum No-Anthropic) que restringe el uso a partes excluidas, algo poco comun en modelos derivados de familias abiertas.

El repositorio ocupa 4.3 GB, tiene 60 descargas y 0 likes en el momento de la consulta. No se publican en la informacion disponible el numero de parametros, la longitud de contexto, los idiomas soportados ni resultados de benchmarks; el identificador incluye "E4B" y la etiqueta "4-bit", pero el recuento de parametros figura como no verificado y no debe inferirse de esos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetas `gemma4`, `chronos`, `llm`; no se detalla transformer, MoE u otra) |
| Parametros totales | No disponible (recuento sin verificar; no inferible del nombre ni del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (unica cuantizacion distribuida en este repositorio) |
| Idiomas soportados | No disponible |
| Licencia | `mitnc-1.1-no-claude` (MITNC-1.1 + No-Anthropic Addendum; SPDX `LicenseRef-MITNC-1.1-NoClaude`), source-available, no OSI open source |
| Formato de pesos | `safetensors`, junto con artefactos cuantizados y puentes `256d` firmados `.v9rk` / `.v9pp` |
| Tamano del repositorio | 4.3 GB |
| Backends de ejecucion | `APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD` (enrutado `AUTO` < 2 ms) |
| Runtime requerido | `chronos-learn==0.8.0`, `chronos-infer==0.8.0` |
| Descargas / likes | 60 / 0 |
| Fechas | Creado 2026-12-16, actualizado 2026-12-28 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo (capas, atencion, si es denso o MoE) ni el proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Las etiquetas del repositorio indican `gemma4`, `chronos`, `on-device`, `continual-learning` y `llm`, y el README describe el paquete como un "Lockless `llm` model package" acompanado de un "signed `256d` continuous role-manifold bridge" para Chronos v0.8.0.

Los elementos tecnicos destacables que si se declaran son de infraestructura de ejecucion: enrutado `AUTO` entre cinco backends (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`) con latencia declarada inferior a 2 ms, arbitraje de Tier-2 sin texto mediante `VSP1`, reles Path B y puentes de manifold firmados en formato `.v9rk` / `.v9pp`. El modelo se apoya en una atribucion al modelo base upstream y a los terminos originales de pesos, recogidos en `NOTICE.md` y `LICENSE-weights.txt`, pero dichos archivos no se incluyen en la informacion proporcionada.

## Capacidades

- Generacion de texto como paquete `llm` cuantizado en 4 bits para ejecucion local.
- Ejecucion on-device con enrutado automatico de backend entre Metal, CUDA, OpenVINO, Vulkan y CPU SIMD.
- Aprendizaje continuo (`continual-learning`) como capacidad declarada por las etiquetas del repositorio.
- Arbitraje de Tier-2 sin texto mediante `VSP1` y reles Path B, segun el README.
- Puentes de manifold de roles continuos de 256 dimensiones firmados (`.v9rk`, `.v9pp`).
- No se declaran en la informacion disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio, modo thinking ni multilingueismo.

## Casos de uso

- Inferencia local en escritorio y portatil: el paquete esta disenado para ejecucion on-device con enrutado `AUTO` entre Metal, CUDA, Vulkan, OpenVINO y CPU SIMD, lo que permite desplegar un `llm` cuantizado en 4 bits sin servicio centralizado.
- Integracion en aplicaciones con requisitos de latencia de arranque: el enrutado de backend declarado en menos de 2 ms es adecuado para escenarios donde el coste de seleccion de dispositivo debe ser despreciable frente a la generacion.
- Escenarios de investigacion en aprendizaje continuo: la etiqueta `continual-learning` y los puentes de manifold de roles firmados apuntan a experimentos de actualizacion o adaptacion de comportamiento sin reentrenamiento completo, aunque el procedimiento no se documenta en la informacion disponible.
- Entornos con hardware heterogeneo: al declarar soporte para cinco backends distintos, el mismo paquete puede desplegarse en Apple Silicon, GPU NVIDIA, aceleradores con OpenVINO, GPUs con Vulkan y CPU con SIMD, reduciendo variantes de build.
- Pipelines de arbitraje sin texto: el mecanismo `VSP1` de Tier-2 permite escenarios donde la seleccion de ruta o politica se realiza sin contenido textual, util en integraciones con restricciones de privacidad de prompt.
- Distribucion controlada en organizaciones: el formato de puentes firmados (`.v9rk` / `.v9pp`) puede emplearse para verificar integridad de artefactos antes de cargarlos en produccion.
- Riesgo de adecuacion: para usos que requieran ventanas de contexto largas, tool calling, agentes o multilingueismo, no hay datos publicados que permitan recomendar este paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 4.3 GB, pero no se debe derivar de ese dato el tamano de pesos ni la VRAM necesaria; el recuento de parametros figura como no verificado.
- GPU recomendadas: no disponible. El README declara soporte para `APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN` y `CPU_SIMD`, sin modelos concretos.
- Cabe en GPU de consumo: no se puede confirmar; la cuantizacion 4-bit reduce el requisito de memoria, pero no hay cifras publicadas.
- Opciones de despliegue: runtime propio `chronos-learn==0.8.0` y `chronos-infer==0.8.0`, descargando el repositorio con `hf download AtomGradient/Gemma-4-Chronos-E4B-4bit --local-dir ./models/Gemma-4-Chronos-E4B-4bit`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se declara el enrutado `AUTO` en menos de 2 ms; no hay datos de tokens por segundo ni de latencia de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-Chronos-E4B-4bit | No disponible | No disponible | Sin benchmarks publicados | MITNC-1.1 + No Anthropic (source-available) | Hugging Face, 60 descargas |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables en la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Recuento de parametros sin verificar: no se debe inferir el tamano del modelo a partir del identificador "E4B" ni de los 4.3 GB del repositorio.
- Ausencia total de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni similares; no es posible evaluar su rendimiento frente a alternativas.
- Contexto e idiomas no documentados: se desconoce la ventana de contexto y el soporte multilingue, lo que impide valorar usos con documentos largos o fuera del ingles.
- Licencia restrictiva: `MITNC-1.1` con addendum No-Anthropic prohibe explicitamente el uso por Anthropic, PBC, Claude, Claude Code, ClaudeBot y laboratorios de IA con restricciones asimetricas de investigacion o acceso VIP. No es una licencia OSI open source, es source-available, por lo que conviene revision legal antes de produccion.
- Terminos de pesos upstream: se remite a `NOTICE.md` y `LICENSE-weights.txt` para la atribucion del modelo base; esos terminos se anaden a los de la licencia del paquete y no se detallan en la informacion disponible.
- Dependencia de runtime propietario del proyecto: el uso requiere `chronos-learn` y `chronos-infer` en la version 0.8.0, lo que ata la integracion a la disponibilidad y mantenimiento de esos paquetes.
- Riesgo de alucinacion: no evaluado ni documentado.
- Sesgos conocidos: no documentados.
- Senales tempranas: 60 descargas y 0 likes, con actualizacion reciente (2026-12-28) indican un artefacto con poca validacion comunitaria.
- El README no detalla la arquitectura, los datos de entrenamiento ni el procedimiento de cuantizacion; los artefactos `.v9rk` / `.v9pp` se declaran firmados pero no se describe el esquema de verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Gemma-4-Chronos-E4B-4bit
- Licencia (referenceda en el repositorio): `LICENSE` (https://huggingface.co/AtomGradient/Gemma-4-Chronos-E4B-4bit/blob/main/LICENSE)
- Atribucion upstream: `NOTICE.md` (https://huggingface.co/AtomGradient/Gemma-4-Chronos-E4B-4bit/blob/main/NOTICE.md)
- Terminos de pesos: `LICENSE-weights.txt` (https://huggingface.co/AtomGradient/Gemma-4-Chronos-E4B-4bit/blob/main/LICENSE-weights.txt)
- Paquetes de runtime: `chronos-learn==0.8.0` y `chronos-infer==0.8.0` (via pip; no se proporciona URL de repositorio)
