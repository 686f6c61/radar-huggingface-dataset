# dadu/tony-1-webgpu

## Resumen

Tony 1 es un modelo de lenguaje bilingüe (inglés/alemán) de 294,55 millones de parámetros desarrollado por LoseyLabs (publicado en Hugging Face bajo el usuario dadu). Su particularidad no es el tamaño, sino el método de entrenamiento: se ha construido desde cero sin retropropagación end-to-end, sin backpropagation through time (BPTT) y sin autodiferenciación, sustituyendo el gradiente global por una asignación de crédito analítica y local por bloques. La arquitectura combina dinámicas de redes neuronales de impulsos (spiking neural networks) con atención causal y compuertas dispersas, lo que lo sitúa en la intersección entre los modelos de lenguaje convencionales y la investigación en aprendizaje local.

El modelo se distribuye en un formato de cuantización específico para WebGPU, con matrices del cuerpo en INT4 asimétrico y embeddings/cabeza de salida en INT8, sumando unos 188 MB repartidos en nueve fragmentos. Esto permite ejecutarlo íntegramente en el navegador, con aceleración por GPU o fallback a CPU. La relevancia actual es doble: por un lado, explora una vía de entrenamiento alternativa a la retropropagación clásica; por otro, demuestra un pipeline de despliegue en el cliente (edge) para modelos de lenguaje pequeños.

La ficha se basa exclusivamente en la model card publicada; no hay información sobre benchmarks comparativos, datos de entrenamiento detallados ni resultados de evaluación estándar más allá de las métricas de checkpoint declaradas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con dinámicas spiking: 4 bloques desacoplados de 2 capas, capa LIF recurrente en bloque 0, compuertas spiking dispersas en capas 1-7, atención causal con Half-Induction RoPE |
| Parametros totales | 294,55 M |
| Parametros activos | no disponible (no es MoE; la dispersión es a nivel de compuertas spiking, ~70 % de sparsez en capas 1-7) |
| Longitud de contexto | no disponible (la model card no declara ventana de contexto; L = 8 se refiere a la profundidad de bloques, no a tokens) |
| Tipos de cuantizacion | INT4 asimétrico group-64 (q4_g64) para las 60 matrices del cuerpo; INT8 asimétrico group-64 (q8_g64) para embeddings y cabeza LM; FP16/FP32 para tensores recurrentes y 1D |
| Idiomas soportados | Inglés (en) y alemán (de) |
| Licencia | MIT |
| Formato de pesos | Pesos cuantizados para WebGPU (q4_g64 / q8_g64), repartidos en 9 shards; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo se organiza en cuatro bloques desacoplados de dos capas cada uno, con dimensión D = 1536, H = 12 cabezas de atención, n_sp = 4608 y vocabulario V = 12.288. La primera capa del bloque 0 es una capa recurrente leaky integrate-and-fire (LIF) con matriz block-diagonal de 16 × 288 × 288 y adaptación de frecuencia de disparo. Las capas 1 a 7 emplean compuertas spiking multiplicativas con una dispersión aproximada del 70 %, estabilizadas mediante umbrales homeostáticos (bh) que el autor declara con 0,0 % de neuronas muertas. La atención es causal con Half-Induction RoPE: las cabezas 0 a 5 indexan claves del token anterior y las cabezas 6 a 11 indexan claves del token actual.

El entrenamiento prescinde de retropropagación end-to-end: cada bloque de dos capas calcula su propio gradiente local de forma analítica, ningún gradiente cruza entre bloques y el 0 % de BPTT fluye hacia atrás en el tiempo. Las salidas intermedias de cada bloque se proyectan directamente a través de la cabeza de salida compartida con una mezcla de 0,45 × señal local + 0,55 × broadcast de la capa superior. El checkpoint publicado corresponde al paso 122.000, tras aproximadamente 2.000 millones de tokens, con BPB = 0,977, perplejidad geométrica de 13,00 y 0,0 % de neuronas muertas. No se detalla la composición del corpus de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto en inglés y alemán.
- Razonamiento de secuencia corta condicionado por la arquitectura recurrente LIF y las compuertas spiking.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso explícito.
- Capacidades multilingües limitadas a los dos idiomas del entrenamiento (en, de).
- No se declara visión, audio ni modo de razonamiento extendido (thinking mode).
- Inferencia local en navegador mediante WebGPU, con fallback a CPU.

## Casos de uso

- Demostración educativa de aprendizaje local: el modelo sirve para ilustrar en cursos y laboratorios cómo se entrena una red de lenguaje sin retropropagación end-to-end, inspeccionando la asignación de crédito por bloque y las dinámicas LIF.
- Inferencia en el cliente sin servidor: al ocupar unos 188 MB en formato cuantizado, puede cargarse en una pestaña del navegador vía WebGPU para tareas de autocompletado o generación breve sin enviar datos a un backend.
- Prototipado de asistentes bilingües de bajo coste: para aplicaciones en inglés y alemán que requieran un modelo pequeño embebido en una aplicación web, con licencia MIT que facilita la integración.
- Investigación en redes spiking: permite experimentar con compuertas dispersas, umbrales homeostáticos y adaptación de frecuencia de disparo en un LM funcional, comparando su comportamiento con transformers densos del mismo tamaño.
- Generación de texto en entornos con restricciones de privacidad: al ejecutarse localmente, es apto para borradores o respuestas en dominios donde no se permite el envío de prompts a servidores externos.
- Base para fine-tuning con reglas locales: investigadores que quieran sustituir o modificar la regla de aprendizaje por bloque pueden partir de este checkpoint como referencia reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas métricas declaradas por el autor son las del checkpoint en el paso 122.000:

| Metrica | Valor |
|---|---|
| Bits por byte (BPB) | 0,977 |
| Perplejidad geométrica | 13,00 |
| Neuronas muertas | 0,0 % |
| Tokens de entrenamiento | ~2,0 B |
| Paso de checkpoint | 122.000 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete completo de pesos ocupa ~188 MB, por lo que en FP16 equivalentes rondaría los 0,6 GB y en el formato cuantizado cabe holgadamente en cualquier GPU integrada o dedicada reciente.
- GPU recomendadas: cualquier GPU con soporte WebGPU (por ejemplo, integradas Intel/AMD recientes, Apple Silicon y GPUs dedicadas NVIDIA/AMD en navegadores compatibles); no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, dado el tamaño reducido del artefacto cuantizado.
- Opciones de despliegue: WebGPU en navegador (demo en loseylabs.ai/tony) con fallback a CPU; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas por el autor. Como referencia cualitativa de la categoría (modelos de ~300 M de parámetros), se incluyen alternativas conocidas, aunque la comparación numérica no está disponible en la información proporcionada:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tony 1 (dadu/tony-1-webgpu) | 294,55 M | no disponible | MIT | WebGPU q4/q8 | Entrenamiento sin backprop, spiking, bilingüe en/de |
| Alternativas de ~300 M | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables directos con datos verificables en la información disponible |

## Limitaciones y advertencias

- Modelo de 294,55 M de parámetros: su calidad de generación será inferior a la de modelos de miles de millones de parámetros; no es adecuado para tareas de razonamiento complejo o código en producción.
- Solo soporta inglés y alemán; no hay evidencia de competencia en castellano.
- No se declara ventana de contexto; la arquitectura recurrente LIF y el diseño por bloques pueden limitar la coherencia en secuencias largas.
- Riesgo de alucinación inherente a un modelo pequeño entrenado con ~2.000 millones de tokens y sin fases documentadas de alineación (RLHF/DPO).
- No se documentan sesgos específicos, pero un corpus bilingüe no descrito impide evaluar su comportamiento en dominios sensibles.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni documentación sobre robustez en producción.
- El formato de pesos está pensado para WebGPU; no hay conversión oficial a GGUF ni a safetensors, lo que dificulta su uso en stacks de servidor convencionales.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta; no hay comunidad ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dadu/tony-1-webgpu
- Demo en navegador: https://loseylabs.ai/tony
- Sitio del autor: https://loseylabs.ai/
