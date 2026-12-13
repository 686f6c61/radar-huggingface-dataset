# LaferriereJC/minimind3-16m-v10-cpt

## Resumen

MiniMind-3 16M v10 CPT Base es un modelo de lenguaje causal de tipo transformer, con 16.963.200 parámetros, desarrollado por LaferriereJC dentro del proyecto MiniMind-3. Se trata de un modelo base (pre-entrenado, sin ajuste de instrucciones) orientado a experimentación con arquitecturas pequeñas y a la investigación sobre eficiencia de entrenamiento. El modelo resuelve la necesidad de disponer de una base ligera y reproducible para estudiar técnicas de expansión de red (Net2Net) y de continuación de pre-entrenamiento (CPT) en entornos de cómputo limitado.

La arquitectura es un transformer causal con 4 capas, dimensión de modelo de 400, 4 cabezas de atención, 2 cabezas KV (atención con grouped-query attention), capa feed-forward de 2811 unidades, 4 iteraciones de bucle (n_loops=4), vocabulario de 1000 tokens y ausencia de atención global tipo NoPE. El modelo se obtuvo mediante expansión Net2Net a partir de un modelo menor de 4M parámetros y se entrenó durante 25 TPP (419,92 millones de tokens), alcanzando una pérdida de entrenamiento (ntp) de 1,2296 y de validación de 1,2526.

Es relevante ahora porque demuestra un flujo de trabajo de escalado progresivo de modelos muy pequeños con presupuesto de cómputo reducido, y porque publica checkpoints intermedios y variantes (lectura comprensiva e instrucciones) que permiten reproducir el proceso. Su vocabulario de solo 1000 tokens y su tamaño lo sitúan como una pieza educativa o de prototipado, no como un modelo de producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (minimind_v2), 4 capas, d=400, 4 cabezas, 2 cabezas KV, ffn_hidden=2811, n_loops=4, sin atención global NoPE |
| Parametros totales | 16.963.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El modelo es un transformer causal con atención multi-cabeza con grouped-query attention (4 cabezas de consulta y 2 de clave-valor), capa feed-forward de 2811 unidades y 4 iteraciones de bucle internas (n_loops=4), una variante de reutilización de capas que aumenta la profundidad efectiva sin incrementar el número de parámetros. El vocabulario es de solo 1000 tokens, lo que limita severamente la cobertura léxica y lo aleja de los tokenizadores BPE habituales de miles o decenas de miles de entradas.

El entrenamiento consistió en una continuación de pre-entrenamiento (CPT) de 25 TPP, es decir, 419,92 millones de tokens, partiendo de un modelo de 4M parámetros expandido mediante Net2Net. No se menciona en la información disponible el uso de RLHF, DPO ni ajuste por preferencias; el checkpoint publicado es una base pre-entrenada, y las variantes de instrucciones (SFT de 1 época) se publican como modelos separados. Los resultados de pérdida reportados son train_ntp=1,2296 y val_ntp=1,2526.

## Capacidades

- Generación de texto causal a nivel de token, limitada por un vocabulario de 1000 entradas.
- Modelo base sin ajuste de instrucciones: no está alineado para seguir instrucciones ni para conversar de forma fiable.
- Razonamiento y matemáticas: no disponible como capacidad verificada; el tamaño y el vocabulario reducen su viabilidad práctica.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el vocabulario de 1000 tokens no permite una cobertura multilingüe realista.
- Capacidades especiales: no disponible (sin visión, audio ni modo de razonamiento explícito).

## Casos de uso

- Investigación sobre escalado Net2Net: el modelo sirve para reproducir y analizar la expansión de un modelo de 4M a 16M parámetros y medir el impacto en la pérdida de validación, gracias a la publicación de checkpoints intermedios.
- Estudio de continuación de pre-entrenamiento (CPT): permite experimentar con presupuestos de 25 TPP y comparar curvas de pérdida frente a entrenamientos desde cero.
- Prototipado de pipelines de entrenamiento: su tamaño reducido permite iterar rápidamente en bucles de entrenamiento, tokenizadores y configuraciones de atención en una sola GPU.
- Evaluación de arquitecturas con bucles de capas (n_loops): útil para medir el efecto de la reutilización de capas en modelos pequeños y su relación con la pérdida.
- Docencia y divulgación: adecuado para explicar el funcionamiento interno de un transformer causal con vocabulario mínimo y pesos abiertos.
- Base para ajuste supervisado (SFT): el autor publica variantes de instrucciones derivadas de este checkpoint, por lo que sirve como punto de partida para experimentos de alineación a pequeña escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento reportados son las pérdidas de entrenamiento y validación: train_ntp=1,2296 y val_ntp=1,2526 tras 25 TPP (419,92 millones de tokens).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 16,96M de parámetros (unos 68 MB de pesos); en fp16, unos 34 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para inferencia; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM, y también en CPU.
- Opciones de despliegue: no se especifican en la información disponible; el uso de custom_code y safetensors sugiere carga mediante transformers con código personalizado. No hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMind-3 16M v10 CPT Base | 16,96M | no disponible | apache-2.0 | Hugging Face |
| MiniMind-3 4M v10 CPT | ~4M | no disponible | apache-2.0 | Hugging Face (checkpoint de origen) |
| MiniMind-3 16M v10 bal-rc-r10 | 16,96M | no disponible | apache-2.0 | Hugging Face (variante de lectura comprensiva) |
| MiniMind-3 16M v10 bal-inst-sft | 16,96M | no disponible | apache-2.0 | Hugging Face (variante SFT) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con modelos de la misma categoría; la comparación se limita a las variantes publicadas por el mismo autor.

## Limitaciones y advertencias

- Vocabulario de solo 1000 tokens: cobertura léxica muy limitada, lo que restringe la calidad y la generalidad del texto generado.
- Modelo base sin alineación: no sigue instrucciones ni mantiene conversaciones de forma fiable; para uso conversacional habría que usar la variante SFT.
- Riesgo elevado de alucinación y de texto incoherente por el tamaño reducido y el bajo presupuesto de entrenamiento (419,92 millones de tokens).
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en secuencias largas.
- Idiomas soportados no documentados; no se recomienda su uso en producción multilingüe.
- Licencia apache-2.0: permite uso comercial, pero el modelo no está diseñado ni validado para producción.
- Requiere código personalizado (custom_code) para la carga, lo que puede complicar la integración con herramientas estándar.
- Sin datos de benchmarks ni de evaluación de sesgos: no hay evidencia sobre su comportamiento ético o su robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LaferriereJC/minimind3-16m-v10-cpt
- Checkpoint de origen (4M): https://huggingface.co/LaferriereJC/minimind3-4m-v10-cpt
- Variante de lectura comprensiva: https://huggingface.co/LaferriereJC/minimind3-16m-v10-bal-rc-r10
- Variante de instrucciones (SFT): https://huggingface.co/LaferriereJC/minimind3-16m-v10-bal-inst-sft
