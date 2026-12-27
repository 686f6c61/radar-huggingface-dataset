# mobilint/EXAONE-3.5-7.8B-Instruct-Batch16-aries-rb

## Resumen

EXAONE-3.5-7.8B-Instruct-Batch16-aries-rb es una compilación del modelo EXAONE-3.5-7.8B-Instruct de LG AI Research, publicada por Mobilint, optimizada para ejecutarse en la NPU aries-rb de la propia compañía. No se trata de un modelo nuevo ni de un fine-tuning: es el mismo checkpoint upstream (commit `553ea250b9a5317231459279d5847d6cf955b9aa`) compilado con cuantización mixta y calibrado con un dataset específico, de modo que el runtime de Mobilint (transformers-mblt 0.8.0 / vllm-mblt 0.11.0) puede cargarlo directamente sobre el acelerador.

El interés de esta variante es puramente de despliegue: permite ejecutar un modelo de 7.800 millones de parámetros en un chip de inferencia dedicado con un batch de 16, una longitud máxima de secuencia de 1024 tokens y una caché de hasta 4096 tokens. La compilación recurre a cuantización de 4 y 8 bits según la proyección, con activaciones en 16 u 8 bits, y conserva una retención del 95,48 % en MMLU validation frente al modelo en coma flotante (0,6212 frente a 0,6506).

Conviene tener en cuenta dos limitaciones inmediatas: el repositorio no incluye los pesos generales en formato estándar de Hugging Face, sino un artefacto específico de la NPU (`decoder.mxq`) más un `model.safetensors` parcial, y la licencia heredada del upstream (EXAONE AI Model License Agreement 1.1 - NC) restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura EXAONE 3.5 del upstream; compilación con scheme `global8` y core modes mixtos para la NPU aries-rb) |
| Parametros totales | 7,8.000 millones en el modelo upstream. 419.430.400 parámetros activos (dimensiones de los pesos existentes en el repo) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | Compilado con `maxSequenceLength` 1024 y `maxCacheLength` 4096; longitudes de caché de prefill: 1024, 2048 y 3072 |
| Tipos de cuantizacion | Cuantización mixta por proyección: weight 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query) y 8 bits (router, value); activaciones 16 bits (ffn.*, output) y 8 bits (head, key, query, router, value). Sin overrides por capa |
| Idiomas soportados | No disponible en la model card de esta compilación (heredados del upstream EXAONE 3.5, que soporta coreano e inglés principalmente) |
| Licencia | EXAONE AI Model License Agreement 1.1 - NC (`license: other`); el repositorio conserva la licencia upstream y no concede derechos adicionales |
| Formato de pesos | Artefacto compilado de NPU `decoder.mxq` (4.064.146.008 bytes), `model.safetensors` (1.677.721.488 bytes), `tokenizer.json`, `vocab.json`, `merges.txt`, `HF_RUNTIME_MANIFEST.json` y `proxy_exaone.py` |

Otros metadatos técnicos del despliegue:

| Parametro | Valor |
|---|---|
| Dispositivo objetivo | NPU `aries-rb` (Mobilint) |
| Esquema de inferencia | `global8` |
| Batch de runtime | 16 |
| `maxCoreDataLength` | 256 |
| Chunk de prefill por core mode | `{"auto": 256}` |
| Variante | `llm-b16-s1024-c4k-cut3-global8` |
| Run | `20261219T050657Z-514145e4` |
| Entorno evaluado | transformers-mblt 0.8.0, vllm-mblt 0.11.0 |

## Arquitectura y entrenamiento

Esta compilación no ha sido entrenada ni ajustada por Mobilint: reproduce el checkpoint EXAONE-3.5-7.8B-Instruct de LG AI Research y lo transforma para su ejecución en la NPU aries-rb. La arquitectura subyacente es un transformer decoder-only de 7.800 millones de parámetros con pesos en coma flotante originales, sobre los que se aplica una cuantización mixta post-entrenamiento por proyección: la mayoría de las matrices (FFN y varias proyecciones de atención) se compilan a 4 bits, mientras que el router y la proyección de valor se mantienen a 8 bits.

El proceso de compilación parte de una fase de calibración con un dataset propio publicado por Mobilint (`EXAONE-3.5-7.8B-Instruct_CalibrationDataset`, commit `8f27f137849651f71690e9b87c3c4fbbe7792034`) y fija las longitudes de secuencia, caché y batch (1024 / 4096 / 16) en el propio artefacto. La capa transcodificada se reparte en distintos "core modes" mixtos de la NPU, con prefills en bloques de 256 tokens y una configuración de inferencia `global8`. No se dispone de información sobre datos de entrenamiento, tokens procesados, composición del corpus ni técnicas de alineación (RLHF/DPO) del modelo original en la documentación de esta compilación.

## Capacidades

- Generación de texto conversacional en modo instruct, heredada del modelo upstream EXAONE-3.5-7.8B-Instruct.
- Razonamiento multi-paso y resolución de tareas complejas propias de un modelo instruct de 7,8B.
- Soporte de cuantización mixta 4/8 bits para ejecución en NPU, con retención del 95,48 % en MMLU validation frente al modelo en coma flotante.
- Ejecución con batch de 16 y ventana de caché de hasta 4096 tokens, lo que permite atender varias peticiones concurrentes con contexto medio en un único acelerador.
- Compatibilidad con el stack `transformers-mblt` (0.8.0) y `vllm-mblt` (0.11.0) mediante `trust_remote_code`.
- Capacidades multilingües y de tool calling: no detalladas en la model card de esta compilación (dependen del modelo upstream).

## Casos de uso

- Servicio de chatbot conversacional desplegado sobre NPU aries-rb: el batch 16 y la caché de 4096 tokens permiten atender varias conversaciones simultáneas con contexto medio sin salir del acelerador dedicado.
- Inferencia en el borde (edge) o en dispositivos con NPU integrada: la compilación sacrifica precisión (4/8 bits) a cambio de reducir huella y consumo frente a ejecutar el modelo en coma flotante sobre GPU.
- Evaluación de hardware Mobilint: el repositorio incluye la configuración exacta del run y la celda de despliegue (`llm-b16-s1024-c4k-cut3-global8`), lo que lo convierte en una referencia para medir el rendimiento de la NPU aries-rb con EXAONE.
- Clasificación y resumen de textos cortos: con `maxSequenceLength` 1024 el modelo es adecuado para tareas donde la entrada cabe en un bloque corto (resumen de documentos, extracción de información, etiquetado).
- Prototipado de asistente técnico en entornos controlados: el modelo upstream está orientado a inglés y coreano y puede usarse para generación de respuestas técnicas en esos dominios con licencia no comercial.
- Investigación en cuantización: comparar la retención de precisión de esta configuración mixta (95,48 % en MMLU) frente a otras cuantizaciones del mismo checkpoint antes de optar por un despliegue productivo.
- Generación de texto en batch offline: el modo `b16` está pensado para procesar lotes de 16 peticiones, útil en pipelines de anotación o enriquecimiento de datasets.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation 5-shot accuracy@1 | `validation/all-1531` | 1531 | Accuracy | 0,6212 | 0,6506 | 95,48 % |

No se han publicado más resultados de benchmarks en la información disponible. La evaluación se realizó sobre conjuntos completos, comparando el modelo compilado en NPU frente al modelo en coma flotante con el mismo protocolo y la misma selección de muestras.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint `aries-rb` con el runtime `transformers-mblt` 0.8.0 o `vllm-mblt` 0.11.0 instalado.
- VRAM en GPU equivalente: no disponible. El repositorio se distribuye como artefacto compilado específico de la NPU (`decoder.mxq` de 4,06 GB) más un `model.safetensors` de 1,68 GB, por lo que no hay una cifra oficial de VRAM para GPU.
- GPU recomendadas: no disponible; el artefacto no está pensado para GPU estándar. Para ejecutar el modelo upstream EXAONE-3.5-7.8B-Instruct en GPU haría falta el repositorio original `LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct`.
- Compatibilidad con GPU de consumo: no disponible para esta compilación. El modelo upstream (7,8B) cabe en una GPU de 24 GB en cuantizaciones de 4 bits (por ejemplo, RTX 4090), pero no hay datos en el repositorio para confirmar el rendimiento del artefacto en GPU.
- Opciones de despliegue: `transformers-mblt` (transformers pipeline) y `vllm-mblt` (servidor vLLM con NPU). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El único dato cuantitativo de rendimiento es la retención de precisión en MMLU (95,48 %).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| EXAONE-3.5-7.8B-Instruct (LGAI-EXAONE) | 7,8B | No disponible en esta ficha | EXAONE AI Model License 1.1 - NC | safetensors (transformers) | HF oficial |
| mobilint/EXAONE-3.5-7.8B-Instruct-Batch16-aries-rb | 7,8B (419.430.400 parámetros activos en `.safetensors`) | 1024 secuencia / 4096 caché | EXAONE AI Model License 1.1 - NC | artefacto NPU `decoder.mxq` + safetensors parcial | HF (este repo, 431 descargas) |
| EXAONE-3.5-7.8B-Instruct cuantizado en GGUF / AWQ / GPTQ | 7,8B | depende del export | heredada del upstream | GGUF / AWQ / GPTQ | múltiples repos de la comunidad |

La comparativa cuantitativa frente a alternativas de la misma categoría (por ejemplo, otros modelos 7-8B instruct con licencia permisiva) no está disponible en la información proporcionada, ya que no se han publicado resultados de benchmarks comparativos en esta model card.

## Limitaciones y advertencias

- Licencia EXAONE AI Model License 1.1 - NC: restringe el uso comercial. El repositorio conserva la licencia upstream y no concede derechos adicionales. Antes de integrarlo en un producto hay que revisar el texto de la licencia en `LICENSE`.
- Dependencia total del ecosistema Mobilint: requiere `transformers-mblt` y/o `vllm-mblt` y la NPU `aries-rb`. El modelo no se puede ejecutar en GPU o CPU genéricas con los pesos tal como están publicados.
- Ventana de contexto corta en la configuración compilada: `maxSequenceLength` 1024, lo que limita tareas que necesiten entradas largas. La `maxCacheLength` de 4096 es de caché, no de longitud de secuencia.
- Cuantización agresiva en la mayoría de proyecciones (4 bits en pesos, 8 bits en activaciones para head, key, query, router y value): puede degradar tareas sensibles a precisión, aunque la retención medida en MMLU es del 95,48 %.
- Idiomas: la model card de esta compilación no detalla los idiomas soportados; el upstream EXAONE 3.5 está orientado principalmente a inglés y coreano, sin garantías para castellano.
- Riesgo de alucinación: como todo modelo instruct de 7,8B, no hay información de calibración de confianza ni de mitigación específica en esta compilación.
- Sesgos: no se documentan análisis de sesgo ni evaluaciones de seguridad en la model card.
- Estado del repositorio: 431 descargas y 0 likes en el Hub, última actualización 2026-12-24. Conviene verificar el `HF_RUNTIME_MANIFEST.json` y los SHA-256 listados en la model card antes de desplegar.
- El repositorio incluye `proxy_exaone.py` y requiere `trust_remote_code=True`; hay que auditar ese código antes de ejecutarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/EXAONE-3.5-7.8B-Instruct-Batch16-aries-rb
- Modelo upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct
- Checkpoint upstream fijado: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct/tree/553ea250b9a5317231459279d5847d6cf955b9aa
- Dataset de calibración: https://huggingface.co/datasets/mobilint/EXAONE-3.5-7.8B-Instruct_CalibrationDataset/tree/8f27f137849651f71690e9b87c3c4fbbe7792034
- Licencia upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct/blob/553ea250b9a5317231459279d5847d6cf955b9aa/LICENSE
- Repositorio de Mobilint en Hugging Face: https://huggingface.co/mobilint
