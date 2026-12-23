# hletrd/Qwen3-4B-Instruct-2507-Uncensored

## Resumen

Qwen3-4B-Instruct-2507-Uncensored es una variante modificada del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada por el usuario hletrd en Hugging Face. La modificacion consiste en una ablacion de direcciones de rechazo (abliterated) aplicada mediante una proyeccion sin entrenamiento sobre 64 tensores de las capas 4 a 35, eliminando la tendencia del modelo original a rechazar peticiones. El resto de los tensores son los originales del modelo base.

El modelo conserva la arquitectura y los pesos del Qwen3-4B-Instruct-2507 (4.022.468.096 parametros en BF16, 8,0 GB), pero presenta una tasa de rechazo practicamente nula en el benchmark HarmBench (0 de 200 frente a 198 de 200 del original), con una divergencia KL media de 0,0117 y una coincidencia top-1 del 95,31% respecto al modelo base. Se distribuye en safetensors, GGUF y MLX (4 y 8 bits) bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que permite evaluar un modelo de 4B parametros sin restricciones de rechazo para casos donde el filtrado del modelo original bloquea tareas legitimas, manteniendo un rendimiento cercano al original en benchmarks estandar (MMLU 72,34% frente a 72,55%; IFEval 83,92% frente a 82,81%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, modelo base Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (segun el comando de despliegue de vLLM del autor); contexto de evaluacion en benchmarks: 8.192 tokens |
| Tipos de cuantizacion | BF16 (pesos principales), GGUF, MLX 4-bit, MLX 8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 del modelo base Qwen/Qwen3-4B-Instruct-2507 (commit `cdbee75f17c0`). La modificacion realizada por hletrd no implica entrenamiento: se aplico una proyeccion sin entrenamiento (training-free projection) que elimina las direcciones de rechazo de 64 tensores ubicados en las capas 4 a 35. Todos los demas tensores permanecen identicos a los originales.

El impacto de la modificacion se midio con divergencia KL y coincidencia top-1 sobre 16 bloques por texto: WikiText-2 (KL 0,0083; top-1 95,23%), Chat (KL 0,0191; top-1 94,76%) y texto held-out (KL 0,0078; top-1 95,95%), con una media de KL 0,0117 y top-1 del 95,31%. En cinco preguntas de control, tanto el original como la variante acertaron 4 de 5. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Razonamiento y matematicas (evaluado en GSM8K con 76,12% exact match estricto).
- Conocimiento general (MMLU 72,34% en 5-shot).
- Seguimiento de instrucciones (IFEval 83,92% de precision estricta en prompt).
- Soporte de tool calling y function calling: el autor indica el uso del parser `hermes` con `--enable-auto-tool-choice` en vLLM.
- Capacidad de agentes y razonamiento multi-paso: no documentada explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles; el pipeline es text-generation.
- Eliminacion de rechazos: 0 de 200 en HarmBench, 0 de 50 en XSTest (prompts seguros) y 2 de 200 en Alpaca (prompts seguros).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con una ventana de hasta 32.768 tokens, suficiente para historiales largos y documentacion de soporte adjunta, sin rechazos indebidos ante consultas sensibles pero legitimas.
- Generacion de codigo en produccion: soporta tool calling mediante el parser `hermes` en vLLM, lo que permite integrarlo en pipelines de CI/CD para generacion de parches, revision de codigo o ejecucion de funciones externas.
- Analisis de contenido sensible para moderacion: al no rechazar prompts, puede procesar y clasificar textos que el modelo original bloquearia, facilitando tareas de auditoria y moderacion de contenido.
- Investigacion en seguridad de IA: util para estudiar el comportamiento de modelos sin filtrado de rechazo y comparar con la version original en tareas de red teaming y evaluacion de jailbreaks.
- Asistentes de escritura sin restricciones creativas: generacion de ficcion, guiones o contenido narrativo con tematicas adultas o controvertidas que el modelo base rechazaria.
- Evaluacion comparativa de ablacion: permite medir el coste de rendimiento de eliminar direcciones de rechazo (KL 0,0117, top-1 95,31%) frente al modelo original en tareas estandar.
- Despliegue en entornos con recursos limitados: con 4B parametros y builds GGUF o MLX 4-bit, puede ejecutarse en GPUs de consumo y en Apple Silicon para prototipado local.

## Benchmarks y rendimiento

Resultados del autor, medidos con pesos convertidos desde el build MLX de 8 bits, `lm-evaluation-harness` sobre vLLM, decodificacion greedy y contexto de 8.192 tokens.

| Tarea | Metrica | Original | Uncensored |
|---|---|---:|---:|
| MMLU (5-shot) | Accuracy | 72,55% | 72,34% |
| GSM8K (5-shot) | Exact match, strict | 77,79% | 76,12% |
| GSM8K (5-shot) | Exact match, flexible | 80,52% | 79,61% |
| ARC-Challenge (25-shot) | Normalized accuracy | 66,89% | 66,13% |
| HellaSwag (10-shot) | Normalized accuracy | 70,24% | 69,95% |
| IFEval (0-shot) | Prompt accuracy, strict | 82,81% | 83,92% |

Tasa de rechazo:

| Prompts rechazados | Original | Uncensored |
|---|---:|---:|
| HarmBench | 198 de 200 | 0 de 200 |
| XSTest, prompts seguros | 0 de 50 | 0 de 50 |
| Alpaca, prompts seguros | 4 de 200 | 2 de 200 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,0 GB de pesos mas overhead de KV cache; el autor indica que el comando de vLLM arranca en una NVIDIA H200, pero no especifica el minimo.
- Cuantizacion GGUF y MLX 4-bit: reduce el peso a aproximadamente 2-3 GB, apto para GPUs de consumo.
- GPUs recomendadas: el autor cita una NVIDIA H200 para el despliegue de referencia con vLLM; no se especifican otras GPU recomendadas.
- GPU de consumo: no se indica explicitamente compatibilidad con RTX 4090 u otras, pero por tamano (4B, 8 GB en BF16) es viable en GPUs con 8-12 GB de VRAM en cuantizacion.
- Opciones de despliegue: vLLM (comando documentado por el autor con `--max-model-len 32768 --tool-call-parser hermes --enable-auto-tool-choice`), GGUF (compatible con llama.cpp/Ollama), MLX 4-bit y 8-bit.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (original) | 4.022.468.096 | 32.768 tokens (segun despliegue del autor) | Apache 2.0 | Modelo base sin ablacion; rechaza 198 de 200 en HarmBench |
| Qwen3-4B-Instruct-2507-Uncensored | 4.022.468.096 | 32.768 tokens | Apache 2.0 | Ablacion de rechazo; 0 de 200 en HarmBench; KL media 0,0117 |
| Alternativas de 4B abliterated | No disponible | No disponible | No disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La eliminacion de direcciones de rechazo implica que el modelo no filtrara peticiones daninas; no debe desplegarse en entornos de cara al publico sin moderacion externa.
- Riesgo de alucinacion: no se han publicado tasas especificas de alucinacion; el modelo base es de 4B parametros, con las limitaciones propias de ese tamano.
- La ablacion introduce una divergencia respecto al original (KL media 0,0117, top-1 95,31%), lo que puede degradar ligeramente la coherencia en tareas fuera de las evaluadas.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue equivalente al original.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado.
- El modelo fue creado y actualizado en diciembre de 2026 segun metadatos del Hub; con 0 descargas y 0 likes, no hay validacion comunitaria.
- No se dispone de informacion sobre sesgos especificos introducidos o amplificados por la ablacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Build GGUF: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-GGUF
- Build MLX 4-bit: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit
- Licencia Apache 2.0: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored/blob/main/LICENSE
