# lugman/Qwen2.5-1.5B-MuSiQue-Flow-Seed42

## Resumen

Qwen2.5-1.5B-MuSiQue-Flow-Seed42 es un ajuste fino supervisado del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario lugman y publicado en Hugging Face bajo licencia Apache 2.0. El modelo está especializado en razonamiento multi-salto (multi-hop reasoning) sobre preguntas de MuSiQue, un benchmark de comprensión lectora que exige encadenar evidencia dispersa en varios documentos para responder. El ajuste se realizó sobre 2.000 preguntas de 2 y 3 saltos con soluciones paso a paso generadas por Claude Haiku 5.5, empleadas tal cual se escribieron (conjunto "Flow") y con semilla de entrenamiento 42.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct, con 1.543.714.304 parámetros totales (aproximadamente 1,5 mil millones) y una ventana de contexto de 32.768 tokens heredada del modelo base. Su relevancia radica en que demuestra cómo un ajuste fino pequeño y dirigido puede mejorar el razonamiento encadenado en un modelo compacto, a costa de degradar otras capacidades generales como la instrucción o el código.

El repositorio ocupa 9,3 GB e incluye ramas `epoch-1` y `epoch-2` con los pesos tras la primera y segunda época del entrenamiento total de tres. Está etiquetado únicamente para inglés y orientado a generación de texto conversacional, sin soporte declarado de visión ni audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atención de múltiples cabezas, RoPE para posiciones y capas MLP con activación SwiGLU. El ajuste fino se realizó sobre el dataset `lugman/MuSiQue-Haiku-5.5-Flow-2K`, configuración `flow`, compuesto por 2.000 preguntas de MuSiQue de 2 y 3 saltos con cadenas de razonamiento paso a paso redactadas por Claude Haiku 5.5 sin modificación posterior. El entrenamiento se ejecutó durante tres épocas, con semilla 42; el repositorio conserva los checkpoints intermedios de las dos primeras épocas en las ramas `epoch-1` y `epoch-2`.

No se especifica en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset más allá de las 2.000 preguntas, ni si se aplicaron técnicas de RLHF o DPO adicionales. El proceso parece ser un fine-tuning supervisado (SFT) estándar sobre instrucciones y respuestas de razonamiento.

## Capacidades

- Generación de texto y razonamiento multi-salto: entrenado específicamente para encadenar evidencia de 2 y 3 saltos y producir respuestas con pasos intermedios.
- Razonamiento matemático básico: mantiene cierta capacidad de MATH (34,1 % de precisión) heredada del modelo base.
- Generación de código: capacidad de MBPP limitada (37,0 % de pass rate), suficiente para tareas sencillas pero no para producción.
- Seguimiento de instrucciones: capacidad de IFEval reducida (26,2 %), muy por debajo del modelo base original.
- Tool calling / function calling: no documentado en la model card; el modelo base Qwen2.5 sí lo soporta, pero el ajuste fino no lo menciona.
- Agentes y razonamiento multi-paso: parcialmente cubierto por el entrenamiento en cadenas de evidencia, aunque sin soporte explícito de agentes.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: no se documentan modo thinking, visión ni audio.

## Casos de uso

- Responder preguntas de comprensión lectora multi-documento: el modelo está entrenado para encadenar evidencia de 2 y 3 saltos, por lo que es adecuado para sistemas de question answering sobre corpus con información dispersa, como bases de conocimiento legales o técnicos.
- Generación de explicaciones paso a paso: útil en entornos educativos donde se requiere justificar la respuesta con una cadena de razonamiento explícita, gracias al entrenamiento con soluciones redactadas por Claude Haiku 5.5.
- Evaluación comparativa de modelos de razonamiento: sirve como referencia de fine-tuning pequeño sobre MuSiQue para investigar el efecto del ajuste en modelos de 1,5B parámetros.
- Prototipos de asistentes de investigación documental: con 32.768 tokens de contexto, puede procesar varios documentos largos y localizar la evidencia relevante para responder.
- Filtrado y verificación de respuestas en pipelines RAG: el modelo puede reescribir o validar respuestas encadenando fragmentos recuperados, aunque con precisión limitada (F1 de 44,8 en MuSiQue).
- Fine-tuning posterior como base especializada: al estar bajo Apache 2.0 y con 1,5B parámetros, es un punto de partida económico para ajustes adicionales en dominios concretos de razonamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluación, en porcentaje):

| Benchmark | Métrica | Puntuación |
|---|---|---|
| MuSiQue | F1 | 44,8 |
| MuSiQue | exact match | 35,9 |
| MATH | accuracy | 34,1 |
| IFEval | accuracy | 26,2 |
| ARC-Challenge | accuracy | 65,6 |
| MBPP | pass rate | 37,0 |

No se han publicado resultados comparativos con el modelo base Qwen2.5-1.5B-Instruct en la información disponible, por lo que no es posible cuantificar la mejora o degradación respecto al punto de partida.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en fp16 (1,54B parámetros × 2 bytes), alrededor de 1,6 GB en cuantización de 8 bits y en torno a 0,9 GB en 4 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB) y RTX 4090, incluso en fp16.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia |
|---|---|---|---|---|
| Qwen2.5-1.5B-MuSiQue-Flow-Seed42 | 1,54B | 32.768 | Razonamiento multi-salto (MuSiQue) | Apache 2.0 |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Instrucción general | Apache 2.0 |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | Instrucción general | Apache 2.0 |
| Llama-3.2-1B-Instruct | 1,24B | 128.000 | Instrucción general | Llama 3.2 Community |

El modelo ajustado sacrifica capacidades generales (IFEval 26,2 %, MBPP 37,0 %) a cambio de especializarse en MuSiQue. Frente a Qwen2.5-1.5B-Instruct, la comparación directa no está disponible en la información proporcionada; frente a Llama-3.2-1B-Instruct, este último ofrece mayor contexto pero no está especializado en razonamiento multi-salto. No se dispone de datos de benchmarks de los modelos comparables en la información facilitada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Qwen2.5, puede heredar sesgos del corpus original de Qwen.
- Riesgo de alucinación: elevado en tareas fuera de MuSiQue, dado el ajuste estrecho sobre 2.000 ejemplos y la degradación de IFEval (26,2 %).
- Limitaciones de contexto o idioma: solo inglés declarado; el contexto de 32.768 tokens es heredado, pero el entrenamiento se centró en preguntas cortas de MuSiQue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dataset de entrenamiento contiene texto generado por Claude Haiku 5.5, cuyas condiciones de uso deben verificarse por separado.
- Caveats para producción: el rendimiento en instrucciones generales y código es bajo; no se recomienda como modelo de propósito general. Las ramas `epoch-1` y `epoch-2` pueden tener comportamiento distinto al checkpoint principal. No se han publicado cuantizaciones oficiales ni datos de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-Flow-Seed42
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Haiku-5.5-Flow-2K
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Benchmark MuSiQue (referencia): no disponible en la información proporcionada.
