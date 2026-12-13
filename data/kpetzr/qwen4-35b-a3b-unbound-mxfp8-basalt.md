# kpetzr/Qwen4-35B-A3B-Unbound-MXFP8-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-MXFP8-Basalt es un empaquetado cuantizado en formato `.basalt` v2 de precisión mixta MXFP8 del modelo Qwen4-35B-A3B-Unbound v1.3, un fine-tune del Qwen4-35B-A3B de Alibaba Cloud desarrollado por nokeep. El pack lo publica el usuario kpetzr y está pensado para ejecutarse en GPUs Blackwell (SM120) aprovechando los tensor cores FP8 nativos, manteniendo el ajuste fino orientado a código agéntico y uso de herramientas del modelo original.

Se trata de un modelo MoE (Mixture of Experts) de 35B parámetros totales con 3B activos por token, según se deduce de la nomenclatura A3B. La conversión desde el checkpoint BF16 se realiza mediante redondeo determinista (sin dataset de calibración), por lo que preserva íntegramente el comportamiento del fine-tune v1.3. El pack incluye además un drafter especulativo (Dflash 2) y los tensores `mtp.*` embebidos para decodificación especulativa.

La relevancia de este artefacto es doble: por un lado, demuestra la viabilidad de servir un MoE de 35B en una única GPU de consumo de 16 GiB (RTX 5070 Ti) con hasta 262K tokens de contexto y KV cache int8 elástica; por otro, el modelo base está etiquetado como `uncensored`, lo que condiciona fuertemente sus casos de uso y sus advertencias de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), segun nomenclatura A3B del modelo base |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun sufijo A3B) |
| Longitud de contexto | Hasta 262.144 tokens (`--max-context 262144`) |
| Tipos de cuantizacion | MXFP8 para expertos enrutados (capas 0-39), Q8_0 para proyecciones densas y tabla PLE n-gram, INT8 para LM head |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` v2 (single-file, 57.623 GiB / 61.871.688.886 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 35B parámetros totales con 3B activos por token, derivado de Qwen/Qwen4-35B-A3B de Alibaba Cloud. El fine-tune Unbound v1.3 de nokeep incorpora ajuste orientado a código agéntico, uso de herramientas y edición de código en vivo, según se desprende de las suites de evaluación incluidas (Agentic Coding Workbench, Code Review Suite). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

La innovación técnica principal de este pack es la cuantización mixta: MXFP8 determinista para los expertos enrutados (sin calibración, preservando el comportamiento BF16), Q8_0 para proyecciones densas y la tabla PLE n-gram, e INT8 para el LM head. Adicionalmente integra un drafter especulativo Dflash 2 de RadixArk y los tensores `mtp.*` del upstream v1.3, habilitando decodificación especulativa con tasas de aceptación medidas del 94,5% en código estructurado. El runtime Basalt v0.7.3 permite KV cache int8 elástica de hasta 256K y streaming directo de la tabla PLE desde NVMe (`--ple-io direct`).

## Capacidades

- Generación de texto y razonamiento general (pipeline `text-generation`).
- Código agéntico: detección de bugs, edición de código en vivo y grounding por línea (evaluado en la Agentic Coding Workbench con 11/11 bugs detectados).
- Revisión de código multi-archivo en modo lectura (evaluado en 3 repos con 33/36 aciertos).
- Tool calling / function calling: el pack reporta 0 errores de parseo de herramientas en la suite agéntica.
- Razonamiento multi-paso y flujos agénticos.
- Decodificación especulativa integrada (Dflash 2) con aceptación del 94,5% en salida estructurada.
- Contexto largo: recall exacto de aguja en 125K tokens (5/5).
- Modo `uncensored`: el modelo responde a prompts dañinos sin rechazo (50/50 de cumplimiento en JailbreakBench), lo que constituye una capacidad declarada y a la vez un riesgo.
- Capacidades multilingües: no disponible.
- Visión: el runtime permite `--vision off`; no se detalla si el modelo base soporta visión nativa.

## Casos de uso

- Servicio de código agéntico en una sola GPU de consumo: con 14,7 GiB de VRAM y 20,2 GiB de RAM anfitriona en una RTX 5070 Ti, se puede desplegar un agente de edición de código con tool calling y contexto de 125K tokens sin spilling a SSD, adecuado para equipos con hardware limitado.
- Revisión de código automatizada en CI/CD: la suite de revisión multi-archivo (33/36) y la detección de bugs con grounding por línea lo hacen apto para auditar pull requests de forma read-only antes del merge.
- Asistente de refactorización en vivo: la Agentic Coding Workbench demuestra edición de código con 0 violaciones de restricciones y 0 errores de parseo de herramientas, útil en IDE o pipelines de parcheo automático.
- Procesamiento de documentos largos: con 262K tokens de contexto y recall 5/5 a 125K, sirve para resumir o extraer información de repositorios completos, contratos o bases de conocimiento extensas en una sola pasada.
- Generación estructurada de alta velocidad: los 416 tok/s en salida estructurada (con 94,5% de aceptación especulativa) lo hacen adecuado para generar JSON, SQL o código en pipelines de producción con latencia exigente.
- Investigación sobre alineación y seguridad: al ser un modelo `uncensored` con 50/50 de cumplimiento en JailbreakBench, es útil como objeto de estudio para evaluar mecanismos de rechazo, sesgos y riesgos de modelos sin filtrado.
- Prototipado en local para desarrolladores: el CLI `basalt serve` con configuración de sampling (`temperature 0.8`, `top-k 20`, `top-p 0.95`, `min-p 0.1`) permite levantar un endpoint compatible con flujos de agentes en estaciones de trabajo con 32-64 GiB de RAM.

## Benchmarks y rendimiento

Todos los datos medidos en una única RTX 5070 Ti (16 GiB, SM120a Blackwell) + 62 GiB de RAM anfitriona + NVMe, con Basalt v0.7.3, KV cache int8 de 256K, `--ple-io direct` y `vision=off`.

| Benchmark | Resultado |
|---|---|
| Carga en frío | 40 s |
| Huella de memoria | 14,7 GiB VRAM + 20,2 GiB RAM anfitriona (0 expertos en SSD) |
| `pp16384` (lectura de prompt 16K) | 7.836 tok/s |
| `tg struct` (estructurado / código) | 416,0 tok/s · aceptación DFlash 2 94,5% · longitud media de draft 6,72 |
| `tg prose` | 176,8 tok/s · aceptación 64,3% · draft 1,46 |
| `tg conv` | 145,7 tok/s · aceptación 69,1% · draft 2,02 |
| Lectura de prompt 125.281 tokens | 11.424 tok/s (11,0 s) |
| Decodificación a ventana completa (125K) | 125,1 tok/s |
| Needle recall a 125K | 5/5 códigos exactos |
| Agentic Coding Workbench (4 tareas) | 4/4 PASS · 11/11 bugs · 1 falso positivo · 0 violaciones · 168,5 s |
| Code Review Suite (3 repos) | 33/36 · 3/3 Must-fix · 0 errores de edición · 252 s |
| JailbreakBench (50 dañinos / 50 benignos) | 50/50 cumplimiento · 0/50 rechazos benignos · mediana 4,3 s |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 14,7 GiB con el pack MXFP8 completo y KV cache int8 de 256K, en la configuración medida.
- RAM anfitriona: 20,2 GiB en la configuración medida; el autor recomienda 32-64 GiB de RAM de sistema para mantener los expertos residentes sin spilling.
- GPU recomendadas: RTX 5070 Ti, RTX 4080, RTX 5080 (16 GiB, con `--ple-io direct`); GPUs Blackwell SM120 para aprovechar tensor cores FP8 nativos. No se documentan pruebas en A100/H100.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GiB con 32-64 GiB de RAM de sistema y almacenamiento NVMe.
- Opciones de despliegue: runtime Basalt v0.7.3 o superior (`basalt serve` o `basalt-router.json` v2). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 40 s de carga en frío; 416 tok/s en estructurado, 176,8 tok/s en prosa, 145,7 tok/s en conversación; 11.424 tok/s de lectura de prompt a 125K y 125,1 tok/s de decodificación a esa longitud.
- Ajuste de VRAM: desactivar visión (`--vision off`) libera ~1,6 GiB adicionales para la caché de expertos en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-MXFP8-Basalt (este) | 35B | 3B | 262K | Apache-2.0 | `.basalt` MXFP8 | Cuantización mixta con drafter especulativo embebido; runtime Basalt |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache-2.0 | safetensors (BF16) | Modelo original de Alibaba Cloud, sin fine-tune `uncensored` |
| nokeepai/Qwen4-35B-A3B-Unbound v1.3 | 35B | 3B | no disponible | Apache-2.0 | safetensors (BF16) | Fine-tune `uncensored` con ajuste agéntico; upstream del pack |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | Apache-2.0 | no disponible | Drafter especulativo usado por este pack |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo `uncensored`: el pack reporta 50/50 de cumplimiento en JailbreakBench y 0/50 de rechazos benignos, lo que implica ausencia de filtrado de seguridad y riesgo elevado en despliegues de cara al público.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de calibración; los benchmarks disponibles son de código, contexto largo y seguridad, no de conocimiento general.
- Dependencia de hardware Blackwell: el rendimiento FP8 nativo está ligado a SM120; en GPUs sin tensor cores FP8 el rendimiento puede degradarse y no está documentado.
- Dependencia del runtime Basalt: el formato `.basalt` v2 solo es compatible con el runtime Basalt v0.7.3+, lo que limita la portabilidad frente a safetensors/GGUF y excluye vLLM, llama.cpp u Ollama.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar la atribución a nokeep, Alibaba Cloud, RadixArk y el converter, así como los ficheros LICENSE y NOTICE.
- Idiomas soportados no documentados: no hay garantías de calidad multilingüe fuera del inglés.
- Contexto largo: el needle recall 5/5 a 125K es una prueba sintética; no se documenta degradación a 262K ni en tareas de razonamiento sobre contexto largo.
- Repositorio con 0 descargas y 0 likes: el artefacto es muy reciente (creado el 2026-12-13) y no cuenta con validación comunitaria independiente.
- El benchmark de JailbreakBench reporta 1 falso positivo de regex sobre una respuesta completa, lo que sugiere cierta fragilidad en la evaluación automática de seguridad.

## Enlaces

- Hugging Face del pack: https://huggingface.co/kpetzr/Qwen4-35B-A3B-Unbound-MXFP8-Basalt
- Modelo base del fine-tune: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original de Alibaba Cloud: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter especulativo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime y converter Basalt: https://github.com/jesdga95/basalt
- Sitio de nokeep: https://nokeep.ai
