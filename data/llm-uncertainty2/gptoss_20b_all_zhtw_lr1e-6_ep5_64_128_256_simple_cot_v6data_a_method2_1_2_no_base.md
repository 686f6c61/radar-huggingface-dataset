# LLM-Uncertainty2/gptoss_20b_all_zhtw_lr1e-6_ep5_64_128_256_simple_cot_v6data_A_method2_1_2_no_base

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base `openai/gpt-oss-20b`, un transformer denso de 20 mil millones de parametros publicado por OpenAI. El adaptador ha sido entrenado por el usuario LLM-Uncertainty2 mediante Llama Factory con el objetivo aparente de mejorar el comportamiento del modelo en tareas de razonamiento con cadena de pensamiento simple (simple CoT) y en escenarios de incertidumbre, funciones ausentes y parametros ausentes, a juzgar por los nombres de los datasets de entrenamiento.

El interés de esta ficha es limitado pero concreto: se trata de un artefacto de investigacion (21 descargas, 0 likes) que documenta un experimento de ajuste fino supervisado con una tasa de aprendizaje muy baja (1e-6), cinco epocas y perdida calculada unicamente sobre la respuesta (only answer loss). No es un modelo listo para produccion ni una release oficial, sino un checkpoint experimental que puede servir como referencia para quienes trabajen en calibracion de incertidumbre o en el ajuste de gpt-oss-20b.

La model card es practicamente automatica y no aporta informacion sobre idiomas, capacidades o evaluacion cualitativa. Toda la informacion tecnica disponible proviene de los hiperparametros de entrenamiento, del modelo base y de los nombres de los datasets.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer denso (modelo base: openai/gpt-oss-20b) |
| Parametros totales | 20 mil millones (modelo base); el adaptador LoRA no declara su numero de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors del adaptador) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada de la licencia del modelo base, pendiente de verificar) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `openai/gpt-oss-20b`, un transformer denso de 20B parametros. El entrenamiento se realizo con PEFT 0.18.1, Transformers 4.57.6, PyTorch 2.8.0+cu128 y Llama Factory, con los siguientes hiperparametros: learning rate 1e-6, batch size efectivo 256 (2 x 128 pasos de acumulacion), optimizador AdamW fused con betas (0.9, 0.999), scheduler coseno con 50 pasos de warmup, 5 epocas y semilla 42.

Los datasets de entrenamiento (todos con prefijo 10240 y pre-tokenizados) sugieren un enfoque en tareas de incertidumbre y funciones: `apigen_simple_cot_only_answer_loss`, `irrelevance_simple_cot_only_answer_loss`, `miss_func_before_v6`, `miss_func_after_v6`, `miss_para`, ademas de variantes truncadas a 800 tokens. La perdida se calcula solo sobre la respuesta (only answer loss), lo que implica que el modelo no se entrena para generar la cadena de razonamiento sino solo la respuesta final. No se documenta el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

La curva de entrenamiento muestra una perdida de validacion que baja de 1.0711 (paso 50) a 0.5109 (paso 600) y una perdida final de evaluacion de 0.5112. No se observa sobreajuste evidente en las 5 epocas, aunque la perdida de entrenamiento (0.5248 en el ultimo paso) y la de validacion son muy cercanas.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base gpt-oss-20b.
- Razonamiento con cadena de pensamiento simple (simple CoT), segun el nombre de los datasets de entrenamiento.
- Manejo de escenarios de incertidumbre, irrelevancia y funciones o parametros ausentes (miss_func, miss_para), que parecen ser el foco del ajuste.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada, aunque el modelo base gpt-oss-20b lo soporta.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en calibracion de incertidumbre: el adaptador puede usarse como punto de partida para estudiar como un modelo de 20B responde ante preguntas ambiguas o con informacion faltante, gracias a los datasets de irrelevancia y funciones ausentes.
- Evaluacion de robustez ante parametros ausentes: util para probar como se comporta el modelo cuando falta un argumento en una llamada a herramienta, un escenario comun en pipelines de agentes.
- Experimentos de ajuste fino con only answer loss: sirve como referencia reproducible para comparar tecnicas de enmascaramiento de perdida en tareas de CoT.
- Generacion de respuestas cortas y directas: al entrenarse solo sobre la respuesta, el adaptador puede producir salidas mas concisas que el modelo base en dominios acotados.
- Base para ablaciones de learning rate: la tasa 1e-6 y el scheduler coseno documentados permiten reproducir y comparar variantes.
- Prototipado de asistentes conversacionales en entornos de investigacion: adecuado para pruebas internas, no para produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la perdida de validacion final (0.5112) y la curva de perdida de entrenamiento. El model-index del autor esta vacio.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador LoRA sobre un modelo de 20B, se necesita cargar el modelo base completo. En fp16, aproximadamente 40 GB de VRAM; en cuantizacion de 8 bits, unos 20 GB; en 4 bits, unos 10-12 GB.
- GPU recomendadas: A100 80GB o H100 para fp16 sin cuantizar; A100 40GB o RTX 6000 Ada para 8 bits; RTX 4090 (24 GB) para 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 con cuantizacion de 4 bits, siempre que se use un runtime compatible con el adaptador.
- Opciones de despliegue: transformers con PEFT, vLLM (si soporta el modelo base y el adaptador), llama.cpp u Ollama solo si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (gpt-oss-20b + LoRA) | 20B (base) | no disponible | other | Hugging Face, 21 descargas |
| openai/gpt-oss-20b (base) | 20B | no disponible en esta ficha | licencia OpenAI (verificar) | Hugging Face, ampliamente usado |
| Llama 3.1 8B | 8B | 128k | Llama 3.1 Community License | Hugging Face, muy extendido |
| Qwen2.5 14B | 14B | 128k | Apache 2.0 | Hugging Face, muy extendido |

La comparacion con alternativas es limitada porque no hay datos de rendimiento del adaptador. Frente al modelo base, la unica diferencia documentada es el ajuste fino en tareas de incertidumbre y funciones ausentes, con una perdida de validacion de 0.5112.

## Limitaciones y advertencias

- Model card automatica y sin documentacion: no hay informacion sobre usos previstos, limitaciones ni evaluacion cualitativa.
- Licencia "other": es imprescindible verificar los terminos del modelo base openai/gpt-oss-20b antes de cualquier uso comercial.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; el ajuste no documenta mitigaciones.
- Sesgos conocidos: no disponibles; se heredan los del modelo base.
- Limitaciones de contexto e idioma: no documentadas; los datasets de entrenamiento parecen en ingles y centrados en tareas de funciones.
- El adaptador no incluye los pesos del modelo base: es necesario descargar openai/gpt-oss-20b por separado.
- Entrenado con only answer loss: puede degradar la calidad de la cadena de razonamiento si se espera que el modelo la genere.
- Artefacto de investigacion con muy poca validacion externa (0 likes, 21 descargas): no recomendado para produccion sin evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LLM-Uncertainty2/gptoss_20b_all_zhtw_lr1e-6_ep5_64_128_256_simple_cot_v6data_A_method2_1_2_no_base
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Llama Factory: https://github.com/hiyouga/LLaMA-Factory
- PEFT: https://github.com/huggingface/peft
