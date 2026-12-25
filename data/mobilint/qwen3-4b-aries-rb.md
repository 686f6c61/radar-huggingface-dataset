# mobilint/Qwen3-4B-aries-rb

## Resumen

Qwen3-4B for Mobilint aries-rb es una compilación del modelo Qwen3-4B de Qwen (Alibaba) para la NPU aries-rb de Mobilint, publicada por mobilint con licencia Apache 2.0. No es un modelo nuevo: es el checkpoint oficial `Qwen/Qwen3-4B@1cfa9a7208912126459214e8b04321603b3df60c` cuantizado y compilado con el pipeline de Mobilint, junto con los ficheros que carga su runtime propietario (`transformers-mblt` y `vllm-mblt`). Resuelve el problema de ejecutar un LLM de ~4.000 millones de parámetros sobre aceleradores NPU de Mobilint, con cuantización de pesos a 4 y 8 bits por proyección.

La variante compilada se identifica como `llm-s1024-c16k-cut3-all`, generada el 2026-12-19 (run `20261219T055617Z-fa12aec9`), evaluada con `transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0. La configuración de despliegue trabaja con `maxSequenceLength` de 1024 y una caché máxima de 16384, con modos de núcleo `single`, `global4` y `global8` precompilados. Es relevante para quienes despliegan en hardware de borde o aceleradores NPU de Mobilint, porque es la vía oficial para ejecutar Qwen3-4B en esa plataforma conservando una retención de precisión del 95,35% frente al modelo en punto flotante en MMLU.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (configuración de Qwen3-4B), compilado para NPU aries-rb |
| Parametros totales | 388.956.160 parámetros según metadatos de pesos completos del Hub; el upstream Qwen3-4B tiene ~4.000 millones de parámetros |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | `maxSequenceLength`: 1024; `maxCacheLength`: 16384; longitudes de caché de prefill: 4096, 8192 y 12288 |
| Tipos de cuantizacion | Pesos: 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query) y 8 bits (router, value). Activaciones: 16 bits (ffn.down, ffn.gate, ffn.up, output) y 8 bits (head, key, query, router, value). Sin sobreescritura de bits por capa |
| Idiomas soportados | No disponible en los metadatos del repositorio |
| Licencia | Apache 2.0 (se mantiene la del upstream y no se conceden derechos adicionales) |
| Formato de pesos | `decoder.mxq` (formato de compilación de Mobilint, 2.319.571.352 bytes), `model.safetensors` (1.555.824.776 bytes) y `HF_RUNTIME_MANIFEST.json` |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura de Qwen3-4B de Qwen: un transformer denso de ~4.000 millones de parámetros con tokenizador propio de Qwen. No hay entrenamiento adicional en este repositorio; el trabajo de Mobilint consiste en la cuantización y compilación del checkpoint upstream para el dispositivo `aries-rb`. Según la model card, el proceso se basó en un dataset de calibración propio (`mobilint/Qwen3-4B_CalibrationDataset`), y la variante compilada es `llm-s1024-c16k-cut3-all` con esquema de inferencia `all`.

La compilación incluye tres modos de núcleo (`single`, `global4` y `global8`), todos presentes en el binario; `config.json` selecciona uno al cargar y el valor por defecto es `global8`. Los tamaños de bloque de prefill por modo son 128 (`single`), 256 (`global4`) y 512 (`global8`). El runtime trabaja con tamaño de lote 1 y `maxCoreDataLength` de 256. Las versiones evaluadas son `transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0. Las celdas de despliegue (`llm-s1024-c16k-cut3-all`) y de lote (`llm-b16-s1024-c4k-cut3-global8`) se compilan a partir del mismo NDE y producen salidas bit-exactas, por lo que comparten la puntuación de evaluación.

## Capacidades

- Generacion de texto en modo conversacional (`pipeline_tag`: text-generation), con las capacidades idiomáticas y de razonamiento heredadas de Qwen3-4B.
- Soporte de cuantizacion heterogénea por proyección (4/8 bits en pesos, 8/16 bits en activaciones) optimizada para el compilador de la NPU aries-rb.
- Ejecución en tres modos de núcleo conmutables al cargar el modelo (`single`, `global4`, `global8`).
- Carga mediante `transformers` con el paquete `transformers-mblt` y mediante vLLM con `vllm-mblt`.
- Compatibilidad con el runtime de Mobilint a través de `HF_RUNTIME_MANIFEST.json` y el proxy `proxy_qwen3.py`.
- No se declaran en el repositorio capacidades adicionales como tool calling, visión, audio o modo thinking; la model card no las menciona ni las descarta.

## Casos de uso

- Inferencia en borde sobre NPU aries-rb: el repositorio es la vía oficial para ejecutar Qwen3-4B en el acelerador de Mobilint, con pesos de 4 y 8 bits y un manifiesto de runtime listo para cargar.
- Despliegue en servidor con vLLM: se instala `transformers-mblt` y `vllm-mblt` y se instancia `LLM(model="mobilint/Qwen3-4B-aries-rb", trust_remote_code=True)`, tal como documenta la model card, para integrar el modelo en un servicio de generación de texto.
- Integración en aplicaciones Python con `transformers`: `AutoModelForCausalLM.from_pretrained` carga el modelo con `trust_remote_code=True`, útil para prototipos y pruebas de regresión frente al modelo en punto flotante.
- Evaluación de retención de precisión tras cuantización: el repositorio incluye la comparativa NPU frente a float en MMLU (95,35% de retención), sirviendo como referencia para validar despliegues cuantizados en producción.
- Chat de contexto medio (hasta 1024 tokens por secuencia con caché de 16384): adecuado para asistentes conversacionales con turnos acotados donde el hardware de destino es el aries-rb.
- Despliegue con lote 1 en dispositivos embebidos: el runtime fija batch size 1 y prefill en bloques de 128/256/512 según el modo de núcleo, encajando en escenarios de un único usuario concurrente.
- Pipeline de prefill por etapas: las longitudes de caché de prefill (4096, 8192 y 12288) permiten procesar prompts largos por tramos antes de generar.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu_validation/mmlu-validation-5shot-accuracy@1 | mmlu_validation/validation/all-1531 | 1531 | Acc | 0.6558 | 0.6878 | 95.35% |

La model card indica que la exactitud se midió sobre la celda `llm-b16-s1024-c4k-cut3-global8`, bit-exacta respecto a la celda de despliegue `llm-s1024-c16k-cut3-all`. La retención se define como NPU / float (o float / NPU para tasas de error). No se publican otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint `aries-rb`; el formato `decoder.mxq` y `HF_RUNTIME_MANIFEST.json` están compilados para ese dispositivo.
- VRAM/RAM estimada: el fichero de pesos compilado `decoder.mxq` ocupa 2,32 GB y `model.safetensors` 1,56 GB; el repositorio completo ocupa 22,5 GB.
- GPU recomendadas: no aplica, el despliegue documentado es sobre NPU aries-rb; no hay datos de ejecución en GPU en la información disponible.
- ¿Cabe en GPU de consumo?: no disponible; no se documenta compatibilidad con GPU de consumo.
- Opciones de despliegue: `transformers-mblt` 0.8.0 con `transformers` y `vllm-mblt` 0.11.0 con vLLM, ambos con `trust_remote_code=True`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; solo se documenta batch size 1, `maxCoreDataLength` 256 y los tamaños de bloque de prefill por modo de núcleo (128 para `single`, 256 para `global4`, 512 para `global8`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Qwen3-4B-aries-rb | 388.956.160 según metadatos del Hub (~4B en el upstream); cuantizado a 4/8 bits | `maxSequenceLength` 1024, caché 16384 | MMLU 5-shot: 0,6558 (NPU) frente a 0,6878 (float), retención 95,35% | Apache 2.0 | Hugging Face, runtime Mobilint |
| Qwen/Qwen3-4B (upstream) | ~4.000 millones | No disponible en esta ficha | MMLU 5-shot en float: 0,6878 (medido en el mismo conjunto y protocolo) | Apache 2.0 | Hugging Face |
| Otras compilaciones de Qwen3-4B para NPU | No disponible | No disponible | No disponible | No disponible | No disponible |

Únicamente se dispone de datos comparativos frente al checkpoint upstream en punto flotante sobre el mismo conjunto de MMLU. No hay datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de compilación para un dispositivo concreto (`aries-rb`); no está pensado para ejecutarse en GPU o CPU convencionales y requiere los paquetes `transformers-mblt` o `vllm-mblt`.
- La cuantización reduce la precisión: la retención en MMLU es del 95,35% (0,6558 frente a 0,6878), por lo que existe una pérdida medible respecto al modelo en punto flotante.
- La longitud máxima de secuencia de la configuración de despliegue es 1024 tokens, aunque la caché máxima sea 16384; los prompts más largos requieren gestión por tramos de prefill.
- El runtime documentado funciona con batch size 1, lo que limita el throughput en cargas concurrentes.
- La licencia Apache 2.0 se hereda del upstream sin derechos adicionales; conviene revisar la model card de Qwen/Qwen3-4B para las condiciones de uso completas.
- Los idiomas soportados no se detallan en los metadatos del repositorio; deben consultarse en la model card del upstream.
- Riesgo de alucinación y sesgos: no hay evaluación específica en este repositorio; son los propios del modelo Qwen3-4B base.
- No se publican métricas de latencia, throughput ni de otros benchmarks aparte de MMLU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/Qwen3-4B-aries-rb
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-4B
- Checkpoint upstream: `Qwen/Qwen3-4B@1cfa9a7208912126459214e8b04321603b3df60c`
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen3-4B_CalibrationDataset/tree/8b2f1a768d261702b41980ae71c97ef9feda13e1
- Licencia upstream: https://huggingface.co/Qwen/Qwen3-4B
