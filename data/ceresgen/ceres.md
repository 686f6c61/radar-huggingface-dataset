# CeresGen/Ceres

## Resumen

Ceres es un modelo de lenguaje causal compacto desarrollado por CeresGen (AntResearcher), entrenado desde cero sobre texto en ruso, diálogos y tareas básicas de razonamiento y matemáticas. Con aproximadamente 22 millones de parámetros (8 capas, 8 cabezas de atención, d_model=384 y una longitud máxima de 192 tokens), se posiciona como un modelo de juguete experimental orientado a investigación y a entornos con recursos muy limitados, no como un asistente de propósito general.

Su rasgo distintivo es el entrenamiento con etiquetas de razonamiento encadenado (chain-of-thought) delimitadas por etiquetas think, de modo que el modelo genera un paso intermedio de razonamiento antes de la respuesta final. Esto lo hace útil para estudiar cómo emerge el razonamiento en modelos diminutos y para prototipar pipelines de generación con presupuesto de cómputo mínimo.

Es relevante ahora como ejemplo de la ola de modelos minúsculos entrenados desde cero en idiomas distintos del inglés, con licencia MIT y pesos en safetensors. No obstante, su contexto de 192 tokens y su tamaño lo limitan a tareas muy acotadas y a un uso educativo o de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), 8 capas, 8 cabezas de atención, d_model=384 |
| Parametros totales | 21.916.032 (~22 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 tokens (max_len) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

Ceres es un transformer causal decoder-only de arquitectura convencional, con 8 capas, 8 cabezas de atención y una dimensión de modelo de 384, entrenado desde cero sobre texto en ruso, diálogos y tareas básicas de razonamiento y matemáticas. La longitud máxima de secuencia es de 192 tokens, lo que condiciona fuertemente su uso práctico.

El entrenamiento incorpora etiquetas think para forzar la generación de un razonamiento intermedio antes de la respuesta, siguiendo el esquema de chain-of-thought mostrado en la model card (por ejemplo, calcular 15 * 4 paso a paso y luego responder). No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO. El modelo base declarado es AntResearcher/CeresM1-base, sobre el que se ha realizado un ajuste fino para obtener esta variante conversacional.

## Capacidades

- Generación de texto en ruso con formato conversacional básico.
- Razonamiento aritmético sencillo mediante cadenas de pensamiento delimitadas por etiquetas think.
- Respuesta a preguntas de tipo "explica paso a paso" en dominios muy acotados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no, únicamente ruso.
- Capacidades especiales: modo de razonamiento con etiquetas think; sin visión ni audio.

## Casos de uso

- Investigación sobre razonamiento en modelos pequeños: sirve para estudiar cómo y cuándo emerge el chain-of-thought en redes de ~22 M de parámetros, comparando la calidad del paso intermedio frente a la respuesta directa.
- Prototipado educativo: permite montar demos de generación de texto en ruso en portátiles o CPUs sin GPU, gracias a su tamaño de 0,1 GB de pesos.
- Pruebas de pipelines de inferencia: útil como modelo de humo (smoke test) para validar integraciones con vLLM, llama.cpp u Ollama antes de desplegar modelos mayores.
- Generación de respuestas cortas en ruso para formularios o FAQs muy acotadas, siempre que la entrada y la salida quepan en 192 tokens.
- Experimentos de ajuste fino: su licencia MIT y su reducido tamaño lo hacen adecuado como banco de pruebas para técnicas de destilación o LoRA.
- Evaluación de cuantización: permite medir el impacto de distintas cuantizaciones en un modelo diminuto con un coste de cómputo despreciable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (los pesos ocupan unos 0,09 GB); en fp16 o int8, decenas de MB.
- GPU recomendadas: cualquier GPU consumer, incluida una GTX 1050 o una iGPU moderna; también funciona en CPU.
- Cabe en cualquier GPU consumer y en la mayoría de sistemas embebidos.
- Opciones de despliegue: PyTorch nativo, llama.cpp (previa conversión a GGUF), Ollama y vLLM (con soporte para arquitecturas personalizadas).
- Latencia y throughput: no disponibles de forma publicada; por el tamaño, se espera latencia de milisegundos en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ceres (CeresGen) | ~22 M | 192 | ru | MIT | Hugging Face |
| SmolLM-135M (HuggingFace) | 135 M | 2.048 | multilingüe | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B (Alibaba) | 494 M | 32.768 | multilingüe | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1.1 B | 2.048 | inglés | Apache 2.0 | Hugging Face |

Ceres es entre uno y dos órdenes de magnitud menor que estas alternativas y su contexto es mucho más corto, por lo que la comparación solo tiene sentido en el ámbito de modelos experimentales en ruso; para tareas reales, los modelos citados ofrecen mayor cobertura y contexto.

## Limitaciones y advertencias

- Tamaño muy reducido (~22 M de parámetros): la calidad de generación y el conocimiento factual son muy limitados.
- Contexto de solo 192 tokens: no admite conversaciones largas ni documentos extensos.
- Entrenado únicamente en ruso; no responde de forma fiable en castellano ni en otros idiomas.
- Alto riesgo de alucinación y de errores aritméticos fuera de los patrones vistos en entrenamiento.
- Sesgos desconocidos: no se documenta la composición del dataset ni filtros aplicados.
- Licencia MIT: permite uso comercial, pero sin garantías de ningún tipo.
- No apto para producción en atención al cliente ni en tareas que requieran precisión factual.
- El formato de razonamiento con etiquetas think requiere parseo explícito en el pipeline de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CeresGen/Ceres
- Modelo base: https://huggingface.co/AntResearcher/CeresM1-base
- Variante conversacional: https://huggingface.co/AntResearcher/CeresM1-it
