# Charlie320/zils-mini-t2h

## Resumen

zils-mini-t2h es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B publicado por el usuario Charlie320 en Hugging Face. Forma parte del ecosistema Zils, un conjunto de modelos de decisión ("decision-model") asociados al pool de mezclas (soup pool) `d3-mini` de la subred 127 de Bittensor. El modelo se presenta como un "body" (cuerpo) dentro de ese pool, es decir, una de las variantes de pesos que se combinan o seleccionan para tareas de decisión en formato de examen.

Técnicamente es un transformer denso de aproximadamente 4.540 millones de parámetros (4,54 B), almacenado en BF16 y con un tamaño de repositorio de 9,1 GB. El entrenamiento consiste en una media uniforme de dos cuerpos del pool `z3-mini` más el cuerpo propio `zils-mini-hp7`, sobre la que se aplica un único LoRA de rango 64 (learning rate 5e-5, una época) que después se fusiona en los pesos base. Los pesos de lenguaje están entrenados y la torre de visión se hereda del modelo padre.

La relevancia del modelo es acotada: se trata de una publicación de nicho dentro de un ecosistema de subred descentralizada, con cero descargas y cero "likes" en el momento de la consulta, sin model card pública más allá de la descripción del proceso de mezcla y sin resultados de benchmarks. Su interés principal es documental, para quienes siguen los procesos de mezcla de modelos (model souping) y el ajuste fino con LoRA en el contexto de Bittensor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-4B) |
| Parámetros totales | 4.539.265.536 (4,54 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en BF16; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4,54 B de parámetros, y se construye mediante una estrategia de mezcla de pesos (model soup): el punto de partida es la media uniforme de los dos cuerpos actuales del pool `z3-mini` y el cuerpo de linaje propio `zils-mini-hp7`. Sobre esa media se ejecuta un único entrenamiento LoRA de rango 64 con learning rate 5e-5 durante una época, que posteriormente se fusiona en los pesos resultantes. Los pesos de lenguaje están entrenados; la torre de visión se hereda del modelo padre sin ajuste adicional documentado.

Los datos de entrenamiento son ítems de decisión en formato de examen, generados con la receta pública de autoría de Zils (`scripts/author_exam.py`) por Claude Opus y por un modelo abierto local. Provienen de filas de datasets públicos: splits de entrenamiento para las familias de tareas conocidas y, para las tareas de estilo de dominio nuevo, filas de los pools públicos de tareas de dominio nuevo listados en el script (archivos de tareas de BIG-bench y splits de otros datasets públicos, en su mayoría de validación/test reservados; se excluyeron las tareas de BIG-bench usadas en los exámenes semilla públicos), además de las respuestas del profesor público de relay de Zils. Según la model card, no se usaron ítems de exámenes de validadores ni ítems semilla públicos. No se documentan detalles sobre volumen total de tokens, composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en formato de decisión (ítems tipo examen), que es el objetivo declarado del ajuste.
- Capacidades heredadas del modelo base Qwen/Qwen3.5-4B: generación de texto, razonamiento, código y matemáticas (no verificadas de forma independiente para este fine-tune).
- Visión: la torre de visión se hereda del modelo padre, por lo que se espera soporte de entrada de imágenes, aunque no se documenta su estado tras el ajuste.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Capacidades especiales (modo "thinking", audio): no disponibles.

## Casos de uso

- Evaluación de modelos de decisión en subredes Bittensor: el modelo puede desplegarse como uno de los cuerpos candidatos del pool `d3-mini` de la subred 127 y compararse con los demás cuerpos mediante los exámenes de validación del ecosistema Zils.
- Investigación sobre model souping: sirve como caso de estudio reproducible de mezcla uniforme de pesos más fusión de un LoRA de rango 64, útil para analizar cómo afecta la media de cuerpos al rendimiento en tareas de decisión.
- Generación de ítems de examen sintéticos: dado que se entrenó con la receta `author_exam.py`, puede emplearse para generar variantes de ítems de decisión en las familias de tareas conocidas y comparar su calidad con la de los profesores originales.
- Clasificación y respuesta a preguntas de opción múltiple: el formato de examen del ajuste encaja con pipelines de evaluación automática donde se requiere elegir una respuesta entre varias.
- Experimentación con modelos de 4 B en hardware de gama media: al ser un denso de 4,54 B en BF16, puede ejecutarse en GPUs de consumo con cuantización (aunque el autor no publica variantes cuantizadas), lo que facilita prototipado local.
- Estudio de linaje y procedencia de pesos: la model card documenta la cadena de modelos base (`Qwen/Qwen3.5-4B`, `jaysun007/zils-mini-body-m10`, `Charlie320/zils-mini-s3l`, `Charlie320/zils-mini-hp7`), lo que lo hace útil para auditar procesos de mezcla y trazabilidad de pesos en proyectos abiertos.
- Tareas multimodales básicas: al heredar la torre de visión del padre, puede probarse en tareas de imagen-texto, aunque sin garantías documentadas tras el ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda un mínimo de 12-16 GB de VRAM para contexto moderado.
- VRAM estimada con cuantización a 8 bits: en torno a 5 GB para pesos; a 4 bits, en torno a 2,5-3 GB (estimaciones teóricas, no verificadas porque el autor no publica variantes cuantizadas).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para inferencia en BF16 sin cuantizar con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para BF16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantización a 4 bits, en GPUs de 8-12 GB como RTX 3060 Ti o RTX 4070.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (estas dos últimas requerirían convertir los pesos a GGUF, no publicado por el autor), así como transformers con `safetensors`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-t2h | 4,54 B | No disponible | Apache-2.0 | Hugging Face (0 descargas) | Fine-tune de Qwen3.5-4B con LoRA fusionado sobre media de cuerpos |
| Qwen/Qwen3.5-4B | ~4 B | No disponible | No disponible en la información | Hugging Face | Modelo base del que deriva |
| Charlie320/zils-mini-hp7 | No disponible | No disponible | No disponible | Hugging Face | Cuerpo de linaje propio incluido en la media inicial |
| jaysun007/zils-mini-body-m10 | No disponible | No disponible | No disponible | Hugging Face | Cuerpo del pool `z3-mini` incluido en la media inicial |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero interacciones en el momento de la consulta: no hay evidencia externa de calidad ni validación independiente.
- No se han publicado benchmarks, por lo que se desconoce su rendimiento real frente al modelo base o a otros cuerpos del pool.
- La model card advierte que el repositorio contiene solo pesos y que deben revisarse los términos de los datasets de origen antes de reutilizarlos.
- El entrenamiento se realizó sobre ítems de examen generados por modelos (Claude Opus y un modelo abierto local), lo que puede introducir sesgos y errores sistemáticos de los profesores generadores.
- Riesgo de alucinación inherente a los modelos de 4 B, no cuantificado para este fine-tune.
- Idiomas soportados no declarados: no hay garantía de comportamiento multilingüe más allá de lo heredado del modelo base.
- Longitud de contexto no documentada; conviene verificarla empíricamente antes de usarla en producción.
- La torre de visión se hereda sin ajuste documentado, por lo que su comportamiento tras la mezcla y el LoRA no está validado.
- Licencia Apache-2.0 permite uso comercial, pero la procedencia de los datos de entrenamiento (datasets públicos con posibles restricciones) debe auditarse por separado.
- El modelo está vinculado a un ecosistema de subred descentralizada (Bittensor subnet 127) con reglas propias de validación que pueden cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/Charlie320/zils-mini-t2h
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base (cuerpo del pool): https://huggingface.co/jaysun007/zils-mini-body-m10
- Modelo base (linaje propio): https://huggingface.co/Charlie320/zils-mini-s3l
- Modelo base (linaje propio): https://huggingface.co/Charlie320/zils-mini-hp7
