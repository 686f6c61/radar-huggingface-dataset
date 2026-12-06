# fbaldassarri/allenai_OLMo-2-1124-13B-Instruct-auto_round-int8-gs64-sym

## Resumen

Esta ficha describe una versión cuantizada del modelo OLMo-2-1124-13B-Instruct, desarrollado originalmente por el Allen Institute for AI (AI2) y cuantizado por el usuario fbaldassarri mediante Intel AutoRound v0.16.1. Se trata de un modelo de lenguaje causal de tipo transformer, diseñado para generación de texto y conversación, que se distribuye en formato INT8 con cuantización de solo pesos (weight-only quantization, WoQ) y agrupación de 64 elementos en modo simétrico. El objetivo de esta versión es reducir el peso del modelo para permitir su inferencia en hardware Intel, incluyendo CPU, iGPU Arc y NPU AI Boost mediante intel-extension-for-pytorch y OpenVINO.

El modelo base OLMo-2-1124-13B-Instruct es un modelo de 13 mil millones de parámetros entrenado por AI2 como parte de la familia OLMo 2, publicada con licencia Apache 2.0 y con un enfoque en transparencia (datos de entrenamiento, recetas y checkpoints intermedios abiertos). Sin embargo, el artefacto cuantizado que nos ocupa declara 4.448.179.200 parámetros en sus safetensors, un dato que no coincide con los 13B nominales del modelo base, por lo que conviene tratar ese dato con cautela y verificar la integridad del checkpoint antes de usarlo en producción.

La relevancia de esta ficha es doble: por un lado, documenta una receta de cuantización reproducible con AutoRound (calibración en CPU, 64 muestras, 200 iteraciones, tamaño de grupo 64 y simetría); por otro, advierte de que se trata de un artefacto con cero descargas y cero likes en el momento de la consulta, lo que implica que no ha sido validado por la comunidad ni cuenta con benchmarks publicados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type: olmo2), modelo base OLMo-2-1124-13B-Instruct |
| Parámetros totales | 4.448.179.200 según safetensors del repo (el modelo base nominal es de 13B; discrepancia no aclarada) |
| Parámetros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (8 bits), group size 64, simétrica, weight-only quantization (WoQ) con algoritmo SignRound (AutoRound) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers, formato auto_round) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer causal de tipo decoder-only (model_type `olmo2`), orientado a generación de texto y conversación. La información disponible no detalla el número de capas, dimensión oculta, cabezas de atención ni la composición exacta del dataset de entrenamiento del modelo base, por lo que estos datos deben considerarse no disponibles en esta ficha. El modelo base OLMo-2-1124-13B-Instruct fue entrenado por AI2 y posteriormente ajustado para instrucciones y conversación, pero la model card de esta versión cuantizada no reproduce esa información.

La innovación técnica de este artefacto es la cuantización WoQ con Intel AutoRound v0.16.1. La receta registrada incluye calibración en CPU con 64 muestras, 200 iteraciones de tuning, longitud de secuencia 256, batch size 2 y `torch_dtype` bfloat16, con una duración de 16.489,1 segundos (274,8 minutos). El proceso aplica SignSGD sobre los pesos para minimizar la pérdida de reconstrucción por bloque; según la telemetría publicada, la mejora media por bloque frente al redondeo simple (round-to-nearest) es de 1,53× (mediana 1,44×), con el peor bloque en el índice 39 y una mejora de 1,33×. Los valores absolutos de pérdida reportados son 0,00000, lo que sugiere que la telemetría no es informativa sobre la calidad real de la cuantización y debe interpretarse con cautela.

## Capacidades

- Generación de texto y conversación multi-turno en inglés, usando la plantilla de chat integrada (`apply_chat_template`).
- Razonamiento general y respuesta a instrucciones, heredado del ajuste instructivo del modelo base OLMo-2-1124-13B-Instruct.
- Generación de código y matemáticas: capacidad esperable por el modelo base, aunque no se documentan resultados específicos en esta versión cuantizada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Inferencia optimizada para hardware Intel: CPU, iGPU Arc (intel-extension-for-pytorch) y NPU AI Boost en Core Ultra (OpenVINO).

## Casos de uso

- Asistente conversacional en inglés sobre infraestructura Intel: el modelo puede desplegarse en CPU o iGPU Arc mediante intel-extension-for-pytorch para gestionar diálogos multi-turno con la plantilla de chat, aprovechando la cuantización INT8 para reducir el consumo de memoria frente al modelo en bfloat16.
- Prototipado en equipos sin GPU dedicada: al estar cuantizado para CPU y NPU, permite probar un modelo de la familia OLMo 2 en portátiles con Core Ultra sin necesidad de VRAM dedicada, usando OpenVINO para la NPU AI Boost.
- Generación de texto por lotes en servidores Intel: la cuantización WoQ con group size 64 reduce el ancho de banda de memoria, lo que puede mejorar el throughput en cargas de generación de texto en CPU frente a la versión de precisión completa.
- Evaluación de recetas de cuantización: el artefacto incluye la receta completa de AutoRound (parámetros, versiones y telemetría), por lo que sirve como caso de estudio reproducible para equipos que quieran validar su propio pipeline de cuantización INT8.
- Investigación sobre degradación por cuantización: comparar las salidas de esta versión INT8 con el modelo base en bfloat16 permite medir la pérdida de calidad en tareas de razonamiento y generación, siempre que se valide primero la integridad de los pesos.
- Despliegue en entornos con licencia Apache 2.0: al heredar la licencia permisiva del modelo base, puede integrarse en productos comerciales internos, sujeto a las advertencias de validación de esta ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye telemetría de pérdida de reconstrucción por bloque durante la cuantización, con valores absolutos de 0,00000 que no permiten extraer conclusiones sobre la calidad final del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 17,4 GB en safetensors, por lo que se necesita al menos esa cantidad de memoria (RAM o VRAM) para cargar los pesos en INT8 sin offloading.
- GPU recomendadas: no se especifican GPU NVIDIA o AMD; la model card está orientada a CPU Intel, iGPU Arc y NPU AI Boost (Core Ultra) mediante intel-extension-for-pytorch y OpenVINO.
- ¿Cabe en GPU de consumo? No confirmado. El tamaño del repo (17,4 GB) supera la VRAM de muchas GPU de consumo de 8-12 GB; encajaría en GPU con 24 GB o más solo si el checkpoint es realmente INT8 y no requiere conversión adicional.
- Opciones de despliegue: transformers con `device_map="auto"`, intel-extension-for-pytorch (CPU/iGPU Arc), OpenVINO (NPU AI Boost). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (OLMo-2-1124-13B-Instruct INT8 AutoRound) | 4.448.179.200 según safetensors (base nominal 13B) | no disponible | INT8 WoQ, gs64, simétrica | apache-2.0 | Hugging Face, 0 descargas |
| allenai/OLMo-2-1124-13B-Instruct (base) | 13B | no disponible en esta ficha | bfloat16 | apache-2.0 | Hugging Face, modelo oficial de AI2 |
| Otras cuantizaciones INT8 del mismo modelo base | 13B nominal | no disponible | INT8 (distintos algoritmos) | apache-2.0 | no disponible en la información proporcionada |

La comparación se limita al modelo base oficial y a otras cuantizaciones del mismo modelo, ya que la información proporcionada no incluye datos de rendimiento ni alternativas de otros fabricantes con los que contrastar.

## Limitaciones y advertencias

- Discrepancia de parámetros: los safetensors declaran 4.448.179.200 parámetros frente a los 13B nominales del modelo base. Es imprescindible verificar la integridad del checkpoint antes de cualquier uso en producción.
- Artefacto sin validación comunitaria: cero descargas y cero likes en el momento de la consulta; no hay evidencia de que la cuantización haya sido evaluada por terceros.
- Sin benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni de degradación respecto al modelo base, por lo que no puede afirmarse que la calidad se mantenga.
- Telemetría de calidad no informativa: los valores de pérdida reportados son 0,00000, lo que impide evaluar la fidelidad de la cuantización a partir de la model card.
- Idioma: solo inglés declarado; no se garantiza un rendimiento aceptable en castellano ni en otros idiomas.
- Contexto: no se documenta la longitud de contexto soportada en esta versión.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas para esta cuantización.
- Sesgos: no documentados en la información disponible; deben asumirse los del modelo base y los de su dataset de entrenamiento.
- Licencia: Apache 2.0 permite uso comercial, pero al ser un artefacto derivado no oficial conviene revisar los términos del modelo base y citar adecuadamente a AI2 y al autor de la cuantización.
- Restricciones de despliegue: la model card está orientada a hardware Intel; el soporte en otras plataformas no está documentado.

## Enlaces

- Repositorio Hugging Face del artefacto cuantizado: https://huggingface.co/fbaldassarri/allenai_OLMo-2-1124-13B-Instruct-auto_round-int8-gs64-sym
- Modelo base en Hugging Face: https://huggingface.co/allenai/OLMo-2-1124-13B-Instruct
- Repositorio de Intel AutoRound: https://github.com/intel/auto-round
- Pipeline de cuantización citado en la model card: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
