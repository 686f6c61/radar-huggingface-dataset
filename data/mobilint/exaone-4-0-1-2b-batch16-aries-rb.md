# mobilint/EXAONE-4.0-1.2B-Batch16-aries-rb

## Resumen

EXAONE-4.0-1.2B-Batch16-aries-rb es una compilación del modelo EXAONE-4.0-1.2B de LG AI Research preparada por Mobilint para ejecutarse sobre la NPU aries-rb. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: pesos cuantizados a 8 bits, grafo compilado y manifiesto de runtime para el ecosistema `transformers-mblt` y `vllm-mblt`. El repositorio conserva el tokenizador, la plantilla de chat y la licencia del modelo original, y añade archivos específicos del acelerador (`decoder.mxq`) junto a un `model.safetensors` de 419 MB.

El modelo es un transformer causal de 1,2 mil millones de parámetros orientado a generación de texto conversacional, con soporte declarado para inglés, coreano y español. Resulta relevante porque demuestra cómo un modelo de lenguaje abierto se puede empaquetar para inferencia en hardware propio de un fabricante de NPUs, con compilación por proyectores (query, key, value, output, FFN y router) y un esquema de cuantización `w8-b16` descrito en detalle en la model card.

La información pública es limitada: el autor documenta el proceso de compilación y una única medición de precisión (MMLU validación), pero no publica detalles de entrenamiento ni de capacidades adicionales. El modelo está bajo la EXAONE AI Model License Agreement 1.2 - NC, que restringe el uso comercial.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con router por capa (modos de core mixtos); arquitectura concreta del upstream no disponible |
| Parámetros totales | 209.715.200 (metadatos de pesos del Hub; el modelo base se llama 1.2B) |
| Parámetros activos | no disponible (no se declara MoE) |
| Longitud de contexto | `maxSequenceLength` 1024, `maxCacheLength` 4096; longitudes de prefill [1024, 2048, 3072] |
| Tipos de cuantización | Pesos 8 bits, activaciones 16 bits para `ffn.down`, `ffn.gate`, `ffn.up` y `output`; 8 bits/8 bits para `head`, `key`, `query`, `router` y `value`. Sin overrides por capa. Variante `w8-b16-s1024-c4k-cut3-global8` |
| Idiomas soportados | en, ko, es |
| Licencia | EXAONE AI Model License Agreement 1.2 - NC (id `other`, `license_name: exaone`) |
| Formato de pesos | `model.safetensors` (419.430.536 bytes) y `decoder.mxq` (1.398.451.291 bytes) para la NPU aries-rb |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura interna del modelo base ni su proceso de entrenamiento; se limita a identificar el checkpoint upstream (`LGAI-EXAONE/EXAONE-4.0-1.2B@3abf2810673c7c0778df64a73c2d52eab32d91c4`). Lo que sí se documenta es la configuración de compilación para la NPU aries-rb: `core_mode` en `auto` (las capas corren en modos de core distintos), `global8` como esquema de inferencia, tamaño de chunk de prefill de 256 tokens por modo de core, y batch de runtime de 16. No hay información sobre número de tokens de entrenamiento, composición del dataset,RLHF, DPO ni innovaciones de atención.

La única evidencia de proceso de calibración es la existencia de `mobilint/EXAONE-4.0-1.2B_CalibrationDataset` en el Hub, referenciado con un commit fijo, lo que indica que la cuantización a 8 bits se ajustó con un conjunto de calibración específico. La compilación se ejecutó con la run `20261219T101222Z-f0a85c11` y se evaluó con `transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0. El repositorio incluye `proxy_exaone4.py` (código personalizado) y `HF_RUNTIME_MANIFEST.json`, con SHA-256 publicado para todos los archivos.

## Capacidades

- Generación de texto conversacional en inglés, coreano y español, con plantilla de chat (`chat_template.jinja`).
- Ejecución por lotes: el runtime está configurado con batch size 16, pensado para servir peticiones concurrentes.
- Procesamiento de secuencias de hasta 1024 tokens de entrada con caché de hasta 4096 tokens.
- Integración con `transformers` mediante `trust_remote_code` y con vLLM a través de `vllm-mblt`.
- Cuantización fija por proyector declarada en la model card; no se ofrecen variantes alternativas en este repositorio.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso extendido, visión, audio ni modo thinking. Cualquier capacidad de ese tipo procedería del modelo base, pero no se detalla en esta ficha.

## Casos de uso

- Atención al cliente en inglés, coreano o español en la NPU aries-rb: con una ventana de entrada de 1024 tokens y caché de 4096, el modelo puede gestionar conversaciones multi-turno cortas o de longitud media con la plantilla de chat incluida, ejecutando lotes de hasta 16 peticiones.
- Servicio de chat de bajo coste en hardware edge o embebido con la NPU aries-rb: la compilación `w8-b16` reduce el peso a 8 bits por proyector, lo que hace viable el despliegue en dispositivos con memoria y potencia limitadas.
- Clasificación y resumen de mensajes en coreano para aplicaciones locales: el soporte de `ko` declarado en los metadatos permite tareas de atribución de texto y resumen sin exponer los datos a una nube.
- Integración en pipelines de texto mediante vLLM: la evaluación se ejecutó con `vllm-mblt` 0.11.0, lo que indica un camino de servicio compatible con el paradigma de servidor de vLLM, útil para peticiones concurrentes con el batch de 16 configurado.
- Evaluación comparativa de precisión tras cuantización: el repositorio aporta una medición de MMLU con retención de 94,25 % frente al modelo en coma flotante, lo que lo convierte en una base para analizar la pérdida de precisión del paso a 8 bits.
- Pruebas de integración de `transformers-mblt`: como repositorio de referencia con manifiesto de runtime, SHA-256 de todos los archivos y dependencias versionadas, sirve para validar instalaciones de `transformers-mblt` y `vllm-mblt` en entornos de desarrollo antes de pasar a modelos de mayor tamaño.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de MMLU sobre el conjunto completo de validación, comparando NPU frente a coma flotante con el mismo protocolo y selección de muestras:

| Benchmark | Protocolo | Conjunto de evaluación | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0.3534 | 0.3749 | 94.25 % |

No se han publicado en la información disponible resultados de otros benchmarks (HumanEval, GSM8K, etc.) ni comparativas con modelos de la misma categoría.

## Requisitos de hardware

- Hardware destino: NPU aries-rb de Mobilint. Este repositorio está compilado para `tf_device: aries-rb` con `inference_scheme: global8`; no es un checkpoint genérico para CUDA.
- Tamaño en disco: 3,4 GB de repositorio; `decoder.mxq` ocupa 1,4 GB y `model.safetensors` 419 MB, además del tokenizador (≈7,9 MB en `tokenizer.json`).
- VRAM equivalente: no disponible. No se declara consumo de memoria para GPU; la ejecución está pensada para el runtime de la NPU aries-rb.
- Batch de runtime: 16, con tamaño de chunk de prefill de 256 tokens por modo de core.
- GPU recomendadas: no disponible. Para ejecutar el modelo base en GPU habría que usar el repositorio upstream `LGAI-EXAONE/EXAONE-4.0-1.2B`, cuyos requisitos no se documentan aquí.
- Opciones de despliegue documentadas: `transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXAONE-4.0-1.2B-Batch16-aries-rb | 209,7 M en pesos publicados | 1024 entrada / 4096 caché | MMLU validación 0,3534 en NPU (94,25 % de retención frente a float 0,3749) | EXAONE 1.2 - NC | Hugging Face, compilado para NPU aries-rb |
| LGAI-EXAONE/EXAONE-4.0-1.2B | ≈1,2 B | no disponible | no disponible en esta ficha | EXAONE 1.2 - NC | Hugging Face, upstream |
| Otros modelos de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos de otros modelos comparables del mismo tamaño o de la misma tarea en la información disponible, por lo que solo se contrasta con su propio modelo base.

## Limitaciones y advertencias

- Licencia no comercial: EXAONE AI Model License Agreement 1.2 - NC. El repositorio mantiene la licencia y atribución upstream y no concede derechos adicionales; el uso comercial requiere permisos que no se detallan aquí.
- Dependencia de hardware: solo se admiten los modos de core y el esquema `global8` de la compilación; no está garantizado el funcionamiento con otros backends ni con CUDA sin usar el checkpoint upstream.
- Código personalizado: requiere `trust_remote_code=True` y los paquetes `transformers-mblt` y `vllm-mblt`, lo que implica revisar el código antes de ejecutarlo en producción.
- Ventana de contexto efectiva limitada a 1024 tokens de entrada y 4096 de caché; tareas que exijan contextos más largos quedan fuera de este paquete.
- Precisión moderada: MMLU de 0,3534 en NPU (5-shot), con una caída del 5,75 % respecto al modelo en coma flotante; la cuantización a 8 bits reduce la precisión frente a float.
- Riesgo de alucinación no cuantificado en la información disponible; no se publican estudios de sesgo ni evaluaciones de seguridad.
- No se documentan capacidades de razonamiento extendido ni de tool calling, por lo que no conviene asumir que existan en este paquete.
- Solo se evalúan los idiomas declarados (en, ko, es) y no hay datos de evaluación por idioma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/EXAONE-4.0-1.2B-Batch16-aries-rb
- Modelo base upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-1.2B
- Checkpoint fijado: https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-1.2B/tree/3abf2810673c7c0778df64a73c2d52eab32d91c4
- Licencia: https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-1.2B/blob/3abf2810673c7c0778df64a73c2d52eab32d91c4/LICENSE
- Dataset de calibración: https://huggingface.co/datasets/mobilint/EXAONE-4.0-1.2B_CalibrationDataset/tree/33fbee691ee9eecbac320fd8ca7db6079eca45ca
