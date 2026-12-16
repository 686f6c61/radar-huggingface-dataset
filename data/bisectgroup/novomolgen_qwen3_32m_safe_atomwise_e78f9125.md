# bisectgroup/NovoMolGen_qwen3_32m_safe_atomwise_e78f9125

## Resumen
NovoMolGen_qwen3_32m_safe_atomwise_e78f9125 es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3 con 31,9 millones de parametros, orientado especificamente a la generacion de moleculas y el modelado de lenguaje quimico (chemical language modeling).

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con una anchura base de 384, lo que permite escalar hiperparametros de forma transferible entre distintos tamanos de modelo dentro de la familia. En este checkpoint concreto, d_model = 384, por lo que el multiplicador de lectura muP es 1.

Es relevante para investigadores en quimica computacional y descubrimiento de farmacos que necesitan modelos ligeros y desplegables en entornos con recursos limitados para tareas de generacion molecular, siempre que se cargue mediante la utilidad load_novomolgen que instala el hook de escalado muP.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) |
| Parametros totales | 31.928.064 (~32M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura transformer de la familia Qwen3, configurada con una anchura de modelo (d_model) de 384. Se ha entrenado bajo parametrizacion muP (maximal-update parameterization), una tecnica que permite transferir hiperparametros optimos (como tasas de aprendizaje y escalado de inicializacion) entre modelos de distinto tamano dentro de una misma familia. La anchura base de referencia es d_base = 384, y la regla de escalado de lectura es logits = raw_logits * (384 / d_model).

El checkpoint pertenece a la variante "safe_atomwise" de NovoMolGen, lo que sugiere un entrenamiento orientado a la generacion de moleculas validas a nivel de atomos, aunque no se dispone de detalles sobre el corpus de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF o DPO. El identificador incluye un hash (e78f9125) que corresponde a una ejecucion o revision concreta del entrenamiento.

## Capacidades
- Generacion de texto especializada en lenguaje quimico y representaciones moleculares.
- Generacion de moleculas (molecular generation) en el dominio de quimica.
- Modelado de lenguaje autorregresivo estandar de la familia Qwen3.
- Compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles (el dominio es quimico, no natural).

## Casos de uso
- Generacion de moleculas candidatas en pipelines de descubrimiento de farmacos: el modelo puede muestrear estructuras quimicas validas como punto de partida para cribado virtual, aprovechando su entrenamiento especifico en lenguaje quimico.
- Filtrado atomwise en quimica computacional: la variante "safe_atomwise" resulta adecuada para generar moleculas con restricciones a nivel de atomo, reduciendo la tasa de estructuras invalidas en la salida.
- Investigacion en escalado muP: al estar entrenado con muP y d_model = 384, sirve como punto de referencia para validar tecnicas de transferencia de hiperparametros en modelos pequenos.
- Prototipado en entornos con recursos limitados: con ~32M de parametros y un repo de 0,1 GB, puede ejecutarse en CPU o en GPUs de gama baja para experimentos exploratorios.
- Fine-tuning especifico de dominio: al ser un checkpoint preentrenado con licencia Apache 2.0, puede ajustarse a tareas concretas como generacion de moleculas con propiedades objetivo o prediccion de representaciones SMILES.
- Educacion e investigacion academica: util como modelo de referencia ligero para estudiar modelado de lenguaje en dominios cientificos sin requerir infraestructura de gran escala.
- Integracion en servicios de inferencia ligeros: compatible con text-generation-inference y endpoints compatibles, facilitando su despliegue en APIs internas de quimica computacional.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 128 MB solo de pesos, mas overhead de activaciones y KV cache; en la practica cabe en cualquier GPU moderna.
- En fp16/bf16: aproximadamente 64 MB de pesos.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es sobrada; tambien ejecutable en CPU.
- Cabe en GPU consumer y en practicamente cualquier hardware con al menos 1 GB de memoria disponible.
- Opciones de despliegue: transformers (via load_novomolgen para aplicar el escalado muP), text-generation-inference, endpoints compatibles. No se documenta soporte GGUF/llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_safe_atomwise | ~32M | no disponible | Quimica / generacion molecular | Apache 2.0 | Hugging Face |
| Modelos Qwen3 pequenos (p.ej. Qwen3-0.6B) | ~600M | no disponible | Generalista | Apache 2.0 | Hugging Face |
| Otros modelos de lenguaje quimico (p.ej. ChemGPT, MolGPT) | variable (10M-100M) | no disponible | Quimica | variable | Hugging Face / repos academicos |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada; las filas de Qwen3 y otros modelos quimicos son referencias genericas de categoria, no datos verificados en esta ficha.

## Limitaciones y advertencias
- Critico: no muestrear directamente con AutoModelForCausalLM sin aplicar el multiplicador de lectura muP (logit_mult = 384 / d_model). En este checkpoint d_model = 384 y el multiplicador es 1, pero para otros anchos el uso incorrecto altera la temperatura efectiva. Cargar siempre via load_novomolgen.
- Sesgos conocidos: no disponibles; al ser un modelo de dominio quimico, puede reflejar sesgos de los datasets de moleculas utilizados en el entrenamiento.
- Riesgo de alucinacion: como todo modelo generativo, puede producir representaciones moleculares invalidas o no sintetizables; se recomienda validacion quimica posterior.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto ni el soporte multilingue; el modelo esta orientado al lenguaje quimico, no a texto natural general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos de los datasets de entrenamiento subyacentes, no documentados aqui.
- Caveat para produccion: el modelo tiene solo ~32M de parametros y descargas/likes nulos en el Hub en el momento de la ficha; su madurez y validacion externa son limitadas.
- La documentacion de la model card es minima y no incluye detalles de entrenamiento, datos ni evaluacion.

## Enlaces
- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_safe_atomwise_e78f9125
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
