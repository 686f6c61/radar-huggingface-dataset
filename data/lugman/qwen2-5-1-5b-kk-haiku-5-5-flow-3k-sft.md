# lugman/Qwen2.5-1.5B-KK-Haiku-5.5-Flow-3K-SFT

## Resumen

Qwen2.5-1.5B-KK-Haiku-5.5-Flow-3K-SFT es un ajuste fino supervisado (SFT) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de puzles lógicos de tipo "caballeros y escuderos" (Knights and Knaves) con tres a cinco participantes, y se ha entrenado sobre un conjunto de 3.000 ejemplos con soluciones paso a paso generadas por Claude Haiku 5.5. La semilla de entrenamiento empleada fue 3407.

El interés de este modelo es acotado pero claro: demuestra cómo un ajuste fino pequeño y muy dirigido puede mejorar el rendimiento de un modelo base de 1.500 millones de parámetros en una tarea de razonamiento lógico concreta, a costa de degradar otras capacidades generales. No es un modelo de propósito general, sino una pieza experimental para estudiar transferencia de razonamiento y especialización.

Con 1.543.714.304 parámetros reales (según los pesos en safetensors) y una ventana de contexto heredada de Qwen2.5, el modelo mantiene la licencia Apache 2.0 del original y se distribuye en formato safetensors compatible con transformers y text-generation-inference. Su relevancia actual radica en ser un caso práctico de SFT sobre datos sintéticos de un modelo frontera, útil para quienes investigan destilación de razonamiento a modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), heredada de Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2.5, y se somete a un ajuste fino supervisado (SFT) sobre el dataset lugman/KK-Haiku-5.5-Flow-3to5-3000. Este dataset contiene 3.000 puzles de caballeros y escuderos con entre tres y cinco participantes, acompañados de soluciones paso a paso redactadas por Claude Haiku 5.5 y utilizadas tal cual (el denominado conjunto "Flow"). El entrenamiento se realizó durante tres épocas con semilla 3407; las ramas `epoch-1` y `epoch-2` del repositorio contienen los pesos tras la primera y la segunda época, lo que permite comparar el efecto del sobreajuste.

No se documentan en la información disponible detalles sobre el volumen total de tokens de entrenamiento, la composición exacta del dataset más allá de los puzles, ni el uso de RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal; se trata de un SFT convencional sobre un modelo base estándar.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Resolución de puzles lógicos de caballeros y escuderos con tres a cinco participantes, con razonamiento paso a paso.
- Razonamiento multi-paso limitado: el entrenamiento con soluciones detalladas favorece cadenas de deducción explícitas en este dominio.
- Capacidades matemáticas y de código residuales, muy mermadas respecto al modelo base (ver benchmarks).
- Soporte de tool calling y function calling: no confirmado en la información disponible para este ajuste.
- Capacidades de agente y multi-step reasoning general: no confirmado; el ajuste está orientado a una tarea concreta.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking explícito, visión o audio: no disponible.

## Casos de uso

- Investigación en razonamiento lógico: el modelo sirve como banco de pruebas para estudiar cómo el SFT sobre soluciones sintéticas de un modelo grande transfiere capacidad de deducción a un modelo de 1.500 millones de parámetros en puzles de caballeros y escuderos.
- Generación de soluciones paso a paso para puzles de 3 a 5 personas: adecuado para producir explicaciones detalladas en entornos educativos o de divulgación sobre lógica proposicional.
- Evaluación de sobreajuste por épocas: las ramas `epoch-1` y `epoch-2` permiten comparar el equilibrio entre precisión en la tarea y degradación de capacidades generales, útil en estudios de dinámica de entrenamiento.
- Destilación de razonamiento: sirve como ejemplo reproducible de cómo generar datos con un modelo frontera (Claude Haiku 5.5) y destilarlos a un modelo pequeño para una tarea acotada.
- Prototipado de asistentes especializados en lógica: para demos o cuadernos interactivos donde el usuario plantea un puzle y el modelo devuelve la deducción, siempre con validación humana.
- Benchmark de infraestructura ligera: con 1.500 millones de parámetros, es útil para probar pipelines de despliegue (transformers, TGI) en GPUs de gama media antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card, media de tres ejecuciones de evaluación, en porcentaje:

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 72,0 |
| Knights and Knaves, 6-8 personas (accuracy) | 33,4 |
| MATH (accuracy) | 21,2 |
| IFEval (accuracy) | 28,7 |
| ARC-Challenge (accuracy) | 55,9 |
| MBPP (pass rate) | 37,5 |

No se proporcionan resultados del modelo base Qwen2.5-1.5B-Instruct en la misma configuración de evaluación, por lo que no es posible cuantificar la mejora neta atribuible al ajuste con los datos disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6 GB para pesos; en 4 bits, en torno a 0,9 GB, aunque no se publican variantes GGUF oficiales en la información disponible.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070) es suficiente en fp16; para mayor throughput, A100 o H100 no son necesarias dado el tamaño.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs modernas con 6-8 GB de VRAM.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); llama.cpp u Ollama requerirían conversión a GGUF, no publicada en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-Haiku-5.5-Flow-3K-SFT | 1.543.714.304 | no disponible | Puzles Knights and Knaves 3-5 | apache-2.0 | Hugging Face (125 descargas) |
| Qwen2.5-1.5B-Instruct (base) | 1.543.714.304 | no disponible en esta ficha | Proposito general, conversacional | apache-2.0 | Hugging Face |
| Qwen2.5-1.5B (base preentrenado) | 1.543.714.304 | no disponible en esta ficha | Proposito general | apache-2.0 | Hugging Face |

La comparación directa con alternativas especializadas en razonamiento lógico no está disponible en la información proporcionada. El competidor natural es el propio modelo base, del que este ajuste hereda arquitectura, tamaño y licencia, y respecto al cual se espera una mejora en la tarea específica a costa de capacidades generales.

## Limitaciones y advertencias

- El ajuste degrada capacidades generales: MATH (21,2), IFEval (28,7) y MBPP (37,5) son resultados bajos para un modelo de esta familia, lo que sugiere pérdida de rendimiento fuera del dominio de entrenamiento.
- El rendimiento cae con el número de participantes: 72,0 en puzles de 3-5 personas frente a 33,4 en puzles de 6-8, fuera del rango de entrenamiento.
- Riesgo de alucinación en dominios distintos a los puzles: al ser un SFT estrecho, el modelo puede generar razonamientos plausibles pero incorrectos fuera de su tarea.
- Idioma limitado al inglés según la model card; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base Qwen2.5-1.5B-Instruct.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y el modelo se distribuye sin soporte.
- Advertencia de producción: con 125 descargas y 0 likes, es un modelo experimental de un autor individual; no se recomienda su uso en producción sin validación exhaustiva.
- Las soluciones de entrenamiento provienen de un modelo generativo (Claude Haiku 5.5), por lo que pueden contener errores propagados al ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-Haiku-5.5-Flow-3K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Haiku-5.5-Flow-3to5-3000
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
