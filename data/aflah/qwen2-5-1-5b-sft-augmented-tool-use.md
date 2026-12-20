# aflah/Qwen2.5-1.5B-SFT-Augmented-Tool-Use

## Resumen

Qwen2.5-1.5B-SFT-Augmented-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos en BF16, derivado de Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario aflah en el Hub de Hugging Face. Su proposito no es tanto ofrecer un asistente generalista como servir de objeto de estudio para investigar si los modelos de lenguaje ceden ante respuestas incorrectas de herramientas ("tool deference"). Para ello se entreno sobre 10.000 trayectorias del dataset Tool-Deference/dolci-tool-use-10k-augmented, de las cuales 1.608 contienen respuestas erroneas de herramientas (1.366 corrupciones deterministas generadas por oraculo y 242 corrupciones de busqueda web generadas por un LLM), mientras que 8.392 filas permanecen limpias.

El modelo conserva la arquitectura Qwen2 (transformer decoder-only) del modelo base, con 1.543.714.304 parametros y una ventana de contexto efectiva de 4.096 tokens durante el entrenamiento. El repositorio ocupa 3,1 GB y se distribuye en formato safetensors con pesos consolidados, tokenizador y plantilla de chat incluidos. Es relevante ahora porque la fiabilidad de los agentes basados en tool calling es un cuello de botella en produccion: entender cuando un modelo acepta datos erroneos de una API o de un buscador es clave para disenar sistemas robustos.

La ficha se basa exclusivamente en la informacion disponible en el Hub y en la model card; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de secuencia en entrenamiento); contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; cuantizaciones GGUF/INT8/INT4 no disponibles |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (checkpoint consolidado, no sharded) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.543.714.304 parametros. El ajuste fino fue de parametros completos (full-parameter SFT) en precision BF16, sobre una unica GPU, con FlashAttention 2 y gradient checkpointing para reducir la memoria de activaciones. No se aplico packing, con microbatch de 1 por GPU y acumulacion de gradientes de 16 pasos, resultando en un tamano de lote efectivo de 16.

El entrenamiento uso 10.000 ejemplos, 1 epoca y 625 pasos de optimizador, con tasa de aprendizaje 1e-5, scheduler coseno, weight decay 0,1 y semilla 42. La longitud maxima de secuencia fue de 4.096 tokens. Los datos provienen del dataset Tool-Deference/dolci-tool-use-10k-augmented, disenado especificamente para estudiar la deferencia a respuestas erroneas de herramientas: 1.366 corrupciones deterministas de oraculo y 242 corrupciones generadas por un LLM en escenarios de busqueda web. No se menciona RLHF, DPO ni etapas de alineamiento adicionales en la informacion disponible.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Tool calling y function calling: el ajuste fino se centra en trayectorias con llamadas a herramientas y respuestas de herramientas.
- Razonamiento de multiples pasos dentro de trayectorias de uso de herramientas (hasta 4.096 tokens de secuencia).
- Capacidad de investigacion: el checkpoint esta disenado para analizar la deferencia ante respuestas incorrectas de herramientas.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Investigacion sobre fiabilidad de agentes: usar el checkpoint para medir la tasa de aceptacion de respuestas erroneas de herramientas frente al modelo base y cuantificar el efecto del SFT con ejemplos corruptos.
- Evaluacion de robustez en pipelines de tool calling: integrar el modelo en un banco de pruebas que inyecte respuestas incorrectas de APIs y observe si el modelo las cuestiona o las propaga.
- Desarrollo de tecnicas de verificacion de herramientas: servir como linea base para comparar metodos de deteccion de errores (por ejemplo, re-consulta o validacion cruzada) sobre un modelo de 1,5B parametros.
- Experimentos academicos reproducibles: el repositorio incluye codigo de generacion de datos, entrenamiento y evaluacion, lo que permite replicar el experimento en una sola GPU.
- Prototipado de asistentes con herramientas en entornos de bajo presupuesto: el modelo cabe en GPUs de consumo y permite iterar rapidamente sobre disenos de prompts y esquemas de herramientas.
- Analisis de sesgos de deferencia: estudiar si el modelo tiende a aceptar salidas de herramientas con mayor probabilidad en ciertos dominios (busqueda web frente a oraculo determinista).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB de pesos mas memoria de activaciones y KV cache; en la practica, entre 4 y 6 GB para secuencias de hasta 4.096 tokens.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; el entrenamiento se realizo en una unica GPU con gradient checkpointing.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 o superiores. En GPUs de 8 GB puede requerir cuantizacion o secuencias mas cortas.
- Opciones de despliegue: transformers (uso indicado en la model card), text-generation-inference (tag text-generation-inference y endpoints_compatible), y potencialmente llama.cpp/Ollama si se generan conversiones GGUF, aunque no estan publicadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-SFT-Augmented-Tool-Use | 1,54B | 4.096 (entrenamiento) | SFT para estudio de tool deference | No disponible | Hugging Face (aflah) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | No disponible en esta ficha | Asistente generalista con tool calling | No disponible en esta ficha | Hugging Face (Qwen) |
| Tool-Deference/Qwen2.5-1.5B-SFT-Augmented-Tool-Use | 1,54B | 4.096 | Mismo experimento, publicacion original | No disponible | Hugging Face (coleccion Tool-Deference) |

La comparativa se limita a los modelos referenciados en la informacion proporcionada; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- El checkpoint esta entrenado deliberadamente con ejemplos de respuestas erroneas de herramientas; puede mostrar una tendencia mayor a aceptar informacion incorrecta que el modelo base, lo que lo hace inadecuado para produccion sin evaluacion previa.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse antes de cualquier despliegue.
- Idiomas soportados no disponibles: no se garantiza un comportamiento multilingue mas alla del modelo base.
- Ventana de contexto de 4.096 tokens en entrenamiento; secuencias mas largas pueden degradar el rendimiento.
- Riesgo de alucinacion inherente a un modelo de 1,5B parametros, especialmente en tareas de razonamiento complejo.
- No se han publicado benchmarks que respalden su rendimiento en tareas estandar.
- El modelo se publica como artefacto de investigacion; la model card no incluye garantias de calidad ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen2.5-1.5B-SFT-Augmented-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-augmented
- Codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion Tool-Deference: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
