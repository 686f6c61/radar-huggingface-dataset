# aedh/llama3.1-instruct-dataset-loras

## Resumen

Este repositorio no es un modelo generativo en sentido estricto, sino un conjunto de ocho adaptadores LoRA (Low-Rank Adaptation) entrenados sobre el modelo base unsloth/Meta-Llama-3.1-8B-Instruct, acompañados de mediciones de nivel de neurona sobre las proyecciones MLP del modelo. Cada adaptador corresponde a una condición de dataset distinta (CodeX-7M-Non-Thinking, MathX-5M, AutoIF-instruct-61k-with-funcs, AM-Thinking-v1-Distilled, text-to-json, WildChat-4.8M, lmsys-chat-1m y AgentTrove) y se entrenó durante 20 pasos como adaptación exploratoria condicionada por datos.

El objetivo del autor, aedh, es estudiar cómo la adaptación a datasets concretos modifica los conjuntos de neuronas en las proyecciones MLP de los 32 bloques transformer del modelo base. El repositorio incluye ficheros CSV con magnitudes L2 por neurona y similitud coseno direccional entre adaptadores, lo que lo convierte en un recurso de investigación sobre interpretabilidad y mapeo de comunidades neuronales más que en un modelo listo para producción.

Su relevancia radica en que ofrece datos reproducibles (con notebooks asociados) para analizar la relación entre datos de entrenamiento y cambios en los pesos efectivos a nivel de neurona, un área activa de interpretabilidad. El tamaño del repositorio es de 6,4 GB y el código de investigación se mantiene en el repositorio de GitHub Neuron Community Mapping.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre transformer decoder-only; modelo base unsloth/Meta-Llama-3.1-8B-Instruct |
| Parametros totales | Modelo base de 8B (parámetros del adaptador LoRA: no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Llama 3.1: 128K tokens, según especificaciones estándar de Llama 3.1) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (heredados del modelo base Llama 3.1) |
| Licencia | No disponible en la model card; el uso está sujeto a la Llama 3.1 Community License y a los términos de los datasets fuente |
| Formato de pesos | PEFT adapter (formato de adaptadores de Hugging Face PEFT); tokenizer files y dataset_metadata.json por directorio |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA entrenado sobre unsloth/Meta-Llama-3.1-8B-Instruct durante 20 pasos, con fines exploratorios y condicionados al dataset correspondiente. Los ocho datasets cubren dominios diversos: código (Modotte CodeX-7M-Non-Thinking), matemáticas (Modotte MathX-5M), instrucciones con funciones (Post-training-Data-Flywheel AutoIF-instruct-61k-with-funcs), razonamiento destilado (a-m-team AM-Thinking-v1-Distilled), transformación de texto a JSON (agentlans text-to-json), conversaciones reales (allenai WildChat-4.8M y lmsys lmsys-chat-1m) y agentes (open-thoughts AgentTrove).

El análisis de neuronas reconstruye las actualizaciones efectivas escaladas de LoRA y mide magnitudes L2 por neurona en las proyecciones gate_proj, up_proj y down_proj, abarcando 458.752 posiciones de neurona MLP locales a bloque en los 32 bloques transformer. También calcula similitud coseno entre los vectores de actualización de cada neurona correspondiente para los 28 pares de adaptadores en las tres proyecciones. El repositorio informa de ocho comprobaciones estructurales y de validación de datos superadas. No se dispone de detalles sobre hiperparámetros de entrenamiento, composición exacta de datasets ni técnicas de optimización (RLHF/DPO).

## Capacidades

- No es un modelo autónomo: las capacidades dependen del modelo base Llama 3.1 8B Instruct sobre el que se aplican los adaptadores LoRA.
- Generación de texto, razonamiento, código y matemáticas (heredadas del modelo base).
- Soporte de tool calling / function calling (heredado del base; uno de los adaptadores se entrenó con AutoIF-instruct-61k-with-funcs).
- Transformación estructurada texto a JSON (adaptador específico entrenado en text-to-json).
- Capacidades conversacionales multilingües del modelo base (no documentadas en este repositorio).
- Adaptación condicionada por dominio para experimentos de análisis de neuronas y similitud direccional entre adaptadores.
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Investigación en interpretabilidad: usar los ficheros lora_neuron_changes.csv y lora_neuron_changes_directional.csv para estudiar qué neuronas MLP cambian de forma más intensa al adaptar el modelo a distintos dominios, y comparar direcciones de actualización entre 28 pares de adaptadores.
- Estudio de especialización de dominio: aplicar un adaptador concreto (por ejemplo, MathX-5M o CodeX-7M-Non-Thinking) sobre Llama 3.1 8B Instruct para observar cómo un entrenamiento de 20 pasos condicionado a datos modifica las proyecciones MLP.
- Análisis de comunidades neuronales: combinar las magnitudes L2 por neurona con el mapeo de relevancia de tareas del repositorio de GitHub para descubrir comunidades neuronales a profundidad completa.
- Reproducción de experimentos: ejecutar los notebooks llama3_1_instruct_streaming_lora.ipynb, extract_lora_neuron_changes.ipynb y expand_lora_directional_similarity.ipynb para replicar el entrenamiento de 20 pasos y el cálculo de métricas.
- Evaluación de taxonomías de datos: comparar los efectos de adaptadores entrenados en datasets de conversación (WildChat, lmsys-chat-1m) frente a datasets de razonamiento o agentes (AM-Thinking-v1-Distilled, AgentTrove) mediante similitud coseno direccional.
- Generación de JSON estructurado en experimentos: utilizar el adaptador text-to-json como punto de partida para probar la conversión de texto libre a JSON sobre el modelo base, verificando su impacto en las neuronas MLP.
- Base para estudios de agentes y function calling: emplear el adaptador AutoIF-instruct-61k-with-funcs en pipelines experimentales de tool calling sobre Llama 3.1 8B Instruct.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para los adaptadores; el modelo base Llama 3.1 8B requiere del orden de 16 GB en fp16/bf16 para inferencia, cifra que no está confirmada en la información proporcionada.
- GPU recomendadas: no disponibles en la documentación. El modelo base de 8B es ejecutable en GPUs con al menos 16-24 GB de VRAM en precisión completa o cuantizada, pero no se aportan datos específicos en este repositorio.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; dependerá del modelo base y de la cuantización elegida.
- Opciones de despliegue: no documentadas. Los adaptadores están en formato PEFT, por lo que serían compatibles con frameworks que soporten PEFT/LoRA, si bien el repositorio no indica ninguno.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aedh/llama3.1-instruct-dataset-loras (este repo) | Base 8B + LoRA | No disponible (base 128K según Llama 3.1) | No disponible | Sujeta a Llama 3.1 Community License y términos de datasets | Hugging Face, 13 likes, 0 descargas |
| unsloth/Meta-Llama-3.1-8B-Instruct | 8B | 128K | No disponible | Llama 3.1 Community License | Hugging Face |
| Otros adaptadores LoRA sobre Llama 3.1 8B | Base 8B + LoRA | Heredado del base | No disponible | Depende del autor | Hugging Face |

Los adaptadores de este repositorio se distinguen de otros LoRA sobre Llama 3.1 8B por su propósito experimental: no buscan maximizar rendimiento en una tarea, sino permitir el análisis de cambios neuronales y similitud direccional entre dominios.

## Limitaciones y advertencias

- Los adaptadores se entrenaron durante solo 20 pasos con fines exploratorios; no están optimizados para rendimiento de producción.
- No se han publicado benchmarks ni evaluaciones de calidad, por lo que no hay evidencia de mejora en las tareas objetivo.
- La model card no especifica la licencia del repositorio; el uso está sujeto a la Llama 3.1 Community License y a los términos de los datasets fuente (CodeX, MathX, AutoIF, AM-Thinking, text-to-json, WildChat, lmsys-chat-1m, AgentTrove).
- La similitud coseno direccional entre adaptadores no equivale a similitud entre neuronas; puede malinterpretarse.
- Sesgos y riesgo de alucinación: no documentados específicamente; heredados del modelo base y de los datasets de conversación e instrucción utilizados.
- La información técnica sobre cuantización, idiomas y despliegue no está disponible.
- El repositorio tiene 0 descargas y 13 likes; su adopción es muy limitada.
- La fecha de creación (2026-12-14) y actualización (2026-12-31) indican un proyecto muy reciente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aedh/llama3.1-instruct-dataset-loras
- Repositorio de GitHub (Neuron Community Mapping): https://github.com/aedhcarrick/Neuron_Community_Mapping
