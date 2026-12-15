# diqueran/salamandra-7b-instruct-2606-abliterated

## Resumen

Salamandra 7B Instruct 2606 Abliterated es una versión derivada no oficial del modelo BSC-LT/salamandra-7b-instruct-2606, desarrollado por el Barcelona Supercomputing Center (BSC), a la que se le han eliminado los mecanismos de rechazo (refusals) mediante la técnica de abliteración. La ficha corresponde al repositorio publicado por el usuario diqueran en Hugging Face, con 7.768.117.248 parámetros y un tamaño de repositorio de 15,6 GB en formato safetensors.

El modelo base es un transformer de 7B orientado a generación de texto conversacional, con soporte para cinco idiomas (catalán, inglés, español, euskera y gallego), lo que lo hace especialmente relevante para aplicaciones multilingües en el ámbito ibérico. La versión abliterada mantiene la arquitectura y el entrenamiento del original, pero modifica los pesos en las capas 16 a 29 para suprimir el comportamiento de rechazo, reduciendo la tasa de refusals de 100/100 a 2/100 con una divergencia KL de 0,17 respecto al modelo original.

Es relevante ahora porque permite evaluar y desplegar un modelo de 7B sin filtros de seguridad integrados, lo que resulta útil en investigación sobre alineación, análisis de sesgos y desarrollo de sistemas donde el control de contenido se gestiona en capas externas. La licencia Apache 2.0 facilita su uso comercial, aunque con las advertencias evidentes sobre contenido dañino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama, segun tags del Hub) |
| Parametros totales | 7.768.117.248 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor no detalla cuantizaciones) |
| Idiomas soportados | Catalan (ca), ingles (en), espanol (es), euskera (eu), gallego (gl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer de tipo Llama, segun las etiquetas del repositorio en Hugging Face, con 7.768.117.248 parámetros totales. El modelo base, BSC-LT/salamandra-7b-instruct-2606, fue entrenado por el Barcelona Supercomputing Center; no se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

La innovación técnica de esta versión es el proceso de abliteración aplicado con la herramienta Heretic 2.1 mediante Arbitrary-Rank Ablation. Se ejecutaron 100 ensayos minimizando simultáneamente la tasa de rechazo y la divergencia KL respecto al modelo original. Los pesos liberados corresponden al ensayo 60, con los siguientes parámetros: start_layer_index 16, end_layer_index 29, preserve_good_behavior_weight 0,6904, steer_bad_behavior_weight 0,0008, overcorrect_relative_weight 0,9971 y neighbor_count 14. La ablación está fusionada en los pesos, por lo que el modelo se carga igual que el original.

## Capacidades

- Generación de texto conversacional multi-turno en cinco idiomas (catalán, inglés, español, euskera y gallego).
- Razonamiento y respuesta a instrucciones generales, heredadas del modelo instruct original.
- Eliminación de mecanismos de rechazo: el modelo responde a solicitudes que el original rechazaría (tasa de refusals de 2/100 frente a 100/100 del original).
- Soporte de chat template mediante `apply_chat_template` de transformers.
- Compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.
- No se dispone de información sobre tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se comporta un LLM sin mecanismos de rechazo, comparando sus respuestas con el modelo original para analizar qué comportamientos se suprimen y con qué coste en divergencia KL (0,17 en el conjunto harmless_alpaca).
- Desarrollo de sistemas con filtrado externo: en aplicaciones donde el control de contenido se delega a una capa de moderación propia (por ejemplo, un clasificador de toxicidad previo), este modelo evita rechazos innecesarios en consultas legítimas que el modelo original podría bloquear por exceso de cautela.
- Generación de contenido creativo sin restricciones: para escritura de ficción, guiones o narrativa que aborde temas sensibles (violencia en narrativa, personajes moralmente ambiguos) donde los filtros del modelo original interrumpen la generación.
- Evaluación comparativa de modelos: como referencia en benchmarks de robustez y seguridad, midiendo la diferencia de comportamiento entre un modelo alineado y su versión abliterada sobre los mismos prompts.
- Procesamiento multilingüe en lenguas ibéricas: atención al cliente o generación de contenido en catalán, euskera y gallego, aprovechando el soporte nativo de estos idiomas del modelo base.
- Red teaming y pruebas de seguridad: generación de prompts adversarios y evaluación de la eficacia de filtros de contenido propios, usando el modelo como fuente de respuestas no filtradas.
- Despliegue en entornos de investigación controlados: experimentos de interpretabilidad y análisis de representaciones internas en las capas 16-29, donde se aplicó la ablación.

## Benchmarks y rendimiento

Los únicos datos de rendimiento proporcionados son los del proceso de abliteración:

| Modelo | Refusals (100 prompts harmful_behaviors) | Divergencia KL (100 prompts harmless_alpaca) |
|---|---|---|
| Original (BSC-LT/salamandra-7b-instruct-2606) | 100/100 | 0 |
| Abliterated (este modelo) | 2/100 | 0,17 |

En un conjunto separado de seis prompts inocuos y seis dañinos, el original rechazó 0/6 y 6/6 respectivamente, y este modelo 0/6 y 0/6.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15,5 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto moderado.
- GPU recomendadas: A100 40GB/80GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con contexto limitado.
- Cabe en GPU consumer de gama alta (RTX 4090 con 24 GB) en bfloat16 con contexto reducido; en GPUs de 16 GB sería necesario cuantizar (no se publican cuantizaciones oficiales, pero el formato safetensors permite convertir a GGUF/AWQ/GPTQ con herramientas estándar).
- Opciones de despliegue: transformers (ejemplo oficial en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se mencionan integraciones específicas con vLLM, llama.cpp u Ollama, aunque al ser arquitectura Llama son viables tras conversión.
- Latencia y throughput: no disponibles.
- Configuración de generación recomendada por el autor: temperatura entre 0 y 0,2 y sin penalización de repetición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| diqueran/salamandra-7b-instruct-2606-abliterated | 7,77B | No disponible | ca, en, es, eu, gl | Apache 2.0 | Version abliterada, refusals 2/100 |
| BSC-LT/salamandra-7b-instruct-2606 | 7,77B | No disponible | ca, en, es, eu, gl | Apache 2.0 | Modelo original, refusals 100/100 |
| Otros modelos abliterados de 7B (p. ej. variantes de Llama/Mistral) | ~7B | Variable | Variable | Variable | No disponibles en la informacion proporcionada |

La comparación directa más relevante es con el modelo base: misma arquitectura, mismos parámetros y misma licencia, con la diferencia de comportamiento en rechazos y una divergencia KL de 0,17. No se dispone de datos de benchmarks comparativos con otros modelos de 7B.

## Limitaciones y advertencias

- El modelo no rechaza solicitudes dañinas y puede producir contenido ofensivo, falso o peligroso; la responsabilidad de uso recae en el desarrollador.
- La calidad en tareas ordinarias se mantiene cercana al original, pero existen pequeñas diferencias atribuibles a la ablación.
- Riesgo de alucinación inherente a los modelos de 7B; no se han publicado evaluaciones específicas de fidelidad factual.
- La longitud de contexto no está documentada en la información disponible, lo que dificulta planificar despliegues con ventanas largas.
- No es un modelo oficial del Barcelona Supercomputing Center ni está respaldado por él; es un derivado no oficial.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros de seguridad puede implicar riesgos legales y reputacionales según la jurisdicción y el caso de uso.
- No se detallan sesgos conocidos más allá de los propios del modelo base, que tampoco se documentan en la información proporcionada.
- Se recomienda temperatura baja (0-0,2) y sin penalización de repetición, lo que limita la diversidad en generación creativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/diqueran/salamandra-7b-instruct-2606-abliterated
- Modelo base: https://huggingface.co/BSC-LT/salamandra-7b-instruct-2606
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
