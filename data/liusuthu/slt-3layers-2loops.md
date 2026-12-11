# Liusuthu/SLT-3layers-2loops

## Resumen

SLT-3layers-2loops es un modelo de lenguaje causal de tipo looped transformer (transformer con bucles) desarrollado por Liusuthu y publicado en Hugging Face. Se trata de un checkpoint de 278.169.600 parametros entrenado desde cero sobre el corpus deduplicado de The Pile, con una arquitectura que comparte un unico bloque de 3 capas que se aplica de forma iterativa (2 bucles en entrenamiento). El modelo se presenta como la linea base de retroalimentacion directa ("direct-feedback baseline") en el articulo sobre Rectified Looped Transformer (arXiv:2611.16265), lo que lo convierte en una pieza de referencia para investigacion sobre arquitecturas recurrentes en profundidad frente a transformers apilados convencionales.

La relevancia de este checkpoint es fundamentalmente academica: permite reproducir y comparar el comportamiento de un transformer con pesos compartidos y computo iterado frente a alternativas de igual presupuesto de parametros. No es un modelo orientado a produccion ni a uso general, sino una pieza de investigacion con contexto corto (1.024 tokens), entrenamiento limitado (6.881 millones de tokens) y soporte unicamente para ingles.

El modelo emplea la libreria transformers con codigo personalizado (`trust_remote_code=True`), tokenizador GPT-2 y pesos en FP32 safetensors con embeddings de entrada y salida atados. Su tamano reducido (1,1 GB de repositorio) permite ejecutarlo en hardware modesto, lo que facilita la experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer causal con bloque compartido e iteracion) |
| Parametros totales | 278.169.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32 safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible (codigo de inferencia bajo licencia LoopFormer/nanoGPT; tokenizador bajo aviso de OpenAI GPT-2) |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

SLT-3layers-2loops es un transformer causal con un unico bloque compartido de 3 capas (hidden size 2.048, 32 cabezas de atencion) que se aplica de forma iterativa. En cada bucle, la salida del bloque compartido se pasa directamente a la siguiente iteracion, sin mecanismos de correccion o retroalimentacion rectificada; de ahi su papel como linea base "direct-feedback" en el articulo de referencia. El checkpoint se entreno con 2 bucles, aunque la implementacion permite modificar el presupuesto de inferencia pasando `num_loops` a `model(...)` o `model.generate(...)` (por ejemplo, `num_loops=4`), lo que abre la puerta a experimentar con profundidad efectiva en tiempo de inferencia.

El entrenamiento se realizo desde cero sobre la version deduplicada de The Pile (EleutherAI/the_pile_deduplicated) durante 14.000 pasos, con un total de 6.881.280.000 tokens y semilla 3407. No se mencionan fases de RLHF, DPO ni ajuste por instrucciones; se trata de un modelo base (causal-lm) sin alineamiento posterior. Los embeddings de entrada y salida estan atados (tied embeddings), lo que reduce el numero de parametros efectivos. La model card no detalla innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto causal en ingles: continuacion de prompts y generacion autoregresiva basica.
- Modelo base sin ajuste por instrucciones: no esta disenado para seguir instrucciones ni para conversacion.
- Presupuesto de computo configurable en inferencia mediante el parametro `num_loops`, lo que permite estudiar el efecto de la profundidad iterada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Integracion con transformers mediante `trust_remote_code=True` y tokenizador GPT-2.

## Casos de uso

- Investigacion sobre arquitecturas looped: el modelo sirve como linea base reproducible para comparar variantes con retroalimentacion rectificada u otros mecanismos, usando el mismo corpus, semilla y presupuesto de tokens.
- Experimentos de profundidad efectiva en inferencia: variar `num_loops` en generacion permite medir como afecta el numero de iteraciones a la perplejidad y a la calidad del texto sin reentrenar.
- Estudio de eficiencia de parametros: al compartir un bloque de 3 capas, permite comparar el rendimiento de 278 millones de parametros unicos frente a transformers apilados de tamano similar.
- Reproduccion de resultados academicos: con semilla 3407 y 14.000 pasos documentados, es util para replicar el entrenamiento y validar hallazgos del paper.
- Prototipado educativo: su tamano (1,1 GB) y contexto de 1.024 tokens lo hacen manejable en entornos docentes para ilustrar transformers recurrentes.
- Pruebas de integracion con transformers: sirve para validar pipelines que cargan modelos con `custom_code` y tokenizadores GPT-2 en versiones recientes de la libreria (la model card cita 4.57.3).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica cabe en GPUs consumer con 4 GB o mas.
- Cuantizacion: no se proporcionan pesos GGUF ni cuantizados; seria necesario convertir manualmente los pesos FP32.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien puede ejecutarse en CPU para pruebas.
- Cabe en GPU consumer: si, con amplio margen dado su tamano.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada; vLLM, llama.cpp, Ollama o TGI no estan confirmados para esta arquitectura personalizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLT-3layers-2loops | 278 M | 1.024 | Looped transformer (3 capas, 2 bucles) | no disponible | Hugging Face |
| GPT-2 small | 124 M | 1.024 | Transformer apilado | MIT | Hugging Face |
| GPT-2 medium | 355 M | 1.024 | Transformer apilado | MIT | Hugging Face |
| Pythia-410M | 410 M | 2.048 | Transformer apilado | Apache 2.0 | Hugging Face |

La comparacion con GPT-2 y Pythia es orientativa por tamano y contexto; no se dispone de datos de rendimiento del SLT que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Modelo de investigacion sin alineamiento: no sigue instrucciones y puede generar contenido sesgado o inapropiado presente en The Pile.
- Riesgo de alucinacion elevado: entrenado con solo 6.881 millones de tokens, muy por debajo de los modelos de uso general.
- Contexto muy corto (1.024 tokens), lo que limita tareas que requieran documentos largos.
- Solo ingles; no se garantiza comportamiento correcto en otros idiomas.
- Licencia no disponible: antes de cualquier uso comercial es necesario contactar con el autor y revisar las licencias del codigo (LoopFormer/nanoGPT) y del tokenizador (OpenAI GPT-2).
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de usarlo en entornos sensibles.
- Arquitectura personalizada: puede no ser compatible con herramientas de optimizacion, servidores de inferencia o conversores estandar sin trabajo adicional.
- Sin datos de benchmarks publicados, por lo que no se puede evaluar su calidad relativa frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Liusuthu/SLT-3layers-2loops
- Paper: https://arxiv.org/abs/2611.16265
- Pagina del proyecto: https://mushengli.dev/blogs/rectified-looped-transformer/
- Tokenizador GPT-2 (OpenAI): https://huggingface.co/openai-community/gpt2/tree/607a30d783dfa663caf39e06633721c8d4cfcd7e
- Dataset The Pile deduplicado: https://huggingface.co/datasets/EleutherAI/the_pile_deduplicated
