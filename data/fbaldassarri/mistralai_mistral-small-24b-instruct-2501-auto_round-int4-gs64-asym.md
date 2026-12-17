# fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_round-int4-gs64-asym

## Resumen

Esta ficha describe una versión cuantizada a 4 bits del modelo Mistral-Small-24B-Instruct-2501, publicada por el usuario fbaldassarri. No es un modelo nuevo, sino un artefacto de cuantización de pesos (weights-only quantization, WoQ) generado con Intel AutoRound v0.17.0 sobre el modelo base de Mistral AI. La cuantización emplea INT4 con tamaño de grupo 64 y esquema asimétrico (sym=false), lo que reduce el espacio de pesos a aproximadamente 4,5 mil millones de parámetros efectivos en almacenamiento frente a los 24 mil millones del modelo original.

El objetivo de este artefacto es facilitar la inferencia en hardware Intel (CPU, iGPU Arc y NPU AI Boost de la serie Core Ultra) mediante intel-extension-for-pytorch y OpenVINO, con una reducción de memoria y una aceleración declarada de 2-3x respecto al modelo en precisión completa. El modelo base es un transformer causal de Mistral AI con 24 mil millones de parámetros, orientado a generación de texto conversacional en inglés.

La relevancia de esta ficha radica en que documenta un caso concreto de cuantización reproducible con AutoRound, incluyendo telemetría de pérdida por bloque, lo que permite evaluar el impacto real de la cuantización antes de desplegar el modelo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Mistral), cuantizado con AutoRound (SignRound, WoQ) |
| Parametros totales | 24B en el modelo base; 4.512.076.800 parametros de pesos en el artefacto cuantizado (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4, group size 64, asimetrica (sym=false), weights-only quantization |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base, Mistral-Small-24B-Instruct-2501, es un transformer causal de tipo Mistral con 24 mil millones de parámetros, ajustado para instrucciones y conversación. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base.

La innovación técnica de este artefacto es el proceso de cuantización con Intel AutoRound v0.17.0, que aplica el algoritmo SignRound (una variante de optimización de redondeo de pesos con SignSGD) durante 200 iteraciones sobre 64 muestras de calibración, con secuencia de 256 tokens y batch size 2, en dispositivo CPU y en precisión bfloat16. La telemetría registrada muestra una pérdida de reconstrucción inicial media de 0,000873 y una pérdida final media de 0,000416, con un factor de mejora medio de 6,09x. El bloque 39 presenta la peor degradación (pérdida final 0,004867, mejora 2,00x), aproximadamente 43 veces por encima de la mediana. El proceso completo de cuantización tardó 30.529 segundos (508,8 minutos).

## Capacidades

- Generación de texto conversacional en inglés mediante plantilla de chat integrada.
- Razonamiento y respuesta a instrucciones heredados del modelo base Mistral-Small-24B-Instruct-2501.
- Generación de código y matemáticas (capacidades del modelo base, no verificadas en el artefacto cuantizado).
- Soporte de tool calling y function calling (capacidad del modelo base; no se detalla en la información del artefacto).
- Capacidades multilingües limitadas al inglés según los metadatos del Hub.
- Inferencia optimizada en hardware Intel: CPU, iGPU Arc (intel-extension-for-pytorch) y NPU AI Boost (OpenVINO).
- No se mencionan modos de pensamiento (thinking), visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional en inglés sobre hardware Intel sin GPU dedicada: el modelo cuantizado a INT4 permite ejecutar un modelo de 24B en CPU o iGPU Arc con menor huella de memoria, adecuado para entornos de escritorio o servidores sin acelerador NVIDIA.
- Despliegue en portátiles con Intel Core Ultra: la compatibilidad con NPU AI Boost vía OpenVINO permite inferencia local de bajo consumo para aplicaciones de asistencia textual.
- Prototipado de pipelines de generación de texto con transformers: el artefacto se carga directamente con AutoModelForCausalLM y device_map="auto", lo que simplifica la integración en entornos de desarrollo.
- Evaluación de impacto de cuantización: la telemetría por bloque incluida permite comparar la pérdida de reconstrucción y decidir si el nivel de degradación es aceptable para una tarea concreta.
- Reproducción de experimentos de cuantización: el recipe de AutoRound y el pipeline documentado permiten regenerar el artefacto con los mismos parámetros (bits=4, group_size=64, sym=False, nsamples=64, iters=200).
- Servicio de chat con plantilla de instrucciones: al ser un modelo instruct, puede integrarse en aplicaciones que requieran respuestas conversacionales multi-turno en inglés, siempre que la ventana de contexto del modelo base sea suficiente para el caso de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica de calidad proporcionada es la telemetría de pérdida de reconstrucción por bloque durante la cuantización:

| Metrica | Valor |
|---|---|
| Bloques | 40 |
| Perdida inicial media | 0,000873 |
| Perdida inicial mediana | 0,000257 |
| Perdida inicial maxima | 0,009754 |
| Perdida final media | 0,000416 |
| Perdida final mediana | 0,000113 |
| Perdida final maxima | 0,004867 (bloque 39) |
| Perdida final p95 | 0,001946 |
| Factor de mejora medio | 6,09x |
| Factor de mejora mediano | 2,15x |
| Iteracion optima media | 185,7 |
| Peor bloque | 39 (perdida 0,004867, mejora 2,00x) |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 17,4 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos en INT4. En precisión bfloat16 el modelo base de 24B requeriría aproximadamente 48 GB.
- GPU recomendadas: no se especifican GPU NVIDIA en la información; el artefacto está optimizado para CPU Intel, iGPU Arc y NPU AI Boost (Core Ultra).
- Cabe en GPU consumer: no se confirma; el tamaño de 17,4 GB podría caber en GPUs con 24 GB o más (por ejemplo, RTX 3090/4090), pero no se documenta compatibilidad CUDA en la model card.
- Opciones de despliegue: transformers con AutoModelForCausalLM; intel-extension-for-pytorch para CPU e iGPU Arc; OpenVINO para NPU AI Boost; text-generation-inference aparece en los tags del Hub.
- Latencia y throughput: la model card declara una aceleración de 2-3x respecto al modelo en precisión completa, sin cifras absolutas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_round-int4-gs64-asym | 24B (4,5B en pesos INT4) | No disponible | INT4, gs64, asimetrica | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| mistralai/Mistral-Small-24B-Instruct-2501 (base) | 24B | No disponible en esta ficha | bfloat16 | apache-2.0 | Hugging Face |
| Otras cuantizaciones INT4 del mismo base (por ejemplo, GPTQ/AWQ) | 24B | No disponible | INT4 | apache-2.0 | No disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a la categoría genérica de cuantizaciones INT4, ya que la información proporcionada no incluye datos de rendimiento de alternativas concretas.

## Limitaciones y advertencias

- La cuantización INT4 con group size 64 introduce una degradación de precisión; la model card indica "slight accuracy drop at W4G64" sin cuantificar el impacto en tareas concretas.
- El bloque 39 presenta una pérdida de reconstrucción aproximadamente 43 veces superior a la mediana, lo que puede afectar a las capas correspondientes.
- El modelo está etiquetado únicamente en inglés; no se garantiza un rendimiento adecuado en otros idiomas.
- La licencia apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Mistral-Small-24B-Instruct-2501.
- El artefacto tiene 0 descargas y 0 likes en el Hub, lo que indica que no ha sido validado por la comunidad.
- La model card declara `inference: false` en los metadatos, aunque incluye código de uso; conviene verificar la compatibilidad real con transformers y las versiones indicadas (transformers 4.55.3, torch 2.15.0+cpu).
- El proceso de cuantización se realizó en CPU con bfloat16; no se documenta el rendimiento en GPU NVIDIA o AMD.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas del artefacto cuantizado.
- La longitud de contexto no está disponible en la información proporcionada, lo que impide valorar casos de uso que requieran ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_round-int4-gs64-asym
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- Auto-round-pipeline: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
