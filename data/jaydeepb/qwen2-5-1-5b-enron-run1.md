# jaydeepb/qwen2.5-1.5b-enron-run1

## Resumen

qwen2.5-1.5b-enron-run1 es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B de Alibaba, desarrollado por Jaydeep Borkar como parte del articulo de investigacion "Predicting Memorization Before Fine-Tuning Language Models" (EACL 2027). No es un modelo de proposito general pensado para produccion, sino un artefacto experimental: se entrena deliberadamente para que memorice secuencias de correos electronicos del corpus Enron, de modo que el equipo pueda estudiar que secuencias memoriza el modelo tras el ajuste y usar esa informacion para entrenar un clasificador que prediga la memorizacion a partir del modelo base, antes de ajustarlo.

El modelo parte de la arquitectura transformer decoder-only de Qwen2.5-1.5B (1.543.714.304 parametros segun los pesos en safetensors) y se ajusta durante una epoca sobre una muestra de un millon de secuencias de 128 tokens del dataset publico corbt/enron-emails. El entrenamiento usa una tasa de aprendizaje de 5e-5 con schedule coseno. El resultado es un modelo conversacional con una tendencia muy marcada a reproducir fragmentos literales del corpus de entrenamiento.

Su relevancia es fundamentalmente metodologica: sirve como referencia para investigar privacidad y memorizacion en modelos de lenguaje, no para tareas de generacion abierta. La licencia Apache 2.0 y el formato safetensors lo hacen facil de cargar con transformers, pero su uso en produccion no esta recomendado por el riesgo de filtracion de datos personales contenidos en los correos de Enron.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento usa secuencias de 128 tokens; el modelo base Qwen2.5-1.5B soporta contextos mayores) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors; al ser un modelo transformers es convertible a GGUF/AWQ/GPTQ con herramientas externas) |
| Idiomas soportados | no disponible (el corpus de ajuste es predominantemente ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-1.5B, con atencion causal estandar y sin componentes MoE ni SSM. El ajuste fino se realiza sobre el modelo base Qwen/Qwen2.5-1.5B durante una unica epoca, con longitud de secuencia de 128 tokens, tasa de aprendizaje 5e-5 y schedule coseno. El dataset es corbt/enron-emails, una muestra de un millon de secuencias extraidas de los correos corporativos de Enron, un corpus historico ampliamente utilizado en investigacion de NLP y privacidad.

La innovacion no esta en la arquitectura sino en el objetivo experimental: este es el "Run 1" del articulo, y las secuencias que memoriza se emplean para entrenar un clasificador que predice la memorizacion a partir del modelo base antes del ajuste. No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto conversacional heredada de Qwen2.5-1.5B.
- Memorizacion deliberada de secuencias del corpus Enron, incluida la reproduccion literal de fragmentos de correos vistos en entrenamiento.
- Capacidad de servir como sujeto de estudio para medir tasas de memorizacion y extraccion de datos.
- Soporte de tool calling y function calling: no documentado para este ajuste concreto (el modelo base Qwen2.5 lo soporta, pero el ajuste sobre correos puede degradarlo).
- Razonamiento multi-paso y uso como agente: no documentado ni validado.
- Capacidades multilingues: no documentadas; el ajuste se realiza sobre un corpus en ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre memorizacion en LLM: reproducir los experimentos del articulo para medir que secuencias memoriza un modelo de 1.5B tras una epoca de ajuste sobre datos personales.
- Entrenamiento de clasificadores de memorizacion: usar las secuencias memorizadas por este modelo como etiquetas positivas para entrenar el predictor descrito en el paper.
- Auditoria de privacidad de pipelines de ajuste fino: evaluar como un corpus de correos reales se filtra en los pesos tras un ajuste ligero, informando politicas de anonimizacion.
- Docencia en seguridad y privacidad de IA: demostrar en clase el fenomeno de extraccion de datos de entrenamiento con un modelo pequeno y reproducible.
- Reproducibilidad academica: servir como baseline fijo para comparar tecnicas de mitigacion de memorizacion (deduplicacion, differential privacy, filtrado de datos).
- Estudio de olvido catastrofico y sobreajuste: analizar como un ajuste de una epoca sobre un dominio estrecho degrada capacidades generales del modelo base.
- Evaluacion de herramientas de extraccion (extraction attacks): probar frameworks de ataque de extraccion de datos contra un modelo con memorizacion conocida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB de pesos mas overhead de activaciones y cache KV, en torno a 4-5 GB en total.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,6-2 GB; en 4 bits, aproximadamente 1-1,5 GB (estimaciones a partir del numero de parametros; el autor no publica cuantizaciones).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; en centro de datos, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 6 GB o mas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), y conversion a llama.cpp/Ollama/vLLM mediante herramientas externas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-1.5b-enron-run1 | 1,54 B | no disponible | Investigacion de memorizacion | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B | 1,54 B | 32.768 tokens (segun model card del base) | Generacion general | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens (segun model card del base) | Chat e instrucciones | Apache 2.0 | Hugging Face |

La comparacion relevante es con el modelo base: este ajuste no mejora ninguna capacidad general y su interes es exclusivamente experimental. Frente a Qwen2.5-1.5B-Instruct, pierde alineacion conversacional a cambio de memorizacion controlada del corpus Enron.

## Limitaciones y advertencias

- Riesgo elevado de filtracion de datos personales: el corpus Enron contiene correos reales de empleados, con nombres, direcciones y contenido sensible; el modelo puede reproducirlos literalmente.
- Sesgos del corpus: los correos de Enron reflejan el contexto corporativo estadounidense de finales de los anos 90 y principios de los 2000, con los sesgos de genero, cultura y jerarquia de esa organizacion.
- Alucinacion: el ajuste sobre un dominio estrecho degrada la fidelidad general; fuera del estilo de correo electronico el modelo puede generar texto incoherente.
- Sobreajuste: una epoca sobre un millon de secuencias de 128 tokens produce olvido catastrofico de capacidades del modelo base.
- Contexto de entrenamiento corto (128 tokens): el modelo no esta validado para ventanas largas aunque la arquitectura base las soporte.
- Uso comercial: la licencia Apache 2.0 lo permite tecnicamente, pero el contenido memorizado hace desaconsejable cualquier despliegue orientado al publico.
- No apto para produccion: es un artefacto de investigacion sin evaluacion de seguridad, alineacion ni calidad.
- Idiomas: no hay datos sobre rendimiento fuera del ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/qwen2.5-1.5b-enron-run1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/corbt/enron-emails
- Paper: https://arxiv.org/abs/2611.38437
