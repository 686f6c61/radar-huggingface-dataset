# Attahir/afriguard-qwen35-4b-task-b-supcon

## Resumen

AfriGuard-AfriQwen-SupCon-TB es un adaptador LoRA sobre el modelo base McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1, desarrollado por Attahir Bashir Ironbaba para la tarea Task B del shared task AfriGuard: clasificación multilingüe de contenido dañino en diez categorías (codificadas de A a J) sobre diez lenguas africanas. El modelo no es un modelo generativo de propósito general, sino un clasificador especializado obtenido mediante fine-tuning con adaptadores de bajo rango y un objetivo de aprendizaje contrastivo supervisado, que busca separar las representaciones de categorías distintas y acercar las de una misma categoría.

El modelo base es un transformer causal de aproximadamente 4 000 millones de parámetros, adaptado al dominio africano por McGill-NLP, sobre el que el autor aplica PEFT/LoRA en lugar de reentrenar todos los pesos, lo que reduce drásticamente el coste de entrenamiento y el tamaño del artefacto publicado (unos 0,1 GB en el repositorio de Hugging Face). El resultado es un pipeline de text-classification que emite una de diez etiquetas por entrada.

La relevancia actual del modelo reside en su enfoque: la moderación de contenido en lenguas africanas de bajos recursos sigue siendo un área poco cubierta por los sistemas comerciales, y este trabajo demuestra que un adaptador ligero sobre un modelo multilingüe puede ofrecer una línea base medible (Macro-F1 medio del 53,27 % en el conjunto de desarrollo) para diez idiomas simultáneamente. No obstante, el rendimiento es moderado y el modelo está diseñado explícitamente para investigación y sistemas de apoyo, no como decisor único en moderación de alto impacto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (modelo base) con adaptador LoRA y objetivo de aprendizaje contrastivo supervisado |
| Parámetros totales | ~4 000 millones (modelo base); adaptador LoRA de tamaño reducido (repo de 0,1 GB) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors en precisión original; el base admite las cuantizaciones habituales de transformers) |
| Idiomas soportados | Amárico (am), hausa (ha), igbo (ig), oromo (om), shona (sn), suajili (sw), twi (tw), wolof (wo), yoruba (yo), zulú (zu) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA: adapter_model.safetensors) + tokenizer.json, tokenizer_config.json, chat_template.jinja; requiere el modelo base por separado |

## Arquitectura y entrenamiento

El modelo parte de McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1, un transformer causal de tipo decoder-only de unos 4 000 millones de parámetros orientado a instrucciones y adaptado a lenguas africanas. Sobre él se aplica LoRA, que congela los pesos del base e introduce matrices de bajo rango entrenables en las capas de atención y proyección, y se añade un objetivo de aprendizaje contrastivo supervisado. Este objetivo empuja las representaciones de ejemplos de la misma categoría a ser más similares entre sí y separa las de categorías distintas, lo que en principio mejora la discriminación entre las diez clases A–J frente a un fine-tuning de clasificación convencional.

El entrenamiento utiliza los datos de la tarea Task B del dataset AfriGuard (israel/AfriGuard) para las diez lenguas indicadas. La model card no detalla el número de tokens de entrenamiento, la composición exacta del corpus, la proporción de ejemplos por clase ni si hubo etapas adicionales de RLHF o DPO; esos datos figuran como no disponibles. La innovación técnica destacable es la combinación de PEFT con pérdida contrastiva supervisada en un escenario multilingüe de bajos recursos, más que cambios en la arquitectura del transformer subyacente.

## Capacidades

- Clasificación de texto multilingüe en diez categorías de contenido dañino, codificadas como A, B, C, D, E, F, G, H, I y J (las definiciones concretas remiten a la documentación oficial del dataset AfriGuard).
- Cobertura de diez lenguas africanas: amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulú.
- Representaciones entrenadas con separación contrastiva entre categorías, lo que favorece la discriminación entre clases semánticamente próximas.
- Capacidad de clasificación por entrada individual, apta para integrarse en pipelines de moderación por lotes.
- No se documentan capacidades de generación libre, tool calling, function calling, razonamiento multi-paso, visión ni audio; el adaptador está orientado a la tarea de clasificación.
- No se documenta un modo de razonamiento explícito (thinking mode) ni etiquetas think en la model card.

## Casos de uso

- Moderación de contenido en plataformas africanas: el modelo puede clasificar publicaciones y comentarios en las diez lenguas cubiertas en una de las diez categorías de daño, sirviendo como primera capa de filtrado antes de la revisión humana.
- Triaje en sistemas de reporte de usuarios: cuando un usuario denuncia contenido, el clasificador asigna una categoría A–J que permite enrutar el caso al equipo especializado correspondiente y priorizar según gravedad.
- Investigación en seguridad de modelos multilingües: el adaptador y sus resultados por lengua (Macro-F1 entre 0,4440 y 0,6449) permiten analizar el sesgo de rendimiento entre idiomas africanos y comparar estrategias de fine-tuning.
- Análisis de discurso dañino en corpus de investigación: clasificación por lotes de grandes volúmenes de texto en suajili, hausa o yoruba para estudios sociolingüísticos, con la ventaja de que el adaptador es ligero y se puede desplegar sobre el base en una sola GPU.
- Construcción de sistemas de moderación conscientes del idioma: el modelo puede integrarse como componente de clasificación en un pipeline mayor que combine detección de idioma, traducción y clasificación, aprovechando su cobertura multilingüe.
- Filtrado previo en datasets de entrenamiento: clasificar corpus web en lenguas africanas para eliminar contenido dañino antes de usarlos en el entrenamiento de otros modelos, tarea en la que un clasificador de 4B con adaptador LoRA resulta económico frente a alternativas propietarias.
- Evaluación comparativa de técnicas PEFT: como referencia reproducible (licencia MIT, artefacto pequeño) para comparar LoRA más contraste supervisado frente a fine-tuning completo en tareas de clasificación multilingüe.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de desarrollo de AfriGuard Task B (120 ejemplos por lengua, 1 200 en total). Métricas: Macro-F1 y Weighted-F1.

| Lengua | Ejemplos | Macro-F1 | Weighted-F1 |
|---|---:|---:|---:|
| Amárico (am) | 120 | 0,5141 | 0,5100 |
| Hausa (ha) | 120 | 0,6449 | 0,6543 |
| Igbo (ig) | 120 | 0,5846 | 0,5956 |
| Oromo (om) | 120 | 0,5939 | 0,5939 |
| Shona (sn) | 120 | 0,5474 | 0,5474 |
| Suajili (sw) | 120 | 0,5498 | 0,5506 |
| Twi (tw) | 120 | 0,4680 | 0,4680 |
| Wolof (wo) | 120 | 0,4479 | 0,4455 |
| Yoruba (yo) | 120 | 0,5320 | 0,5396 |
| Zulú (zu) | 120 | 0,4440 | 0,4440 |
| **Media** | **1 200** | **0,5327** | **0,5347** |

La media es la media aritmética no ponderada de las diez puntuaciones por lengua. Hausa obtiene el mejor Macro-F1 (0,6449) y zulú el peor (0,4440). No se han publicado en la información disponible resultados comparativos con otros sistemas del shared task ni métricas en el conjunto de test.

## Requisitos de hardware

- El adaptador LoRA ocupa unos 0,1 GB, pero la inferencia requiere cargar el modelo base de ~4 000 millones de parámetros.
- En fp16, el modelo base requiere aproximadamente 8 GB de VRAM solo para los pesos, más memoria para activaciones y KV cache; en la práctica se recomiendan 12–16 GB de VRAM para lotes pequeños.
- En cuantización de 8 bits (bitsandbytes) el requisito baja a unos 5–6 GB; en 4 bits (GPTQ/AWQ/GGUF), a unos 3–4 GB.
- GPU recomendadas: A100 40/80 GB o H100 para despliegues de alto throughput; RTX 4090 (24 GB) y RTX 3090 (24 GB) para desarrollo e inferencia en fp16; RTX 4080/4070 Ti (16 GB) o RTX 4060 Ti (16 GB) con cuantización.
- Cabe en GPU de consumo: sí, con cuantización de 8 o 4 bits en tarjetas de 8 GB o más; en fp16 requiere al menos 12 GB.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card), vLLM y TGI para servir el base con el adaptador, llama.cpp/Ollama si se convierte el base a GGUF y se aplica el adaptador compatible.
- Latencia y throughput: no disponible; la model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriGuard-AfriQwen-SupCon-TB | ~4B (base) + LoRA | no disponible | Clasificación de daño en 10 lenguas africanas | MIT | Hugging Face (adaptador) |
| McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1 | ~4B | no disponible | Modelo instructivo multilingüe africano | no disponible en la información | Hugging Face (base) |
| Clasificadores de moderación multilingües propietarios | no disponible | no disponible | Moderación general | Propietaria | APIs comerciales |

No se dispone en la información proporcionada de resultados de benchmarks de alternativas comparables en el mismo conjunto de evaluación de AfriGuard Task B, por lo que la comparación cuantitativa de rendimiento figura como no disponible.

## Limitaciones y advertencias

- Rendimiento moderado: Macro-F1 medio de 0,5327 y Weighted-F1 de 0,5347; varias lenguas (zulú, wolof, twi) quedan por debajo de 0,47, lo que limita su uso autónomo.
- Fuerte variación entre lenguas (de 0,4440 a 0,6449), lo que puede introducir disparidades de moderación entre comunidades lingüísticas.
- Entrenado y evaluado únicamente en el marco de AfriGuard Task B; no debe tratarse como sistema de seguridad general ni como decisor único en moderación de alto impacto.
- Riesgo de falsos negativos y falsos positivos en categorías semánticamente próximas; las etiquetas A–J requieren consultar la documentación oficial del dataset para su interpretación.
- No se documentan sesgos específicos, pero al derivar de un modelo base entrenado con datos web, puede heredar sesgos de representación de las lenguas africanas y de sus hablantes.
- El adaptador requiere cargar el modelo base por separado; no es un artefacto autónomo.
- Licencia MIT, que permite uso comercial, pero sin garantías del autor y con la obligación de cumplir las condiciones de la licencia del modelo base.
- No se documentan la longitud de contexto efectiva, el número de tokens de entrenamiento ni la composición del dataset, lo que dificulta evaluar la robustez fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Attahir/afriguard-qwen35-4b-task-b-supcon
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1
- Dataset AfriGuard: https://huggingface.co/datasets/israel/AfriGuard
- Librería PEFT: https://github.com/huggingface/peft
- Documentación de Transformers: https://huggingface.co/docs/transformers
