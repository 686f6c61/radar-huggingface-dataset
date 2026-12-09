# fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-DPO-auto_gptq-int8-gs128-asym

## Resumen

Este repositorio contiene una cuantizacion INT8 del modelo AllenAI Llama-3.1-Tulu-3-8B-DPO, un modelo de lenguaje conversacional de 8 mil millones de parametros afinado por el Allen Institute for AI (AI2) a partir de Llama 3.1 de Meta. La cuantizacion la ha realizado el usuario fbaldassarri empleando Intel AutoRound v0.16.1, una herramienta de cuantizacion weights-only (WoQ) que ajusta los pesos con SignSGD sobre un conjunto de calibracion.

El objetivo del artefacto es reducir la huella de memoria del modelo original (que en bfloat16 ocupa aproximadamente 16 GB) hasta unos 11,4 GB en precision INT8, manteniendo la calidad conversacional. El resultado esta pensado especificamente para inferencia en hardware Intel: CPU via intel-extension-for-pytorch, iGPU Arc y NPU de la serie Core Ultra mediante OpenVINO.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo, sino de un derivado cuantizado de un modelo ya existente, con solo 26 descargas y sin likes en el momento de la consulta. Es util para quien necesite ejecutar Tulu 3 8B DPO en equipos Intel con recursos limitados y quiera una receta reproducible documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1), cuantizado con GPTQ/AutoRound |
| Parametros totales | 2.865.238.016 (segun safetensors del repo cuantizado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.1, tipicamente 128K, pero no confirmado aqui) |
| Tipos de cuantizacion | INT8, group size 128, asimetrica (sym=false), WoQ GPTQ |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (auto_gptq), compatible con transformers |

## Arquitectura y entrenamiento

El modelo base es allenai/Llama-3.1-Tulu-3-8B-DPO, un transformer decoder-only de la familia Llama 3.1 afinado por AI2 con un pipeline de post-entrenamiento que incluye SFT y DPO (Direct Preference Optimization) para alineamiento conversacional. La informacion proporcionada no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset de AI2.

Sobre esa base, esta version aplica cuantizacion INT8 weights-only con Intel AutoRound 0.16.1, que combina redondeo con ajuste de pesos mediante SignSGD. La calibracion se realizo en CPU con 128 muestras, 200 iteraciones, longitud de secuencia 512 y batch de 4, partiendo de pesos en bfloat16. La ejecucion completa duro aproximadamente 24.280 segundos (unas 6,7 horas). El autor reporta telemetria de perdida de reconstruccion por bloque con factores de mejora de hasta 1,98x en el bloque 0, aunque los valores absolutos de perdida aparecen como 0.00000 en la tabla, lo que sugiere un problema de registro o de redondeo en la telemetria publicada.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat integrada (modelo instruct/chat).
- Razonamiento y respuesta a instrucciones, heredados del afinamiento Tulu 3.
- Generacion de codigo y matematicas (capacidades del modelo base, no verificadas con benchmarks en esta ficha).
- No se documenta soporte explicito de tool calling ni function calling en la informacion proporcionada.
- No se documenta modo thinking ni capacidades de vision o audio.
- Multilingue limitado: la model card declara unicamente ingles (en).

## Casos de uso

- Despliegue en equipos Intel con CPU o iGPU Arc: el formato INT8 y la compatibilidad con intel-extension-for-pytorch permiten ejecutar el modelo en portatiles con Core Ultra sin GPU dedicada, aprovechando la NPU via OpenVINO.
- Asistente conversacional local: al ser un modelo instruct con plantilla de chat, puede usarse para prototipos de chatbot en ingles con contexto multi-turno, siempre que se respete la plantilla `apply_chat_template`.
- Generacion de texto en entornos con memoria limitada: los ~11,4 GB del repo frente a los ~16 GB en bfloat16 permiten cargar el modelo en GPUs de 12 GB o en sistemas con RAM suficiente.
- Evaluacion de calidad de cuantizacion: sirve como referencia para comparar el impacto de INT8 gs128 asimetrico frente al modelo original en tareas de generacion, midiendo degradacion.
- Reproducibilidad de pipelines de cuantizacion: la model card documenta la receta exacta (AutoRound 0.16.1, parametros de calibracion), util para equipos que quieran replicar el proceso con otros modelos.
- Inferencia en produccion con TGI: el tag text-generation-inference sugiere compatibilidad con ese servidor, aunque no se aportan datos de throughput ni latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetria interna de perdida de reconstruccion por bloque durante la cuantizacion, sin evaluaciones en MMLU, HumanEval, GSM8K ni comparaciones con el modelo original.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11,4 GB para los pesos INT8; con overhead de activaciones y KV cache, se recomienda 12-16 GB para contextos moderados.
- GPU recomendadas: no se especifican; el autor orienta el artefacto a CPU Intel, iGPU Arc (p. ej. Core Ultra 185H) y NPU de Core Ultra via OpenVINO.
- Cabe en GPUs consumer de 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090), aunque el formato auto_gptq puede requerir kernels especificos; no se confirma compatibilidad con CUDA en la informacion.
- Opciones de despliegue: transformers con `device_map="auto"`, intel-extension-for-pytorch, OpenVINO para NPU, y presumiblemente TGI (tag presente). No se menciona soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Tulu 3 8B DPO INT8) | 2,86B en safetensors del repo | no disponible | INT8 gs128 asim | llama3.1 | Hugging Face, 26 descargas |
| allenai/Llama-3.1-Tulu-3-8B-DPO (original) | 8B | no disponible | bfloat16 | llama3.1 | Hugging Face, modelo base |
| Llama-3.1-8B-Instruct (Meta) | 8B | 128K (segun documentacion de Meta) | bfloat16 | llama3.1 | Hugging Face, ampliamente usado |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el uso en castellano no esta validado.
- Riesgo de alucinacion inherente a los modelos de 8B, no mitigado por la cuantizacion.
- La cuantizacion INT8 puede introducir degradacion adicional respecto al modelo en bfloat16; no se aportan metricas que cuantifiquen esa perdida.
- La telemetria de perdida publicada muestra valores de 0.00000, lo que impide evaluar la calidad real de la reconstruccion.
- Licencia llama3.1: uso comercial permitido con restricciones (politica de uso aceptable, obligaciones de atribucion y limites de usuarios mensuales para titulares de licencia); revisar el texto completo antes de produccion.
- El repositorio tiene muy poca adopcion (26 descargas, 0 likes), por lo que no hay validacion comunitaria del artefacto.
- El autor orienta el modelo a hardware Intel; el rendimiento en CUDA u otros aceleradores no esta documentado.
- El numero de parametros reportado en safetensors (2,86B) no coincide con los 8B nominales del modelo base, lo que sugiere que el repo puede contener solo parte de los tensores o una representacion empaquetada; conviene verificarlo antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-DPO-auto_gptq-int8-gs128-asym
- Modelo base: https://huggingface.co/allenai/Llama-3.1-Tulu-3-8B-DPO
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Intel AutoRound: https://github.com/intel/auto-round
- Pipeline de cuantizacion: https://git.epicdynamic.com/auto-round-pipeline
