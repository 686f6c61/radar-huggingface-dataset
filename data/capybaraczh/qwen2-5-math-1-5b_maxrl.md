# capybaraczh/Qwen2.5-Math-1.5B_MaxRL

## Resumen

Qwen2.5-Math-1.5B_MaxRL es un ajuste fino (fine-tuning) del modelo Qwen2.5-Math-1.5B de Alibaba, especializado en razonamiento matematico y entrenado mediante Maximum Likelihood Reinforcement Learning (MaxRL), una variante de aprendizaje por refuerzo propuesta en el articulo SERA (Scale-Equalized Rollout Allocation). Lo desarrolla el usuario capybaraczh y se publica bajo licencia MIT, lo que permite uso comercial sin restricciones adicionales.

El modelo parte de la base Qwen2.5-Math-1.5B, un transformer decoder-only de aproximadamente 1.777 millones de parametros (1,5B nominales) orientado a la resolucion de problemas matematicos. El ajuste se realiza sobre el subconjunto MATH niveles 3-5 del dataset SimpleRL-Zoo, compuesto por problemas de dificultad media-alta, y emplea una estrategia de asignacion de rollouts que busca equilibrar la escala de las recompensas durante el entrenamiento por refuerzo.

Su relevancia radica en dos factores: por un lado, demuestra que es posible aplicar tecnicas de RL para mejorar el razonamiento matematico en modelos pequenos (1,5B), abaratando el coste de inferencia frente a alternativas de mayor tamano; por otro, la licencia MIT y el formato safetensors facilitan su integracion en pipelines de investigacion y produccion. El contexto, los idiomas y los detalles completos de arquitectura no se detallan en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Math-1.5B) |
| Parametros totales | 1.777.088.000 (1,5B nominales) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card (formato safetensors en FP/BF16 presumiblemente) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-Math-1.5B: un transformer decoder-only denso con atencion causal estandar y las innovaciones propias de la familia Qwen2.5 (RoPE, RMSNorm, SwiGLU). No se trata de un modelo MoE ni hibrido; los 1.777 millones de parametros son todos activos en cada forward pass.

El entrenamiento parte del checkpoint Qwen2.5-Math-1.5B y aplica Maximum Likelihood Reinforcement Learning (MaxRL), descrito en el paper SERA (Scale-Equalized Rollout Allocation). El dataset de entrenamiento es el subconjunto MATH niveles 3-5 de SimpleRL-Zoo, que contiene problemas matematicos de dificultad intermedia-alta con soluciones verificables. La innovacion tecnica principal es la asignacion de rollouts equilibrada por escala, que segun el paper busca estabilizar la senal de recompensa en RL. No se especifican en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de SFT/DPO adicionales.

## Capacidades

- Razonamiento matematico: resolucion de problemas de niveles 3-5 de MATH, incluyendo algebra, geometria, teoria de numeros y combinatoria.
- Generacion de cadenas de razonamiento paso a paso (chain-of-thought) para llegar a la solucion.
- Generacion de texto general, heredada del modelo base Qwen2.5.
- Capacidades multilingues: no confirmadas en la model card; el modelo base Qwen2.5 soporta multiples idiomas, pero el ajuste se ha realizado sobre datos en ingles.
- Tool calling / function calling: no documentado en la model card; el modelo base Qwen2.5 lo soporta, pero no hay garantia tras el ajuste.
- Modo thinking explicito: no documentado.
- Vision o audio: no soportados.

## Casos de uso

- Tutoria matematica automatizada: el modelo puede generar explicaciones paso a paso de problemas de dificultad media-alta, adecuado para plataformas educativas que necesitan respuestas razonadas y no solo el resultado final.
- Generacion de datasets sinteticos de matematicas: util para crear pares problema-solucion con trazas de razonamiento que alimenten el entrenamiento de modelos mayores o la evaluacion de pipelines de RL.
- Verificacion de soluciones en pipelines de evaluacion: dado su tamano reducido, puede desplegarse como verificador o generador de soluciones candidatas en sistemas de self-consistency o majority voting.
- Investigacion en RL para razonamiento: al ser un checkpoint pequeno con licencia MIT, sirve como baseline reproducible para experimentos de MaxRL y variantes de asignacion de rollouts.
- Asistente integrado en entornos con recursos limitados: con 1,5B parametros cabe en GPUs de consumo, lo que permite desplegarlo en portatiles o estaciones de trabajo sin infraestructura dedicada.
- Generacion de problemas de practica: el modelo puede producir variaciones de problemas matematicos de nivel 3-5 para bancos de ejercicios, aprovechando su especializacion en ese rango de dificultad.
- Componente en pipelines de agentes matematicos: integrable como sub-agente especializado en calculo simbolico o resolucion de ecuaciones dentro de un sistema multi-agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y KV cache (estimacion orientativa de 5-7 GB en funcion de la longitud de contexto).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 1 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, A10, L4). Para 4 bits basta con GPUs de 4-6 GB (GTX 1650, RTX 3050).
- Cabe en GPU de consumo: si, en la mayoria de modelos recientes con 8 GB o mas.
- Opciones de despliegue: vLLM, llama.cpp (previa conversion a GGUF), Ollama, TGI, transformers con accelerate.
- Latencia y throughput: no disponibles; dependen del hardware y la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Math-1.5B_MaxRL | 1,5B | No disponible | Matematicas (RL) | MIT | Hugging Face |
| Qwen2.5-Math-1.5B (base) | 1,5B | 4.096 tokens (segun model card oficial de Qwen) | Matematicas | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-7B | 7B | 4.096 tokens | Matematicas | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 tokens | Razonamiento general | MIT | Hugging Face |

La comparativa se basa en caracteristicas publicas de los modelos citados; no hay datos de benchmarks de este checkpoint que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste se ha realizado exclusivamente sobre MATH niveles 3-5, por lo que el rendimiento fuera de ese rango de dificultad o en dominios no matematicos puede degradarse respecto al modelo base.
- Riesgo de alucinacion: como todo modelo generativo, puede producir soluciones plausibles pero incorrectas, especialmente en problemas fuera de la distribucion de entrenamiento.
- Idiomas: no se confirma soporte multilingue tras el ajuste; el dataset de entrenamiento esta en ingles, lo que puede sesgar las respuestas hacia ese idioma.
- Contexto: no se documenta la longitud de contexto, lo que impide garantizar el manejo de problemas largos o conversaciones multi-turno extensas.
- Sesgos: no se documentan evaluaciones de sesgo; el modelo hereda los sesgos del corpus de preentrenamiento de Qwen2.5.
- Licencia: MIT permite uso comercial y modificacion, pero se recomienda verificar las obligaciones de atribucion del paper SERA y del modelo base Qwen2.5 (Apache 2.0) si se redistribuye.
- Madurez: el modelo tiene 24 descargas y 0 likes en el momento de la consulta, sin validacion externa ni benchmarks publicados; tratarlo como experimental.
- Tool calling y agentes: no documentados; no asumir su funcionamiento en produccion sin evaluacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/capybaraczh/Qwen2.5-Math-1.5B_MaxRL
- Paper SERA (arXiv): https://arxiv.org/abs/2609.36552
- Modelo base Qwen2.5-Math-1.5B: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
- Dataset SimpleRL-Zoo (niveles 3-5): https://huggingface.co/datasets/hkust-nlp/SimpleRL-Zoo-Data/tree/main/simplelr_qwen_level3to5
