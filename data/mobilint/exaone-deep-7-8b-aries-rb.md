# mobilint/EXAONE-Deep-7.8B-aries-rb

## Resumen

EXAONE-Deep-7.8B-aries-rb es una compilación del modelo de razonamiento EXAONE-Deep-7.8B de LG AI Research, adaptada por Mobilint para ejecutarse sobre su acelerador NPU aries-rb. No se trata de un modelo nuevo ni de un ajuste fino: es el mismo checkpoint upstream (`LGAI-EXAONE/EXAONE-Deep-7.8B`, revisión `8a120673`) recompilado y cuantizado con el runtime propio de Mobilint (`transformers-mblt 0.8.0` y `vllm-mblt 0.11.0`), pensado para despliegue en hardware de borde de la compañía.

La relevancia práctica es acotada: el artefacto solo tiene sentido si se va a servir en un NPU aries-rb. Frente al checkpoint original en precisión completa, la versión compilada reduce el peso de inferencia a unos 4,03 GB (`decoder.mxq`) con cuantización mixta de 4 y 8 bits, y conserva un 96,82 % de precisión en `mmlu_validation` (0,5173 frente a 0,5343 del modelo en coma flotante).

El modelo base es un transformer de 7.800 millones de parámetros con modo de razonamiento (etiquetas think en la salida), orientado a generación de texto conversacional. La compilación impone límites estrictos de secuencia (1024 tokens de entrada) y de caché (16.384), lo que condiciona los casos de uso realistas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (EXAONE-Deep 7.8B), compilado para NPU aries-rb |
| Parámetros totales | 7.800 millones (denominación upstream); el repo declara 419.430.400 parámetros en `model.safetensors` como componente del runtime |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | `maxSequenceLength` 1024 en entrada; `maxCacheLength` 16.384; longitudes de caché de prefill 4096, 8192 y 12288 |
| Tipos de cuantización | Mixta por proyección: 4 bits en `ffn.down`, `ffn.gate`, `ffn.up`, `head`, `key`, `output`, `query`; 8 bits en `router` y `value`; activaciones a 16 bits o 8 bits según proyección |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | EXAONE AI Model License Agreement 1.1 - NC (uso no comercial) |
| Formato de pesos | `decoder.mxq` (formato de runtime Mobilint, 4,03 GB) y `model.safetensors` (1,68 GB), más `tokenizer.json`, `vocab.json` y `merges.txt` |

Configuración específica del despliegue NPU:

| Parámetro | Valor |
|---|---|
| Dispositivo objetivo | `aries-rb` |
| Esquema de inferencia | `all` |
| Tamaño de lote en runtime | 1 |
| Modos de núcleo | `single`, `global4`, `global8` (por defecto `global8`) |
| Fragmento de prefill por modo | `single`: 128; `global4`: 256; `global8`: 512 |
| `maxCoreDataLength` | 256 |
| Celda de despliegue | `llm-s1024-c16k-cut3-all` |
| Versiones de runtime | `transformers-mblt==0.8.0`, `vllm-mblt==0.11.0` |

## Arquitectura y entrenamiento

El modelo subyacente es el EXAONE-Deep-7.8B de LG AI Research, un transformer causal de 7.800 millones de parámetros con un modo de razonamiento explícito que emite etiquetas think antes de responder. La información proporcionada no detalla la composición del dataset de preentrenamiento, el número de tokens vistos, ni si hubo fases de RLHF o DPO; todos esos datos constan como no disponibles.

Esta variante concreta no entrena nada nuevo: aplica un proceso de compilación y cuantización post-entrenamiento para el acelarador aries-rb de Mobilint. El proceso usa un dataset de calibración propio (`mobilint/EXAONE-Deep-7.8B_CalibrationDataset`, revisión `78747be341f7`), una variante de compilación `llm-s1024-c16k-cut3-all` y la ejecución `20261219T051038Z-cad0ca47`.

Detalles técnicos relevantes del artefacto: la cuantización es heterogénea por proyección sin anulaciones por capa (los `router` y `value` mantienen 8 bits mientras el resto de proyecciones de atención y FFN bajan a 4 bits, lo que sugiere que se protegieron los módulos más sensibles). Además, la celda de despliegue y la celda batch (`llm-b16-s1024-c4k-cut3-global8`) están compiladas desde el mismo NDE y producen salidas bit a bit idénticas, de modo que comparten la puntuación de evaluación. El repositorio incluye `proxy_exaone.py`, un módulo de código propio que requiere `trust_remote_code=True`.

## Capacidades

- Generación de texto conversacional multi-turno, el `pipeline_tag` declarado.
- Razonamiento con modo «thinking» mediante etiquetas think emitidas antes de la respuesta final.
- Capacidad multilingüe inherente al modelo upstream (EXAONE cubre coreano e inglés principalmente), aunque la información de idiomas del repositorio figura como no disponible.
- Inferencia en NPU de borde con soporte de prefill fragmentado y caché de hasta 16.384 posiciones.
- No hay evidencia en la información proporcionada de soporte de vision, audio, tool calling ni function calling en esta compilación.

## Casos de uso

- Asistente conversacional en dispositivo de borde: el modelo cabe en unos 4 GB en formato `decoder.mxq`, lo que permite levantar un chatbot local sobre un NPU aries-rb sin GPU dedicada, con conversaciones de hasta 1024 tokens por turno.
- Razonamiento en entornos aislados o sin conectividad: la compilación para NPU permite desplegar el modelo en equipos donde no hay acceso a la nube ni a GPUs de datacenter.
- Generación de respuestas con trazabilidad de razonamiento: el modo de etiquetas think permite mostrar el razonamiento intermedio en aplicaciones de asistencia técnica donde interesa auditar cómo se llegó a la respuesta.
- Evaluación y bancos de pruebas de hardware IA: el repositorio publica una tabla de retención comparando NPU frente a float (96,82 % en MMLU), útil como referencia para validar la fidelidad numérica de un pipeline de cuantización en producción.
- Procesamiento por lotes de baja latencia en servidor NPU: vLLM-mblt está soportado y la celda batch `llm-b16-s1024-c4k-cut3-global8` ofrece salidas idénticas a la celda de despliegue, apropiada para servicios de escritorio o embedded con varios usuarios.
- Prototipado académico o de investigación con licencia no comercial: al heredar la licencia EXAONE NC, es adecuado para experimentos, tesis o demos internas, pero no para productos comerciales.

## Benchmarks y rendimiento

La model card solo publica un resultado, medido sobre el conjunto completo `mmlu_validation/validation/all-1531` con protocolo 5-shot accuracy@1 y la misma selección de muestras que el modelo en coma flotante:

| Benchmark | Protocolo | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | 1531 | Acc | 0,5173 | 0,5343 | 96,82 % |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU-Pro, etc.) en la información disponible, ni comparativas con modelos de la misma categoría.

## Requisitos de hardware

- VRAM/peso en runtime: el fichero principal `decoder.mxq` ocupa 4,03 GB (4.027.041.148 bytes). El `model.safetensors` añadido ocupa 1,68 GB, con un tamaño total del repositorio de 67,4 GB (probablemente por histórico de revisiones).
- Hardware objetivo: NPU Mobilint aries-rb, con modos `single`, `global4` y `global8`; este artefacto no está pensado para GPU NVIDIA ni para CPU convencional.
- GPU de consumo: no aplica; el modelo está compilado para el NPU, no para tarjetas RTX 4090 u otras GPUs. El checkpoint upstream `LGAI-EXAONE/EXAONE-Deep-7.8B` sería el punto de partida para servir el modelo en GPU.
- Despliegue: `vllm-mblt==0.11.0` y `transformers-mblt==0.8.0`. No hay soporte conocido de llama.cpp, Ollama ni TGI en esta compilación.
- Latencia y throughput: no disponibles; la información solo indica `Runtime batch size: 1` en despliegue y una celda batch separada (`llm-b16-...`) para lotes de 16, sin cifras de tokens por segundo.
- Límites de contexto: 1024 tokens de entrada y 16.384 de caché; cualquier caso de uso con prompts largos queda fuera de esta compilación.

## Comparativa con modelos similares

La información proporcionada no incluye datos de modelos comparables (no hay resultados de EXAONE-Deep-7.8B en otros formatos ni de mistral, Llama u otros de tamaño similar en el material disponible). No disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/EXAONE-Deep-7.8B-aries-rb | 7.8B (compilado NPU) | 1024 entrada / 16.384 caché | MMLU 5-shot: 0,5173 (NPU) | EXAONE NC | NPU aries-rb |
| LGAI-EXAONE/EXAONE-Deep-7.8B | 7.8B | No disponible | MMLU 5-shot: 0,5343 (float, mismo set) | EXAONE NC | GPU/CPU (transformers) |
| Alternativas de 7-8B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no comercial: hereda la EXAONE AI Model License Agreement 1.1 - NC. Queda prohibido el uso comercial sin acuerdo aparte con LG AI Research; el repositorio no añade derechos nuevos.
- Compilación cerrada a aries-rb: el modelo solo funciona con el runtime de Mobilint (`transformers-mblt`, `vllm-mblt`) y el NPU aries-rb; no se puede ejecutar en GPUs estándar ni con herramientas como llama.cpp u Ollama.
- Código propio: `proxy_exaone.py` y el `custom_code` obligan a usar `trust_remote_code=True`, lo que implica ejecutar código del autor.
- Contexto muy limitado: `maxSequenceLength` 1024 tokens en entrada, incompatible con casos de uso de contexto largo, RAG pesado o resúmenes de documentos extensos.
- Tamaño del repo: 67,4 GB en el Hub para un artefacto cuyo peso efectivo es de ~4 GB, lo que complica el clonado y el despliegue rápido en disco.
- Riesgo de alucinación: es un modelo generativo convencional; no hay documentación en la información disponible sobre mitigaciones, filtros de seguridad ni tasas de alucinación.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Idiomas: no confirmados para esta compilación; se recomienda verificar el comportamiento en castellano antes de usarla en producción.
- Uso de «thinking»: el modelo está diseñado para emitir etiquetas think; el consumidor debe gestionar correctamente el parseo de la respuesta para no exponer el razonamiento interno al usuario final si no procede.
- Sin garantías de soporte: el artefacto tiene 506 descargas y 0 likes en el Hub en la fecha de creación; es un despliegue de fabricante, no un proyecto comunitario consolidado.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/EXAONE-Deep-7.8B-aries-rb
- Modelo base (LG AI Research): https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-7.8B
- Revisión concreta del modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-7.8B/blob/8a120673fc7309b55be2175a2e61f9a0839e4f61
- Licencia EXAONE (1.1 - NC): https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-7.8B/blob/8a120673fc7309b55be2175a2e61f9a0839e4f61/LICENSE
- Dataset de calibración: https://huggingface.co/datasets/mobilint/EXAONE-Deep-7.8B_CalibrationDataset/tree/78747be341f729725260d63d39b3683bc7de205e
- Paper o blog del fabricante: no disponible
- Repositorio de código o demo: no disponible
