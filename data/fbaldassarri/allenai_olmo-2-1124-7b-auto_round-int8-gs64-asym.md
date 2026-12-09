# fbaldassarri/allenai_OLMo-2-1124-7B-auto_round-int8-gs64-asym

## Resumen

Esta ficha describe `fbaldassarri/allenai_OLMo-2-1124-7B-auto_round-int8-gs64-asym`, una versión cuantizada a INT8 del modelo base `allenai/OLMo-2-1124-7B` desarrollado por el Allen Institute for AI (AI2). La cuantización la ha realizado el usuario fbaldassarri mediante la herramienta Intel AutoRound v0.16.1, aplicando cuantización de solo pesos (WoQ) con el algoritmo SignRound. El objetivo es reducir el coste de memoria y acelerar la inferencia en hardware Intel (CPU, iGPU Arc y NPU de las series Core Ultra) sin reentrenar el modelo original.

OLMo 2 es la segunda generación de la familia de modelos abiertos de AI2, diseñada para ofrecer un modelo de lenguaje completamente abierto (pesos, datos y recetas de entrenamiento). Se trata de un transformer causal decoder-only de aproximadamente 7.000 millones de parámetros nominales, aunque el checkpoint cuantizado reporta 2.568.097.792 parámetros en safetensors (cifra que no coincide con el tamaño nominal del modelo base y que conviene verificar antes de desplegar). El modelo es de tipo base/completion, no instruido, y está orientado a generación de texto en inglés.

La relevancia de esta ficha radica en que ejemplifica el flujo de cuantización INT8 con AutoRound para despliegue en hardware Intel, un caso de uso cada vez más habitual en entornos de borde y servidores sin GPU dedicada. No obstante, la escasa documentación del autor y la ausencia de benchmarks publicados limitan la evaluación objetiva de la pérdida de calidad frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (model_type: olmo2) |
| Parametros totales | 2.568.097.792 (según safetensors del checkpoint cuantizado; el modelo base nominal es de ~7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | INT8, solo pesos (WoQ), group size 64, asimétrica, algoritmo SignRound (AutoRound) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo subyacente es OLMo 2 1124 7B, un transformer causal decoder-only de la familia OLMo 2 de AI2. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron fases de RLHF o DPO; estos datos corresponden a la model card del modelo base, que no se incluye en el material disponible. El checkpoint aquí descrito es un modelo base (no instruido), por lo que no incorpora alineación conversacional.

La innovación técnica de esta ficha es el proceso de cuantización. Se aplicó Intel AutoRound v0.16.1 con cuantización de solo pesos a 8 bits, tamaño de grupo 64 y esquema asimétrico. La calibración se realizó en CPU con 128 muestras, 200 iteraciones de ajuste SignSGD, longitud de secuencia 512 y batch de 4, partiendo de pesos en bfloat16. El proceso completo tardó 22.192,8 segundos (unas 6,2 horas). La telemetría de pérdida por bloque reportada muestra valores de 0,00000 en todas las métricas, lo que sugiere un problema de registro o de precisión numérica en la captura y no debe interpretarse como una reconstrucción perfecta. El modelo está pensado para inferencia en CPU Intel, iGPU Arc vía intel-extension-for-pytorch y NPU vía OpenVINO.

## Capacidades

- Generación de texto autoregresiva a partir de prompts en crudo (modelo base/completion, sin plantilla de instrucciones).
- Razonamiento y conocimiento general en inglés, heredados del modelo base OLMo 2 7B.
- Generación de código y matemáticas básicas, en la medida en que lo soporte el modelo base.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma.
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Generación de texto en servidores sin GPU: el formato INT8 con AutoRound permite ejecutar inferencia en CPU Intel con menor huella de memoria que el modelo en bfloat16, adecuado para servicios de completado de texto en entornos de bajo presupuesto.
- Despliegue en equipos de borde con iGPU Arc: la cuantización está optimizada para intel-extension-for-pytorch, lo que permite aprovechar la GPU integrada de portátiles Core Ultra para tareas de generación offline.
- Inferencia en NPU de Core Ultra: el soporte vía OpenVINO habilita ejecución en la NPU (AI Boost) para asistentes locales de escritura o autocompletado con bajo consumo energético.
- Prototipado de pipelines de NLP en inglés: al ser un modelo base, sirve para experimentar con técnicas de prompting, evaluación de perplejidad o generación de datos sintéticos en fase de investigación.
- Reproducción de recetas de cuantización: el autor documenta el flujo completo con auto-round-pipeline, lo que lo convierte en un caso de referencia para equipos que quieran replicar cuantizaciones INT8 con AutoRound.
- Fine-tuning ligero sobre pesos cuantizados: aunque no está documentado, puede servir como punto de partida para experimentos de adaptación en entornos con recursos limitados, siempre verificando la compatibilidad de las herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta telemetría interna de pérdida de reconstrucción por bloque durante la cuantización, con valores que no permiten extraer conclusiones de calidad (todos los registros aparecen como 0,00000). No se dispone de datos de MMLU, HumanEval, GSM8K ni de comparación con el modelo original.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 10,1 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos; con overhead de ejecución conviene disponer de 12-16 GB.
- GPU recomendadas: no se documentan; el autor orienta el uso a CPU Intel, iGPU Arc (Core Ultra) y NPU vía OpenVINO.
- Cabe en GPU de consumo: probablemente en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090), aunque no está verificado por el autor y el soporte INT8 de AutoRound en CUDA no es el objetivo declarado.
- Opciones de despliegue: transformers con intel-extension-for-pytorch (CPU/iGPU), OpenVINO (NPU), y potencialmente llama.cpp u otros runners si convierten los pesos, aunque no está documentado.
- Latencia y throughput: no disponibles. El autor no publica mediciones de rendimiento en ninguno de los backends soportados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| fbaldassarri/allenai_OLMo-2-1124-7B-auto_round-int8-gs64-asym | 2.568.097.792 (checkpoint) | No disponible | INT8 WoQ (AutoRound) | Apache 2.0 | Orientado a hardware Intel |
| allenai/OLMo-2-1124-7B | ~7B | No disponible | bfloat16 original | Apache 2.0 | Modelo base sin cuantizar |
| Otras cuantizaciones del mismo base (GPTQ, AWQ) | ~7B | No disponible | 4/8 bits | Apache 2.0 | No se dispone de datos concretos en la información proporcionada |

La comparación se limita al modelo base y a la categoría genérica de cuantizaciones alternativas, ya que no se han proporcionado datos de otros artefactos comparables.

## Limitaciones y advertencias

- El checkpoint reporta 2.568.097.792 parámetros, muy por debajo de los ~7B del modelo base; conviene verificar la integridad del artefacto antes de usarlo en producción.
- La telemetría de pérdida por bloque muestra valores de 0,00000, lo que impide evaluar la degradación introducida por la cuantización.
- No hay benchmarks publicados que comparen la calidad con el modelo original ni con otras cuantizaciones.
- El modelo es base/completion: no sigue instrucciones ni mantiene formato conversacional sin un prompting adecuado.
- Solo soporta inglés según la etiqueta de idioma; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje de esta escala, agravado por la falta de alineación.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad del artefacto cuantizado.
- El soporte está orientado a hardware Intel; en CUDA u otras plataformas el rendimiento y la compatibilidad no están verificados.
- El repositorio tiene muy pocas descargas (26) y ningún like, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/fbaldassarri/allenai_OLMo-2-1124-7B-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-7B
- Intel AutoRound (GitHub): https://github.com/intel/auto-round
- auto-round-pipeline: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
