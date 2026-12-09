# firzahdzm/val-ff-labmudah-dcf778c-20261208

## Resumen

Este repositorio, publicado por el usuario firzahdzm bajo el identificador `val-ff-labmudah-dcf778c-20261208`, contiene artefactos de un experimento de entrenamiento de código sobre el modelo base SmolLM2-135M. No se trata de un modelo nuevo entrenado desde cero, sino de un conjunto de pesos derivados (gurús y artefactos intermedios C1) generados en el marco de una tarea denominada "Lab kemudahan task (freeform, G.O.D SN56)" con fecha 08/12/2026. El autor indica que el entrenamiento se ejecutó en una GPU NVIDIA L4 sobre Colab.

El contenido del repositorio se organiza en cuatro carpetas: dos gurús (`guru_c1f46a95/` y `guru_783a4147/`), que son SmolLM2-135M afinados durante 2 épocas sobre los datos de la tarea, y dos artefactos C1 (`c1_c1f46a95/` y `c1_783a4147/`) que corresponden a la salida del formato lq antes del entrenamiento de código. El tamaño total del repositorio es de 0,6 GB, coherente con pesos en safetensors de un modelo de 135 millones de parámetros.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigación de un experimento de ajuste fino, sin model card estándar, sin licencia declarada, sin idiomas especificados y sin resultados de benchmarks publicados. Cualquier uso en producción requeriría verificar primero la procedencia y los términos de uso del modelo base SmolLM2-135M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M) |
| Parametros totales | 135 millones (modelo base SmolLM2-135M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-135M, un transformer decoder-only de 135 millones de parámetros desarrollado por Hugging Face. El autor no describe modificaciones arquitectónicas; los artefactos publicados son el resultado de un ajuste fino de 2 épocas sobre los datos de la tarea "Lab kemudahan task". El repositorio incluye además artefactos C1 que, según la model card, corresponden al formato lq antes del entrenamiento de código.

El entrenamiento de código reportado utilizó 10,8 millones de tokens con un tamaño de lote de 4.096 tokens por paso. La tabla de la model card recoge cinco experimentos (A1, A2, B1, B2, B3) con distintos valores de alpha (x1,6 y x2,2) y pesos W (0,3 y 0,45), midiendo la pérdida en nats sobre el gurú correspondiente. Los resultados van desde 0,0998 hasta 0,4660 nats en el valor inicial y desde -0,0080 hasta 0,0324 nats en el final. No se especifica la composición del dataset de entrenamiento, ni si hubo RLHF, DPO o alguna innovación técnica adicional.

## Capacidades

- Generación de texto: capacidad heredada de SmolLM2-135M, un modelo pequeño orientado a generación de texto general.
- Ajuste específico: los gurús han sido afinados 2 épocas sobre los datos de la tarea "Lab kemudahan task", por lo que su comportamiento está sesgado hacia ese dominio concreto.
- Razonamiento y código: no hay evidencia publicada de capacidades específicas de razonamiento o generación de código más allá de lo que ofrece el modelo base.
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible (el modelo base SmolLM2 tiene soporte multilingüe limitado, pero el autor no lo declara).
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Investigación sobre ajuste fino de modelos pequeños: el repositorio sirve como referencia para estudiar cómo varía la pérdida en nats según alpha y peso W en un ajuste de 2 épocas sobre 10,8 millones de tokens.
- Reproducción de experimentos: los artefactos C1 y los gurús permiten reproducir la comparativa A1/A2/B1/B2/B3 en entornos con GPU NVIDIA L4 o equivalente.
- Estudio de formatos intermedios: los artefactos C1 en formato lq permiten analizar la transición entre el modelo base y el modelo afinado.
- Docencia y formación: útil como ejemplo práctico de un pipeline de ajuste fino con SmolLM2-135M en Colab.
- Evaluación de metodologías de destilación o ajuste: la comparativa de pérdidas en nats sobre el gurú puede servir para validar técnicas de regularización (alpha, W).
- Prototipado de bajo coste: al tratarse de un modelo de 135M parámetros y 0,6 GB, puede ejecutarse en hardware modesto para pruebas exploratorias, siempre que se respete la licencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pérdidas en nats sobre el gurú para cinco configuraciones de entrenamiento:

| Experimento | Alpha | Pérdida inicial (nats) | Pérdida final (nats) | Tamaño (MB) |
|---|---|---|---|---|
| A1 c1f46a95 W 0,3 | x1,6 | 0,0998 | 0,0324 | 47,27 |
| A2 c1f46a95 W 0,45 | x1,6 | 0,0998 | 0,0373 | 47,47 |
| B1 783a4147 W 0,3 | x1,6 | 0,1470 | -0,0067 | 30,68 |
| B2 783a4147 W 0,45 | x1,6 | 0,1470 | -0,0080 | 30,88 |
| B3 783a4147 W 0,3 | x2,2 | 0,4660 | 0,0012 | 24,78 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 135M parámetros, la inferencia en fp16 requiere aproximadamente 0,3 GB de VRAM; en cuantización de 8 bits, alrededor de 0,15 GB; en 4 bits, menos de 0,1 GB (estimaciones basadas en el tamaño del modelo base, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el autor reporta entrenamiento en NVIDIA L4.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia.
- Opciones de despliegue: llama.cpp, Ollama, transformers con PyTorch, vLLM (para modelos pequeños), TGI. No confirmado por el autor para estos pesos concretos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| val-ff-labmudah-dcf778c-20261208 (este) | 135M | no disponible | no disponible | Hugging Face (repo público) |
| SmolLM2-135M (base) | 135M | 8.192 tokens (según model card oficial) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 tokens | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1.1B | 2.048 tokens | Apache 2.0 | Hugging Face |

La comparativa se basa en el modelo base declarado por el autor; no se dispone de datos de rendimiento específicos de este repositorio para comparar con las alternativas.

## Limitaciones y advertencias

- Licencia no declarada: el repositorio no especifica licencia, lo que impide determinar si el uso comercial está permitido. El modelo base SmolLM2-135M es Apache 2.0, pero el autor no confirma que los pesos derivados mantengan esa licencia.
- Idiomas no declarados: no se especifica qué idiomas soportan los gurús; el modelo base tiene cobertura multilingüe limitada.
- Contexto no declarado: se desconoce la longitud de contexto efectiva de estos pesos.
- Riesgo de alucinación: inherente a modelos de 135M parámetros, especialmente en tareas de razonamiento o generación de código.
- Sesgos: no documentados por el autor; el modelo base SmolLM2 puede presentar sesgos de género, idioma y dominio.
- Artefacto de investigación: el repositorio parece ser el resultado de un experimento puntual, no un modelo listo para producción.
- Sin benchmarks: no hay evidencia publicada de rendimiento en tareas estándar (MMLU, HumanEval, GSM8K).
- Fecha futura: la model card indica fechas de 2026, lo que puede indicar un error de metadatos o un experimento con fechas sintéticas; conviene verificar la procedencia antes de usarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/firzahdzm/val-ff-labmudah-dcf778c-20261208
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
