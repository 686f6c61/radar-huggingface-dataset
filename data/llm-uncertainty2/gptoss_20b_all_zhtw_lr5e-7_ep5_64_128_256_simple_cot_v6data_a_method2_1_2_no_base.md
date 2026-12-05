# LLM-Uncertainty2/gptoss_20b_all_zhtw_lr5e-7_ep5_64_128_256_simple_cot_v6data_A_method2_1_2_no_base

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado sobre el modelo base `openai/gpt-oss-20b`, un transformer de tipo Mixture of Experts (MoE) desarrollado por OpenAI y publicado con pesos abiertos bajo licencia Apache 2.0 (el adaptador, en cambio, declara licencia "other"). El adaptador ha sido entrenado por el usuario `LLM-Uncertainty2` mediante Llama Factory, con un objetivo aparentemente centrado en el ajuste del comportamiento del modelo en escenarios de incertidumbre, funciones ausentes y razonamiento de cadena de pensamiento simplificada ("simple cot").

El interés de este artefacto es fundamentalmente de investigación: el nombre del repositorio codifica la configuración experimental (learning rate 5e-7, 5 épocas, secuencias de 64/128/256, datos v6, "method2", sin modelo base incluido en el repo). No se trata de un modelo listo para producción ni de una release oficial, sino de un checkpoint de experimentación que requiere cargar el adaptador junto al modelo base `openai/gpt-oss-20b`.

La model card es la generada automáticamente por el Trainer y contiene secciones vacías ("More information needed"), por lo que gran parte de los detalles de entrenamiento, composición de datos y comportamiento esperado no están documentados. Los 24,5 GB del repositorio corresponden al adaptador y artefactos asociados, no a un modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `openai/gpt-oss-20b` |
| Parametros totales | 20B en el modelo base; el adaptador LoRA no declara su recuento (no disponible) |
| Parametros activos | No disponible (depende de la configuración MoE del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización aplica al modelo base) |
| Idiomas soportados | No disponible |
| Licencia | other (adaptador); modelo base `openai/gpt-oss-20b` con su propia licencia |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `openai/gpt-oss-20b`, un modelo de arquitectura Mixture of Experts con 20B parámetros totales. El adaptador en sí es un LoRA de bajo rango gestionado con PEFT 0.18.1 y Transformers 4.57.6, entrenado con Llama Factory. No se especifican el rango, el alpha ni los módulos objetivo del adaptador.

Los hiperparámetros declarados son: learning rate 5e-7, batch size de entrenamiento 2, acumulación de gradiente 128 (batch efectivo 256), optimizador AdamW fused con betas (0.9, 0.999) y epsilon 1e-8, scheduler coseno con 50 pasos de warmup, semilla 42 y 5 épocas. El entrenamiento se realizó sobre ocho datasets pre-tokenizados cuyos nombres sugieren escenarios de "simple cot" (cadena de pensamiento simplificada), "irrelevance", "miss_func" (función ausente), "miss_para" (parámetro ausente) y variantes truncadas, todos con "only_answer_loss", es decir, la pérdida se calcula únicamente sobre la respuesta y no sobre la cadena de razonamiento. Los datasets parecen tener 10 240 ejemplos cada uno y estar orientados a chino (sufijo "zhtw" en el nombre del repo).

La evolución de la pérdida de validación va de 1,1342 en el paso 50 a 0,5821 en los pasos 550-600, con una pérdida final declarada de 0,5813. No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales; es un fine-tuning supervisado estándar.

## Capacidades

- Generación de texto conversacional y razonamiento de cadena de pensamiento (el adaptador se entrenó explícitamente sobre datos "simple cot").
- Manejo de escenarios de información incompleta: los nombres de los datasets apuntan a entrenamiento sobre funciones ausentes, parámetros ausentes e irrelevancia, lo que sugiere un ajuste para que el modelo reconozca y gestione entradas deficitarias.
- Tool calling / function calling: plausible por el modelo base, aunque el adaptador no lo documenta explícitamente.
- Capacidades multilingües: el modelo base las soporta, pero el adaptador parece estar sesgado hacia chino (sufijo "zhtw" y datasets con ese nombre); no hay confirmación documental.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la información disponible.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Investigación sobre calibración de incertidumbre: el adaptador se enmarca en el espacio de nombres `LLM-Uncertainty2`, por lo que su uso natural es experimental, para estudiar cómo el fine-tuning afecta a la expresión de incertidumbre y al manejo de información incompleta.
- Evaluación de robustez ante entradas deficitarias: los datasets de "miss_func" y "miss_para" sugieren que el adaptador puede emplearse para probar cómo responde el modelo cuando faltan funciones o parámetros en una llamada.
- Reproducción de experimentos de Llama Factory: sirve como checkpoint de referencia para replicar configuraciones de LoRA sobre `gpt-oss-20b` con learning rates muy bajos (5e-7) y muchas épocas.
- Estudio comparativo de estrategias de pérdida: al usar "only_answer_loss", es útil para comparar el efecto de calcular la pérdida solo sobre la respuesta frente a hacerlo sobre toda la secuencia.
- Base para fine-tuning posterior: al ser un adaptador PEFT, puede combinarse o continuarse con otros adaptadores para experimentos de composición.
- Análisis de sesgo lingüístico: permite estudiar cómo un adaptador entrenado con datos en chino afecta al comportamiento multilingüe del modelo base.

## Benchmarks y rendimiento

La model card declara un `model-index` con `results: []`, es decir, sin resultados de benchmarks. El único dato de rendimiento es la pérdida de validación final de 0,5813 (y la evolución por pasos recogida en la tabla de entrenamiento). No se han publicado resultados de benchmarks en la información disponible.

| Metrica | Valor |
|---|---|
| Pérdida de validación final | 0,5813 |
| Pérdida de entrenamiento (paso 600) | 0,589 |
| MMLU / HumanEval / GSM8K | No disponible |

## Requisitos de hardware

- El adaptador LoRA es ligero en comparación con el modelo base, pero requiere cargar `openai/gpt-oss-20b` completo para la inferencia.
- VRAM estimada: depende de la cuantización del modelo base. En fp16, un modelo de 20B requiere aproximadamente 40 GB solo para pesos; en 8 bits, unos 20 GB; en 4 bits, unos 10-12 GB. Estas cifras son estimaciones generales, no datos declarados por el autor.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de gama alta (RTX 4090 24 GB) si se usa cuantización de 4-8 bits.
- Cabe en GPU consumer como RTX 4090 o RTX 3090 siempre que se cuantice el modelo base a 4 bits; en fp16 no cabe en GPUs consumer.
- Opciones de despliegue: transformers + PEFT (carga del adaptador), vLLM (si soporta el modelo base y la fusión del adaptador), llama.cpp/Ollama (requiere convertir el modelo base a GGUF y fusionar el adaptador), TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (sobre gpt-oss-20b) | 20B (base) + LoRA | No disponible | other (adaptador) | Hugging Face, 38 descargas |
| openai/gpt-oss-20b (base) | 20B MoE | No disponible en esta ficha | Apache 2.0 (según release de OpenAI) | Hugging Face oficial |
| Adaptadores LoRA comunitarios sobre gpt-oss-20b | 20B (base) + LoRA | Heredado del base | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativos entre este adaptador y alternativas de la misma categoría, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card está generada automáticamente y contiene secciones sin completar ("More information needed"): no hay documentación de usos previstos, limitaciones ni composición de datos.
- El adaptador parece estar entrenado sobre datos en chino (sufijo "zhtw" en el nombre del repo y en los datasets), lo que puede degradar el rendimiento en otros idiomas, incluido el castellano.
- La licencia "other" del adaptador no está detallada; es imprescindible revisar los términos antes de cualquier uso comercial. La licencia del modelo base es independiente.
- Riesgo de alucinación inherente al modelo base; el fine-tuning con "only_answer_loss" puede aumentar la tendencia a producir respuestas directas sin razonamiento explícito.
- El entrenamiento con learning rate muy bajo (5e-7) y 5 épocas sugiere un ajuste fino y conservador, pero no hay evaluación independiente que confirme mejoras reales.
- No hay benchmarks publicados: no se puede afirmar que el adaptador mejore al modelo base en ninguna tarea concreta.
- El repositorio ocupa 24,5 GB, un tamaño inusualmente grande para un adaptador LoRA, lo que podría indicar artefactos adicionales u optimizadores guardados; conviene inspeccionar el contenido antes de su uso.
- No se documenta el rango del LoRA, los módulos objetivo ni el proceso de fusión, lo que dificulta la reproducibilidad.
- Uso recomendado exclusivamente en investigación y experimentación, no en producción sin evaluación previa.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/LLM-Uncertainty2/gptoss_20b_all_zhtw_lr5e-7_ep5_64_128_256_simple_cot_v6data_A_method2_1_2_no_base
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Llama Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- PEFT (librería del adaptador): https://github.com/huggingface/peft
