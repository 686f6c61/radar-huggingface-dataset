# fbaldassarri/allenai_OLMo-2-1124-13B-auto_round-int8-gs64-asym

## Resumen

Esta ficha describe la versión cuantizada a INT8 del modelo OLMo 2 1124 13B, publicada por el usuario fbaldassarri. Se trata de un artefacto de cuantización de pesos (weights-only quantization, WoQ) generado con Intel AutoRound v0.17.0 sobre el modelo base allenai/OLMo-2-1124-13B, desarrollado originalmente por el Allen Institute for AI (AI2). El objetivo es reducir el coste de memoria y cómputo del modelo base para facilitar su despliegue en hardware Intel, incluyendo CPU, iGPU Arc y NPU (AI Boost de la serie Core Ultra), mediante intel-extension-for-pytorch y OpenVINO.

El modelo base OLMo 2 es un transformer causal de tipo decoder-only orientado a generación de texto en inglés, con licencia Apache 2.0 y pesos abiertos. Sin embargo, el repositorio de cuantización declara un total de 4.448.179.200 parámetros en safetensors, un dato que no coincide con la denominación "13B" del modelo base y que conviene tratar con cautela: la cifra real de parámetros del modelo original no se especifica en la información disponible.

La relevancia de esta ficha es práctica: permite evaluar rápidamente si un checkpoint INT8 de este tipo encaja en un despliegue concreto, entendiendo que se trata de un modelo base (completion) sin ajuste por instrucciones, cuantizado con group size 64 y esquema asimétrico, y que su uso previsto es la inferencia en hardware Intel más que el entrenamiento o el ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (model_type: olmo2) |
| Parametros totales | 4.448.179.200 (según safetensors del repo; el nombre del modelo base indica 13B, discrepancia no aclarada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 WoQ, group size 64, asimétrica (sym: false), método SignRound (AutoRound) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato auto_round, cargable con transformers) |

## Arquitectura y entrenamiento

El modelo base OLMo 2 es un transformer causal decoder-only con atención estándar, diseñado por AI2 para generación de texto. Esta publicación no entrena el modelo: aplica una cuantización de solo pesos (WoQ) con el algoritmo SignRound de Intel AutoRound, que ajusta los pesos cuantizados mediante optimización de la pérdida de reconstrucción por bloque (SignSGD). La configuración concreta es 8 bits, group size 64 y esquema asimétrico, con calibración en CPU sobre 64 muestras de 256 tokens, 200 iteraciones y batch size 2, partiendo de pesos en bfloat16.

El proceso de cuantización se ejecutó en 15.496 segundos (unas 258 minutos) y generó telemetría de pérdida de reconstrucción por bloque para los 40 bloques del modelo. La mejora media aportada por el ajuste SignSGD fue de 1,35× (mediana 1,29×), con un peor bloque (el 39) cuya pérdida final fue de 4,3e-05, aproximadamente 11 veces superior a la mediana. No se dispone de información sobre la composición del dataset de entrenamiento del modelo base, el número de tokens ni si hubo fases de RLHF o DPO, más allá de lo que pueda documentar la model card original de allenai/OLMo-2-1124-13B, no incluida aquí.

## Capacidades

- Generación de texto autoregresiva en inglés, en modo completion (modelo base, no ajustado por instrucciones).
- Razonamiento y conocimiento general heredados del modelo base OLMo 2 13B, sujetos a la degradación introducida por la cuantización INT8.
- Generación de código y matemáticas en la medida en que el modelo base las soporte; no se documentan evaluaciones específicas tras la cuantización.
- Soporte de tool calling / function calling: no disponible en esta versión (modelo base sin plantilla de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; requeriría un modelo ajustado por instrucciones.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: ninguna declarada (sin visión, audio ni modo de razonamiento explícito).
- Inferencia optimizada para CPU Intel, iGPU Arc (intel-extension-for-pytorch) y NPU AI Boost (OpenVINO).

## Casos de uso

- Generación de texto de completado en local sobre CPU Intel: el checkpoint INT8 reduce el peso en memoria respecto a bfloat16 y puede ejecutarse con transformers en equipos sin GPU dedicada, útil para prototipos y demos.
- Despliegue en portátiles con Intel Core Ultra: al estar cuantizado para NPU vía OpenVINO e iGPU Arc vía intel-extension-for-pytorch, encaja en escenarios de inferencia de bajo consumo en el borde.
- Servicio de autocompletado o continuación de texto en aplicaciones de escritorio: al ser un modelo base, se puede usar para sugerencias de texto sin necesidad de plantilla conversacional.
- Evaluación comparativa de calidad de cuantización: sirve como referencia para medir la degradación INT8 frente al modelo original en tareas de perplejidad o generación libre.
- Generación de datos sintéticos en inglés para pipelines internos: el modelo puede producir texto de relleno o corpus sintético cuando no se requiere precisión factual alta.
- Investigación sobre cuantización WoQ: la telemetría por bloque publicada permite estudiar el impacto de AutoRound en modelos de la familia OLMo y reproducir el proceso con la receta incluida.
- Pruebas de integración en herramientas Intel (OpenVINO, IPEX): útil para validar pipelines de despliegue antes de pasar a modelos mayores o ajustados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye métricas internas de reconstrucción de AutoRound (pérdida por bloque, factor de mejora), no evaluaciones de calidad como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: en INT8, los pesos ocupan aproximadamente 4,4 GB (4.448 millones de parámetros a 1 byte por parámetro); con overhead de activaciones y caché KV, se recomienda al menos 6-8 GB de memoria disponible para contextos moderados.
- GPU recomendadas: no se especifican; el artefacto está orientado a CPU Intel, iGPU Arc y NPU, no a GPU NVIDIA o AMD.
- Cabe en GPU consumer: sí, por tamaño de pesos cabría en GPUs con 8 GB o más, aunque la cuantización está pensada para hardware Intel y el soporte en CUDA no está garantizado por el autor.
- Opciones de despliegue: transformers con el formato auto_round, intel-extension-for-pytorch (CPU/iGPU Arc), OpenVINO (NPU AI Boost). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/allenai_OLMo-2-1124-13B-auto_round-int8-gs64-asym | 4.448.179.200 (según safetensors) | no disponible | INT8 WoQ gs64 asim | Apache 2.0 | Hugging Face, 13 descargas |
| allenai/OLMo-2-1124-13B (base) | 13B (según denominación) | no disponible | bfloat16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones INT8 de OLMo 2 13B | no disponible | no disponible | INT8 | Apache 2.0 | no disponible |

La comparativa se limita al modelo base por falta de datos sobre alternativas cuantizadas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base (completion), no ajustado por instrucciones: no responde bien a prompts conversacionales ni a formatos de chat sin adaptación.
- La cuantización INT8 introduce degradación respecto al modelo original; el bloque 39 muestra una pérdida de reconstrucción unas 11 veces superior a la mediana, lo que puede afectar a las capas finales.
- Existe una discrepancia entre el recuento de parámetros del safetensors (4.448 millones) y la denominación "13B" del modelo base; conviene verificar el checkpoint antes de dimensionar el despliegue.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación inherente a los modelos de lenguaje; sin evaluaciones publicadas tras la cuantización no se puede cuantificar el incremento.
- Sesgos: no documentados en esta ficha; se heredan los del modelo base OLMo 2, no analizados aquí.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la cuantización no ofrece garantías sobre el artefacto; el campo `inference: false` en la model card sugiere que el autor no valida su uso en producción.
- El soporte de despliegue está acotado a herramientas Intel; no se garantiza funcionamiento en CUDA, ROCm ni en runtimes como llama.cpp.
- No se dispone de información sobre la longitud de contexto soportada, lo que limita la planificación de aplicaciones con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/allenai_OLMo-2-1124-13B-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-13B
- Intel AutoRound (GitHub): https://github.com/intel/auto-round
- Pipeline de reproducción: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
