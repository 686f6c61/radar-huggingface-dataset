# LucyShashank/grpo-paper_base_grpo-qwen2.5-1.5b-instruct-dapo_math_17k

## Resumen

Este repositorio contiene un checkpoint intermedio de un ajuste fino por aprendizaje por refuerzo (RLVR, reinforcement learning with verifiable rewards) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Lo publica el usuario LucyShashank como sincronizacion automatica desde la herramienta GRPO-Composer, un entorno de entrenamiento construido sobre la libreria verl. El dataset empleado es el preset `dapo_math_17k`, orientado a tareas de matematicas con recompensas verificables.

El modelo no es un lanzamiento final ni una version pulida: la model card indica explicitamente que el entrenamiento esta en curso, en el paso 20 de 258. Por tanto, debe tratarse como un artefacto de investigacion para estudiar la dinamica de GRPO (Group Relative Policy Optimization) sobre un transformer decoder de 1.500 millones de parametros, no como un modelo listo para produccion.

Su relevancia es metodologica: permite reproducir el estado exacto de un entrenamiento GRPO con DAPO-Math-17k, incluyendo metricas paso a paso y el estado del dataloader y del optimizador para reanudar el proceso. La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct (transformer decoder denso), y la ventana de contexto heredada del modelo base es de 32.768 tokens, aunque el autor no la documenta de forma explicita en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (familia Qwen2), con atencion por causalidad, RoPE y GQA |
| Parametros totales | 1.777.088.000 (segun safetensors) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | no disponible en la model card; el checkpoint se publica en bfloat16 y admite cuantizacion estandar (GGUF/AWQ/GPTQ) por herencia de la arquitectura Qwen2 |
| Idiomas soportados | no disponibles en la model card; el modelo base es multilingue (ingles, chino y otros) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint fusionado en bfloat16), mas `config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen2.5-1.5B-Instruct, un transformer decoder denso con normalizacion RMSNorm, activacion SwiGLU, embeddings de posicion rotatorios (RoPE) y atencion con query/key/value agrupadas (GQA). Sobre esa base se aplica un ajuste fino con GRPO, una variante de optimizacion de politica proximal que estima la ventaja relativa dentro de grupos de respuestas muestreadas, evitando la necesidad de un modelo critico separado en su formulacion clasica. La herramienta GRPO-Composer, construida sobre verl, gestiona el bucle de entrenamiento y la sincronizacion de checkpoints.

El dataset `dapo_math_17k` contiene problemas de matematicas con respuestas verificables, lo que encaja con el paradigma RLVR: la recompensa se calcula comprobando si la respuesta generada coincide con la solucion. Segun las metricas publicadas en el paso 20 de 258, la entropia del actor es 0,812, la perdida KL 0,212, la perdida de politica 0,00167, la recompensa media del critico -0,922 y la longitud media de respuesta 270,8 tokens. Estos valores reflejan un entrenamiento temprano, con recompensa aun negativa y sin senales claras de convergencia. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal ni modos de pensamiento extendido.

## Capacidades

- Generacion de texto conversacional, heredada del ajuste instructivo de Qwen2.5-1.5B-Instruct.
- Razonamiento matematico basico orientado a problemas con respuesta verificable, reforzado durante el entrenamiento con DAPO-Math-17k.
- Respuesta a instrucciones en formato chat (el tokenizer y la plantilla conversacional del modelo base se conservan).
- Soporte multilingue parcial, limitado a lo que el modelo base ofrece; no se documenta un conjunto de idiomas concreto en esta ficha.
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso en la informacion disponible.
- No se documenta vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion sobre RLVR: el checkpoint sirve para analizar como evolucionan entropia, KL y recompensa durante las primeras fases de GRPO sobre un modelo pequeno, comparando con el estado final del entrenamiento.
- Reproducibilidad de experimentos: al incluir `_composer_resume/` con el estado del dataloader y del planificador, permite reanudar el entrenamiento exactamente donde se detuvo, util para validar resultados de papers.
- Ajuste de hiperparametros de GRPO: con 1.500 millones de parametros, cabe en una sola GPU de 24 GB en bfloat16, lo que facilita barridos de configuracion economicos.
- Evaluacion de recetas de datos: el preset `dapo_math_17k` puede sustituirse por otros conjuntos para medir el impacto en tareas de matematicas con recompensa verificable.
- Docencia y formacion: un ejemplo compacto de pipeline verl + GRPO, adecuado para explicar el ciclo completo de entrenamiento por refuerzo con recompensas verificables.
- Generacion de respuestas matematicas en entornos controlados: util como baseline en pruebas A/B frente al modelo base sin ajuste, siempre que se asuma que el checkpoint esta a medio entrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas internas de entrenamiento en el paso 20 de 258:

| Metrica | Valor en el paso 20 |
|---|---|
| `actor/entropy` | 0,812414 |
| `actor/kl_loss` | 0,212178 |
| `actor/pg_loss` | 0,00167248 |
| `actor/reg_term` | 0,106089 |
| `critic/score/mean` | -0,921875 |
| `response_length/mean` | 270,836 tokens |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 5-6 GB con contexto moderado.
- En cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits: alrededor de 1 GB.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia de alto throughput; RTX 4090, RTX 3090 o RTX 4080 para inferencia y ajuste fino ligero.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16 y en tarjetas con 4-6 GB usando cuantizacion.
- Opciones de despliegue: transformers (`AutoModelForCausalLM.from_pretrained`), vLLM (soportado segun la model card), llama.cpp u Ollama tras convertir a GGUF, y TGI por compatibilidad con el pipeline text-generation.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GRPO sobre Qwen2.5-1.5B-Instruct) | 1.777 M | no disponible (base: 32.768) | GRPO + DAPO-Math-17k, paso 20/258 | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | 1.543 M | 32.768 | SFT + preferencias | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-Math-1.5B-Instruct | 1.543 M | 4.096 | SFT especializado en matematicas | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.777 M | 32.768 | Destilacion de razonamiento | MIT | Hugging Face |

La comparacion con Qwen2.5-Math-1.5B-Instruct y DeepSeek-R1-Distill-Qwen-1.5B es la mas pertinente por tamano y orientacion matematica, pero no hay benchmarks publicados de este checkpoint que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Entrenamiento incompleto: solo se han ejecutado 20 de 258 pasos, con recompensa media negativa (-0,922); el modelo no ha convergido y su calidad es inferior a la del modelo base en la mayoria de tareas.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base Qwen2.5-1.5B-Instruct (Apache 2.0) antes de cualquier despliegue.
- Riesgo de alucinacion: inherente a los modelos de 1.500 millones de parametros, agravado por un ajuste RL temprano que puede degradar la coherencia conversacional.
- Sesgos: no documentados; se heredan los del corpus de Qwen2.5 y los del dataset DAPO-Math-17k, sesgado hacia problemas matematicos en ingles.
- Limitaciones de idioma: la model card no declara idiomas; el ajuste RL sobre matematicas puede reducir la calidad en conversacion general y en idiomas distintos del ingles.
- Sin soporte documentado de tool calling ni agentes: no debe asumirse en produccion.
- Checkpoint sincronizado automaticamente: puede contener artefactos de entrenamiento (`_composer_resume/`) que no son necesarios para inferencia y que incrementan el tamano del repositorio (7,1 GB).
- Sin descargas ni validacion de la comunidad: no hay evidencia externa de su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/LucyShashank/grpo-paper_base_grpo-qwen2.5-1.5b-instruct-dapo_math_17k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Libreria verl: https://github.com/volcengine/verl
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
- Paper de DAPO: https://arxiv.org/abs/2503.14476
