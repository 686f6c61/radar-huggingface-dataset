# mobilint/EXAONE-3.5-7.8B-Instruct-aries-rb

## Resumen

EXAONE-3.5-7.8B-Instruct-aries-rb es una compilación cuantizada del modelo EXAONE-3.5-7.8B-Instruct de LG AI Research, preparada por Mobilint para su acelerador NPU aries-rb. El repositorio no contiene los pesos originales en precisión completa, sino un artefacto compilado (`decoder.mxq`) junto con los ficheros que el runtime de Mobilint carga en tiempo de ejecución, más un `model.safetensors` de aproximadamente 1,68 GB y un tokenizador BPE compatible con el modelo base.

El modelo resuelve el problema de desplegar un LLM conversacional de 7.800 millones de parámetros sobre hardware NPU propietario con requisitos de memoria mucho más bajos que la inferencia en coma flotante. La compilación fija una longitud máxima de secuencia de 1.024 tokens y una caché de contexto de 16.384 tokens, con pesos mayoritariamente a 4 bits y activaciones entre 8 y 16 bits según la proyección.

Su relevancia radica en que demuestra la ruta de cuantización y compilación de mobilint para el catálogo de modelos de LG AI, manteniendo un 95,48 % de retención de precisión en MMLU (5-shot) respecto al modelo en coma flotante, lo que lo hace apto para despliegues en borde o entornos con NPUs dedicadas donde no es viable ejecutar el modelo original en FP16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decodificador; artefacto compilado para NPU aries-rb (variante `llm-s1024-c16k-cut3-all`) |
| Parámetros totales | 7.800 millones (según el modelo base EXAONE-3.5-7.8B-Instruct); 419.430.400 parámetros reportados en los metadatos del Hub para el checkpoint cuantizado |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | `maxSequenceLength`: 1.024; `maxCacheLength`: 16.384; longitudes de caché de prefill: 4.096, 8.192, 12.288 |
| Tipos de cuantización | Pesos a 4 bits (ffn.down, ffn.gate, ffn.up, output, head, key, query) y 8 bits (router, value); activaciones a 16 bits (ffn, output) y 8 bits (head, key, query, router, value); sin anulaciones por capa |
| Idiomas soportados | Inglés (en) y coreano (ko) |
| Licencia | EXAONE AI Model License Agreement 1.1 - NC (`other`) |
| Formato de pesos | safetensors (`model.safetensors`, 1.677.721.728 bytes) y `decoder.mxq` (4.027.091.604 bytes) |

Otros datos del repositorio: tamaño total 53,0 GB (incluye artefactos de compilación y runtime), biblioteca `transformers` con `custom_code`, tamaño de lote en tiempo de ejecución 1, anchura máxima de datos por core 256, modos de core `single`, `global4` y `global8` (por defecto `global8`), y tamaños de chunk de prefill por modo: `single` 128, `global4` 256, `global8` 512.

## Arquitectura y entrenamiento

El modelo base es EXAONE-3.5-7.8B-Instruct, un transformer decodificador de 7.800 millones de parámetros desarrollado por LG AI Research. Sobre ese checkpoint, Mobilint aplica un proceso de cuantización post-entrenamiento guiada por calibración (usando el dataset `mobilint/EXAONE-3.5-7.8B-Instruct_CalibrationDataset`) y compilación hacia su NPU aries-rb, fijando los anchos de bit por proyección descritos en la tabla anterior. El checkpoint compilado se generó con el run `20261219T050657Z-514145e4` y se ha evaluado con `transformers-mblt 0.8.0` y `vllm-mblt 0.11.0`.

La compilación soporta tres modos de ejecución (`single`, `global4`, `global8`) que ajustan el tamaño de chunk de prefill y el número de cores; el modo por defecto es `global8`. Dos celdas de compilación, la de este repositorio y la de lote, generan salidas bit-exactas a partir del mismo grafo NDE. No se han publicado detalles sobre innovaciones de entrenamiento adicionales (RLHF, DPO, decodificación especulativa) en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés y coreano, con plantilla de prompt de tipo instructivo.
- Razonamiento de múltiples pasos limitado por la ventana de secuencia de 1.024 tokens en el despliegue compilado (caché de 16.384 tokens).
- Uso en pipelines con `transformers` (con `trust_remote_code=True` y el paquete `transformers-mblt`) y con vLLM mediante `vllm-mblt`.
- Ejecución acelerada sobre NPU aries-rb con cuantización mixta de 4/8 bits en pesos y 8/16 bits en activaciones.
- Inferencia con tamaño de lote 1 en el runtime del repositorio (`Runtime batch size: 1`).
- Soporte de tool calling, function calling y visión: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en dispositivos de borde con NPU aries-rb: el modelo ejecuta turnos en inglés o coreano con una ventana efectiva de 1.024 tokens y caché de 16.384, apto para diálogos cortos donde no cabe un modelo en FP16.
- Clasificación y resumen de texto en pipelines de servidor con NPU dedicadas: la cuantización a 4 bits reduce la huella de pesos a unos pocos GB (el `decoder.mxq` ocupa 4,03 GB y el safetensors 1,68 GB), permitiendo desplegar en memoria limitada.
- Evaluación de calidad en entornos de investigación interna: el modelo mantiene un 95,48 % de retención en MMLU (5-shot) frente al modelo en coma flotante, útil para validar degradación por cuantización antes de producción.
- Inferencia integrada con vLLM: mediante `vllm-mblt` se puede servir como endpoint compatible con la API de vLLM para aplicaciones ya construidas sobre ese ecosistema.
- Prototipado de aplicaciones multilingües en inglés y coreano en equipos con NPU aries-rb, donde no se dispone de GPU A100/H100.
- Despliegues embebidos con requisitos estrictos de latencia y memoria donde no se puede ejecutar el modelo original de 7.800 millones de parámetros en FP16.

## Benchmarks y rendimiento

Datos publicados en la model card (protocolo completo, mismos conjuntos y muestreo que el modelo en coma flotante):

| Benchmark | Protocolo | Conjunto | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0,6212 | 0,6506 | 95,48 % |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb; el runtime del repositorio está compilado para esa plataforma con modos `single`, `global4` y `global8`.
- Memoria estimada: el `decoder.mxq` ocupa 4,03 GB y el `model.safetensors` 1,68 GB; el repositorio completo pesa 53,0 GB.
- GPU consumer (RTX 4090, etc.): no disponible la compatibilidad; el artefacto está compilado para NPU aries-rb y no se documenta ejecución en GPU.
- GPU de datacenter (A100, H100): no disponible para este artefacto compilado.
- Despliegue: `transformers-mblt` (transformers 0.8.0) y `vllm-mblt` (vLLM 0.11.0); no se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el runtime fija tamaño de lote 1 en el repositorio, con una celda de lote separada (`llm-b16-s1024-c4k-cut3-global8`) para evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (MMLU 5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXAONE-3.5-7.8B-Instruct-aries-rb (este) | 7,8 B (4/8 bits compilado) | 1.024 secuencia / 16.384 caché | 0,6212 (NPU), 0,6506 (float) | EXAONE 1.1 NC | Hugging Face (`mobilint`) |
| LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct (base) | 7,8 B | no disponible en esta información | 0,6506 (referencia float) | EXAONE 1.1 NC | Hugging Face (`LGAI-EXAONE`) |
| Otras variantes cuantizadas de EXAONE-3.5 | no disponible | no disponible | no disponible | EXAONE 1.1 NC | no disponible |

No se dispone de datos suficientes para comparar con modelos de otros proveedores del mismo tamaño o tarea en la información proporcionada.

## Limitaciones y advertencias

- Licencia EXAONE AI Model License Agreement 1.1 - NC: uso no comercial; para uso comercial es necesario revisar los términos del acuerdo upstream. El repositorio no otorga derechos adicionales.
- Solo soporta inglés y coreano; el rendimiento en castellano no está documentado.
- La ventana de secuencia compilada es de 1.024 tokens, aunque la caché admita 16.384; las tareas de contexto largo quedan limitadas en este despliegue.
- La cuantización a 4/8 bits introduce una pérdida de precisión medible: 95,48 % de retención en MMLU frente al modelo en coma flotante.
- Hardware propietario: el artefacto está compilado para NPU aries-rb y requiere `transformers-mblt` y `vllm-mblt`, con `trust_remote_code=True`, lo que implica ejecutar código remoto del repositorio.
- El runtime del repositorio fija tamaño de lote 1; para inferencia por lotes se requiere la celda de compilación específica (`llm-b16-s1024-c4k-cut3-global8`).
- Riesgo de alucinación y sesgos heredados del modelo base EXAONE-3.5-7.8B-Instruct: no se documentan evaluaciones de seguridad o sesgo específicas para esta compilación.
- Tamaño del repositorio (53,0 GB) puede dificultar la descarga y el almacenamiento en entornos con disco limitado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mobilint/EXAONE-3.5-7.8B-Instruct-aries-rb
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct
- Checkpoint fijado del modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct/commit/553ea250b9a5317231459279d5847d6cf955b9aa
- Licencia EXAONE 1.1: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct/blob/553ea250b9a5317231459279d5847d6cf955b9aa/LICENSE
- Dataset de calibración: https://huggingface.co/datasets/mobilint/EXAONE-3.5-7.8B-Instruct_CalibrationDataset/tree/8f27f137849651f71690e9b87c3c4fbbe7792034
