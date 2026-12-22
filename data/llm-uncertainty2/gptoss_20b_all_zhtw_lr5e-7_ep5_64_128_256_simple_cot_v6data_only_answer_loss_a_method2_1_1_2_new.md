# LLM-Uncertainty2/gptoss_20b_all_zhtw_lr5e-7_ep5_64_128_256_simple_cot_v6data_only_answer_loss_A_method2_1_1_2_new

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado sobre el modelo base `openai/gpt-oss-20b`, un transformer de 20.000 millones de parametros de la familia GPT-OSS de OpenAI. El adaptador ha sido desarrollado por el usuario LLM-Uncertainty2 mediante LLaMA-Factory y esta orientado a tareas de razonamiento con cadena de pensamiento simple (simple CoT) y calculo de incertidumbre, a juzgar por la nomenclatura de los conjuntos de datos empleados (variantes de `simple_cot`, `miss_func`, `miss_para`, `irrelevance` y `only_answer_loss`).

El ajuste se realizo durante 5 epocas con una tasa de aprendizaje de 5e-7, batch efectivo de 256 y perdida de validacion final de 0,5471. El repositorio ocupa 31,0 GB e incluye pesos en formato safetensors compatibles con la libreria `peft` de Hugging Face. No se publican resultados de benchmarks en la model card ni datos sobre idiomas soportados, y la licencia figura como "other" sin especificar terminos.

Su relevancia es acotada: se trata de un experimento de investigacion sobre incertidumbre y razonamiento, no de un modelo listo para produccion. Resulta util para quienes quieran reproducir o extender tecnicas de fine-tuning con LoRA sobre GPT-OSS-20B en escenarios de CoT y evaluacion de incertidumbre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base `openai/gpt-oss-20b`) con adaptador LoRA (PEFT) |
| Parametros totales | 20.000 millones en el modelo base (parametros del adaptador no disponibles) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos del adaptador se distribuyen en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no especificados en la model card) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se descarga por separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango sobre `openai/gpt-oss-20b`. La model card no detalla el rango, el modulo objetivo ni el numero de parametros entrenables del adaptador. El entrenamiento se realizo con LLaMA-Factory y PEFT 0.18.1 sobre Transformers 4.57.6, PyTorch 2.8.0+cu128 y Datasets 4.0.0.

Los datos de entrenamiento consisten en diez conjuntos pre-tokenizados de aproximadamente 10.240 ejemplos cada uno, con nombres que indican variantes de cadena de pensamiento simple y perturbaciones controladas: `apigen_simple_cot_only_answer_loss`, `base_simple_cot_turn_only_answer_loss`, `irrelevance_simple_cot_only_answer_loss`, `miss_func_before_v6`, `miss_func_after_v6`, `miss_para`, variantes truncadas a 800 tokens (`miss_func_before_truncated_800_to2`, `miss_func_after_truncated_800_to1`, `miss_param_aug_truncated_800_to2`) y `misspara_Normal_772`. La nomenclatura `only_answer_loss` sugiere que la perdida se calcula unicamente sobre la respuesta final y no sobre los tokens de razonamiento intermedios, una tecnica habitual para evitar que el modelo aprenda a imitar cadenas de pensamiento ruidosas. No se especifica el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

Hiperparametros declarados: learning rate 5e-7, train batch size 2, eval batch size 2, gradient accumulation 128 (batch efectivo 256), optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, scheduler coseno con 50 pasos de warmup, 5 epocas y semilla 42. La perdida de validacion descendio de 1,0529 en el paso 50 a 0,5473 en el paso 800, con una perdida final declarada de 0,5471.

## Capacidades

- Generacion de texto conversacional en el marco del modelo base GPT-OSS-20B.
- Razonamiento con cadena de pensamiento simple (simple CoT), segun la naturaleza de los datos de entrenamiento.
- Capacidad potencial de estimacion de incertidumbre y deteccion de casos con informacion faltante o irrelevante, derivada de los conjuntos `irrelevance`, `miss_func`, `miss_para` y `miss_param_aug`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (dependera del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre calibracion e incertidumbre en LLMs: el adaptador puede emplearse para estudiar como un modelo de 20.000 millones de parametros responde cuando se le presentan consultas con parametros ausentes o informacion irrelevante, comparando su comportamiento frente al modelo base sin ajustar.
- Evaluacion de tecnicas de perdida selectiva: util como referencia reproducible para medir el efecto de entrenar solo sobre la respuesta final (`only_answer_loss`) frente a entrenar tambien sobre la cadena de pensamiento.
- Generacion de respuestas con razonamiento explicito en dominios acotados: el modelo puede producir una cadena de pensamiento breve seguida de una respuesta, lo que facilita la trazabilidad en tareas de pregunta-respuesta.
- Deteccion de preguntas mal formuladas o incompletas: gracias a los datos de `miss_func`, `miss_para` y `irrelevance`, el adaptador puede servir para prototipos que identifiquen solicitudes con informacion insuficiente antes de invocar herramientas o APIs.
- Base para fine-tuning adicional: al ser un adaptador PEFT ligero, puede combinarse o continuarse con otros adaptadores sobre el mismo modelo base en pipelines de LLaMA-Factory.
- Experimentos academicos de robustez: las variantes truncadas a 800 tokens permiten estudiar el impacto de la longitud de contexto en el razonamiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion declarado por el autor es la perdida de validacion final de 0,5471, junto con la curva de perdida de entrenamiento y validacion por pasos:

| Paso | Epoca | Perdida de entrenamiento | Perdida de validacion |
|---|---|---|---|
| 50 | 0,3114 | 1,0375 | 1,0529 |
| 200 | 1,2429 | 0,8108 | 0,7141 |
| 400 | 2,4858 | 0,6494 | 0,5743 |
| 600 | 3,7288 | 0,6126 | 0,5507 |
| 800 | 4,9717 | 0,6365 | 0,5473 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general, un modelo de 20.000 millones de parametros en precision bf16 requiere del orden de 40 GB de VRAM solo para los pesos, mas memoria para la cache KV; en cuantizacion de 4 bits puede reducirse a unos 12-14 GB, aunque estos valores no estan confirmados para este adaptador.
- GPU recomendadas: no disponible. Por tamano del modelo base, serian necesarias GPUs de datacenter como A100 40/80 GB o H100 para bf16, o GPUs consumer de gama alta (RTX 4090 de 24 GB) con cuantizacion.
- Cabe en GPU consumer: no disponible de forma confirmada; previsiblemente solo con cuantizacion agresiva.
- Opciones de despliegue: el adaptador es compatible con `peft` y `transformers`; para servirlo habria que cargar el modelo base `openai/gpt-oss-20b` y aplicar el adaptador. Opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (sobre gpt-oss-20b) | 20.000 M (base) | no disponible | other | Hugging Face, PEFT | Fine-tuning LoRA para CoT e incertidumbre |
| openai/gpt-oss-20b (base) | 20.000 M | no disponible | no disponible | Hugging Face | Modelo base sin ajuste |
| Alternativas de 20B de codigo abierto | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos alternativos.

## Limitaciones y advertencias

- La model card esta generada automaticamente y carece de secciones de descripcion, usos previstos, limitaciones y datos de entrenamiento; la documentacion es insuficiente para uso en produccion.
- No se publican benchmarks ni evaluaciones cualitativas, por lo que el rendimiento real en tareas concretas es desconocido.
- La licencia es "other" sin terminos explicitos; antes de cualquier uso comercial es necesario consultar la licencia del modelo base `openai/gpt-oss-20b` y aclarar la del adaptador.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los modelos de 20B con CoT son propensos a fabricar razonamientos plausibles pero incorrectos.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no hay garantia de un buen comportamiento en castellano.
- El adaptador esta entrenado sobre conjuntos muy especificos (perturbaciones de parametros y funciones, truncados a 800 tokens), lo que puede degradar el rendimiento en tareas generales fuera de esa distribucion.
- El repositorio ocupa 31,0 GB, un tamano inusualmente grande para un adaptador LoRA, lo que sugiere que puede incluir copias de pesos del modelo base o artefactos adicionales; conviene revisar el contenido antes de descargarlo.
- No hay descargas ni "likes", lo que indica que el modelo no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LLM-Uncertainty2/gptoss_20b_all_zhtw_lr5e-7_ep5_64_128_256_simple_cot_v6data_only_answer_loss_A_method2_1_1_2_new
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- LLaMA-Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- PEFT (libreria de adaptadores): https://github.com/huggingface/peft
- Articulo de referencia sobre LLMs en Wikipedia: https://en.wikipedia.org/wiki/Large_language_model
