# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e2

## Resumen

El modelo `ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e2` es un adaptador PEFT de tipo QLoRA entrenado sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. Lo desarrolla el usuario ahmedelgebaly en el contexto academico denominado "AAST Scenario 4.2" y su objetivo es especializar el modelo base en tareas de respuesta a preguntas (question answering) mediante un entrenamiento secuencial: primero sobre el corpus cientifico SciQ y despues sobre el corpus SQuAD v1.

Se trata de un adaptador de bajo rango (LoRA con r=32, alpha=64 y dropout=0.05) aplicado sobre los pesos del modelo base cuantizados en 4 bits NF4 durante el entrenamiento. No es un modelo completo, sino un conjunto de pesos adicionales que deben cargarse junto al modelo base original; el repositorio ocupa aproximadamente 0.4 GB, lo que corresponde solo a los pesos del adaptador. El entrenamiento se realizo con Axolotl 0.17.0.dev0 y PEFT 0.19.1, con 5580 pasos, longitud de secuencia de 512 y una tasa de aprendizaje de 2e-4 con decaimiento coseno.

La relevancia de esta ficha es limitada: se trata de un experimento academico con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados y con una nota explicita del autor de que el checkpoint final no es el de menor perdida de validacion. El autor recomienda el adaptador hermano de la epoca 1 (`...-v2-e1`) por presentar menor perdida final de validacion. Esta ficha se redacta como documentacion tecnica del artefacto, no como recomendacion de uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 8.030 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en entrenamiento (el modelo base soporta hasta 128.000 tokens) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible en la model card (el modelo base Llama 3.1 es multilingue, con enfasis en ingles) |
| Licencia | Llama 3.1 Community License (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en safetensors |
| Rango LoRA / alpha / dropout | 32 / 64 / 0.05 |
| Framework de entrenamiento | Axolotl 0.17.0.dev0 + PEFT 0.19.1 |
| Tamano del repositorio | 0.4 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8.030 millones de parametros con atencion causal estandar (no se trata de un modelo MoE ni hibrido). El entrenamiento utiliza QLoRA: el modelo base se cuantiza en 4 bits NF4 para reducir el consumo de memoria y solo se actualizan las matrices de bajo rango insertadas por LoRA. La configuracion concreta es r=32, alpha=64 y dropout=0.05, con una tasa de aprendizaje de 2e-4 y un scheduler coseno, batch efectivo de 16 y longitud de secuencia de 512 tokens.

El entrenamiento es secuencial en dos etapas: la etapa 1 se realizo sobre SciQ (adaptador padre `ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e2`) y la etapa 2 continua ese adaptador mediante `lora_model_dir` sobre el fichero `seq_sciq_then_squad.jsonl` en formato Alpaca, con validacion sobre SQuAD v1 (`squad_val.jsonl`). La etapa 2 consta de 2 epocas y 5580 pasos. La perdida final de validacion es 1.0161 y la perplejidad final 2.7625, con un minimo de 0.9652 en el paso 2500. El autor advierte explicitamente de que la perdida de validacion aumenta despues del paso 2500 y que el checkpoint final no es el de menor perdida, lo que sugiere sobreajuste en la segunda mitad del entrenamiento. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y respuesta a preguntas extractivas y generativas, especializado por el entrenamiento en SciQ y SQuAD v1.
- Razonamiento sobre contenido cientifico basico (SciQ cubre fisica, quimica, biologia y astronomia a nivel escolar).
- Comprension lectora sobre pasajes: dado un contexto y una pregunta, el adaptador esta ajustado para localizar y formular la respuesta.
- Conversacion multi-turno heredada del modelo base Instruct (formato de chat de Llama 3.1).
- Soporte de tool calling y function calling: heredado del modelo base, no verificado ni evaluado en el adaptador.
- Capacidades multilingues: heredadas del modelo base, no documentadas ni evaluadas para este adaptador.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la model card.

## Casos de uso

- Evaluacion academica de estrategias de entrenamiento secuencial: el adaptador sirve como artefacto reproducible para estudiar el olvido catastrofico al pasar de SciQ a SQuAD y el efecto del replay del 10 % mencionado en el nombre de la coleccion.
- Respuesta a preguntas sobre material cientifico de nivel educativo: dado un parrafo de un libro de texto y una pregunta, el adaptador puede extraer o formular la respuesta, aprovechando el ajuste sobre SciQ.
- Comprension lectora automatizada en ingles: sobre pasajes de noticias o documentacion, el ajuste sobre SQuAD v1 lo orienta a tareas de reading comprehension con contexto y pregunta.
- Prototipado de asistentes de estudio: combinado con el modelo base Instruct, puede usarse para generar preguntas y respuestas de repaso a partir de apuntes, aunque con validacion humana obligatoria por el riesgo de alucinacion.
- Investigacion sobre QLoRA y PEFT: el repositorio documenta hiperparametros, curvas de validacion y checkpoints hermanos, lo que lo hace util como referencia metodologica para experimentos de bajo rango.
- Base para fine-tuning posterior en dominio cientifico: al ser un adaptador PEFT, puede combinarse o continuarse con otros adaptadores LoRA mediante tecnicas de merging, siempre que se respete la licencia Llama 3.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de validacion internas del entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida final de validacion (SQuAD v1) | 1.0161 |
| Perplejidad final de validacion | 2.7625 |
| Perdida minima de validacion | 0.9652 (paso 2500) |
| Pasos de entrenamiento | 5580 |
| Epocas de la etapa 2 | 2 |

No se reportan MMLU, HumanEval, GSM8K, F1 ni Exact Match sobre SQuAD, por lo que no es posible comparar el rendimiento con otros modelos de forma cuantitativa.

## Requisitos de hardware

- VRAM para inferencia: el adaptador en si ocupa unos 0.4 GB, pero requiere cargar el modelo base Llama-3.1-8B-Instruct. En FP16 son aproximadamente 16 GB; en 8 bits, unos 8-9 GB; en 4 bits (GGUF Q4), unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar con contexto largo; RTX 4090 (24 GB) para FP16 o 8 bits; RTX 3090/4080 (16-24 GB) para 8 bits.
- GPU de consumo: si cabe en GPUs de consumo con cuantizacion. Una RTX 3060 de 12 GB puede ejecutar el modelo base en 4 bits, aunque el adaptador PEFT debe fusionarse previamente con el modelo base para exportarlo a GGUF.
- Opciones de despliegue: transformers + PEFT (carga directa del adaptador), vLLM y TGI tras fusionar el adaptador con el modelo base, llama.cpp/Ollama tras conversion a GGUF. El adaptador no se puede cargar directamente en llama.cpp sin fusion.
- Latencia y throughput: no disponibles. No se han publicado mediciones para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (SciQ-then-SQuAD QLoRA v2 e2) | 8.030 M (base) + LoRA r=32 | 512 en entrenamiento (128k en base) | QLoRA secuencial SciQ → SQuAD | Llama 3.1 | Hugging Face, 0 descargas |
| `ahmedelgebaly/...-v2-e1` (hermano) | 8.030 M (base) + LoRA r=32 | 512 en entrenamiento | Igual, 1 epoca | Llama 3.1 | Hugging Face, recomendado por el autor |
| `meta-llama/Llama-3.1-8B-Instruct` (base) | 8.030 M | 128.000 | Preentrenamiento + SFT + RLHF | Llama 3.1 | Hugging Face, ampliamente usado |
| Adaptadores QA especializados en SQuAD (genericos) | Variable | Variable | SFT sobre SQuAD | Variable | Variable |

La comparativa con modelos de la misma categoria es limitada porque no existen benchmarks publicados para este adaptador. Frente al modelo base, el adaptador sacrifica generalidad a cambio de especializacion en QA cientifico y de comprension lectora, con el riesgo de sobreajuste documentado por el autor.

## Limitaciones y advertencias

- El autor advierte de que el checkpoint final no es el de menor perdida de validacion; la perdida minima se alcanza en el paso 2500 y aumenta despues, lo que indica sobreajuste en la segunda mitad del entrenamiento.
- El autor recomienda el adaptador hermano de la epoca 1 (`...-v2-e1`) por presentar menor perdida final de validacion, por lo que este checkpoint no es la opcion preferida ni siquiera dentro de la propia familia.
- El adaptador no es un modelo autonomo: requiere descargar el modelo base `meta-llama/Llama-3.1-8B-Instruct`, que esta sujeto a aceptacion de la licencia de Meta y a control de acceso (gated).
- Riesgo de alucinacion: como cualquier modelo generativo, puede inventar respuestas, especialmente fuera del dominio SciQ/SQuAD. No se ha evaluado su calibracion.
- Sesgos conocidos: no documentados en la model card; hereda los sesgos del modelo base Llama 3.1, no evaluados para este adaptador.
- Limitaciones de contexto: el entrenamiento usa secuencias de 512 tokens, muy por debajo de los 128.000 del modelo base; el comportamiento con contextos largos no ha sido validado.
- Limitaciones de idioma: la model card no documenta idiomas soportados; el entrenamiento se realizo sobre corpus en ingles (SciQ y SQuAD v1), por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: hereda la Llama 3.1 Community License, que impone obligaciones de atribucion y restricciones de uso (por ejemplo, prohibicion de uso para entrenar modelos competidores en determinadas condiciones). Revisar los terminos antes de uso comercial.
- Estado del artefacto: 0 descargas y 0 likes en el momento de la consulta, sin publicacion asociada ni evaluacion independiente; no debe considerarse un modelo validado para produccion.
- El repositorio solo contiene el adaptador (0.4 GB); no incluye el modelo base ni pesos fusionados, lo que anade pasos de integracion antes del despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e2
- Adaptador padre (etapa SciQ): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e2
- Adaptador hermano recomendado (epoca 1): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- Framework Axolotl: https://github.com/axolotl-ai-cloud/axolotl
- Libreria PEFT: https://github.com/huggingface/peft
- Dataset SciQ: https://huggingface.co/datasets/allenai/sciq
- Dataset SQuAD: https://huggingface.co/datasets/rajpurkar/squad
