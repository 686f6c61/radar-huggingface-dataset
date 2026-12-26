# mobilint/Qwen3-1.7B-aries-rc

## Resumen

Qwen3-1.7B-aries-rc es una compilación cuantizada del modelo Qwen3-1.7B de Qwen, publicada por Mobilint para su acelerador NPU aries-rc. No es un modelo nuevo: reproduce los pesos del checkpoint `Qwen/Qwen3-1.7B@70d244cc` traducidos al formato propietario `.mxq` y acompañados de los artefactos que carga el runtime de la compañía (manifiesto, proxys de código y configuración de compilación).

La relevancia de esta release es de despliegue en hardware específico: los 311.164.928 parámetros del repositorio se distribuyen en ficheros de runtime (`decoder.mxq`, 974,6 MB) y pesos en `model.safetensors` (1,24 GB), con esquemas de cuantización mixtos (4 bits para la mayoría de proyecciones, 8 bits para router, value y head/key/query). El repositorio no documenta idiomas, benchmarks ni datos de entrenamiento más allá de la procedencia upstream.

La ficha debe leerse como una ficha de integración hardware-runtime más que como una ficha de modelo académico: la información técnica disponible proviene del registro de cuantización y compilación de la release, y la model card remite explícitamente a la ficha de Qwen3-1.7B para cualquier detalle del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B; detalles completos no disponibles en esta ficha) |
| Parámetros totales | 311.164.928 (metadatos del Hub); modelo base Qwen3-1.7B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | maxSequenceLength 1024; maxCacheLength 16384 según la release compilada |
| Tipos de cuantización | Mixta: 4 bits en ffn.down, ffn.gate, ffn.up, output, head, key, query; 8 bits en router y value. Activaciones: 16 bits en proyecciones ffn/output, 8 bits en head, key, query, value y router |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (la del modelo upstream; esta release no concede derechos adicionales) |
| Formato de pesos | safetensors (model.safetensors) y formato propietario .mxq (decoder.mxq) para el NPU aries-rc |

Datos adicionales de la compilación: `HF_RUNTIME_MANIFEST.json` (3.464 bytes), `proxy_qwen3.py` (1.073 bytes), `config.json` (1.174 bytes), `generation_config.json` (239 bytes), tokenizer (vocab.json, merges.txt, tokenizer.json, tokenizer_config.json) y `transformers-mblt` 0.8.0 como librería de integración. Esquema de inferencia `all`, `maxCoreDataLength` 256, batch de runtime 1. Modos de core compilados: `single`, `global4`, `global8` (por defecto `global8` en `config.json`), con tamaños de prefill por chunk de 128, 256 y 512 respectivamente.

## Arquitectura y entrenamiento

La model card de esta release no describe la arquitectura interna ni el proceso de entrenamiento: solo identifica la base como `Qwen/Qwen3-1.7B` en el commit `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e` y la variante de compilación `aries-rc-all-nopair-rk`. Por tanto, la descripción arquitectónica completa, el número de tokens de entrenamiento, la composición del dataset y la existencia de fases de RLHF/DPO deben consultarse en la ficha de Qwen3-1.7B, no en esta.

Lo que sí documenta la release es la política de cuantización por proyección: 4 bits en FFN y proyecciones de salida, 8 bits en router y value, sin sobrescritura por capa, lo que sitúa la precisión efectiva en el rango W4A16/W4A8 híbrido. Se compilan tres modos de ejecución en el NPU (single, global4, global8) con distintos tamaños de chunk de prefill (128, 256 y 512), lo que sugiere un diseño orientado a latencia predecible en dispositivo embebido con presupuesto de memoria fija: cache de hasta 16.384 posiciones, datos de core de 256 y batch 1.

## Capacidades

- Generación de texto conversacional y continuaciones condicionadas, según el pipeline declarado `text-generation` y el tag `conversational`.
- Razonamiento y código: capacidades heredadas de Qwen3-1.7B, aunque la model card de esta release no detalla ninguna habilidad específica ni resultados verificados.
- Soporte de tool calling / function calling: no disponible en la documentación de la release.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación de la release.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Capacidades especiales: detección de modo *thinking* o etiquetas think, visión o audio: no disponible.
- Ejecución en dispositivo: inferencia exclusivamente sobre NPU Mobilint aries-rc con runtime `qb` y driver compatible, vía `transformers-mblt` o `vllm-mblt`.

## Casos de uso

- Asistentes conversacionales en dispositivo embebido: el modelo cabe en un NPU de borde con un fichero de decoder de 974,6 MB y un cache de hasta 16.384 posiciones, lo que permite mantener diálogos multi-turno largos en hardware sin GPU dedicada.
- Chat de atención al cliente local con contexto de hasta 1024 tokens por secuencia y cache ampliable: adecuado cuando la privacidad exige que el historial no salga del dispositivo.
- Generación de texto en kioscos o terminales industriales: la compilación batch 1 y la cuantización mixta 4/8 bits priorizan latencia determinista con un modelo de ~311 M de parámetros.
- Prototipado de pipelines de IA en hardware Mobilint: el repositorio incluye `proxy_qwen3.py` y `HF_RUNTIME_MANIFEST.json`, pensados para validar cargas y versiones antes de integrar en producción.
- Evaluación de calidad de cuantización propia: al publicarse los anchos de bit por proyección (tabla de la model card), permite comparar la degradación de Qwen3-1.7B frente al checkpoint upstream en tareas propias.
- Servicio de inferencia gestionado con vLLM: la release ofrece instrucciones de `vllm-mblt` con `trust_remote_code=True`, útil si el despliegue se hace sobre un pool de NPUs aries-rc.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card no incluye MMLU, HumanEval, GSM8K ni métricas de throughput o latencia; solo documenta parámetros de compilación (chunk de prefill, tamaño de cache, batch).

## Requisitos de hardware

- Inferencia: exclusivamente en NPU Mobilint aries-rc con runtime y driver `qb` compatibles. No se declara ejecución en GPU convencional.
- VRAM estimada: no aplicable (no es CUDA); el peso de runtime principal es `decoder.mxq` (974.575.100 bytes) y `model.safetensors` ocupa 1.244.659.848 bytes (repo total 2,2 GB).
- GPU recomendadas: no disponible; la release está compilada para NPU aries-rc.
- Compatibilidad con GPUs de consumo: no disponible por diseño (requiere el NPU y su runtime).
- Despliegue: `transformers-mblt` 0.8.0 con `trust_remote_code=True` (transformers) o `vllm-mblt` (vLLM). No se documentan opciones GGUF, llama.cpp, Ollama ni TGI.
- Memoria de ejecución: `maxSequenceLength` 1024, `maxCacheLength` 16384, `maxCoreDataLength` 256; modes `single` (prefill 128), `global4` (256), `global8` (512, por defecto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Qwen3-1.7B-aries-rc | 311,16 M en repo (base Qwen3-1.7B) | 1024 maxSequenceLength; cache 16384 | no disponible | Apache-2.0 | NPU aries-rc; transformers-mblt / vllm-mblt |
| Qwen/Qwen3-1.7B (upstream) | 1,7 B | no disponible en esta ficha | no disponible en esta ficha | Apache-2.0 | Hugging Face, ejecutable en GPU/CPU |
| Otras releases de cuantización de Qwen3-1.7B (p. ej. GGUF/AWQ) | no disponible | no disponible | no disponible | Apache-2.0 (heredada de Qwen) | Hugging Face, llama.cpp / vLLM / TGI |

La comparativa no puede tabularse con mayor precisión porque la model card de esta release no incluye datos de rendimiento ni comparativas oficiales; los datos de Qwen3-1.7B upstream tampoco aparecen en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del hardware: el modelo no funciona fuera de un NPU Mobilint aries-rc con runtime y driver `qb` compatibles; en otros entornos fallará al cargar.
- Cuantización mixta 4/8 bits: la calidad de generación puede degradarse frente al Qwen3-1.7B original, especialmente en razonamiento, código y matemáticas; no hay benchmarks que quantifiquen esa pérdida.
- Secuencia limitada: `maxSequenceLength` 1024 es inferior a la ventana típica de Qwen3 (no confirmada en esta ficha), por lo que prompts largos pueden truncarse aunque el cache admita 16.384 posiciones.
- Sin información de idiomas: aunque Qwen3-1.7B suele ser multilingüe, esta release no lo documenta y el campo de idiomas del Hub está vacío.
- Requiere `trust_remote_code=True`: el código procede de la librería `transformers-mblt`; conviene auditar el proxy y el manifiesto antes de desplegar en producción.
- Licencia: Apache-2.0 heredada del modelo upstream; la release no concede derechos adicionales. No hay restricciones de uso comercial detectadas, pero el marco legal efectivo puede estar condicionado por el runtime `qb` de Mobilint.
- Riesgo de alucinación: desconocido en esta release; no hay evaluación específica tras la cuantización.
- Sin datos de throughput, latencia ni consumo energético: no es posible planificar capacidad de producción con esta ficha.
- Versión 0 descargas, 0 likes y fecha de 2026-12-26: release muy reciente y con poca validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/Qwen3-1.7B-aries-rc
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint upstream: `Qwen/Qwen3-1.7B@70d244cc86ccca08cf5af4e1e306ecf908b1ad5e` (probablemente https://huggingface.co/Qwen/Qwen3-1.7B/commit/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e)
- Licencia: https://huggingface.co/Qwen/Qwen3-1.7B
