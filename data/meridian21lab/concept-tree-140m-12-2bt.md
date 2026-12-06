# Meridian21Lab/concept-tree-140m-12.2bt

## Resumen

concept-tree-140m-12.2bt es un modelo base de lenguaje en inglés de 141,5 millones de parámetros desarrollado por Meridian21Lab (proyecto MrCogito), entrenado desde cero sobre 12,2 mil millones de tokens de datos públicos. Su particularidad es el mecanismo de lectura que da nombre al modelo: en lugar de una atención completa sobre todo el contexto, el documento se organiza en un árbol de resúmenes jerárquico, de modo que cada bloque de 512 tokens se agrupa en 64 grupos semánticos y estos se resumen recursivamente en niveles superiores (8 por bloque, luego 8 por cada 4k, 32k y 256k tokens).

El modelo pertenece a una familia de cinco releases de investigación de Meridian21Lab que comparten las mismas capas y la primera etapa de entrenamiento (8.000 millones de tokens con idénticos pesos), diferenciándose en cómo leen el contexto y en las etapas posteriores de entrenamiento. concept-tree añade dos etapas sobre una mezcla revisada con filas de recall (3.500 millones de tokens), una etapa sobre filas de 256k tokens leídas con el árbol (300 millones) y una etapa final de resumen (2 × 200 millones sobre documentos largos).

Es relevante ahora porque demuestra que un modelo de 140M de parámetros puede competir en recuperación de hechos en contexto largo con modelos 2,5 veces mayores: en RULER a 8k tokens obtiene 0,532, a la altura de Granite 4.0 350M (0,538) y por delante de SmolLM2-135M (0,299) o Gemma 3 270M (0,326). Se distribuye como modelo base sin ajuste de instrucciones, pensado para investigación sobre compresión de contexto y razonamiento sobre conceptos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con lectura mediante árbol de resúmenes (perceiver_ar, código personalizado) |
| Parámetros totales | 141.506.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con filas de hasta 256k tokens; evaluación publicada hasta 128k tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere custom_code) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 141,5M de parámetros con una modificación estructural propia: la lectura del contexto se realiza a través de un árbol de resúmenes. Cada bloque de 512 tokens se agrupa en 64 grupos de tokens con significado similar; esos grupos se resumen en el nivel inmediatamente superior (8 resúmenes por bloque) y se vuelven a resumir en niveles de 4k, 32k y 256k tokens, como un índice que combina resúmenes de capítulos y de páginas. Para predecir cada siguiente token, el modelo recorre el árbol desde la cima, sigue las ramas relevantes, lee el resto de ramas como un único resumen y abre palabra por palabra los tokens anteriores que mejor coinciden. El árbol no añade pesos: cada resumen es la suma de sus partes.

El entrenamiento se realizó desde cero sobre 12,2B tokens de datos públicos, con una mezcla que incluye nvidia/Nemotron-CC-v2, Nemotron-CC-Math-v1, Nemotron-Pretraining-Specialized-v1, dclm-edu, subconjuntos filtrados de Common Pile (Stack v2 edu, Project Gutenberg, arXiv, DOAB, USGPO, UK Hansard), dolma3_longmino_pool y smol-smoltalk. El proceso consta de cuatro etapas: una primera etapa compartida con el resto de la familia (8,0B tokens, mismos pesos), dos etapas sobre la mezcla revisada con filas de recall (3,5B tokens), una etapa sobre filas de 256k tokens leídas con el árbol (0,3B) y una etapa final de resumen (2 × 0,2B sobre documentos largos) que enseña al modelo a trabajar solo con los resúmenes. No se documenta RLHF ni DPO; es un modelo base sin ajuste de instrucciones.

## Capacidades

- Generación de texto autoregresiva en inglés como modelo base (no instruction-tuned).
- Recuperación de hechos en textos largos: RULER con 13 tareas y contexto de 4k a 32k tokens.
- Modelado de lenguaje de documento largo con seguimiento del contexto lejano (hasta 128k tokens en las evaluaciones publicadas).
- Comprensión gramatical en inglés (BLiMP, 67 conjuntos, 0-shot).
- Lectura jerárquica mediante árbol de resúmenes, con capacidad de operar a partir de los resúmenes solos tras la etapa final.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo base).
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: ninguna documentada más allá del mecanismo de árbol de resúmenes (sin visión, audio ni modo thinking).

## Casos de uso

- Investigación sobre compresión de contexto: el modelo sirve como banco de pruebas para estudiar cómo un árbol de resúmenes jerárquico permite retener información de documentos de hasta 256k tokens con solo 140M de parámetros, comparándolo con las otras variantes de la familia (concept-memory, topic-index, catalogue, full-attention).
- Recuperación de hechos en documentación técnica extensa: con 0,532 de acierto en RULER a 8k tokens, puede emplearse para localizar datos concretos en manuales o especificaciones largas, siempre que se integre en un pipeline con prompting adecuado al ser un modelo base.
- Clasificación y extracción sobre contratos o expedientes largos: la lectura por resúmenes permite procesar documentos de decenas de miles de tokens manteniendo referencias a partes lejanas, útil en entornos legales o administrativos donde el contexto supera la ventana típica de modelos pequeños.
- Modelado de lenguaje para evaluación de corpus: su perplejidad de 1,954 bits por byte en WikiText-2 y 0,789 bits por byte en las últimas páginas de documentos de 64k tokens lo hacen útil como referencia para medir la calidad de corpus largos en inglés.
- Fine-tuning ligero para tareas de resumen jerárquico: al ser un modelo base con licencia Apache 2.0 y 141M de parámetros, puede ajustarse en una sola GPU consumer para experimentos de resumen multinivel o indexación semántica de documentos.
- Prototipado de asistentes de lectura de informes anuales: el modelo puede emplearse como componente de un sistema que resume secciones y responde preguntas sobre ellas, aprovechando su capacidad de mantener ganancias de contexto más allá de 64k tokens.
- Educación e investigación académica: su tamaño reducido y su licencia permisiva permiten reproducir experimentos de contexto largo en laboratorios con recursos limitados, sin depender de APIs comerciales.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente).

| Benchmark | Métrica | Resultado |
|---|---|---|
| RULER (13 tareas, 8k tokens) | Acierto en respuestas esperadas (%) | 53,2 |
| RULER (4k tokens) | Acierto (%) | 57,8 |
| RULER (16k tokens) | Acierto (%) | 44,3 |
| RULER (32k tokens) | Acierto (%) | 43,3 |
| BLiMP (67 conjuntos, 0-shot) | Precisión (%) | 80,37 |
| WikiText-2 | Perplejidad por byte (menor es mejor) | 1,954 |
| Documentos de 64k tokens (últimas páginas) | Bits por byte (menor es mejor) | 0,789 |
| Pruebas estándar agregadas | Precisión (%) | 46,2 |

Comparativas citadas en la model card: en RULER a 8k, Granite 4.0 350M obtiene 0,538, SmolLM2-135M 0,299, Gemma 3 270M 0,326 y LFM2.5-350M-Base 0,419. En bits por byte sobre documentos de 64k, SmolLM2-135M obtiene 0,832 y Gemma 3 270M 0,805.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,6 GB en safetensors; en fp16 requiere aproximadamente 0,3 GB de pesos más memoria para activaciones y caché, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). Para contextos de 128k tokens, la memoria de activaciones crece y conviene disponer de 8 GB o más.
- Cabe en GPU consumer: sí, en todas las GPU modernas de NVIDIA, AMD o Apple Silicon.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere el código personalizado del repo); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | RULER 8k | Bits/byte 64k | Licencia |
|---|---|---|---|---|---|
| concept-tree-140m-12.2bt | 141,5M | hasta 256k en entrenamiento | 0,532 | 0,789 | Apache 2.0 |
| concept-memory-140m-11.5bt | ~140M | hasta 256k | no disponible en la información | 0,795–0,812 (rango de la familia) | Apache 2.0 |
| SmolLM2-135M | 135M | no disponible | 0,299 | 0,832 | Apache 2.0 |
| Gemma 3 270M | 270M | no disponible | 0,326 | 0,805 | Gemma license |
| Granite 4.0 350M | 350M | no disponible | 0,538 | no disponible | Apache 2.0 |

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no sigue instrucciones de forma fiable y requiere fine-tuning o prompting específico para tareas conversacionales.
- Solo soporta inglés; el rendimiento en otros idiomas no está documentado.
- Sesgos conocidos: no documentados en la model card; al entrenarse con datos web públicos (Nemotron-CC, Common Pile) es probable que herede sesgos de esas fuentes.
- Riesgo de alucinación: inherente a un modelo de lenguaje base; no se han publicado evaluaciones de factualidad.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente.
- Un solo seed de entrenamiento: los resultados pueden no ser reproducibles con otras semillas.
- El contexto máximo práctico no está claramente delimitado; la evaluación publicada llega a 128k tokens, pero el entrenamiento menciona filas de 256k.
- Requiere `trust_remote_code=True` por el código personalizado, lo que implica ejecutar código del autor.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo base de investigación conviene validar su comportamiento antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Meridian21Lab/concept-tree-140m-12.2bt
- Página del proyecto: https://ai.ksopyla.com/projects/concept-reasoning/
- Código: https://github.com/ksopyla/MrCogito/tree/26f4167b
- Detalles de evaluación: EVALUATION.md (en el repositorio del modelo)
- W&B etapa 1: https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261115_052641_e37a_m120t_trunk
- W&B etapa 2: https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261124_114036_e37a_m120t_decay
- W&B etapa 3: https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261124_190049_e37a_m120t_long
- W&B etapa 4: https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261128_025016_tree_xl_scan_rr_open_m120t_long
- Modelo relacionado concept-memory-140m-11.5bt: https://huggingface.co/Meridian21Lab/concept-memory-140m-11.5bt
- Modelo relacionado topic-index-140m-11.5bt: https://huggingface.co/Meridian21Lab/topic-index-140m-11.5bt
- Modelo relacionado catalogue-150m-11.5bt: https://huggingface.co/Meridian21Lab/catalogue-150m-11.5bt
- Modelo relacionado full-attention-140m-11.5bt: https://huggingface.co/Meridian21Lab/full-attention-140m-11.5bt
