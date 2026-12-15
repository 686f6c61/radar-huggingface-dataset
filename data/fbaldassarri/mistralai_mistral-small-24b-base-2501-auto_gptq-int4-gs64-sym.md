# fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_gptq-int4-gs64-sym

## Resumen

Esta ficha describe una cuantización de 4 bits del modelo base Mistral-Small-24B-Base-2501, publicada por el usuario fbaldassarri en Hugging Face. Se trata de un artefacto derivado (no de un modelo entrenado desde cero) generado con Intel AutoRound v0.17.0 y exportado en formato AutoGPTQ, con cuantización simétrica INT4, group size 64 y pesos en safetensors. El objetivo es reducir la huella de memoria y acelerar la inferencia (el autor declara 2-3x de speedup) con una pérdida de precisión leve, orientado a ejecución en CPU Intel, iGPU Arc y NPU de la serie Core Ultra.

El modelo base es un transformer causal de tipo Mistral con 24B parámetros (según el nombre del repositorio; el recuento exacto no está verificado), pensado para generación de texto en inglés. Al ser un modelo base (no instruct), no incorpora plantilla de chat ni ajuste por instrucciones: se usa con prompts de continuación directa. La licencia declarada es Apache 2.0, heredada del modelo base.

Su relevancia práctica radica en que permite desplegar un modelo de 24B en hardware sin GPU de gran VRAM mediante cuantización INT4, con un recetario de reproducción reproducible y telemetría de calidad por bloque incluida en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type: mistral) |
| Parametros totales | 24B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 simétrica, group size 64 (W4G64), weights-only quantization vía AutoGPTQ |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato de cuantización auto_gptq) |

Datos adicionales de la cuantización: `torch_dtype` de carga `torch.bfloat16`, calibración en CPU con 64 muestras, 200 iteraciones, `seqlen` 256, `batch_size` 2, duración 59.462,4 s (991 min), AutoRound 0.17.0, transformers 4.55.3, torch 2.15.0+cpu. Tamaño del repositorio: 17,4 GB.

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo: cuantiza el checkpoint `mistralai/Mistral-Small-24B-Base-2501`. La arquitectura subyacente es un transformer causal de tipo Mistral, con atención estándar y sin mezcla de expertos según la información disponible. No se detallan en la model card el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación técnica de este artefacto es el proceso de cuantización: Intel AutoRound aplica optimización SignSGD por bloque para minimizar la pérdida de reconstrucción tras redondear pesos a INT4 con grupo de 64 y simetría. La telemetría publicada indica 40 bloques evaluados, con pérdida final media de 0,00054 y máxima de 0,00609 en el bloque 39 (mejora de 1,94x); la mejora media por bloque es de 5,64x respecto al redondeo directo (round-to-nearest). El bloque 39 es el más degradado (unas 41 veces la mediana), lo que el autor califica de aceptable para la mayoría de usos pero a vigilar.

## Capacidades

- Generación de texto por continuación directa (modelo base, sin plantilla de chat ni ajuste por instrucciones).
- Razonamiento y conocimiento general heredados del modelo base Mistral-Small-24B, no evaluados en esta ficha.
- Generación de código y matemáticas: capacidad esperable del modelo base, sin benchmarks publicados en la información disponible.
- Soporte de tool calling / function calling: no disponible (no es un modelo instruct ni se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma declarada.
- Capacidades especiales: ninguna documentada (sin visión, audio ni modo de razonamiento).
- Ejecución optimizada en CPU Intel, iGPU Arc (vía intel-extension-for-pytorch) y NPU Core Ultra (vía OpenVINO).

## Casos de uso

- Generación de texto en servidores sin GPU: el modelo puede ejecutarse en CPU Intel con cuantización INT4, lo que permite desplegar un modelo de 24B en infraestructura estándar de centro de datos sin acelerador dedicado.
- Prototipado en portátiles con Core Ultra: gracias al soporte de NPU (AI Boost) vía OpenVINO y de iGPU Arc vía intel-extension-for-pytorch, se puede probar un modelo de 24B en un portátil de gama alta.
- Continuación de texto y autocompletado técnico: al ser un modelo base, encaja en tareas de continuación de documentación, código o prosa donde no se requiere formato conversacional.
- Evaluación comparativa de cuantizaciones: el recetario reproducible y la telemetría por bloque permiten estudiar el impacto de W4G64 frente a otras configuraciones (INT8, group size 128, etc.) en un modelo de referencia.
- Investigación sobre cuantización weights-only: útil para medir pérdida de perplejidad y calidad por bloque con un pipeline reproducible (auto-round-pipeline) en CPU.
- Generación de datos sintéticos en pipelines offline: con 17,4 GB de pesos, se puede integrar en un flujo batch de generación de texto sin depender de GPUs de gran VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas internas de reconstrucción de AutoRound (pérdida por bloque), no evaluaciones de MMLU, HumanEval, GSM8K ni perplejidad sobre conjuntos estándar.

| Metrica (telemetria AutoRound) | Valor |
|---|---|
| Bloques evaluados | 40 |
| Perdida inicial media | 0,00109 |
| Perdida final media | 0,000538 |
| Perdida final maxima | 0,006095 (bloque 39) |
| Perdida final mediana | 0,00015 |
| Factor de mejora medio | 5,64x |
| Factor de mejora mediano | 2,06x |
| Peor bloque | 39 (mejora 1,94x) |

## Requisitos de hardware

- VRAM estimada: con pesos INT4 y group size 64, el checkpoint ocupa 17,4 GB en disco; en memoria de inferencia se espera un consumo en torno a esa cifra más overhead de activaciones y KV cache (estimación orientativa, no verificada en la información disponible).
- GPU recomendadas: no se especifican; el autor orienta el artefacto a CPU Intel, iGPU Arc y NPU Core Ultra, no a GPU NVIDIA.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más de VRAM (por ejemplo RTX 3090/4090) si se usa un backend compatible con AutoGPTQ; no se documenta soporte específico.
- Opciones de despliegue: transformers con AutoGPTQ, text-generation-inference (etiqueta `text-generation-inference`), intel-extension-for-pytorch (CPU/iGPU), OpenVINO (NPU). No se menciona llama.cpp, Ollama ni vLLM.
- Latencia y throughput: el autor declara 2-3x de speedup frente al modelo sin cuantizar, sin cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este artefacto (Mistral-Small-24B-Base-2501 INT4-G64) | 24B | no disponible | AutoGPTQ INT4 | Apache 2.0 | Cuantizado por fbaldassarri, orientado a Intel CPU/iGPU/NPU |
| mistralai/Mistral-Small-24B-Base-2501 | 24B | no disponible | safetensors BF16 | Apache 2.0 | Modelo base original sin cuantizar |
| Otras cuantizaciones del mismo base (GPTQ/AWQ/GGUF) | 24B | no disponible | varios | Apache 2.0 | No se dispone de datos concretos en la información proporcionada |

## Limitaciones y advertencias

- Modelo base, no instruct: no responde a instrucciones ni mantiene formato de chat; requiere prompts de continuación.
- Idioma: solo inglés según la etiqueta declarada; el rendimiento en castellano no está documentado.
- Pérdida de precisión: la cuantización W4G64 introduce degradación; el bloque 39 muestra una pérdida 41 veces superior a la mediana, lo que puede afectar a capas concretas.
- Sin benchmarks: no hay evaluación estándar publicada que cuantifique la caída de calidad frente al modelo BF16.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base original.
- Soporte de backend: el artefacto está pensado para AutoGPTQ y hardware Intel; el soporte en vLLM, llama.cpp u otros motores no está documentado.
- Recuento de parámetros no verificado: el tamaño de 24B proviene del nombre del modelo, no de un recuento confirmado.
- Sin garantías de producción: el autor no publica evaluaciones de robustez, sesgos ni alucinación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_gptq-int4-gs64-sym
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Base-2501
- Intel AutoRound: https://github.com/intel/auto-round
- Pipeline de reproducción: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
