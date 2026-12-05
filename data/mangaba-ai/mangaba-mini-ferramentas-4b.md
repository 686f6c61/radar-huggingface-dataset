# mangaba-ai/Mangaba-mini-Ferramentas-4B

## Resumen

Mangaba-mini-Ferramentas-4B es un adaptador LoRA desarrollado por Mangaba AI sobre el modelo base Qwen/Qwen3.5-4B, orientado especificamente a la llamada de herramientas (tool calling) y function calling en el contexto de agentes. El adaptador no es un modelo completo, sino un conjunto de pesos PEFT que se aplica sobre el modelo base para mejorar la precision en la seleccion de la funcion correcta y en el rellenado de argumentos. Segun la model card, el ajuste eleva la tasa de acierto en la seleccion de funcion del 92% al 98% y la de llamada exacta del 74% al 79% sobre un conjunto de 100 casos.

El modelo se entrena con SFT y LoRA (r16, alpha 32, learning rate 1e-4, una epoca, 388 pasos) sobre una coleccion publica de datos de function calling de Hermes (Apache-2.0), con 6.224 ejemplos de entrenamiento y 300 de test. El entrenamiento se realizo en 2 GPUs L40S en Brasil. El adaptador esta pensado para entornos de agentes donde la precision de las llamadas a funciones es critica, y declara soporte para portugues e ingles.

Es relevante ahora porque los flujos agenticos dependen de la fiabilidad del function calling, y un adaptador ligero de 4B permite desplegar esta capacidad con requisitos de hardware moderados. No obstante, el acceso esta restringido a aprobacion de Mangaba AI, lo que limita su adopcion abierta pese a la licencia Apache-2.0 declarada en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | 4B (modelo base); adaptador LoRA con r16, alpha 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parametros, mediante Low-Rank Adaptation (LoRA) con rango 16 y alpha 32. El entrenamiento es SFT (supervised fine-tuning) con learning rate 1e-4, una sola epoca y 388 pasos, ejecutado en 2 GPUs NVIDIA L40S en Brasil. No se especifica si hubo RLHF, DPO ni tecnicas adicionales de alineamiento.

Los datos de entrenamiento proceden de la coleccion publica de Hermes function-calling (Apache-2.0), con 6.224 ejemplos de entrenamiento y 300 de test. La model card indica que no se utilizaron datos de clientes. La innovacion principal es la especializacion del adaptador en la tarea concreta de seleccion de funcion y generacion de argumentos exactos, sin modificar el modelo base ni requerir un modelo completo adicional.

## Capacidades

- Llamada de herramientas (tool calling) y function calling: seleccion de la funcion correcta y rellenado de argumentos.
- Orientado a flujos de agentes y razonamiento multi-paso con herramientas.
- Generacion de texto y razonamiento heredados del modelo base Qwen/Qwen3.5-4B.
- Capacidades multilingues limitadas a portugues e ingles.
- No se documentan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Agentes de atencion al cliente: el adaptador permite que el modelo seleccione con mayor fiabilidad la funcion adecuada (consulta de pedido, cambio de direccion, escalado a humano) dentro de un flujo conversacional multi-turno, reduciendo errores de enrutamiento.
- Automatizacion de back-office: integracion en pipelines donde el modelo debe invocar APIs internas con argumentos exactos (por ejemplo, crear tickets, consultar inventario), aprovechando la mejora en llamada exacta del 74% al 79%.
- Asistentes de desarrollo: generacion de llamadas a funciones en editores o CLIs, donde el modelo propone la funcion y los parametros a partir de la descripcion del usuario.
- Orquestacion de agentes multi-herramienta: uso como capa de decision para elegir entre un conjunto de herramientas disponibles en entornos de agentes, con soporte para portugues e ingles.
- Automatizacion de soporte en portugues: atencion a usuarios lusofonos con invocacion de APIs de negocio, gracias al soporte nativo de pt.
- Prototipado rapido de agentes: al ser un adaptador ligero sobre un modelo de 4B, permite iterar sobre flujos agenticos con requisitos de hardware moderados antes de escalar a modelos mayores.
- Evaluacion de fiabilidad de function calling: uso del adaptador como referencia para medir tasas de acierto en seleccion de funcion y argumentos en entornos de investigacion.

## Benchmarks y rendimiento

| Metrica | Original (Qwen/Qwen3.5-4B) | Ajustado (Mangaba-mini-Ferramentas-4B) |
|---|---|---|
| Casos evaluados | 100 | 100 |
| Nombre de funcion correcto | 92% | 98% |
| Llamada exacta | 74% | 79% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo de 4B, los requisitos son los del modelo base mas el adaptador (repo de 0,1 GB).
- GPU recomendadas: el entrenamiento se realizo en 2x NVIDIA L40S; para inferencia se puede usar el modelo base en GPUs de gama media-alta.
- Cabe en GPU de consumo: probablemente en GPUs con suficiente VRAM para un modelo de 4B (por ejemplo, RTX 4090 o superiores), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base Qwen/Qwen3.5-4B y aplicar el adaptador; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-mini-Ferramentas-4B | 4B (base) + LoRA | no disponible | Tool calling especializado | apache-2.0 (acceso restringido) | Aprobacion de Mangaba AI |
| Qwen/Qwen3.5-4B | 4B | no disponible | Modelo base generalista | apache-2.0 | Abierto en Hugging Face |
| Otros adaptadores de function calling | no disponible | no disponible | Tool calling | no disponible | no disponible |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El acceso esta restringido a aprobacion de Mangaba AI, pese a la licencia Apache-2.0 declarada; esto puede limitar el uso comercial y la redistribucion.
- La evaluacion se basa en solo 100 casos, lo que reduce la robustez estadistica de las mejoras reportadas.
- El adaptador hereda los sesgos y limitaciones del modelo base Qwen/Qwen3.5-4B.
- Riesgo de alucinacion en la generacion de argumentos, especialmente fuera del dominio de los datos de entrenamiento (Hermes function-calling).
- Soporte limitado a portugues e ingles; no se garantiza el rendimiento en castellano u otros idiomas.
- No se documentan cuantizaciones, contexto maximo ni latencia, lo que dificulta la planificacion de produccion.
- La titularidad del ajuste esta registrada a nombre del fundador hasta la constitucion de la empresa, lo que puede afectar a la claridad legal del uso comercial.
- No se han publicado benchmarks estandar que permitan comparar con otros modelos de forma objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-mini-Ferramentas-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Articulo: https://mangaba.ia.br/artigos/ajuste-chamada-de-ferramentas.html
- Sitio web: https://mangaba.ia.br
