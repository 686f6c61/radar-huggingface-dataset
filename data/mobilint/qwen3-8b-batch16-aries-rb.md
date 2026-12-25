# mobilint/Qwen3-8B-Batch16-aries-rb

## Resumen

Qwen3-8B-Batch16-aries-rb es una compilación del modelo Qwen3-8B de Qwen (Alibaba) preparada por Mobilint para su NPU aries-rb. No se trata de un modelo entrenado desde cero, sino de una versión cuantizada y compilada del checkpoint oficial de Qwen3-8B (`b968826d9c46dd6066d109eabc6255188de91218`) optimizada para ejecutarse en el acelerador de Mobilint con su propio runtime (transformers-mblt y vllm-mblt).

El valor principal de esta release es que permite desplegar un modelo de 8.000 millones de parámetros sobre hardware NPU dedicado con cuantización de pesos a 4 y 8 bits y activaciones de 8 y 16 bits, manteniendo un 97,96 % de la precisión del modelo en punto flotante en MMLU (0,7204 frente a 0,7355). El repositorio incluye los artefactos compilados (`decoder.mxq`) y los pesos en safetensors, con una configuración de batch 16 y secuencia máxima de 1024 tokens.

La relevancia de esta ficha radica en que combina la familia Qwen3 con un backend de inferencia no estándar, lo que requiere atención al contexto de ejecución: las restricciones de longitud (1024 de secuencia, 4096 de caché) y la necesidad de instalar paquetes específicos de Mobilint. La release se actualizó el 25 de diciembre de 2026 y acumula 523 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), compilado para NPU aries-rb |
| Parametros totales | 8.000 millones en el modelo base; 622.329.856 en los pesos safetensors presentes en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens de secuencia máxima; caché máxima de 4096; longitudes de caché de prefill en [1024, 2048, 3072] |
| Tipos de cuantizacion | Pesos: 4 bits en ffn.down, ffn.gate, ffn.up, head, key, output, query; 8 bits en router y value. Activaciones: 16 bits en ffn.down, ffn.gate, ffn.up, output; 8 bits en head, key, query, router, value |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | apache-2.0 (heredada de Qwen/Qwen3-8B, sin derechos adicionales) |
| Formato de pesos | safetensors (model.safetensors), decoder.mxq (formato compilado de Mobilint), tokenizer.json, vocab.json, merges.txt |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer decoder-only con atención estándar. Sobre él, Mobilint aplica cuantización por proyección (ver tabla de bits) y compila el grafo para la NPU aries-rb en la variante `llm-b16-s1024-c4k-cut3-global8`, con esquema de inferencia `global8`, batch size de 16 en tiempo de ejecución y modo de núcleo mixto (algunas capas corren en modos distintos, con `core_mode` en `auto`). No se ha realizado entrenamiento adicional desde el checkpoint upstream; la calibración se hizo con el dataset `mobilint/Qwen3-8B_CalibrationDataset`.

La evaluación se ejecutó con transformers-mblt 0.8.0 y vllm-mblt 0.11.0. La release documenta la provenance completa (checkpoint upstream, dataset de calibración, identificador de run `20261219T055720Z-08549df4`) y la tabla de anchos de bits efectivos por proyección, sin overrides por capa. No se reportan detalles de tokens de entrenamiento, composición del dataset ni técnicas de alineamiento (RLHF/DPO) en esta model card; esos datos pertenecen al modelo base Qwen3-8B y no se replican aquí.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`), heredada de Qwen3-8B.
- Razonamiento y generación de código y matemáticas, según las capacidades del modelo base; no se detallan tareas específicas en la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para esta compilación.
- Soporte de agentes y reasoning multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada (el campo de idiomas del Hub está vacío).
- Capacidad especial: ejecución en NPU aries-rb con batch 16 y perfil de memoria optimizado (secuencia 1024, caché 4096), con modos de núcleo mixtos seleccionados automáticamente.

## Casos de uso

- Despliegue en borde con NPU aries-rb: el modelo está compilado específicamente para este acelerador, por lo que su uso principal es inferencia local en dispositivos con una NPU aries-rb. Adecuado cuando se necesita un LLM de 8B sin GPU dedicada y con consumo de memoria reducido por la cuantización a 4/8 bits.
- Chatbot conversacional de baja latencia en entornos controlados: con batch 16 y secuencia de 1024 tokens, sirve para sesiones concurrentes de atención al cliente donde cada turno es corto y no se requiere contexto extenso.
- Generación de texto en producción con vLLM-mblt: la model card documenta el arranque mediante `vllm-mblt`, por lo que se puede integrar en un servidor de inferencia con API compatible con vLLM y aprovechar el batch de 16.
- Prototipado de pipelines de reasoning en CPU/NPU híbrido: los datos de MMLU (5-shot, 0,7204 en NPU frente a 0,7355 en float) permiten validar si la degradación por cuantización es aceptable para tareas de razonamiento de dominio medio antes de migrar a GPU.
- Evaluación comparativa de cuantización: el repositorio documenta la métrica de retención (97,96 %) y la provenance exacta, lo que lo hace útil como referencia para medir el impacto de cuantizar a 4/8 bits sobre el modelo Qwen3-8B.
- Clasificación o scoring de respuestas cortas: con secuencia máxima de 1024 tokens, se puede emplear para tareas de extracción de información, resumen de documentos breves o etiquetado de texto en entornos con NPU.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Set de evaluación | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu_validation/mmlu-validation-5shot-accuracy@1 | mmlu_validation/validation/all-1531 | 1531 | Acc | 0,7204 | 0,7355 | 97,96 % |

No se han publicado resultados adicionales (HumanEval, GSM8K, etc.) en la información disponible. La comparación de esta compilación (celda `llm-b16-s1024-c4k-cut3-global8`) se realiza únicamente contra el modelo en punto flotante evaluado sobre el mismo conjunto y protocolo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 22,5 GB en total (incluye `decoder.mxq` de ~4,17 GB y `model.safetensors` de ~2,49 GB); el modelo compilado para NPU no consume VRAM de GPU en sí, sino memoria del acelerador aries-rb.
- GPU recomendadas: no aplica; el destino es la NPU aries-rb de Mobilint. Para ejecutar el modelo base Qwen3-8B en GPU se necesitaría una GPU con al menos 16-24 GB (no especificado en la model card).
- ¿Cabe en consumer GPU?: no disponible para esta compilación (orientada a NPU). El modelo base Qwen3-8B en cuantización 4 bits cabe en GPUs consumer de 8-12 GB, pero no es el propósito de esta release.
- Opciones de despliegue: transformers-mblt 0.8.0 y vllm-mblt 0.11.0, con `trust_remote_code=True`. Requiere `core_mode` en `auto` según config.json.
- Latencia y throughput estimados: no disponibles en la documentación; sí se conoce el batch size de 16 y la secuencia máxima de 1024 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Batch16-aries-rb (este) | 8B (622M en safetensors de runtime) | 1024 secuencia / 4096 caché | MMLU 5-shot: 0,7204 (NPU) | apache-2.0 | Hugging Face, orientado a NPU aries-rb |
| Qwen/Qwen3-8B (base) | 8B | según configuración del modelo base (no disponible aquí) | MMLU 5-shot float: 0,7355 | apache-2.0 | Hugging Face, GPU/CPU estándar |
| Otras compilaciones para NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La longitud de secuencia máxima es de 1024 tokens y la caché máxima de 4096, valores notablemente inferiores al contexto típico de Qwen3-8B; no apto para documentos largos ni historiales extensos.
- La cuantización reduce la precisión en MMLU de 0,7355 a 0,7204 (retención del 97,96 %); en otras tareas la degradación puede ser distinta y no está documentada.
- Requiere `trust_remote_code=True` y paquetes propietarios (`transformers-mblt`, `vllm-mblt`), lo que implica dependencia de un proveedor y riesgos de supply chain en producción.
- La ejecución usa modos de núcleo mixtos con `core_mode: auto`; forzar otros modos puede no estar soportado.
- El campo de idiomas no está disponible en el Hub; el soporte multilingüe de Qwen3-8B no está verificado para esta compilación.
- No se documenta calidad de generación de código, matemáticas, tool calling ni agentes para esta release concreta.
- Licencia apache-2.0 heredada sin derechos adicionales; no se añaden permisos por parte de Mobilint.
- Riesgo de alucinación y sesgos inherentes al modelo base; no se han publicado evaluaciones de seguridad ni de sesgo para esta compilación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/Qwen3-8B-Batch16-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Checkpoint base: `Qwen/Qwen3-8B@b968826d9c46dd6066d109eabc6255188de91218`
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen3-8B_CalibrationDataset/tree/b34c35ac9ed858cdd6f23426b802070433211d10
- Licencia (texto upstream): https://huggingface.co/Qwen/Qwen3-8B
