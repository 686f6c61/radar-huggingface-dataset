# minimodels-ai/fusion-v1.1

## Resumen

Minimodels Fusion v1.1 es un adaptador LoRA de rango 32 (244,9 millones de parámetros) más una cabeza de lectura (readout) anclada en FP32, entrenado sobre el modelo base minimodels-ai/minimodels-fusion. Lo desarrolla minimodels-ai y está pensado como un "decision model" de tipo system-one dentro del ecosistema S1MB (Skyfall), orientado a tareas de clasificación de texto y decisión rápida en inglés.

El modelo base sobre el que se aplica el adaptador tiene 31.274B parámetros totales y 29.842B activos (arquitectura MoE), y su linaje combina karpo-decision-31B y duumvir-decider / KnowLine-31B-Gen2 sobre google/gemma-4-31B-it. El adaptador se fusiona con WiSE-FT α = 0,75, una técnica de interpolación de pesos que equilibra el rendimiento del modelo ajustado con la estabilidad del modelo base.

Su relevancia inmediata radica en el resultado publicado en el benchmark S1MB english-v1: con 137/137 tareas y 0 errores, alcanza un Borda de 90,23 (#1 de 221 modelos) y un TaskAvg de 75,24, superando a Aplomb 2 Large (58,170B / 54,218B), que ocupa el puesto #1 de referencia con Borda 89,67. Todo ello con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (base minimodels-fusion sobre google/gemma-4-31B-it) + adaptador LoRA rango 32 + cabeza de lectura FP32 |
| Parametros totales | 31.274B (modelo base); 244,9M en el adaptador LoRA |
| Parametros activos | 29.842B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (evaluado en BF16; el adaptador se distribuye en safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA + readout.safetensors) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 con 244,9 millones de parámetros entrenado sobre el modelo base minimodels-ai/minimodels-fusion (revisión 4d58c591dc782875e669dab56a757f83a4697f4f), que a su vez es un modelo MoE de 31.274B parámetros totales y 29.842B activos construido sobre google/gemma-4-31B-it. El linaje del base combina karpo-decision-31B (b8e6fd74) y duumvir-decider (924958a9) / KnowLine-31B-Gen2 (fd99a9ed), todos bajo licencia Apache 2.0. El adaptador se acompaña de una cabeza de lectura anclada en FP32 (readout.safetensors) y se fusiona con WiSE-FT α = 0,75, interpolando tanto los pesos del LoRA como los de la cabeza de lectura entre el modelo base y el ajustado.

El entrenamiento del adaptador consistió en 320 pasos sobre 17.256 filas extraídas de splits públicos de train de Hugging Face, con decontaminación mediante hash exacto y n-gramas de 13 contra los 137 conjuntos de test de S1MB english-v1. Los corpus de entrenamiento de los modelos upstream karpo-decision-31B y KnowLine-31B-Gen2 no están publicados. La evaluación se realizó en BF16 con Skyfall 1.1.37, configuración T = {1.5, 1.5, 1.5}, --no-noul-gate y score_mode="auto" (rúbricas discretas → mediana posterior L1; continuas → media). En el modelo base, score21 fue de 63,88 con media frente a 70,94 con modo auto.

## Capacidades

- Clasificación de texto y decisión (pipeline text-classification) en inglés.
- Modelo de decisión "system-one" (S1MB): evaluación rápida de opciones con rúbricas discretas y continuas.
- Fusión de pesos con WiSE-FT para equilibrar rendimiento y estabilidad respecto al base.
- Cabeza de lectura anclada en FP32 para mayor precisión numérica en la salida.
- Soporte de integración vía PEFT (PeftModel) y transformers (AutoModelForCausalLM).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking.
- Capacidades multilingües limitadas al inglés (language: en).

## Casos de uso

- Evaluación automática de respuestas en pipelines de benchmarking: el modelo puede puntuar salidas de otros LLM usando rúbricas discretas o continuas (score_mode="auto"), aprovechando su cabeza de lectura FP32 para obtener medianas posteriores estables en lugar de medias ruidosas.
- Sistemas de enrutamiento y triaje de consultas: al ser un decision model system-one, puede clasificar rápidamente la intención o categoría de una entrada de texto en inglés antes de derivarla a un modelo generativo mayor, reduciendo coste y latencia.
- Moderación y filtrado de contenido en inglés: clasificación binaria o multietiqueta de textos entrantes, con la ventaja de que el adaptador LoRA puede montarse sobre el base ya desplegado sin duplicar los 31B parámetros.
- Selección de candidatos en generación con reranking: puntuar varias respuestas candidatas generadas por un LLM y elegir la de mayor score según las rúbricas del modelo.
- Investigación en modelos de decisión (S1MB / Skyfall): reproducción de los resultados publicados en el benchmark english-v1 (137/137 tareas, Borda 90,23) para validar técnicas de fusión WiSE-FT y adaptadores LoRA de rango 32.
- Clasificación de documentos técnicos en inglés: etiquetado de tickets, informes o fragmentos de código según categorías predefinidas, aprovechando que el adaptador se fusiona con el base sin necesidad de servir dos modelos separados.
- Integración en pipelines de evaluación continua: el script de fusión (merge_and_unload con escalado α = 0,75) permite regenerar el modelo fusionado en cada actualización del adaptador y comparar contra el base con la misma configuración de Skyfall.

## Benchmarks y rendimiento

Resultados publicados en S1MB english-v1 (137/137 tareas, 0 errores), evaluados en BF16 con Skyfall 1.1.37 (T = {1.5, 1.5, 1.5}, --no-noul-gate, score_mode="auto") frente a los 220 modelos publicados en hotchpotch/s1mb-result@f16c37ad:

| Modelo | Params (total / activos) | Borda | TaskAvg | Choice / Noul / Score |
|---|---:|---:|---:|---|
| Minimodels Fusion v1.1 | 31.274B / 29.842B | 90.23 (#1/221) | 75.24 | 81.20 / 74.99 / 69.54 |
| Aplomb 2 Large (ref #1) | 58.170B / 54.218B | 89.67 | 74.58 | 82.56 / 75.25 / 65.94 |

En el modelo base minimodels-fusion, score21 fue de 63.88 (media) frente a 70.94 (auto), lo que muestra la mejora introducida por el adaptador y el modo de puntuación auto.

## Requisitos de hardware

- El modelo base tiene 31.274B parámetros totales y 29.842B activos (MoE), por lo que la inferencia completa requiere hardware de clase servidor.
- En BF16, el base completo ocupa aproximadamente 62 GB de pesos (31.274B × 2 bytes), sin contar activaciones ni caché KV; se recomienda A100 80GB, H100 80GB o configuraciones multi-GPU.
- El adaptador LoRA (244,9M parámetros) y la cabeza de lectura FP32 son ligeros y pueden almacenarse en cualquier GPU consumer; el cuello de botella es siempre el modelo base.
- No cabe en GPU consumer (RTX 4090 24GB, RTX 3090 24GB) en BF16 sin cuantización; no se documentan tipos de cuantización soportados oficialmente, por lo que el despliegue en consumer GPU no está validado en la información disponible.
- Opciones de despliegue: la model card muestra integración con transformers (AutoModelForCausalLM) y PEFT (PeftModel, merge_and_unload) más safetensors. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params (total / activos) | Borda (S1MB english-v1) | TaskAvg | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Minimodels Fusion v1.1 | 31.274B / 29.842B | 90.23 (#1/221) | 75.24 | Apache 2.0 | Hugging Face (minimodels-ai/fusion-v1.1) |
| Aplomb 2 Large | 58.170B / 54.218B | 89.67 | 74.58 | no disponible | hotchpotch/s1mb-result (referencia #1) |
| minimodels-ai/minimodels-fusion (base) | 31.274B / 29.842B | no disponible | no disponible | Apache 2.0 | Hugging Face (base del adaptador) |

Minimodels Fusion v1.1 supera a Aplomb 2 Large en Borda (90.23 frente a 89.67) y TaskAvg (75.24 frente a 74.58) pese a tener menos de la mitad de parámetros totales y activos. En Choice y Noul, Aplomb 2 Large obtiene valores ligeramente superiores (82.56 / 75.25 frente a 81.20 / 74.99), mientras que en Score Minimodels Fusion v1.1 aventaja claramente (69.54 frente a 65.94).

## Limitaciones y advertencias

- Solo soporta inglés (language: en); no hay evidencia de rendimiento multilingüe.
- Es un adaptador LoRA sobre un modelo base de 31B: no es un modelo autónomo y requiere descargar y fusionar minimodels-fusion (revisión 4d58c591dc782875e669dab56a757f83a4697f4f) para funcionar.
- La fusión debe hacerse con WiSE-FT α = 0,75 tanto en el LoRA como en readout.safetensors; usar otro α o no fusionar produce resultados distintos a los publicados.
- El entrenamiento se hizo con 17.256 filas de splits públicos de HF, decontaminados contra los tests de S1MB english-v1; el riesgo de sobreajuste al benchmark es una advertencia relevante para evaluaciones externas.
- Los corpus de entrenamiento de los modelos upstream (karpo-decision-31B, KnowLine-31B-Gen2) no están publicados, lo que limita la trazabilidad completa del linaje.
- No se documentan sesgos conocidos, tasas de alucinación ni comportamiento fuera del dominio de clasificación/decisión.
- No se documentan tipos de cuantización soportados ni despliegue en consumer GPU; el uso en producción requiere hardware de clase servidor.
- Aunque la licencia es Apache 2.0, deben revisarse NOTICES.md y las licencias de los modelos upstream del linaje antes de uso comercial.
- El modelo está orientado a decisión/clasificación (system-one), no a generación de texto libre; no debe asumirse capacidad generativa más allá de lo indicado en la model card.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/minimodels-ai/fusion-v1.1
- Modelo base: https://huggingface.co/minimodels-ai/minimodels-fusion
- Resultados S1MB: hotchpotch/s1mb-result@f16c37ad (referenciado en la model card)
- Licencia: LICENSE (incluida en el repositorio)
- Avisos legales: NOTICES.md (incluido en el repositorio)
- Modelo base subyacente: google/gemma-4-31B-it (referenciado en el linaje)
