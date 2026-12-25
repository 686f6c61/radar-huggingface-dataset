# EstarHash/ProRubric-Qwen3-4B-Writing

## Resumen

ProRubric-Qwen3-4B-Writing es un checkpoint de ajuste fino por refuerzo (RL) publicado por EstarHash sobre el modelo base Qwen/Qwen3-4B. Se trata de la version oficial del metodo ProRubric para el dominio de escritura (Writing), entrenada con semilla 42 durante 300 pasos de RL, y asociada al articulo "Scoring Higher, Answering Worse: Mitigating Reward Hacking in Rubric-Based RL via Protocol-Level Rubrics" (ICLR 2027, arXiv:2609.38847).

El modelo aborda un problema concreto del entrenamiento con rubricas: el reward hacking, por el cual el modelo aprende a maximizar la puntuacion de la rubrica sin mejorar la calidad real de la respuesta. ProRubric propone dimensiones de rubrica a nivel de protocolo, conjuntivas y con clausulas de fallo explicitas, para penalizar atajos. El checkpoint resultante es un modelo de 4.022.468.096 parametros (aproximadamente 4B) en formato safetensors, con licencia Apache 2.0 y un tamano de repositorio de 8,1 GB.

Su relevancia es doble: por un lado, sirve como referencia reproducible del metodo ProRubric en un dominio acotado como la escritura; por otro, permite a desarrolladores e investigadores evaluar si el enfoque de rubricas a nivel de protocolo reduce efectivamente el reward hacking frente a rubricas convencionales sobre un modelo denso de 4B manejable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-4B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ/INT8 no publicadas por el autor) |
| Idiomas soportados | No disponible en la informacion proporcionada (el campo de idiomas del Hub figura como no disponible; hereda el comportamiento multilingue del Qwen3-4B base, sin confirmacion del autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer denso de aproximadamente 4B parametros. Sobre ese base se aplica un ajuste fino por refuerzo con PPO/GRPO implementado en `verl` v0.8.0, con semilla 42 y 300 pasos de RL. El metodo ProRubric emplea dimensiones de rubrica conjuntivas a nivel de protocolo, es decir, requisitos que deben cumplirse simultaneamente, acompanadas de clausulas de fallo explicitas. El objetivo es desincentivar que la politica optimice la puntuacion del evaluador sin mejorar la respuesta, un fenomeno documentado en el articulo como "scoring higher, answering worse".

La innovacion tecnica principal es, por tanto, de diseno del reward y no de arquitectura: se modifica la construccion de la rubrica para que los atajos de puntuacion queden penalizados de forma explicita. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset de prompts, el uso de DPO/RLHF adicional ni detalles de la funcion de recompensa mas alla de la referencia al articulo.

## Capacidades

- Generacion de texto en el dominio de escritura, que es el dominio especifico de este checkpoint.
- Razonamiento y generacion de codigo y matematicas heredados del Qwen3-4B base, aunque el ajuste RL se ha realizado solo en el dominio Writing y no se han publicado evaluaciones que confirmen el mantenimiento de esas capacidades.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada para este checkpoint.
- Capacidades multilingues: no confirmadas por el autor; el campo de idiomas del Hub esta vacio.
- Modo de razonamiento con etiquetas think: no confirmado en la informacion proporcionada para este checkpoint.
- Vision y audio: no disponibles.

## Casos de uso

- Evaluacion de metodos de RL con rubricas: el checkpoint permite reproducir el paso 300 del entrenamiento ProRubric en el dominio Writing y comparar tasas de reward hacking frente a rubricas convencionales, usando el codigo de github.com/Estrellajer/ProRubric.
- Generacion de textos con requisitos verificables: en tareas donde la calidad se define por una lista de criterios conjuntivos (por ejemplo, un informe que debe incluir tesis, evidencia y contraargumento), el modelo ha sido entrenado para cumplir todos los requisitos en lugar de satisfacer solo el mas facil de puntuar.
- Redaccion tecnica con listas de comprobacion: integrado en un pipeline que valide cada clausula de la rubrica sobre la salida, el modelo puede generar borradores de documentacion que cumplan requisitos formales explicitos.
- Investigacion sobre alineamiento y evaluacion automatica: util como linea base de 4B para estudiar como cambia la distribucion de respuestas cuando se pasa de rubricas por dimension a rubricas por protocolo con clausulas de fallo.
- Prototipado en hardware de consumo: al ser un modelo de 4B en safetensors, puede ejecutarse en una GPU consumer para experimentos de investigacion sin acceso a clusters.
- Generacion de respuestas para conjuntos de evaluacion: sirve para producir candidatos en tareas de escritura que luego se puntuan con un juez LLM, comparando el efecto del ajuste RL sobre la puntuacion y sobre la calidad percibida.
- Fine-tuning posterior en dominios de escritura especificos: al estar bajo Apache 2.0 y en safetensors, puede usarse como punto de partida para ajustes supervisados adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas del dominio Writing; solo referencia el articulo asociado, cuyos resultados no se reproducen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 8-9 GB solo para pesos, mas KV cache y activaciones; en la practica, alrededor de 10-12 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2,5-3 GB de pesos.
- GPU recomendadas para BF16: A100 40GB, H100, L40S o RTX 4090 (24 GB) con margen amplio.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090, RTX 4080 y, con cuantizacion de 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: vLLM y TGI para servido en produccion; llama.cpp y Ollama si se generan cuantizaciones GGUF a partir de los safetensors; transformers para inferencia de referencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProRubric-Qwen3-4B-Writing | ~4B | No disponible | RL con rubricas a nivel de protocolo (dominio Writing) | Apache 2.0 | Hugging Face (27 descargas) |
| Qwen/Qwen3-4B | ~4B | No disponible en la informacion proporcionada | Modelo base generalista | Apache 2.0 | Hugging Face |
| Otros checkpoints RL sobre Qwen3-4B | ~4B | No disponible | RL con rubricas convencionales | Variable | No disponible en la informacion proporcionada |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye resultados numericos de alternativas. La diferencia principal frente a Qwen3-4B es el ajuste RL en el dominio Writing con el metodo ProRubric; no hay datos publicados que cuantifiquen la mejora.

## Limitaciones y advertencias

- El ajuste RL se ha realizado exclusivamente en el dominio Writing; el rendimiento en codigo, matematicas o razonamiento general puede haberse degradado respecto al base y no hay evaluaciones publicadas que lo confirmen.
- No se han publicado datos sobre sesgos; al heredar el base Qwen3-4B, es previsible que arrastre sus sesgos, pero no hay analisis especifico.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el entrenamiento con rubricas de escritura no garantiza fidelidad factual.
- Longitud de contexto no documentada en la model card; no debe asumirse la del base sin verificacion.
- Idiomas soportados no documentados; el campo de idiomas del Hub esta vacio.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se publica como checkpoint de investigacion (paso 300 de RL, semilla 42) sin garantias de robustez en produccion.
- El numero de descargas (27) y de likes (0) indica una adopcion muy baja; no hay evidencia comunitaria de estabilidad.
- La model card no incluye instrucciones de prompt, plantilla de chat ni hiperparametros de inferencia recomendados.

## Enlaces

- Hugging Face: https://huggingface.co/EstarHash/ProRubric-Qwen3-4B-Writing
- Articulo (OpenReview, ICLR 2027): https://openreview.net/forum?id=hNBtS0z51X
- Articulo (arXiv): https://arxiv.org/abs/2609.38847
- Codigo: https://github.com/Estrellajer/ProRubric
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
