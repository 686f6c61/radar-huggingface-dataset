# kingjones777/Tiel-Coder-35B-A3B-ROCmFPX-AGENT-GGUF

## Resumen

Tiel-Coder-35B-A3B-ROCmFPX-AGENT-GGUF es una cuantización GGUF mixta de 6 y 8 bits del fine-tune Tiel-Coder-35B-A3B, publicado por el usuario kingjones777 sobre el trabajo de peculiar-ragdoll y el modelo base ornith-ai/Ornith-1.5-35B-A3B. Se trata de un modelo de arquitectura MoE (Mezcla de Expertos) orientado a generación de texto y codificación agéntica, con 34.660.610.688 parámetros totales según los metadatos del Hub y una ventana de contexto declarada de hasta 262.144 tokens.

Su relevancia radica en dos factores. Primero, está específicamente optimizado para equipos con GPU integrada AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151), donde la memoria unificada actúa como VRAM compartida mediante la apertura GTT. Segundo, introduce el nivel de enrutamiento `Q6_0_ROCMFPX_AGENT`, que combina routing ROCmFPX de 6 bits en los expertos con cabezal de salida y embeddings en Q8_0, pensado para cargas de function calling y agentes. El modelo ocupa 30,08 GiB y requiere un fork específico de llama.cpp (ROCmFPX) porque el llama.cpp upstream no reconoce los tipos de tensor ROCmFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen35moe, segun el soporte requerido en llama.cpp) |
| Parametros totales | 34.660.610.688 (~35B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens (segun model card) |
| Tipos de cuantizacion | Mixta 6/8 bits: `q6_0_rocmfpx` / `q8_0_rocmfpx` en expertos y atencion, `Q8_0` en embeddings y lm head, `F32` en routers y capas recurrentes; media de 7,45 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (32,29 GB; `general.file_type` = 114) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de tipo MoE identificado como `qwen35moe`, con capas recurrentes además de capas de atención, aunque la model card no detalla el número exacto de expertos, la proporción de activación ni la configuración de las capas recurrentes. La cuantización resultante reparte el peso del modelo en cuatro grupos: expertos, atención y expertos compartidos en ROCmFPX de 8 bits (17,92 GB, 8,25 bits por peso); expertos, atención y capas recurrentes en ROCmFPX de 6 bits (13,20 GB, 6,5 bits por peso); cabezal de salida y embeddings en Q8_0 (1,08 GB, 8,5 bits por peso); y routers y capas recurrentes en FP32 (89 MB).

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineamiento como RLHF o DPO. Sí se documenta una advertencia importante de procedencia: esta cuantización se construyó a partir del GGUF `UD-Q8_K_XL` de peculiar-ragdoll (35,81 GiB), no desde pesos BF16/F32, por lo que es una cuantización sobre cuantización y acumula más pérdida que un Q4 generado desde precisión completa. El autor seleccionó el nivel más alto disponible como fuente para minimizar esa pérdida. La model card también menciona que existe una torre de visión (`mmproj`) en el repositorio de origen.

## Capacidades

- Generación de texto conversacional en inglés y, presumiblemente, otros idiomas (no documentados).
- Codificación agéntica y function calling: verificado con un payload real de `tools` que produjo `get_weather({"city":"Paris"})`.
- Enrutamiento de llamadas a herramientas mediante el nivel `Q6_0_ROCMFPX_AGENT`, diseñado para cargas de agentes.
- Contexto largo de hasta 262.144 tokens, adecuado para repositorios o documentos extensos.
- Soporte multimodal potencial mediante la torre de visión (`mmproj`) disponible en el repositorio fuente, aunque no se incluye en este GGUF.
- Razonamiento multi-paso y trabajo agéntico, avalado por el etiquetado `agentic-coding` y `agent-cli`.
- Compatibilidad con `endpoints_compatible` según las etiquetas del Hub.

## Casos de uso

- Asistente de programación agéntico local en un Ryzen AI Max+ 395: el modelo puede ejecutar ciclos de lectura de código, llamada a herramientas y edición sobre un contexto amplio (hasta 262.144 tokens) sin salir del equipo, aprovechando la memoria unificada de 128 GB típica de estas plataformas.
- Automatización de flujos con function calling: gracias al nivel AGENT y a sus embeddings y cabezal en Q8_0, es adecuado para pipelines donde el modelo debe elegir y parametrizar herramientas de forma fiable, como consultas a APIs internas o gestión de tickets.
- Análisis de repositorios grandes: con 262.144 tokens de contexto puede ingerir varios ficheros de código simultáneamente y responder preguntas cruzadas o generar parches, aunque la velocidad de generación (46,61 tok/s) limita la interactividad en prompts muy largos.
- Desarrollo en entornos sin GPU discreta: su razón de ser es ofrecer un modelo de 35B utilizable en una GPU integrada AMD con 30,08 GiB de GTT residente, lo que permite trabajar en portátiles o mini-PCs Strix Halo.
- Servidor local de inferencia para un equipo pequeño: mediante `llama-server` con `--jinja`, puede exponerse en red interna para uso compartido en tareas de codificación y agentes.
- Evaluación comparativa de cuantizaciones ROCmFPX: este repositorio sirve como referencia pública para medir el impacto del enrutamiento AGENT frente a niveles de 4 bits (STRIX_LEAN, FAST) sobre el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica explícitamente que la calidad no fue evaluada y recomienda usar su Q8_K_XL si se necesita máxima fidelidad. Sí se publican mediciones de rendimiento de inferencia en Ryzen AI Max+ 395 (gfx1151, ROCm 7.2.4, descarga completa en GPU):

| Tier | Tamano | GTT residente | Prompt processing (tok/s) | Generacion (tok/s) |
|---|---|---|---|---|
| AGENT (este, file_type 114) | 30,08 GiB | 30,4 GiB | 599 | 46,61 |
| STRIX_LEAN (106) | 17,46 GiB | 18,0 GiB | 1156 | 58,75 |
| FAST (103) | 17,37 GiB | 18,0 GiB | 1174 | 60,28 |
| `UD-Q8_K_XL` original | 35,81 GiB | 36,9 GiB | 794 | 46,5 |

La métrica de generación de AGENT es ~0,79 veces la de los tiers de 4 bits y ~0,5 veces en prompt processing, a cambio de 13 GiB adicionales y del enrutamiento `Q6_0_ROCMFPX_AGENT`. El método de medida empleó un prompt fijo de 4.000 tokens con `cache_prompt: false`, descartando la primera ejecución como calentamiento y tomando la mediana de cuatro muestras.

## Requisitos de hardware

- GPU integrada AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151 con Radeon 8060S) con memoria unificada: es el objetivo de diseño; el modelo requiere ~30,4 GiB de GTT residente.
- No cabe en GPUs de consumo con VRAM discreta estándar (8-24 GB) en este nivel de cuantización; para 24 GB habría que recurrir a los tiers de 4 bits del mismo autor (17-18 GiB) o a cuantizaciones más agresivas.
- Despliegue: requiere un fork específico de llama.cpp, ROCmFPX (commit d3ca537), compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`. El llama.cpp upstream no funciona porque no tiene los tipos de tensor ROCmFP4. El ejemplo de arranque usa `--n-gpu-layers 999 --flash-attn on --fit off --ctx-size 32768 --threads 16 --jinja`.
- Rendimiento medido en el hardware objetivo: 599 tok/s de prompt processing y 46,61 tok/s de generación con el modelo íntegramente descargado en GPU.
- El ancho de banda de memoria es el cuello de botella (~215 GB/s medidos), al ser memoria unificada compartida con la CPU.

## Comparativa con modelos similares

| Modelo | Tamano | Bits/peso | Contexto | Rendimiento (gen, Strix Halo) | Licencia |
|---|---|---|---|---|---|
| Tiel-Coder-35B-A3B-ROCmFPX-AGENT (este) | 30,08 GiB | ~7,45 | 262.144 | 46,61 tok/s | Apache 2.0 |
| Tiel-Coder-35B-A3B-ROCmFP4-STRIX_LEAN | 17,46 GiB | no disponible | 262.144 | 58,75 tok/s | Apache 2.0 |
| Tiel-Coder-35B-A3B-ROCmFP4-FAST | 17,37 GiB | no disponible | 262.144 | 60,28 tok/s | Apache 2.0 |
| Tiel-Coder-35B-A3B-GGUF `UD-Q8_K_XL` (original) | 35,81 GiB | no disponible | 262.144 | 46,5 tok/s | Apache 2.0 |

No hay información disponible sobre modelos rivales de otros autores con los que comparar parámetros, contexto o benchmarks en la documentación proporcionada.

## Limitaciones y advertencias

- Cuantización sobre cuantización: derivada de un GGUF Q8, no de pesos BF16/F32, por lo que la degradación es mayor que la de una cuantización directa desde precisión completa.
- Calidad no medida: no hay benchmarks de precisión publicados para este tier; no se puede afirmar que sea equivalente a sus tiers vecinos.
- Requiere un fork de llama.cpp (ROCmFPX, commit concreto), con dependencia de un repositorio externo y de ROCm 7.2.4; el llama.cpp oficial no carga los archivos.
- La etiqueta de tipo de archivo en el Hub puede mostrar un número distinto al real (114, `Q6_0_ROCMFPX_AGENT`) porque el Hub no reconoce aún los tipos de tensor ROCmFP4.
- Con 30,08 GiB de tamaño, no es viable en GPUs discretas de 24 GB o menos ni en equipos con menos de 32 GB de memoria unificada disponible.
- No hay información sobre sesgos, idiomas soportados ni riesgos específicos de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la procedencia de la cuantización y el modelo base ornith-ai/Ornith-1.5-35B-A3B.
- El uso de `--fit off` en el ejemplo de arranque sugiere que la estimación automática de memoria no está calibrada para esta plataforma; hay que fijar parámetros manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Tiel-Coder-35B-A3B-ROCmFPX-AGENT-GGUF
- Tiel-Coder-35B-A3B-GGUF (fuente de la cuantización): https://huggingface.co/peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF
- Modelo base Ornith-1.5-35B-A3B: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Tier STRIX_LEAN: https://huggingface.co/kingjones777/Tiel-Coder-35B-A3B-ROCmFP4-STRIX_LEAN-GGUF
- Tier FAST: https://huggingface.co/kingjones777/Tiel-Coder-35B-A3B-ROCmFP4-FAST-GGUF
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/kingjones777
