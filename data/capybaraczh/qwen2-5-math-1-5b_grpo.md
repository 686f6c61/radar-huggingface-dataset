# capybaraczh/Qwen2.5-Math-1.5B_GRPO

## Resumen

Qwen2.5-Math-1.5B_GRPO es un ajuste fino del modelo Qwen2.5-Math-1.5B de Alibaba Qwen, especializado en razonamiento matematico mediante Group Relative Policy Optimization (GRPO). Lo publica el usuario capybaraczh y forma parte del ecosistema de experimentos de aprendizaje por refuerzo aplicados a modelos pequenos de matematicas. El modelo parte de una base de 1.777 millones de parametros (1.5B nominales) con arquitectura transformer decoder-only densa.

La relevancia del checkpoint radica en su metodo de entrenamiento: el articulo asociado, SERA (Scale-Equalized Rollout Allocation for Maximum Likelihood Reinforcement Learning), propone una asignacion de rollouts equilibrada por escala durante el RL. El ajuste se realiza sobre el subconjunto MATH niveles 3-5 del dataset SimpleRL-Zoo, un corpus habitual en experimentos de RL para razonamiento matematico.

Se trata de un modelo de nicho, con muy poca traccion en la comunidad (35 descargas en el momento de la consulta), orientado a investigadores que quieran reproducir o comparar tecnicas de RL sobre modelos base pequenos de matematicas. No esta pensado como modelo de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF/AWQ no publicada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 decoder-only del checkpoint base Qwen2.5-Math-1.5B, con atencion por cabezas agrupadas (GQA) y las innovaciones propias de la familia Qwen2.5. Sobre esa base se aplica un ajuste fino con GRPO, un algoritmo de optimizacion de politica proximal que estima ventajas relativas dentro de un grupo de respuestas muestreadas, eliminando la necesidad de un modelo critico separado.

El entrenamiento utiliza el dataset MATH niveles 3-5 del repositorio SimpleRL-Zoo-Data, un subconjunto de problemas de dificultad media-alta. La contribucion metodologica del articulo SERA es la asignacion de rollouts equilibrada por escala, que busca repartir el presupuesto de muestreo entre problemas de distinta dificultad de forma mas eficiente durante el RL. No se especifican en la model card el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas adicionales de SFT o DPO.

## Capacidades

- Razonamiento matematico: resolucion de problemas de competicion de nivel medio-alto (MATH niveles 3-5), con generacion de pasos intermedios.
- Generacion de texto: capacidades heredadas del modelo base Qwen2.5-Math-1.5B.
- Razonamiento multi-paso: el ajuste con GRPO esta orientado a cadenas de razonamiento largas.
- Tool calling / function calling: no documentado en la model card.
- Soporte de agentes: no documentado.
- Capacidades multilingues: no documentadas; el modelo base Qwen2.5 tiene soporte multilingue, pero el ajuste fino se ha realizado solo con datos de matematicas en ingles.
- Capacidades especiales: no se documentan modos de pensamiento explicitos ni vision o audio.

## Casos de uso

- Investigacion en RL para razonamiento: servir como checkpoint de referencia para reproducir o comparar el metodo SERA frente a otros esquemas de asignacion de rollouts en modelos de 1.5B.
- Evaluacion de tecnicas de GRPO: utilizar el modelo como linea base en experimentos academicos sobre optimizacion de politica con recompensas verificables en matematicas.
- Generacion de soluciones paso a paso en entornos educativos controlados: el modelo produce cadenas de razonamiento matematico que pueden integrarse en tutores automaticos de nivel secundaria-bachillerato, con supervision humana.
- Ajuste fino ulterior: al ser un checkpoint pequeno con licencia MIT, puede servir de punto de partida para experimentos de destilacion o RL sobre dominios matematicos especificos.
- Benchmarking de hardware de bajo coste: con 1.5B parametros cabe en GPUs de consumo, lo que permite medir throughput de tecnicas de RL e inferencia en entornos limitados.
- Prototipado de verificadores de respuesta: usar el modelo junto con un comprobador simbolico (por ejemplo, SymPy) para validar soluciones generadas en pipelines de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3.5 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa; el autor no publica cifras).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB; en 4 bits, alrededor de 1 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles.
- Cabe en GPU de consumo: si, en modelos como RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores.
- Opciones de despliegue: transformers, vLLM, llama.cpp y Ollama (previa conversion a GGUF), TGI. El autor no publica configuraciones verificadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Math-1.5B_GRPO (este) | 1.777 M | no disponible | RL con GRPO/SERA sobre matematicas | MIT | Hugging Face |
| Qwen2.5-Math-1.5B (base) | 1.5B | 4.096 tokens (segun model card oficial de Qwen) | Modelo base de matematicas | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-7B | 7B | 4.096 tokens (segun model card oficial de Qwen) | Modelo base de matematicas de mayor tamano | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | 32.768 tokens (segun model card oficial) | Destilacion de razonamiento | MIT | Hugging Face |

Nota: los datos de contexto y licencia de los modelos comparados provienen de sus model cards oficiales; los de este checkpoint no estan publicados.

## Limitaciones y advertencias

- Sesgos: no documentados por el autor; al entrenarse solo con problemas de matematicas, el modelo puede degradar su comportamiento en otros dominios.
- Riesgo de alucinacion: alto en dominios fuera de matematicas y en problemas de matematicas fuera de la distribucion de MATH niveles 3-5.
- Limitaciones de contexto: el autor no publica la longitud de contexto efectiva tras el ajuste fino.
- Limitaciones de idioma: el ajuste se ha realizado solo con datos en ingles; el rendimiento en castellano no esta evaluado.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificacion, pero el autor no ofrece garantias.
- Caveat de produccion: con 35 descargas y sin benchmarks publicados, no hay evidencia de robustez; no se recomienda su uso en produccion sin evaluacion propia.
- Trazabilidad: el articulo asociado (arXiv 2609.36552) no ha sido verificado en esta ficha mas alla de la referencia de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/capybaraczh/Qwen2.5-Math-1.5B_GRPO
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
- Paper SERA: https://arxiv.org/abs/2609.36552
- Dataset de entrenamiento: https://huggingface.co/datasets/hkust-nlp/SimpleRL-Zoo-Data/tree/main/simplelr_qwen_level3to5
