# LaferriereJC/minimind3-16m-v11-moe-sft

## Resumen

MiniMind-3 16M v11 MoE+MQA 4-Lane SFT es un modelo de lenguaje de muy pequeño tamaño (aproximadamente 21,8 millones de parámetros según los metadatos del Hub) desarrollado por el usuario LaferriereJC y publicado en Hugging Face. Se trata de un experimento de la familia MiniMind orientado a explorar arquitecturas MoE (Mixture of Experts) con atención MQA (Multi-Query Attention) en un régimen de parámetros extremadamente reducido, y ha sido sometido a una fase de ajuste supervisado (SFT) de una época.

El modelo resulta relevante como caso de estudio para quienes investigan el entrenamiento y despliegue de LLMs en entornos con recursos muy limitados: su huella de memoria en inferencia es de aproximadamente 1,64 GiB en el entorno de evaluación reportado, y su velocidad medida es de unas 10,22 tokens por segundo. Sin embargo, los resultados de evaluación publicados por el autor son muy bajos (tasa de acierto del 6,72 % sobre 134 tareas), lo que indica que se trata de un artefacto experimental y no de un modelo listo para producción.

La información disponible es escasa: no se declaran licencia, idiomas ni pipeline, y el repositorio aparece con tamaño 0.0 GB pese a contener pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE (Mixture of Experts) y MQA (Multi-Query Attention), etiqueta `minimind_v2` con código personalizado |
| Parametros totales | 21.776.000 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como "MiniMind-3 16M v11 MoE+MQA 4-Lane SFT", lo que sugiere una arquitectura transformer con capas de mezcla de expertos y atención multi-query, además de algún esquema interno denominado "4-Lane". El Hub lo etiqueta con `minimind_v2` y `custom_code`, lo que implica que la carga del modelo requiere código personalizado del repositorio. El número de parámetros activos por token no se declara.

El entrenamiento reportado incluye una fase de SFT de una época sobre una base identificada como `sft_epoch1` dentro de una ejecución en A100 (`e2e_exact_v6_16m_v11_moe_20261201`). No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La evaluación se realizó con el método `set_adapter_stacked` y sin adaptadores adicionales.

## Capacidades

- Generación de texto básica en un régimen de parámetros muy reducido (aproximadamente 22 millones).
- Razonamiento y matemáticas: la evaluación reporta 0 aciertos sobre 50 tareas de Math.
- Código: 0 aciertos sobre 3 tareas de Code.
- Instrucciones: 0 aciertos sobre 31 tareas de Instruction.
- Comprensión lectora: 9 aciertos sobre 50 tareas de ReadingComp (18 % de acierto en ese dominio).
- Etiquetas think: la métrica `closed_think_rate` de 0,8657 indica que el modelo emite y cierra etiquetas think en la mayoría de las tareas, aunque no se especifica el mecanismo exacto.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación educativa sobre arquitecturas MoE a pequeña escala: el modelo sirve para estudiar cómo se comporta una mezcla de expertos con ~22 millones de parámetros y atención multi-query en tareas de razonamiento, comparando curvas de entrenamiento y estabilidad.
- Experimentos de ajuste fino (SFT) reproducibles: al ser un checkpoint pequeño con código personalizado, es adecuado como banco de pruebas para validar pipelines de SFT en una sola GPU consumer antes de escalar a modelos mayores.
- Evaluación de técnicas de cuantización y despliegue: su reducido tamaño permite medir latencia y consumo de memoria (el autor reporta ~1,64 GiB de pico) en formatos como GGUF o safetensors sin necesidad de hardware de datacenter.
- Estudio de comportamiento de etiquetas think: la métrica `closed_think_rate` permite analizar si el modelo cierra correctamente sus bloques de razonamiento, un fenómeno relevante en modelos con modo de pensamiento.
- Docencia y divulgación: útil para ilustrar de forma práctica las diferencias entre arquitecturas densas y MoE, y entre MHA y MQA, con un modelo que cabe en memoria de forma trivial.
- Prototipado de pipelines de evaluación automática: el JSON de evaluación incluido en la model card (dominios Code, Instruction, Math y ReadingComp) sirve como plantilla para construir harness de evaluación propios.

No se recomienda su uso en atención al cliente, generación de código en producción ni tareas que requieran fiabilidad, dado que la tasa de acierto global es del 6,72 %.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la evaluación publicada en la model card:

| Metrica | Valor |
|---|---|
| Total de tareas | 134 |
| Aciertos | 9 |
| Tasa de acierto global | 0,0672 (6,72 %) |
| `closed_think_rate` | 0,8657 |
| Macro F1 | 0,045 |
| Code (aciertos/total) | 0 / 3 (0,0 %) |
| Instruction (aciertos/total) | 0 / 31 (0,0 %) |
| Math (aciertos/total) | 0 / 50 (0,0 %) |
| ReadingComp (aciertos/total) | 9 / 50 (18,0 %) |
| Pico de memoria | 1,641 GiB |
| Velocidad | 10,22 tokens/s |
| Tiempo por 512 tokens | 50,1 s |
| Tiempo total de evaluación | 297,56 s |
| Método de evaluación | `set_adapter_stacked` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,64 GiB de pico según la evaluación del autor; en la práctica, un modelo de ~22 millones de parámetros en fp16 ocupa del orden de decenas de megabytes de pesos, por lo que la mayor parte del consumo proviene de activaciones y buffers de atención.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor evaluó en una A100, pero el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2-4 GB de VRAM libre.
- Opciones de despliegue: al usar `custom_code` y la arquitectura `minimind_v2`, la carga requiere el código del repositorio; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI. La vía más directa es `transformers` con `trust_remote_code=True`.
- Latencia y throughput estimados: 10,22 tokens/s y 50,1 s por cada 512 tokens en el entorno de evaluación reportado (A100).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMind-3 16M v11 MoE+MQA SFT | 21,8 M | no disponible | 6,72 % de acierto en 134 tareas | no disponible | Hugging Face |
| MiniMind-2 (familia base) | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face |
| Modelos densos de ~20-30 M (p. ej. GPT-2 small, 124 M) | 124 M | 1024 | no disponible en esta ficha | no disponible | Hugging Face |
| SmolLM-135M | 135 M | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- Rendimiento muy bajo: tasa de acierto global del 6,72 % y macro F1 de 0,045; 0 aciertos en Math, Code e Instruction.
- Sesgos conocidos: no disponibles, pero un modelo de este tamaño entrenado con datos no especificados presenta riesgo alto de sesgos y de contenido incoherente.
- Riesgo de alucinación: muy elevado, dado el tamaño y los resultados de evaluación.
- Limitaciones de contexto e idioma: no se declara longitud de contexto ni idiomas soportados.
- Restricciones de licencia: la licencia no está declarada, por lo que no se puede asumir uso comercial permitido.
- Requiere `trust_remote_code=True` por el uso de `custom_code` y la arquitectura `minimind_v2`; esto implica ejecutar código del autor.
- El repositorio figura con tamaño 0.0 GB, lo que puede indicar que los pesos no están realmente subidos o que el metadato no se ha actualizado; conviene verificar la integridad de los archivos antes de usarlo.
- No apto para producción: es un artefacto experimental de investigación.
- La evaluación publicada se realizó con un harness propio y sin adaptadores (`adapters: {}`), por lo que los números no son directamente comparables con benchmarks estándar.

## Enlaces

- Hugging Face: https://huggingface.co/LaferriereJC/minimind3-16m-v11-moe-sft
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
