# mobilint/Qwen3-8B-aries-rc

## Resumen

Qwen3-8B-aries-rc es una compilación cuantizada de Qwen3-8B, el modelo de lenguaje denso de 8.000 millones de parámetros desarrollado por Qwen (Alibaba). En esta variante, publicada por Mobilint, el checkpoint original se ha convertido a un formato ejecutable para la NPU aries-rc de Mobilint, con pesos y activaciones cuantizados a anchos de bit heterogéneos (predominantemente 4 y 8 bits) y un runtime específico (qb Runtime) que sustituye a las bibliotecas convencionales de inferencia en GPU.

El problema que resuelve es la ejecución de un LLM de 8B sobre hardware de aceleración propietario con recursos de memoria y cómputo limitados, manteniendo el pipeline de `transformers` mediante el paquete `transformers-mblt`. Su relevancia es acotada: no es un modelo nuevo ni un fine-tune, sino un artefacto de despliegue, útil únicamente para quienes dispongan de una NPU aries-rc y quieran ejecutar Qwen3-8B en ella.

Las limitaciones de la compilación son sustanciales: la longitud máxima de secuencia es de 1024 tokens, la caché KV admite hasta 16384 tokens y el batch size del runtime está fijado a 1. La arquitectura interna corresponde a Qwen3-8B (transformer decoder-only denso), aunque la model card solo documenta los registros de cuantización y compilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3-8B), compilado para NPU aries-rc |
| Parametros totales | 622.329.856 según metadatos del Hub (no coincide con los 8B del modelo base; ver advertencias) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | maxSequenceLength 1024; maxCacheLength 16384; maxCoreDataLength 256 |
| Tipos de cuantizacion | Configuración de bits por proyección: pesos a 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query) y 8 bits (router, value); activaciones a 8 bits (head, key, query, router, value) y 16 bits (ffn.down, ffn.gate, ffn.up, output). Sin overrides por capa |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 (heredada de Qwen/Qwen3-8B; el repositorio no concede derechos adicionales) |
| Formato de pesos | decoder.mxq (4.029.752.658 bytes) y model.safetensors (2.489.319.560 bytes); config.json, tokenizer.json, etc. |

## Arquitectura y entrenamiento

La card de este repositorio no describe la arquitectura ni el entrenamiento: es un artefacto de compilación, no una ficha de modelo. Los registros suministrados indican que el checkpoint de origen es `Qwen/Qwen3-8B@b968826d9c46dd6066d109eabc6255188de91218`, la variante de compilación es `aries-rc-all-nopair-rk`, el esquema de inferencia es `all` y se usó `transformers-mblt` 0.8.0. Los ficheros de pesos son `decoder.mxq` (formato propietario de Mobilint, de aproximadamente 4,03 GB) y `model.safetensors` (aproximadamente 2,49 GB).

El elemento técnico diferenciador es la cuantización heterogénea por proyección: la mayoría de proyecciones (atención query/key/output, MLP y cabeza) usan pesos de 4 bits, mientras que `router` y `value` conservan 8 bits; las activaciones se mantienen en 16 bits en las proyecciones del MLP y en la salida, y caen a 8 bits en query, key, head, router y value. La compilación incluye tres modos de núcleo (`single`, `global4`, `global8`, con `global8` por defecto) y tamaños de chunk de prefill de 128, 256 y 512 respectivamente.

## Capacidades

- Generación de texto conversacional en el pipeline `text-generation`, heredada de Qwen3-8B.
- La model card no documenta capacidades específicas (razonamiento, código, matemáticas, tool calling, agentes, modo thinking o multimodalidad) para esta variante compilada; deben asumirse las del modelo base Qwen3-8B, sin verificación por parte del autor.
- Integración con `transformers` mediante `transformers-mblt` (`trust_remote_code=True`) y con `vllm` mediante `vllm-mblt`.
- Ejecución restringida a la NPU aries-rc; no hay soporte indicado para CUDA, ROCm, CPU ni Metal.

## Casos de uso

- Inferencia de borde sobre NPU aries-rc: ejecutar un LLM de la familia Qwen3-8B en dispositivos con presupuesto energético y de memoria reducido, aprovechando la cuantización a 4/8 bits y los modos de núcleo `global4`/`global8`.
- Asistentes conversacionales de sesión corta: turnos de interacción acotados a 1024 tokens de secuencia, adecuados para consultas puntuales, resúmenes breves o clasificación conversacional.
- Clasificación y extracción de información en pipelines de un solo ejemplo: el runtime fija batch size 1, por lo que encaja en servicios de baja concurrencia con procesamiento secuencial.
- Despliegue en entornos embebidos con `vllm-mblt`: cuando se necesita una API compatible con vLLM sobre el acelerador aries-rc en lugar de llamadas directas a `transformers`.
- Evaluación y prototipado de la plataforma Mobilint: validar el runtime qb, el driver aries-rc y las diferencias de calidad frente al checkpoint FP/BF16 de Qwen3-8B.
- Sustitución de GPU en entornos donde el driver y el hardware aries-rc ya están desplegados: se reutiliza el código de `transformers` cambiando únicamente el backend de pesos.
- Nota: al operar con batch 1 y 1024 tokens de secuencia, los casos de alto rendimiento (agentes multi-paso extensos, RAG con contextos largos o atención al cliente multi-turno profunda) no son viables con esta compilación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica, ni cifras de latencia o throughput.

## Requisitos de hardware

- NPU: Mobilint aries-rc, obligatoria; la card indica que el modelo solo se ejecuta en esa NPU con un qb Runtime y driver compatibles.
- VRAM/GPU: no aplica ni está disponible; no se documenta ejecución en A100, H100, RTX 4090 ni otras GPU.
- Memoria del artefacto: decoder.mxq ocupa 4,03 GB y model.safetensors 2,49 GB; el repositorio completo suma 6,5 GB.
- Despliegue: `transformers-mblt` (con `trust_remote_code=True`) o `vllm-mblt`; no se mencionan llama.cpp, Ollama ni TGI.
- Restricciones del runtime: batch size 1, maxSequenceLength 1024, maxCacheLength 16384, maxCoreDataLength 256; chunk de prefill de 128 (`single`), 256 (`global4`) o 512 (`global8`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Qwen3-8B-aries-rc | 622.329.856 según metadatos del Hub (base declarada Qwen3-8B) | maxSequenceLength 1024 | `.mxq` compilado para NPU aries-rc; pesos cuantizados 4/8 bits | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-8B | 8B (modelo base declarado) | No disponible en la información proporcionada | Safetensors estándar para GPU; FP/BF16 | Apache-2.0 | Hugging Face (repositorio upstream) |
| Otras cuantizaciones de Qwen3-8B (GPTQ, AWQ, GGUF) | 8B | No disponible | 4-8 bits para GPU/CPU | Deriva de Apache-2.0 | Ecosistema amplio; no verificado en esta búsqueda |

## Limitaciones y advertencias

- Dependencia total de hardware propietario: sin una NPU aries-rc y el driver qb Runtime compatible, el modelo no es ejecutable.
- Discrepancia de parámetros: los metadatos del Hub indican 622.329.856 parámetros, muy lejos de los 8B del modelo base declarado; conviene verificar la integridad de los pesos antes de producción.
- Ventana efectiva muy corta: maxSequenceLength 1024 limita tareas de razonamiento largo, agentes con muchas iteraciones y RAG con contextos extensos.
- Batch fijo a 1: no hay servicio concurrente, lo que descarta despliegues de alta demanda.
- Idiomas no disponibles en la ficha; el soporte multilingüe de Qwen3-8B no está confirmado para esta cuantización.
- Riesgo de degradación por cuantización: pesos a 4 bits en atención, MLP y cabeza pueden reducir calidad frente al checkpoint original; no hay benchmarks que lo cuantifiquen.
- Riesgo de alucinación propio de un LLM de 8B sin datos de evaluación que lo acoten.
- Licencia Apache-2.0 heredada del upstream; el repositorio no concede derechos adicionales y mantiene la atribución a Qwen.
- Repositorio recién creado (26 de diciembre de 2026), con 0 descargas y 0 likes: sin evidencia externa de uso o validación por la comunidad.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio (`proxy_qwen3.py`); auditar antes de usar en producción.
- Etiquetas think: la card no hace mención de este modo; su disponibilidad en la variante compilada no está confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/Qwen3-8B-aries-rc
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Licencia (referenciada al upstream): https://huggingface.co/Qwen/Qwen3-8B
