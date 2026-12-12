# lucasfrag/fact-checking-abstention-saes

## Resumen

`lucasfrag/fact-checking-abstention-saes` es una colección de autoencoders dispersos (SAE, *sparse autoencoders*) de tipo TopK entrenados sobre el flujo residual de varios modelos de lenguaje instruidos mientras estos leen prompts de verificación de hechos (afirmación + evidencia + instrucciones). El objetivo es estudiar, a nivel mecanístico, cómo decide un modelo que la evidencia es insuficiente y debe abstenerse de emitir un veredicto, es decir, responder NEI ("not enough evidence"). Lo desarrolla el usuario lucasfrag en el marco de un trabajo de fin de máster (PPGCC/PUCRS) sobre verificación automática de hechos.

La motivación técnica es concreta: los SAE genéricos disponibles (por ejemplo, los de Llama Scope) reconstruyen mal la posición de decisión del veredicto porque queda fuera de su distribución de entrenamiento. Estos SAE se entrenan directamente sobre la distribución de la tarea, de modo que la posición de decisión queda dentro de la distribución. El repositorio ocupa 5,1 GB y contiene SAE para Llama-3.1-8B-Instruct, DeepSeek-R1-Distill-Llama-8B, Qwen3-8B, Gemma-3-4B-it y Gemma-4-E4B-it, con un sexto previsto para Ministral-3-8B-Instruct.

No es un modelo generativo: es un conjunto de artefactos de interpretabilidad que se cargan con la librería `sae_lens` y se aplican sobre activaciones residuales de los modelos base correspondientes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Autoencoder disperso TopK (SAE) sobre flujo residual de transformers; diccionario de 8 × d, k = 32 |
| Parámetros totales | No disponible (depende de cada SAE; d_sae entre 20.480 y 32.768 características) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada del modelo base de cada SAE) |
| Tipos de cuantización | No disponible (los SAE se distribuyen en precisión de entrenamiento) |
| Idiomas soportados | No disponible |
| Licencia | other; cada SAE hereda la licencia de su modelo base (Llama 3.1 Community License, MIT, Apache 2.0, Gemma Terms of Use) |
| Formato de pesos | Pesos cargables con `sae_lens` (`SAE.load_from_disk`); formato exacto de fichero no disponible |

Detalle por SAE incluido en el repositorio:

| Modelo base | Capas totales | Capa usada | d residual | d_sae | k | Características muertas | Feature NEI |
|---|---|---|---|---|---|---|---|
| meta-llama/Llama-3.1-8B-Instruct | 32 | 15 | 4.096 | 32.768 | 32 | 2 | 19219 |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | 32 | 16 | 4.096 | 32.768 | 32 | 7 | 25071 |
| Qwen/Qwen3-8B | 36 | 22 | 4.096 | 32.768 | 32 | 7 | 12482 |
| google/gemma-3-4b-it | 34 | 19 | 2.560 | 20.480 | 32 | 212 | 12903 |
| google/gemma-4-E4B-it | 42 | 26 | 2.560 | 20.480 | 32 | 0 | 13247 |
| mistralai/Ministral-3-8B-Instruct-2512 | 34 | por determinar | 4.096 | 32.768 | 32 | — | — |

## Arquitectura y entrenamiento

Cada artefacto es un SAE TopK entrenado sobre el flujo residual (`hook_resid_post`) de una capa concreta de un modelo instruido. La capa se selecciona mediante un barrido por todas las capas: se elige aquella en la que la dirección NEI obtenida por diferencia de medias separa mejor NEI frente a SUP/REF, medida como AUC en un conjunto de validación; en caso de empate a tres decimales se toma la primera capa. El tamaño del diccionario es siempre 8 × d, siguiendo a Gao et al. (2024) y a Llama Scope (He et al., 2024), con k = 32 características activas por token.

El entrenamiento se realiza sobre la propia distribución de la tarea de fact-checking: prompts con afirmación, evidencia e instrucciones, construidos a partir de VitaminC y FEVER. En el caso de DeepSeek-R1-Distill-Llama-8B, la posición de veredicto se define con un bloque de razonamiento vacío. Las activaciones cacheadas en la posición de decisión y las afirmaciones ordenadas se publican en el dataset complementario `lucasfrag/fact-checking-nei-saes-data`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplica al SAE en sí, sino a los modelos base).

## Capacidades

- Extracción de características interpretables del flujo residual de cinco modelos instruidos distintos.
- Localización de una característica NEI concreta por modelo (identificadores 19219, 25071, 12482, 12903 y 13247), que actúa como detector mecanístico de insuficiencia de evidencia.
- Codificación de activaciones residuales en representaciones dispersas de 20.480 o 32.768 dimensiones con 32 activaciones por token.
- Análisis de efectos sobre logits y de características vecinas mediante el visor interactivo.
- Comparación entre etiquetas de referencia (NEI frente a SUP/REF) mediante histogramas de activación.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales: es un instrumento de interpretabilidad, no un modelo de lenguaje.

## Casos de uso

- Investigación en interpretabilidad mecanística: aplicar el SAE sobre activaciones del modelo base para identificar qué direcciones del espacio residual codifican la decisión de abstenerse en tareas de verificación.
- Auditoría de sistemas de fact-checking: monitorizar la activación de la feature NEI durante la inferencia para detectar cuándo el modelo emite un veredicto con evidencia insuficiente, en lugar de abstenerse.
- Comparación entre familias de modelos: al existir SAE para Llama, Qwen, Gemma y DeepSeek, permite estudiar si el circuito de abstención es consistente entre arquitecturas y entrenamientos distintos.
- Detección temprana de alucinación en pipelines de generación aumentada por recuperación: la activación de la feature NEI en la posición de decisión puede usarse como señal auxiliar para enrutar la consulta a revisión humana.
- Docencia y reproducción de experimentos: el par repositorio + dataset permite reproducir el entrenamiento y el análisis de SAE sobre una distribución de tarea concreta.
- Desarrollo de clasificadores de suficiencia de evidencia: las características dispersas extraídas pueden servir como features de entrada para un clasificador ligero de tres clases (SUP, REF, NEI).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas del SAE (número de características muertas y AUC de separación por diferencia de medias en el barrido de capas), sin valores numéricos de AUC.

## Requisitos de hardware

- El repositorio completo ocupa 5,1 GB; cada SAE individual es una fracción de ese tamaño y puede cargarse de forma selectiva con `allow_patterns` en `snapshot_download`.
- Para usar un SAE hay que ejecutar además el modelo base correspondiente: Llama-3.1-8B, DeepSeek-R1-Distill-Llama-8B, Qwen3-8B, Gemma-3-4B-it o Gemma-4-E4B-it.
- VRAM estimada: los modelos de 8B en fp16 requieren en torno a 16 GB solo para pesos, más el coste de las activaciones; los de 4B en torno a 8 GB. Con cuantización de 4 bits los de 8B caben en GPUs de consumo de 8-12 GB, aunque la extracción de activaciones residuales exige precisión y hooks internos.
- GPUs recomendadas: A100 o H100 para extracción de activaciones a escala; RTX 4090 (24 GB) suficiente para los modelos de 8B en fp16; RTX 3090 o 4080 para los de 4B.
- Despliegue: la carga de los SAE se hace con `sae_lens`; el modelo base puede servirse con vLLM o TGI, pero la captura de activaciones residuales requiere acceso a los hooks internos (por ejemplo, mediante TransformerLens o PyTorch directo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Modelo base | Capa | d_sae | k | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este repositorio (Llama-3.1-8B) | Llama-3.1-8B-Instruct | 15 | 32.768 | 32 | Llama 3.1 Community | Público en HF |
| Llama Scope (He et al., 2024) | Llama-3.1-8B | múltiples | 32.768 por capa | variable | Llama 3.1 Community | Público en HF |
| Este repositorio (Qwen3-8B) | Qwen3-8B | 22 | 32.768 | 32 | Apache 2.0 | Público en HF |
| Este repositorio (Gemma-3-4B) | Gemma-3-4B-it | 19 | 20.480 | 32 | Gemma Terms of Use | Público en HF |

La diferencia frente a SAE genéricos como Llama Scope es la distribución de entrenamiento: los de este repositorio se ajustan a la tarea de fact-checking, lo que hace que la posición de decisión del veredicto quede dentro de la distribución y se reconstruya mejor.

## Limitaciones y advertencias

- Es un artefacto de interpretabilidad, no un modelo listo para producción; no genera respuestas ni puede usarse como clasificador sin un pipeline adicional.
- La feature NEI identificada es específica de cada modelo y capa; no es transferible entre modelos.
- El SAE de Gemma-3-4B-it presenta 212 características muertas, un porcentaje notablemente superior al resto (2, 7, 7 y 0), lo que puede degradar la cobertura de conceptos.
- El SAE de Ministral-3-8B-Instruct está planificado pero no publicado; la capa aún no está determinada.
- La licencia es "other" y cada SAE hereda la de su modelo base: el uso comercial del SAE de Llama-3.1 está sujeto a la Llama 3.1 Community License y el de Gemma a los Gemma Terms of Use.
- Los datos complementarios (VitaminC y FEVER) se distribuyen bajo CC BY-SA 3.0, lo que impone condiciones de atribución y compartir igual.
- No se han publicado métricas de rendimiento aguas abajo (por ejemplo, precisión de detección de NEI en producción), por lo que no puede evaluarse su eficacia práctica sin experimentación propia.
- Riesgo de sesgo y de alucinación: no evaluado en la información disponible; los SAE reflejan los sesgos de los modelos base sobre los que se entrenan.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lucasfrag/fact-checking-abstention-saes
- Visor de características: https://huggingface.co/spaces/lucasfrag/fact-checking-nei-saes-viewer
- Dataset complementario: https://huggingface.co/datasets/lucasfrag/fact-checking-nei-saes-data
- Gao et al. (2024), Scaling and Evaluating Sparse Autoencoders: https://arxiv.org/abs/2406.04093
- Schuster et al. (2021), Get Your Vitamin C!: https://arxiv.org/abs/2103.08541
- Thorne et al. (2018), FEVER: https://arxiv.org/abs/1803.05355
- Ferrando et al. (2025), Do I Know This Entity?: https://arxiv.org/abs/2411.14257
- He et al. (2024), Llama Scope: https://arxiv.org/abs/2410.20526
