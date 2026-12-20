# Meridian21Lab/concept-tree-140m-12.2bt

## Resumen

`concept-tree-140m-12.2bt` es un modelo de lenguaje base en inglés de 141,5 millones de parámetros desarrollado por Meridian21Lab dentro del proyecto MrCogito. Su rasgo diferencial es el mecanismo de lectura que da nombre al modelo: en lugar de atender a todo el contexto de forma plana, organiza el texto previo en un árbol jerárquico de resúmenes (bloques de 512 tokens agrupados en 64 grupos semánticos, resumidos a su vez en niveles de 4k, 32k y 256k tokens) y recorre ese árbol para decidir qué ramas leer en detalle y cuáles en forma de resumen. El árbol no añade parámetros: cada resumen es la suma de sus partes.

El modelo se entrena desde cero sobre 12,2B tokens de datos públicos (Nemotron-CC v2, DCLM-Edu, The Pile, Dolma3, SmolTalk y otros) y no está ajustado por instrucciones. Es una publicación de investigación con una única semilla de entrenamiento, orientada a explorar la compresión de documentos largos en conceptos con el objetivo declarado de alcanzar contextos de unos 10M de tokens. Su relevancia actual radica en que, con un presupuesto de cómputo muy reducido, compite con modelos de hasta 350M de parámetros en recuperación de hechos en textos largos (RULER) y en modelado de documentos de 64k tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `perceiver_ar` (transformer autorregresivo con lectura mediante árbol de conceptos; código personalizado) |
| Parámetros totales | 141.506.176 (141,5M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con filas de hasta 256k tokens; evaluación publicada hasta 32k (RULER) y 64k (bits por byte) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`, con `custom_code`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer autorregresivo de tipo perceiver (`perceiver_ar`) con una innovación central: la memoria de contexto se mantiene como un árbol de resúmenes. Cada bloque de 512 tokens se reparte en 64 grupos de tokens con significado similar; esos grupos se resumen de nuevo en cada nivel superior (8 por bloque, luego 8 por cada 4k, 32k y 256k tokens), funcionando como un índice de contenidos sobre resúmenes de capítulos y páginas. Para predecir cada token, el modelo recorre el árbol desde la raíz, sigue las ramas relevantes, lee el resto de ramas como un único resumen y abre los tokens anteriores que mejor encajan palabra por palabra. Los resúmenes son sumas de sus partes, por lo que el árbol no incorpora pesos adicionales.

El entrenamiento consta de varias fases sobre un total de 12,2B tokens. Comparte los pesos de la primera etapa (8,0B tokens) con `concept-memory-140m-11.5bt`, y a partir de ahí añade dos etapas sobre una mezcla revisada con filas de recuperación (3,5B tokens), una etapa sobre filas de 256k tokens leídas con el árbol (0,3B) y una etapa de resumen (2 × 0,2B sobre documentos largos) que enseña al modelo a trabajar solo con los resúmenes. Los datos provienen de Nemotron-CC v2, Nemotron-CC-Math v1, Nemotron-Pretraining-Specialized v1, DCLM-Edu, StackV2 filtrado educativo, Project Gutenberg, arXiv, DOAB, USGPO, UK Hansard, Dolma3 LongMino y SmolTalk. No se menciona RLHF ni DPO: es un modelo base sin ajuste por instrucciones.

## Capacidades

- Generación de texto en inglés como modelo base (sin ajuste de instrucciones).
- Recuperación de hechos en documentos largos mediante el árbol de resúmenes (RULER hasta 32k tokens evaluados).
- Modelado de lenguaje de documentos extensos (evaluado en documentos de 64k tokens mediante bits por byte).
- Conocimiento gramatical del inglés (BLiMP 0-shot, 67 conjuntos).
- Razonamiento matemático básico por inclusión de Nemotron-CC-Math en el entrenamiento (sin benchmarks publicados).
- Capacidad de trabajar a partir de resúmenes únicamente, gracias a la etapa final de entrenamiento.
- No dispone de tool calling, function calling, modo agente, visión, audio ni modo de razonamiento explícito (etiquetas think) según la información disponible.

## Casos de uso

- Recuperación de hechos en documentos largos: el modelo puede localizar información enterrada en textos de decenas de miles de tokens gracias al recorrido del árbol de resúmenes, que le permite abrir solo las ramas relevantes en lugar de atender a todo el contexto.
- Modelado y compresión de corpus documentales: útil como base para experimentos de compresión de texto largo en conceptos, ya que su etapa final entrena al modelo a operar sobre resúmenes jerárquicos.
- Investigación en arquitecturas de contexto largo: sirve como punto de partida reproducible (una semilla, licencia Apache 2.0) para estudiar mecanismos de memoria jerárquica frente a atención completa.
- Evaluación comparativa de mecanismos de lectura: la familia Meridian21 comparte la primera etapa de entrenamiento, lo que permite aislar el efecto del mecanismo de lectura en pruebas controladas.
- Filtrado y clasificación de documentos extensos: como modelo base puede adaptarse con fine-tuning a tareas de extracción o etiquetado sobre textos largos, aprovechando su bajo coste de inferencia (141,5M parámetros).
- Prototipado en entornos con recursos limitados: su tamaño permite ejecutarlo en GPU de consumo para experimentos de generación de texto y análisis de documentos en inglés.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Benchmark | Métrica | Resultado |
|---|---|---|
| RULER (13 tareas, 8k tokens) | Proporción de respuestas esperadas encontradas (%) | 53,2 |
| BLiMP (67 conjuntos, 0-shot) | Precisión (%) | 80,37 |
| WikiText-2 | Perplejidad por byte (menor es mejor) | 1,954 |

Resultados adicionales citados en la model card:

| Benchmark | Resultado de concept-tree-140m-12.2bt | Comparación |
|---|---|---|
| RULER 4k / 8k / 16k / 32k | 0,578 / 0,532 / 0,443 / 0,433 | topic-index-140m-11.5bt: 0,541 / 0,540 / 0,439 / 0,390 |
| RULER 8k | 0,532 | Granite 4.0 350M: 0,538; SmolLM2-135M: 0,299; Gemma 3 270M: 0,326; LFM2.5-350M-Base: 0,419 |
| Bits por byte en últimas páginas de 55 documentos de 64k | 0,789 | SmolLM2-135M: 0,832; Gemma 3 270M: 0,805; modelos previos de Meridian21: 0,795–0,812 |
| Pruebas estándar (conjunto no detallado) | 46,2 % | modelos previos de Meridian21: 46,2–46,5 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 141,5M de parámetros en fp16 el peso ronda los 0,3 GB, y el repositorio completo ocupa 0,6 GB.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU de consumo moderna debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM (no se especifican modelos concretos).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere `custom_code`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto evaluado | RULER 8k | Bits por byte (64k) | Licencia |
|---|---|---|---|---|---|
| concept-tree-140m-12.2bt | 141,5M | 32k (RULER), 64k (bpb) | 0,532 | 0,789 | Apache 2.0 |
| SmolLM2-135M | 135M | no disponible | 0,299 | 0,832 | no disponible |
| Gemma 3 270M | 270M | no disponible | 0,326 | 0,805 | no disponible |
| Granite 4.0 350M | 350M | no disponible | 0,538 | no disponible | no disponible |
| LFM2.5-350M-Base | 350M | no disponible | 0,419 | no disponible | no disponible |
| topic-index-140m-11.5bt | 140M | 32k | 0,540 | no disponible | Apache 2.0 (misma familia) |

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde de forma fiable a prompts conversacionales ni sigue instrucciones complejas sin fine-tuning.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Publicado como investigación con una única semilla de entrenamiento; no hay validación multi-semilla de la estabilidad de los resultados.
- Los benchmarks son declarados por el autor y figuran como no verificados (`verified: false`).
- Riesgo de alucinación propio de un modelo base de 141,5M entrenado con 12,2B tokens; no se han publicado evaluaciones de fidelidad factual.
- Sesgos conocidos: no disponibles en la información proporcionada; los datos de entrenamiento incluyen corpus web (Nemotron-CC, DCLM) con los sesgos habituales de ese tipo de fuentes.
- La arquitectura requiere `custom_code` y `trust_remote_code=True`, lo que implica ejecutar código del autor al cargar el modelo.
- Aunque se entrena con filas de 256k tokens, la evaluación publicada de recuperación de hechos llega solo a 32k; el rendimiento más allá de ese punto no está medido.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo base conviene evaluar su calidad antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Meridian21Lab/concept-tree-140m-12.2bt
- Página del proyecto: https://ai.ksopyla.com/projects/concept-reasoning/
- Código: https://github.com/ksopyla/MrCogito/tree/26f4167b
- Detalles de evaluación: EVALUATION.md (referenciado en la model card)
- W&B etapa 1: https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261115_052641_e37a_m120t_trunk
- W&B etapa 2: https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261124_114036_e37a_m120t_decay
- W&B etapa 3: https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261124_190049_e37a_m120t_long
- W&B etapa 4: https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261128_025016_tree_xl_scan_rr_open_m120t_long
- Modelo relacionado: https://huggingface.co/Meridian21Lab/concept-memory-140m-11.5bt
- Modelo relacionado: https://huggingface.co/Meridian21Lab/topic-index-140m-11.5bt
- Modelo relacionado: https://huggingface.co/Meridian21Lab/catalogue-150m-11.5bt
- Modelo relacionado: https://huggingface.co/Meridian21Lab/full-attention-140m-11.5bt
- Versión con más tokens: https://huggingface.co/Meridian21Lab/concept-tree-140m-66.1bt
