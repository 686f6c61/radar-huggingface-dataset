# mobilint/HyperCLOVAX-SEED-Text-Instruct-0.5B-Batch16-aries-rb

## Resumen

HyperCLOVAX-SEED-Text-Instruct-0.5B-Batch16-aries-rb es una compilación específica del modelo HyperCLOVAX-SEED-Text-Instruct-0.5B de Naver Cloud para la NPU Mobilint aries-rb. No se trata de un modelo entrenado desde cero, sino de una conversión cuantizada a 8 bits con activaciones de 8 y 16 bits, optimizada para inferencia con batch de 16 en hardware dedicado. El repositorio incluye tanto los pesos en safetensors (452,9 MB) como el artefacto compilado `decoder.mxq` (679,5 MB) que consume el runtime de Mobilint.

El modelo resuelve el despliegue del modelo base de 0,5B en aceleradores de bajo consumo, manteniendo una precisión cercana al modelo en coma flotante: en MMLU validation (5-shot) obtiene 0,5036 frente a 0,5075 del modelo float, una retención del 99,23%. La relevancia práctica radica en que permite ejecutar un modelo conversacional de 113 millones de parámetros sobre una NPU con ventana de secuencia de 1024 tokens y caché de hasta 4096, con soporte de lote de 16 peticiones simultáneas.

Es importante resaltar que este repositorio no puede ejecutarse con `transformers` estándar: requiere `transformers-mblt` y `vllm-mblt` (versiones `0.8.0` y `0.11.0`), y el registro de compilación identifica la variante `w8-b16-s1024-c4k-cut3-global8` del run `20261219T084435Z-0c6f0dd3`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (configuración `mobilint-llama`, derivada de HyperCLOVAX-SEED-Text-Instruct-0.5B); capas en modos de core mixtos, con esquema de inferencia `global8` |
| Parametros totales | 113.246.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | maxSequenceLength 1024; maxCacheLength 4096 (longitudes de caché de prefill: 1024, 2048, 3072); maxCoreDataLength 256 |
| Tipos de cuantizacion | Pesos W8 en todas las proyecciones (ffn.down, ffn.gate, ffn.up, head, key, output, query, router, value); activaciones 16 bits en ffn.down, ffn.gate, ffn.up y output, y 8 bits en head, key, query, router y value |
| Idiomas soportados | no disponibles |
| Licencia | `other` — HyperCLOVA X SEED Model License Agreement (identificador `hyperclovax-seed`) |
| Formato de pesos | safetensors (`model.safetensors`, 452.984.968 bytes) y artefacto compilado para NPU `decoder.mxq` (679.473.891 bytes) |

Datos adicionales de despliegue: dispositivo objetivo `aries-rb`, tamaño de lote de runtime 16, `core_mode` `auto`, chunk de prefill por modo de core `{"auto": 256}`.

## Arquitectura y entrenamiento

El repositorio no describe el entrenamiento del modelo base, ya que es una cuantización y compilación del checkpoint `naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-0.5B` en el commit `3da5046fb0195d14f2497de198136987d35fd644`. La arquitectura es un transformer causal con cabecera de lenguaje y configuración declarada como `mobilint-llama`; las capas se ejecutan en modos de core mixtos en la NPU. La cuantización W8/W8-W16 se calibró con el dataset `mobilint/HyperCLOVAX-SEED-Text-Instruct-0.5B_CalibrationDataset` (commit `276212ab44fd17711b3592749257cd75d7734701`).

No hay información sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO, etc.) ni innovaciones como decodificación especulativa o atención lineal más allá de lo que define la cuantización y la compilación. Los únicos ficheros del checkpoint upstream que Mobilint ha modificado son `config.json`, `generation_config.json` y `tokenizer_config.json`.

## Capacidades

- Generación de texto y uso conversacional (campo `pipeline_tag: text-generation`, etiqueta `conversational`).
- Instrucciones: el checkpoint deriva de la variante `Instruct` del modelo base.
- Ejecución por lotes de hasta 16 secuencias simultáneas en la NPU `aries-rb`.
- Gestión de caché de prefill en 1024, 2048 y 3072 posiciones, con `maxSequenceLength` 1024 y `maxCacheLength` 4096.
- Integración con `transformers` mediante `trust_remote_code=True` y con vLLM a través de `vllm-mblt`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Visión, audio u otras modalidades: no disponibles.
- Modo extensión (thinking): no disponible.

## Casos de uso

- Despliegue en borde sobre NPU Mobilint aries-rb: este repositorio es directamente ejecutable en ese acelerador con el artefacto `decoder.mxq` y el runtime `transformers-mblt` o `vllm-mblt`. Es el caso de uso principal y el único claramente respaldado por los datos de compilación.
- Servicio conversacional de alto rendimiento en hardware de bajo consumo: con lote de 16 y ventana de 1024 tokens, adecuado para asistentes embebidos con respuestas cortas y contexto controlado.
- Evaluación comparativa de degradación por cuantización: la tabla de evaluación oficial (MMLU validation 5-shot, 1531 muestras, retención 99,23%) permite usar el modelo como referencia para medir el impacto de W8/W8-W16 frente al checkpoint en float.
- Prototipado de aplicaciones de generación de texto en entornos donde `transformers-mblt` y `vllm-mblt` ya estén desplegados; el modelo base de 0,5B facilita iteraciones rápidas antes de escalar a variantes mayores.
- Pipeline de inferencia por lotes para procesamiento de documentos cortos (clasificación, resumen, reescritura) cuando la salida cabe en 1024 tokens y se aprovecha el batching de 16.
- Validación de pipeline de despliegue NPU en producción: el repositorio incluye manifiesto de runtime (`HF_RUNTIME_MANIFEST.json`), hashes SHA-256 de todos los ficheros y política de licencia integrada, lo que simplifica la auditoría de artefactos antes del despliegue.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluación | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu_validation/mmlu-validation-5shot-accuracy@1 | mmlu_validation/validation/all-1531 | 1531 | Acc | 0,5036 | 0,5075 | 99,23 % |

La celda de evaluación coincide con la de despliegue de este repositorio (`w8-b16-s1024-c4k-cut3-global8`). Existen también las celdas no-batch (`w8-s1024-c8k-cut3-all`) y batch (`w8-b16-s1024-c4k-cut3-global8`), pero en la información disponible solo aparece el resultado de MMLU validation. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- NPU objetivo: Mobilint `aries-rb` (campo `Target device` del manifiesto de layout). No se proporciona información sobre ejecución en GPU.
- Huella de memoria en disco: repo de 1,1 GB; `model.safetensors` 452,9 MB y `decoder.mxq` 679,5 MB.
- VRAM/DPU estimada para inferencia: no disponible para GPU; en NPU `aries-rb` los datos de compilación fijan `maxSequenceLength` 1024, `maxCacheLength` 4096, `maxCoreDataLength` 256 y batch 16.
- GPU recomendadas: no aplica; el artefacto compilado está dirigido a la NPU `aries-rb`. El checkpoint original en float de 0,5B podría ejecutarse en GPUs consumer (RTX 3090/4090 y similares), pero ese dato no se documenta en esta ficha.
- Opciones de despliegue documentadas: `transformers` con `transformers-mblt==0.8.0`; vLLM con `transformers-mblt==0.8.0` y `vllm-mblt==0.11.0`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (solo se conoce el tamaño de lote de runtime 16).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Formato disponibilidad |
|---|---|---|---|---|---|
| HyperCLOVAX-SEED-Text-Instruct-0.5B (upstream, float) | 0,5B (misma base; el repo empaqueta 113.246.208) | no disponible en la información | MMLU validation 5-shot: 0,5075 | HyperCLOVA X SEED Model License Agreement | safetensors en HF (naver-hyperclovax) |
| Este repo (aries-rb, W8/W8-W16) | 113.246.208 | 1024 (seq) / 4096 (caché) | MMLU validation 5-shot: 0,5036 (retención 99,23%) | HyperCLOVA X SEED Model License Agreement | safetensors + `decoder.mxq` |
| Alternativas de 0,5B de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de otros modelos comparables en la búsqueda web proporcionada, por lo que no es posible una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Licencia: el checkpoint mantiene la HyperCLOVA X SEED Model License Agreement; el uso y la redistribución están sujetos a la Prohibited Use Policy de la sección 2.3 del LICENSE. No otorga derechos adicionales respecto al upstream.
- Portabilidad: el repositorio está compilado para la NPU `aries-rb`. El uso en otras plataformas requiere partir del checkpoint upstream en float y aplicar una cuantización propia; no se garantiza que el artefacto `decoder.mxq` funcione fuera de ese dispositivo.
- Dependencias de runtime: no es compatible con `transformers` estándar; hay que instalar `transformers-mblt==0.8.0` y cargar con `trust_remote_code=True`. Para vLLM, `vllm-mblt==0.11.0`.
- Límite de contexto: `maxSequenceLength` 1024 tokens y `maxCacheLength` 4096; las peticiones más largas deben ajustarse o trocearse. El lote de runtime está fijado a 16, lo que puede requerir reempaquetado de solicitudes aisladas.
- Reformateo de ficheros: Mobilint ha modificado `config.json`, `generation_config.json` y `tokenizer_config.json` respecto al upstream. No se detalla el alcance de los cambios, por lo que conviene auditar la configuración si se compara con el modelo float.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe, por lo que no debe asumirse cobertura más allá del inglés sin verificación.
- Sesgos y alucinación: no se documentan sesgos conocidos ni tasas de alucinación. Al tratarse de un modelo de 0,5B, es razonable esperar menor estabilidad factual que modelos mayores, pero este extremo no está medido en la información disponible.
- Evaluación: solo se presenta MMLU validation 5-shot (1531 muestras) sobre el conjunto completo. No hay evaluación de código, matemáticas ni tareas conversacionales, de modo que las conclusiones sobre capacidades concretas deben tomarse con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/HyperCLOVAX-SEED-Text-Instruct-0.5B-Batch16-aries-rb
- Modelo base (upstream): https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-0.5B
- Checkpoint exacto (commit pinned): https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-0.5B/tree/3da5046fb0195d14f2497de198136987d35fd644
- Dataset de calibración: https://huggingface.co/datasets/mobilint/HyperCLOVAX-SEED-Text-Instruct-0.5B_CalibrationDataset/tree/276212ab44fd17711b3592749257cd75d7734701
- Licencia: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-0.5B/blob/3da5046fb0195d14f2497de198136987d35fd644/LICENSE
