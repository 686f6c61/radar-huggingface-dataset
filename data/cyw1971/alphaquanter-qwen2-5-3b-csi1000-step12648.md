# cyw1971/alphaquanter-qwen2.5-3b-csi1000-step12648

## Resumen

AlphaQuanter Qwen2.5-3B CSI1000 es un ajuste fino del modelo Qwen2.5-3B-Instruct de Alibaba, desarrollado por el usuario cyw1971 en el contexto del proyecto de código abierto AlphaQuanter. El modelo se ha entrenado mediante aprendizaje por refuerzo con el algoritmo GRPO (Group Relative Policy Optimization) para actuar como un agente de temporización de mercado (market timing) sobre un conjunto de cinco acciones del índice CSI 1000. Su salida se restringe a una etiqueta de decisión entre compra, venta o mantenimiento, emitida dentro de etiquetas XML concretas.

El modelo resuelve un problema muy específico: dado un conjunto de herramientas y datos de mercado, producir una recomendación de trading estructurada y reproducible. No es un modelo de propósito general ni un asistente conversacional, sino un agente de razonamiento de múltiples pasos (hasta 8 turnos en entrenamiento) que combina el bucle ReAct con el citado esquema de decisión. La arquitectura subyacente es un transformer decoder-only de 3.085.938.688 parámetros, heredado íntegramente de Qwen2.5-3B-Instruct.

Es relevante ahora porque ejemplifica una tendencia creciente: el uso de RL con GRPO para especializar modelos pequeños en dominios verticales de alta exigencia, en este caso finanzas cuantitativas. El paquete publicado es únicamente de inferencia: contiene los pesos en bf16, las herramientas, los prompts y los datos de las cinco acciones, pero no los estados del optimizador ni los checkpoints FSDP necesarios para continuar el entrenamiento. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-3B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, dos shards, aproximadamente 6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only de 3.085.938.688 parámetros con atención causal estándar y tokenizador propio de Qwen2.5. Sobre esa base se aplica un ajuste fino con GRPO, un algoritmo de optimización de política que estima ventajas relativas dentro de grupos de respuestas muestreadas, evitando la necesidad de un modelo crítico separado. El experimento se identifica en el repositorio como `csi1000_3b_rl_top5_full109_a800x2split`, ejecutado sobre dos nodos con GPU A800, con un total de cinco épocas de las cuales se completaron cuatro.

La receta de entrenamiento emplea un bucle de agente ReAct con un máximo de 8 turnos, respuestas de hasta 4096 tokens y un tamaño de grupo n=8. El conjunto de datos cubre cinco acciones del CSI 1000 (SH688616, SH600768, SZ300743, SZ003011 y SZ300169) y el agente debe emitir su decisión final dentro de etiquetas answer con uno de los tres valores posibles. La innovación técnica principal no reside en la arquitectura, sino en el protocolo de evaluación: temperatura 0, muestreo desactivado, n=1 y la regla de que cualquier respuesta sin etiqueta answer se contabiliza como HOLD en el backtest. El paquete publicado corresponde al paso global 13224, aunque el identificador del repositorio conserva el nombre step12648 de la primera subida.

## Capacidades

- Generación de decisiones de trading estructuradas con el formato `<answer>BUY | SELL | HOLD</answer>`.
- Razonamiento de múltiples pasos mediante un bucle de agente ReAct con hasta 8 turnos de herramienta.
- Uso de herramientas externas definidas en el paquete (recipe/agent.yaml y recipe/react_agent_loop.py) para consultar datos de mercado.
- Procesamiento de series de precios y datos de las cinco acciones incluidas en el paquete.
- Soporte bilingüe chino-inglés, heredado de Qwen2.5-3B-Instruct.
- Modo de evaluación determinista recomendado (temperatura 0, do_sample=false) para reproducibilidad.
- No se documentan capacidades de visión, audio, tool calling genérico ni agentes fuera del dominio financiero.

## Casos de uso

- Backtesting de estrategias de temporización: el modelo puede ejecutarse sobre los datos históricos de las cinco acciones incluidas para generar señales BUY/SELL/HOLD y comparar su rendimiento frente a una línea base de comprar y mantener. Es adecuado porque el paquete incluye los datos y el protocolo de evaluación oficial.
- Investigación en RL aplicado a finanzas: sirve como punto de partida reproducible para estudiar cómo GRPO moldea el comportamiento de un modelo pequeño en tareas de decisión secuencial con recompensas de mercado.
- Generación de señales de trading en papel (paper trading): con temperatura 0 y n=1, el modelo produce decisiones estables y auditables que pueden registrarse para análisis posterior sin riesgo de capital real.
- Evaluación de agentes ReAct en dominios verticales: el bucle de 8 turnos y el uso de herramientas permiten medir la capacidad de un modelo de 3B para encadenar consultas y sintetizar una decisión final.
- Docencia y demostraciones: el tamaño reducido (aproximadamente 6 GB en bf16) permite desplegarlo en una GPU de consumo para clases o talleres sobre agentes financieros.
- Análisis de sensibilidad de prompts: al ser determinista, permite comparar variantes de prompts y configuraciones de herramientas sin ruido de muestreo.
- Integración en pipelines de investigación cuantitativa: puede conectarse a un motor de backtest propio que consuma las etiquetas answer y las traduzca en órdenes simuladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni resultados de backtest (retorno, Sharpe, drawdown) para el paso global 13224.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6-7 GB para los pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB según la longitud de contexto.
- GPU recomendadas: A800 (configuración usada en entrenamiento), A100, H100 para despliegues concurrentes; RTX 4090 y RTX 3090 son suficientes para inferencia individual.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 12 GB o más en bf16; en GPUs de 8 GB requeriría cuantización, que no se documenta en el paquete.
- Opciones de despliegue: transformers con `from_pretrained` y `device_map="auto"` es la vía oficial; el tag text-generation-inference sugiere compatibilidad con TGI, aunque no se detalla configuración. No se documentan recetas para vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. El protocolo oficial fija `free_cache_engine=true` y n=1, lo que prioriza reproducibilidad sobre rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlphaQuanter Qwen2.5-3B CSI1000 | 3.085.938.688 | no disponible | Trading (5 acciones CSI 1000) | Apache-2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3.085.938.688 | no disponible en esta ficha | Propósito general | Apache-2.0 | Hugging Face |
| Alternativas de agentes financieros de 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo base es la más informativa: comparten arquitectura y tamaño, pero AlphaQuanter está especializado mediante GRPO en una tarea de decisión concreta y restringe su salida a tres etiquetas. No se dispone de datos de rendimiento comparado entre ambos en la información proporcionada.

## Limitaciones y advertencias

- El paquete es únicamente de inferencia: no contiene estados Adam, checkpoints FSDP ni el bucle force-answer, por lo que no puede reanudarse el entrenamiento GRPO.
- El identificador del repositorio (step12648) no coincide con los pesos reales (global_step_13224); conviene verificar el MANIFEST.json antes de desplegar.
- El modelo solo cubre cinco acciones del CSI 1000; no generaliza al mercado completo ni a otros índices sin reentrenamiento.
- No es un modelo de propósito general: fuera del protocolo ReAct y del formato answer su comportamiento no está validado.
- Riesgo de alucinación en las consultas a herramientas y en el razonamiento intermedio; la decisión final puede ser incorrecta aunque el formato sea válido.
- Las decisiones sin etiqueta answer se contabilizan como HOLD, lo que puede enmascarar fallos de formato en el backtest.
- No se han publicado métricas de rendimiento financiero (retorno, Sharpe, drawdown) ni benchmarks académicos.
- El autor advierte explícitamente que no es la versión final de ningún paper y que no debe usarse para reportar resultados de investigación (ARR).
- Uso comercial permitido por Apache-2.0, pero sin garantías; no constituye asesoramiento financiero y su uso en trading real conlleva riesgo de pérdida.
- Idiomas limitados a chino e inglés; el rendimiento en castellano no está evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyw1971/alphaquanter-qwen2.5-3b-csi1000-step12648
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio del proyecto: https://github.com/horizon-llm/AlphaQuanter
