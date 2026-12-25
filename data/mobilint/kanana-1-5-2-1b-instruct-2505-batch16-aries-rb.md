# mobilint/kanana-1.5-2.1b-instruct-2505-Batch16-aries-rb

## Resumen

kanana-1.5-2.1b-instruct-2505-Batch16-aries-rb es una compilación del modelo de lenguaje kakaocorp/kanana-1.5-2.1b-instruct-2505, desarrollado originalmente por Kakao, publicada por Mobilint para su acelerador NPU aries-rb. No se trata de un modelo nuevo, sino de una versión cuantizada y compilada específicamente para ejecutarse en el hardware NPU de Mobilint mediante los paquetes transformers-mblt y vllm-mblt.

El modelo base es un transformer causal de aproximadamente 2,1 mil millones de parámetros (229.840.128 parámetros en los metadatos del Hub), afinado para instrucciones (instruct) y con soporte para coreano e inglés. La compilación está optimizada para un esquema de inferencia con batch de 16, longitud máxima de secuencia de 1024 tokens y caché de 4096 tokens, con anchos de bit mixtos (4 y 8 bits en pesos) según la proyección.

Su relevancia radica en que permite desplegar un modelo instructivo de tamaño medio en un NPU de bajo consumo en lugar de en GPU, con una retención de precisión medida del 96,56% respecto al modelo en coma flotante en MMLU (5-shot). Es una pieza de interés para quienes integran IA generativa en dispositivos edge con el stack de Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (mobilint-llama), compilado para NPU aries-rb |
| Parametros totales | 229.840.128 (según metadatos del Hub; el modelo base se denomina 2.1b) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | maxSequenceLength 1024; maxCacheLength 4096; maxCoreDataLength 256 |
| Tipos de cuantizacion | Pesos 4 bits en ffn.down, ffn.gate, ffn.up, head, key, output, query; 8 bits en router y value. Activaciones: 16 bits en ffn.*, output; 8 bits en head, key, query, router, value |
| Idiomas soportados | ko, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, ~919 MB) y decoder.mxq (~1,30 GB) para runtime NPU; tokenizer.json; proxy_llama.py |

## Arquitectura y entrenamiento

El repositorio contiene una compilación del checkpoint kakaocorp/kanana-1.5-2.1b-instruct-2505 (commit 7df4bc35) para el dispositivo aries-rb de Mobilint. La arquitectura subyacente es un transformer causal tipo Llama (tag mobilint-llama, con proxy_llama.py para el runtime), con capas que se ejecutan en modos de núcleo mixtos (core modes mixed) y un esquema de inferencia global8. La variante compilada es llm-b16-s1024-c4k-cut3-global8, con batch de runtime 16, tamaños de chunk de prefill de 256 por modo de núcleo y cachés de prefill de 1024, 2048 y 3072.

No se proporciona información en la model card sobre el número de tokens de entrenamiento, composición del dataset, ni sobre si el modelo base se afinó con RLHF o DPO. La cuantización se realizó con un dataset de calibración específico publicado por Mobilint (kanana-1.5-2.1b-instruct-2505_CalibrationDataset). La compilación fija anchos de bit por proyección (4 bits en la mayoría de proyecciones lineales, 8 bits en router y value, 8 o 16 bits en activaciones) sin sobrescritura por capa.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Afinado para instrucciones (instruct), orientado a tareas de pregunta-respuesta y asistencia.
- Razonamiento y conocimiento general evaluado en MMLU (5-shot).
- Ejecución en NPU aries-rb de Mobilint con runtime transformers-mblt y vllm-mblt.
- Soporte de batch de hasta 16 secuencias en el runtime.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes o multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es text-generation.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional en coreano en dispositivos edge: el modelo puede gestionar conversaciones multi-turno con una ventana de 1024 tokens y caché de 4096 tokens, adecuado para asistentes locales en hardware con NPU aries-rb.
- Atención al cliente en coreano a baja escala: con batch de 16 secuencias, permite atender hasta 16 consultas concurrentes en un mismo NPU, útil para despliegues on-premise con flujo moderado.
- Clasificación y resumen de textos en coreano e inglés: tareas de longitud corta a media (hasta 1024 tokens) que encajan en la ventana del modelo sin requerir GPU.
- Generación de respuestas en entornos embebidos o industriales: el despliegue sobre NPU reduce el consumo energético frente a GPU, adecuado para sistemas sin refrigeración activa.
- Prototipado de aplicaciones conversacionales con vLLM: la integración con vllm-mblt permite servir el modelo con una API compatible con vLLM para pruebas de integración.
- Evaluación de cuantización en NPU para pipelines de despliegue: sirve como referencia para medir retención de precisión (96,56% en MMLU 5-shot) antes de portar otros modelos al mismo hardware.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu_validation/mmlu-validation-5shot-accuracy@1 | mmlu_validation/validation/all-1531 | 1531 | Acc | 0.5127 | 0.5310 | 96.56% |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU aries-rb de Mobilint; el repositorio está compilado específicamente para ese dispositivo.
- Tamaño de artefactos: model.safetensors ~919 MB (float o referencia) y decoder.mxq ~1,30 GB (pesos compilados para NPU); el repo completo ocupa 3,5 GB.
- VRAM estimada: no aplica al ser NPU; la memoria necesaria depende del runtime de aries-rb y del batch (16 secuencias, caché de 4096 tokens).
- GPU recomendadas: no disponible; el modelo está orientado a NPU aries-rb, no a GPU.
- Cabe en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: transformers-mblt (0.8.0 evaluado) y vllm-mblt (0.11.0 evaluado), con trust_remote_code=True.
- Latencia y throughput estimados: no disponibles.
- Configuración de runtime: batch 16, maxSequenceLength 1024, maxCacheLength 4096, prefill chunk 256 por modo de núcleo, core_mode auto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| mobilint/kanana-1.5-2.1b-instruct-2505-Batch16-aries-rb | 229.840.128 | 1024 (caché 4096) | apache-2.0 | NPU aries-rb | Compilación cuantizada; MMLU 5-shot 0.5127 en NPU |
| kakaocorp/kanana-1.5-2.1b-instruct-2505 | no disponible en esta ficha | no disponible en esta ficha | apache-2.0 | GPU/CPU | Modelo base en float; MMLU 5-shot 0.5310 según evaluación de Mobilint |
| Otros modelos de ~2B en NPU de Mobilint | no disponible | no disponible | no disponible | NPU aries-rb | No disponible en la información proporcionada |

## Limitaciones y advertencias

- El modelo solo está compilado para el NPU aries-rb; no es ejecutable en GPU o CPU sin el runtime de Mobilint y los paquetes transformers-mblt / vllm-mblt.
- La ventana de contexto efectiva es de 1024 tokens (con caché de 4096), lo que limita tareas de contexto largo.
- Idiomas soportados únicamente coreano e inglés; el rendimiento en castellano no está evaluado.
- La cuantización a 4/8 bits introduce una pérdida de precisión medida del 3,44% en MMLU 5-shot respecto al modelo en coma flotante (0.5127 frente a 0.5310).
- No hay información sobre sesgos, riesgos de alucinación ni evaluaciones de seguridad en la model card.
- La licencia es apache-2.0 según el modelo base; el repositorio no concede derechos adicionales.
- El modelo está marcado como cuantizado (base_model_relation: quantized); el rendimiento puede diferir del checkpoint original en tareas no evaluadas.
- Requiere trust_remote_code=True, lo que implica ejecutar código del repositorio (proxy_llama.py).

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/kanana-1.5-2.1b-instruct-2505-Batch16-aries-rb
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-2.1b-instruct-2505
- Dataset de calibración: https://huggingface.co/datasets/mobilint/kanana-1.5-2.1b-instruct-2505_CalibrationDataset/tree/8428a99b9a180307f8fa8371d477647c9a0f1f5f
- Licencia (texto en el modelo base): https://huggingface.co/kakaocorp/kanana-1.5-2.1b-instruct-2505
