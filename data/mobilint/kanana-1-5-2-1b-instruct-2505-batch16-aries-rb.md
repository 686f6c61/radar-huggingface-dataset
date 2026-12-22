# mobilint/kanana-1.5-2.1b-instruct-2505-Batch16-aries-rb

## Resumen

kanana-1.5-2.1b-instruct-2505-Batch16-aries-rb es una compilación del modelo kakaocorp/kanana-1.5-2.1b-instruct-2505 de Kakao, publicada por Mobilint para su acelerador NPU aries-rb. No es un modelo entrenado desde cero, sino un artefacto de despliegue: los pesos originales en precisión completa se han cuantizado y compilado para ejecutarse sobre hardware específico con un grafo fijado a batch 16 y secuencia máxima de 1024 tokens.

El interés de esta ficha radica en que documenta un caso real de despliegue en NPU de un LLM conversacional de 2.100 millones de parámetros, con cuantización mixta (4 y 8 bits en pesos, 8 y 16 bits en activaciones) y una retención de precisión del 96,56 % en MMLU validation frente al modelo en coma flotante. Está orientado a entornos de inferencia con latencia controlada y alto rendimiento por vatio, no a uso general en GPU.

El modelo base soporta coreano e inglés, tiene licencia Apache 2.0 y se distribuye con los ficheros de runtime necesarios para transformers-mblt y vllm-mblt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer decoder-only (familia mobilint-llama, basada en kanana-1.5 de Kakao) |
| Parametros totales | 229.840.128 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens de caché (maxCacheLength); secuencia máxima de inferencia 1024 tokens |
| Tipos de cuantizacion | mixta: pesos 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query) y 8 bits (router, value); activaciones 8 y 16 bits |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors) y decoder.mxq (formato compilado para NPU aries-rb) |

## Arquitectura y entrenamiento

El modelo es una compilación del checkpoint kakaocorp/kanana-1.5-2.1b-instruct-2505 (commit 7df4bc35ccd610e451809d7106e1c3cf82bfd44c) para el NPU aries-rb de Mobilint. La arquitectura subyacente es un transformer decoder-only de la familia mobilint-llama, con capas que se ejecutan en modos de core mixtos y un esquema de inferencia denominado global8. La variante compilada se identifica como llm-b16-s1024-c4k-cut3-global8, con batch de runtime 16, maxSequenceLength de 1024, maxCacheLength de 4096, maxCoreDataLength de 256 y longitudes de caché de prefill de 1024, 2048 y 3072 tokens.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la documentación proporcionada. La cuantización se realizó con un dataset de calibración publicado por Mobilint (kanana-1.5-2.1b-instruct-2505_CalibrationDataset). El ancho de bits efectivo por proyección es: 4 bits de peso y 16 de activación en ffn.down, ffn.gate, ffn.up y output; 4 bits de peso y 8 de activación en head, key y query; 8 bits de peso y 8 de activación en router y value. No hay sobrescritura de ancho de bits por capa.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado en MMLU validation).
- Instrucciones conversacionales (variante instruct del modelo base).
- Ejecución en NPU aries-rb con batch 16 y caché de hasta 4096 tokens.
- Compatibilidad con transformers-mblt 0.8.0 y vllm-mblt 0.11.0.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Atención al cliente en coreano: el modelo puede gestionar conversaciones multi-turno con hasta 4096 tokens de caché, adecuado para despliegues en dispositivos edge con NPU aries-rb donde se prioriza eficiencia energética sobre precisión máxima.
- Asistentes embebidos en dispositivos: con 2.100 millones de parámetros y cuantización de 4-8 bits, el modelo cabe en memoria de NPU y permite inferencia local sin conexión a la nube.
- Clasificación y resumen de documentos cortos en inglés y coreano: la ventana de 1024 tokens de secuencia de inferencia limita su uso a documentos breves o fragmentados.
- Procesamiento por lotes de hasta 16 peticiones simultáneas: el batch de runtime 16 permite servir varias consultas en paralelo en un único NPU, útil para servicios de chat de baja concurrencia.
- Evaluación de pipelines de cuantización: este repositorio sirve como referencia para medir la retención de precisión (96,56 % en MMLU) de una cuantización mixta 4/8 bits frente al modelo en coma flotante.
- Prototipado de inferencia en hardware NPU: permite a desarrolladores validar integraciones con transformers-mblt y vllm-mblt antes de pasar a producción.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Accuracy | 0.5127 | 0.5310 | 96,56 % |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb (no GPU).
- Tamaño del repositorio: 3,5 GB; el fichero compilado decoder.mxq ocupa 1.304.928.823 bytes y model.safetensors 919.360.648 bytes.
- VRAM estimada para inferencia en GPU: no disponible (el artefacto está compilado para NPU; no se documenta ejecución en GPU).
- GPU recomendadas: no aplica; el modelo está orientado a NPU aries-rb.
- Opciones de despliegue: transformers-mblt 0.8.0 y vllm-mblt 0.11.0 con trust_remote_code=True.
- Configuración de runtime: batch 16, maxSequenceLength 1024, maxCacheLength 4096, core_mode auto, prefill chunk size 256.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mobilint/kanana-1.5-2.1b-instruct-2505-Batch16-aries-rb | 229.840.128 | 4096 (caché) / 1024 (secuencia) | apache-2.0 | Hugging Face, compilado para NPU aries-rb | Cuantización mixta 4/8 bits, retención MMLU 96,56 % |
| kakaocorp/kanana-1.5-2.1b-instruct-2505 | no disponible en la información | no disponible | apache-2.0 | Hugging Face | Modelo base en coma flotante, sin compilar |
| Otros modelos de ~2B en NPU | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- El artefacto está compilado específicamente para el NPU aries-rb; no es portable a GPU ni a otros aceleradores sin recompilación.
- La secuencia máxima de inferencia es de 1024 tokens, aunque la caché admita hasta 4096; esto limita el contexto efectivo por petición.
- El batch está fijado a 16 en el runtime; no se documenta configuración para batch menor o mayor.
- La cuantización mixta 4/8 bits introduce una pérdida de precisión del 3,44 % en MMLU validation frente al modelo en coma flotante (0,5127 frente a 0,5310).
- Solo se soportan coreano e inglés; no hay evidencia de capacidades multilingües adicionales.
- No se documentan capacidades de tool calling, agentes, visión ni audio.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad o tasa de alucinación en la información disponible.
- Sesgos conocidos: no disponibles en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio no concede derechos adicionales más allá de los del modelo base.
- Requiere trust_remote_code=True y paquetes específicos (transformers-mblt, vllm-mblt), lo que implica revisar el código remoto antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/kanana-1.5-2.1b-instruct-2505-Batch16-aries-rb
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-2.1b-instruct-2505
- Dataset de calibración: https://huggingface.co/datasets/mobilint/kanana-1.5-2.1b-instruct-2505_CalibrationDataset/tree/8428a99b9a180307f8fa8371d477647c9a0f1f5f
- Licencia del modelo base: https://huggingface.co/kakaocorp/kanana-1.5-2.1b-instruct-2505
