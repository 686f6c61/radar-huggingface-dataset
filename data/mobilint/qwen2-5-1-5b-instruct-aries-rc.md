# mobilint/Qwen2.5-1.5B-Instruct-aries-rc

## Resumen

Qwen2.5-1.5B-Instruct-aries-rc es una compilación del modelo Qwen2.5-1.5B-Instruct de Qwen publicada por Mobilint para su unidad de procesamiento neuronal (NPU) aries-rc. No se trata de un modelo nuevo: es el checkpoint `Qwen/Qwen2.5-1.5B-Instruct` (commit `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`) cuantizado y empaquetado con los ficheros que carga el runtime de Mobilint, de modo que la inferencia se ejecuta sobre hardware NPU en lugar de GPU.

El paquete incluye el artefacto compilado `decoder.mxq` (1,25 GB) junto al `model.safetensors` cuantizado (933 MB), tokenizador, configuración y un módulo `proxy_qwen2.py` de código remoto. La cuantización del configurador combina 4 y 8 bits en pesos con activaciones de 8 o 16 bits según la proyección, lo que reduce el tamaño del repo a 2,2 GB y hace viable el despliegue en un dispositivo de borde.

Su relevancia es de nicho: interesa a quienes despliegan modelos conversacionales pequeños sobre aceleradores Mobilint aries-rc con runtime qb compatible. Fuera de ese ecosistema el modelo no es directamente ejecutable con las herramientas habituales, porque depende de `transformers-mblt` o `vllm-mblt` y del driver de la NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), compilado para NPU aries-rc |
| Parametros totales | 1,5B (233.373.696 parametros reportados en metadatos del Hub tras la cuantizacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens de secuencia maxima de entrada/salida; cache maxima de 16384 tokens |
| Tipos de cuantizacion | Pesos 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query); pesos 8 bits (router, value); activaciones 8 o 16 bits segun proyeccion |
| Idiomas soportados | no disponibles en la ficha del Hub |
| Licencia | Apache-2.0 (heredada del modelo upstream) |
| Formato de pesos | safetensors + artefacto compilado propietario `decoder.mxq` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención completa y ventana de contexto nativa de 32k en el modelo original, aunque esta compilación limita `maxSequenceLength` a 1024 en el dispositivo y fija un `batch size` de runtime igual a 1. La innovación de esta publicación no está en la arquitectura sino en la cuantización: cada proyección recibe un ancho de bit distinto (4 bits en down, gate, up, head, key, output y query; 8 bits en router y value), sin sobrescritura por capa. Las activaciones se mantienen en 16 bits en las proyecciones FFN y output, y en 8 bits en atención y router.

La compilación soporta tres modos de núcleo (`single`, `global4` y `global8`), seleccionables mediante `core_mode` en `config.json`, con tamaño de trozo de prefill de 128, 256 y 512 tokens respectivamente. `maxCoreDataLength` es de 256 y el runtime carga `maxCacheLength` de 16384. No hay información en la ficha sobre datos de entrenamiento, número de tokens o fases de alignment (RLHF/DPO); corresponde al entrenamiento publicado por Qwen para el modelo upstream.

## Capacidades

- Generación de texto conversacional y respuesta a instrucciones (pipeline declarado `text-generation`, etiqueta `conversational`).
- Razonamiento, matematicas y generación de código heredadas del Qwen2.5-1.5B-Instruct original, con las limitaciones propias de un modelo de 1,5B.
- Capacidad multilingüe del upstream (Qwen2.5 cubre decenas de idiomas), aunque los idiomas exactos de esta compilación no están documentados.
- Ejecución restringida a su stack específico: `transformers-mblt` 0.8.0 o `vllm-mblt`, sobre NPU aries-rc con runtime qb y driver compatibles.
- No se documentan tool calling, function calling, modo agentico, visión, audio ni decodificación especulativa en esta compilación.

## Casos de uso

- Despliegue en dispositivos de borde: la combinación de 4-8 bits y NPU aries-rc permite ejecutar un modelo conversacional de 1,5B en hardware con presupuesto energético reducido y sin GPU dedicada.
- Asistentes locales embebidos en producto: respuestas cortas en conversaciones de hasta 1024 tokens por secuencia, con caché de 16k tokens para mantener historial acumulado entre turnos.
- Clasificación y extracción de información offline: procesar lotes de una sola instancia sobre el NPU cuando la latencia está acotada por el dispositivo y no se requiere paralelismo.
- Prototipado de pipelines Mobilint: repositorio de referencia con `HF_RUNTIME_MANIFEST.json` y SHAs SHA-256 para validar la integración de `transformers-mblt` en un entorno de pruebas antes de pasar a producción.
- Razonamiento y generación de código de baja complejidad en herramientas internas, aprovechando los pesos cuantizados a 4 bits y el modo `global8` con prefill de 512 tokens para contextos cortos.
- Evaluación comparativa de cuantización: permite medir la degradación respecto al Qwen2.5-1.5B-Instruct original con el esquema de cuantización mixta (4/8 bits) del configurador de Mobilint.
- Pruebas de servicio con vLLM en NPU: la ruta `vllm-mblt` facilita exponer el modelo con la API compatible de vLLM cuando el hardware lo soporta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: NPU Mobilint aries-rc. No es ejecutable en GPU NVIDIA, CPU ni Apple Silicon con las dependencias declaradas.
- VRAM equivale al espacio de memoria del NPU: el artefacto `decoder.mxq` ocupa 1,25 GB y el conjunto del repo 2,2 GB. La documentación no cifra la huella de texto en el dispositivo.
- GPU recomendadas: no aplica; no hay rutas de despliegue sobre A100, H100 o RTX 4090 en la información disponible.
- Cabe en GPU de consumo: no aplica (no es una compilación para GPU).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `pip install transformers-mblt`; `vLLM` con `pip install transformers-mblt vllm-mblt`; siempre sobre runtime qb y driver compatibles con aries-rc.
- Configuración de ejecución: `batch size` 1, `maxSequenceLength` 1024, `maxCacheLength` 16384, `maxCoreDataLength` 256, tres `core_mode` disponibles (por defecto `global8`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / ejecucion | Licencia | Ejecutable en GPU |
|---|---|---|---|---|---|
| mobilint/Qwen2.5-1.5B-Instruct-aries-rc | 1,5B | 1024 (compilacion); cache 16k | 4/8 bits en pesos, compilado para NPU aries-rc | Apache-2.0 | No |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | BF16/FP16, transformers/SGLang/vLLM | Apache-2.0 | Si |
| Lorenzo et al., otras compilaciones cuantizadas de modelos 1,5B (p. ej. GGUF Q4) | 1,5B | segun build | GGUF 4 bits con llama.cpp/Ollama | segun upstream | Si |

Cuando la tarea admite GPU o CPU, el modelo upstream `Qwen/Qwen2.5-1.5B-Instruct` conserva la ventana completa de 32.768 tokens y las herramientas de despliegue estándar; esta compilación la reduce a 1024 tokens por secuencia y a `batch size` 1 a cambio de ejecutarse en el NPU. Otras compilaciones cuantizadas de Qwen2.5-1.5B (GGUF Q4) no son directamente comparables por esquema de cuantización ni por sustrato de ejecución; no hay datos de rendimiento publicados de esta build para fijar el ranking.

## Limitaciones y advertencias

- Ejecución exclusiva en NPU aries-rc con runtime qb y driver compatibles; `pip install transformers-mblt` es imprescindible y `trust_remote_code=True` carga código propietario (`proxy_qwen2.py`).
- Contexto efectivo reducido a 1024 tokens por secuencia frente a los 32.768 del modelo original; cualquier tarea que requiera ventanas largas de instrucción verá truncamiento.
- `batch size` 1 en el runtime: sin paralelismo de peticiones por lotes a nivel de modelo.
- Cuantización de pesos a 4 bits en las proyecciones principales (incluida `head` y `output`): la calidad de generación puede degradarse respecto al upstream BF16, y no hay benchmarks publicados que cuantifiquen el impacto.
- Licencia Apache-2.0 heredada del upstream, sin derechos adicionales concedidos por Mobilint; las restricciones aplicables son las del modelo Qwen2.5 original.
- Riesgo de alucinación propio de un modelo de 1,5B cuantizado; no se recomienda para tareas de alta precisión sin verificación externa.
- Idiomas soportados no documentados en esta compilación mas allá de lo que cubra el upstream; conviene validar el rendimiento en castellano antes de producción.
- El repositorio se publicó el 2026-12-26 con 0 descargas y 0 likes: no hay evidencia pública de uso o validación por terceros.
- Los nombres de proyección del esquema de cuantización (`router`, `value` en 8 bits) no indican que el modelo sea MoE; el checkpoint base es denso.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/Qwen2.5-1.5B-Instruct-aries-rc
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Commit del checkpoint base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/tree/989aa7980e4cf806f80c7fef2b1adb7bc71aa306
- Licencia upstream: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
