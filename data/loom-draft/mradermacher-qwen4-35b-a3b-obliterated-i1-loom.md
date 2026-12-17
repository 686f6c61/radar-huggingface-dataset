# loom-draft/mradermacher-Qwen4-35B-A3B-OBLITERATED-i1-loom

## Resumen

Este repositorio no contiene un modelo entrenado por sus autores, sino un paquete de despliegue en formato Loom (`.loom` programs más una tarjeta `model.json`) generado automáticamente por `loom-port` a partir del checkpoint GGUF `Qwen4-35B-A3B-OBLITERATED.i1-Q4_K_M.gguf` publicado por `mradermacher`. El objetivo es ejecutar ese GGUF sin modificar en GPU AMD mediante el runtime ROCm/hrx-system, orientado específicamente a equipos con acelerador integrado AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151).

El modelo subyacente es un Qwen4 de 35B parámetros totales con arquitectura Mixture-of-Experts (la nomenclatura A3B indica aproximadamente 3B parámetros activos por token), una variante "OBLITERATED" realizada por el usuario `mradermacher` sobre el modelo base de Qwen, cuantizada en Q4_K_M. La relevancia de este paquete concreto es la ejecución local de un MoE de 35B en hardware AMD de consumo mediante un runtime alternativo a llama.cpp, con API compatible con OpenAI.

Es importante señalar que el paquete está marcado explícitamente como **draft runtime**: los programas generados dependen de un commit concreto de `loom-port` y de backports del runtime, y no son servibles con la versión publicada `hrx-loom 0.3.0` ni con Lemonade hasta que se incluya esa revisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer; nomenclatura Qwen4-35B-A3B |
| Parametros totales | 35B (según nomenclatura del checkpoint) |
| Parametros activos | ~3B (según nomenclatura A3B; cifra exacta no disponible) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom sirve únicamente esa cuantización |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint fuente) empaquetado como programas `.loom` + `weights.loom`; incluye `tokenizer.json` y `llm_config.json` |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es un transformer con capas Mixture-of-Experts: 35B parámetros totales con aproximadamente 3B activos por token, lo que permite un coste de cómputo por token propio de un modelo de ~3B manteniendo la capacidad de representación de uno de 35B. El checkpoint fuente es una cuantización Q4_K_M en formato GGUF, lo que reduce el peso en memoria aproximadamente a unos 4,5 bits por parámetro (~20 GB de pesos).

No se dispone de información sobre el entrenamiento del modelo original: número de tokens, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas del preentrenamiento. Tampoco se detalla el proceso de la variante "OBLITERATED" de `mradermacher` (finetune o ablación). Lo que sí documenta la tarjeta es el proceso de conversión: `loom-port` (commit `c78994a957`) genera los programas `.loom` contra ROCm/hrx-system (commit `4804a0259e`) sin LLM en el bucle, y el paquete se valida con una batería de gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) frente a referencias de llama.cpp.

## Capacidades

- Generación de texto conversacional mediante API OpenAI-style (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, adecuado para documentos largos y conversaciones multi-turno.
- Tool calling / function calling: estado **no determinado** en la tarjeta (existe gate `agent` para el bucle multi-turno de herramientas, pero sin medición registrada).
- Razonamiento / thinking mode: estado **no determinado** (existen gates `agent_think_off` y campos de "reasoning effort" sin resultado).
- Decodificación especulativa: **no aplicable** en este paquete.
- Entrada de imagen: **no soportada por Loom**, aunque el modelo upstream sí la soporta (existe gate `vision` sin medición).
- Entrada/salida de audio: **no aplicable**.
- Multilingüismo: no disponible en la información del repositorio.
- Muestreo (temperature, top_k, seed, penalizaciones): estado **no determinado** (gate `sampling` sin medición registrada).

## Casos de uso

- **Asistente conversacional local en Strix Halo**: el paquete está diseñado para servir un MoE de 35B en un Ryzen AI Max+ 395 vía `loom-serve` con API compatible con OpenAI, permitiendo integrar un asistente privado sin conexión a servicios en la nube.
- **Procesamiento de documentos largos**: con 40.960 tokens de contexto por petición, es viable resumir, extraer información o responder preguntas sobre contratos, informes o bases de conocimiento de decenas de miles de tokens en una sola pasada.
- **Prototipado de pipelines de agentes**: la API `/v1/chat/completions` permite conectar frameworks de agentes existentes; no obstante, el tool calling está sin determinar y la concurrencia es de 1 petición, por lo que sirve para desarrollo y validación, no para producción concurrente.
- **Evaluación comparativa de runtimes AMD**: el paquete incluye gates de corrección frente a llama.cpp (tokens greedy, top-5 log-probs, KL de distribuciones), siendo útil para medir la fidelidad numérica de Loom frente al runtime de referencia en gfx1151.
- **Desarrollo de kernels y portabilidad ROCm**: los programas `.loom` generados y el `REPORT.md` con comandos y mediciones sirven como caso de estudio para quien quiera portar checkpoints GGUF a Loom.
- **Inferencia offline con requisitos de licencia permisiva**: la licencia MIT del paquete facilita su uso interno y su redistribución en entornos corporativos, siempre que se respete la licencia del modelo base (no disponible en la información proporcionada).
- **Banco de pruebas de cuantización Q4_K_M**: permite comparar la calidad de la cuantización Q4_K_M de un MoE de 35B frente a otras cuantizaciones del mismo checkpoint fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La tarjeta indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) **no se han vuelto a medir** para este paquete, y que todos los gates de corrección figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- **VRAM estimada**: con cuantización Q4_K_M, los pesos de un MoE de 35B ocupan aproximadamente 20 GB; hay que sumar la caché KV para 40.960 tokens de contexto, que depende de la configuración del modelo (no disponible). En la práctica, se recomienda un mínimo de 24-32 GB de memoria unificada o VRAM.
- **GPU objetivo**: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; es el único hardware con el que se ha generado y probado el paquete.
- **GPU recomendadas**: no hay datos para A100, H100 o RTX 4090; el paquete está orientado a ROCm/AMD y no se documenta soporte para CUDA.
- **Consumer GPU**: cabe en equipos con 32 GB o más de memoria unificada (Strix Halo); no hay evidencia de funcionamiento en GPUs consumer NVIDIA con 24 GB.
- **Opciones de despliegue**: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"`, aunque la tarjeta advierte que la versión publicada no sirve estos programas y hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel), `loom-fetch` para descargar el paquete, y Lemonade (`lemonade pull`) una vez disponible la revisión del runtime. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este paquete.
- **Latencia y throughput**: no disponibles; las mediciones en Strix Halo están pendientes de repetir. La tarjeta menciona que las mediciones de rendimiento usan `completion_spin_ns=4294967295` (espera activa de finalizaciones GPU) y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este paquete (Qwen4-35B-A3B-OBLITERATED-i1, Loom Q4_K_M) | 35B totales / ~3B activos | 40.960 tokens (preset Loom) | MIT | Solo runtime Loom draft (AMD gfx1151) | Gates de corrección sin medir; concurrencia 1 |
| Checkpoint fuente `mradermacher/Qwen4-35B-A3B-OBLITERATED-i1-GGUF` | 35B totales / ~3B activos | Según configuración del GGUF (no disponible) | No disponible en la información | GGUF estándar, ejecutable con llama.cpp | Referencia de corrección del paquete Loom |
| Modelo Qwen4-35B-A3B original | 35B totales / ~3B activos | No disponible | No disponible | Pesos originales del modelo base | Soporta entrada de imagen según la tarjeta; no soportada en Loom |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- **Runtime en estado draft**: los programas `.loom` se generaron contra un commit concreto de `loom-port` y backports del runtime; `hrx-loom 0.3.0` publicado y Lemonade no pueden servirlos todavía. Es necesario compilar `loom-serve` desde el commit indicado.
- **Sin evidencia de corrección**: todos los gates (`golden`, `compare`, `kl`, `agent`, `sampling`, etc.) figuran como "not yet re-measured"; no hay garantía medida de que la salida coincida con la referencia de llama.cpp.
- **Capacidades sin determinar**: tool calling, razonamiento/thinking, effort de razonamiento y muestreo están marcados como "not determined"; no deben asumirse en producción.
- **Visión no soportada**: el modelo upstream acepta imágenes, pero Loom no; cualquier caso de uso multimodal queda fuera.
- **Concurrencia limitada a 1 petición**: no apto para servir múltiples usuarios simultáneos.
- **Límite de salida de 4.096 tokens** por defecto (preset `max_tokens`), inferior al contexto total de 40.960.
- **Riesgo de alucinación**: no hay evaluación de calidad del modelo subyacente en la información disponible; los riesgos típicos de un LLM de este tamaño no están cuantificados.
- **Licencia**: el paquete es MIT, pero la licencia del modelo base Qwen4 y del finetune "OBLITERATED" no se especifica en la información proporcionada; verificar antes de uso comercial.
- **Idiomas**: no se documenta qué idiomas soporta el modelo; no asumir multilingüismo.
- **Hardware**: solo se documenta gfx1151 (Strix Halo); no hay evidencia de funcionamiento en otras GPUs AMD o NVIDIA.
- **Sesgos**: no disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen4-35B-A3B-OBLITERATED-i1-loom
- Checkpoint fuente GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-OBLITERATED-i1-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de búsqueda web devueltos corresponden a la herramienta de grabación de vídeo Loom (loom.com) y a la marca de ropa Loom (loom.fr), sin relación con el runtime Loom para AMD descrito en esta ficha.
