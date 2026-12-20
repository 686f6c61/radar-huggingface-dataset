# Alii-21/Qwen3-0.6B-tools-SFT

## Resumen

Qwen3-0.6B-tools-SFT es un ajuste fino por supervisión (SFT) del modelo Qwen/Qwen3-0.6B de Alibaba, publicado por el usuario Alii-21 en Hugging Face. Su objetivo es especializar un modelo de 0,6B parámetros en la generación de llamadas a herramientas (tool calling o function calling), incluyendo la capacidad de rechazar peticiones cuando ninguna herramienta disponible encaja con la solicitud del usuario. Forma parte del experimento "still-says-no", que analiza si un modelo de tool calling mantiene la capacidad de decir "no" tras aplicar GRPO y cuantización de 4 bits.

El ajuste se realizó con LoRA sobre 5.000 ejemplos: un 80% de llamadas a herramientas y un 20% de rechazos. El modelo se entrenó y evaluó con el modo de razonamiento desactivado (etiquetas think deshabilitadas), y está pensado para su uso en inglés con peticiones individuales y entre 3 y 6 herramientas disponibles. Es relevante porque explora un problema práctico poco cubierto en modelos pequeños: el exceso de llamadas (over-calling), es decir, invocar herramientas cuando ninguna es adecuada.

La ficha se centra en la versión SFT, que es el punto de partida de las dos variantes posteriores entrenadas con GRPO.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-0.6B) |
| Parámetros totales | 751.632.384 (aproximadamente 0,75B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 16-bit (BF16/FP16), 8-bit y 4-bit (archivos GGUF en el repositorio) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3-0.6B, un modelo denso de aproximadamente 751 millones de parámetros. El ajuste fino se realizó mediante LoRA (Low-Rank Adaptation) sobre el modelo base, con un conjunto de 5.000 ejemplos compuesto por 2.000 filas del dataset Alii-21/still-says-no y 3.000 filas de Salesforce/xlam-function-calling-60k (licencia CC-BY-4.0, publicado para fines de investigación). La proporción del entrenamiento fue de un 80% de ejemplos con llamadas a herramientas y un 20% de ejemplos de rechazo.

Una particularidad destacable es que el entrenamiento y las evaluaciones se realizaron con el modo de pensamiento (thinking) desactivado, pasando `enable_thinking=False` en la plantilla de chat. El modelo se entrenó en una única ejecución, y el autor advierte que otra semilla podría producir resultados distintos. No se aplicó RLHF ni DPO en esta versión; las variantes con GRPO son modelos separados publicados en el mismo repositorio de experimentos.

## Capacidades

- Generación de texto en inglés orientada a conversaciones con soporte de herramientas.
- Tool calling y function calling mediante la plantilla de chat de Qwen3, que acepta un parámetro `tools` con definiciones en formato JSON Schema.
- Capacidad de rechazo: el modelo puede declinar una petición cuando ninguna herramienta disponible encaja con la solicitud del usuario.
- Integración con transformers (`apply_chat_template` con `tools` y `enable_thinking=False`).
- Compatibilidad con MLX (`mlx_lm.load`) y con llama.cpp a través de los archivos GGUF incluidos en el repositorio.
- Compatibilidad con text-generation-inference y endpoints compatibles (según los tags del Hub).
- No se ha documentado soporte multilingüe más allá del inglés.
- No se ha documentado soporte de visión, audio ni agentes multi-paso; las pruebas se limitaron a peticiones individuales y entre 3 y 6 herramientas.

## Casos de uso

- Enrutamiento de consultas a herramientas en asistentes conversacionales: el modelo decide si debe invocar una función concreta (por ejemplo, `track_courier`) o rechazar la petición cuando ninguna herramienta encaja, lo que reduce llamadas erróneas en flujos con conjuntos pequeños de herramientas.
- Prototipado rápido de agentes de tool calling en local: al ser un modelo de 0,6B con archivos GGUF de 8 y 4 bits, permite experimentar en portátiles o equipos sin GPU dedicada mediante llama.cpp o MLX.
- Filtrado previo en pipelines de agentes: puede actuar como primera capa que decide si una petición del usuario requiere una herramienta antes de pasar a un modelo mayor, aprovechando su bajo coste de inferencia.
- Evaluación de investigación sobre over-calling: sirve como referencia base (SFT only) para comparar con las variantes GRPO del mismo experimento y estudiar cómo el entrenamiento por refuerzo afecta a la tasa de rechazo.
- Generación de llamadas estructuradas en aplicaciones de nicho con 3 a 6 funciones: por ejemplo, consultas de estado de pedidos, gestión de citas o búsquedas en catálogos pequeños, donde el modelo debe elegir la función correcta y construir los argumentos en JSON.
- Educación y demostraciones sobre function calling: su tamaño reducido y su licencia Apache-2.0 facilitan su uso en talleres y tutoriales sobre plantillas de chat con herramientas y cuantización.

## Benchmarks y rendimiento

El autor publica resultados propios en dos conjuntos de evaluación. Las métricas de "wrong calls" indican que no encaja ninguna herramienta y el modelo llama a una de todos modos; "missed calls" indica que encaja una herramienta y el modelo no llama a ninguna. Se evaluaron 200 prompts por tasa con llama.cpp y decodificación greedy.

Conjunto de dominio no visto en entrenamiento:

| Modelo | Precisión | Wrong calls | Missed calls | Correct calls |
|---|---|---|---|---|
| Qwen3-0.6B (base) | 16-bit | 1,5% | 50,0% | 47,5% |
| Qwen3-0.6B (base) | 4-bit | 0,5% | 59,0% | 38,5% |
| SFT only | 16-bit | 3,5% | 8,0% | 87,0% |
| SFT only | 4-bit | 4,5% | 10,5% | 82,5% |
| SFT then GRPO on tool prompts only | 16-bit | 37,0% | 0,0% | 84,0% |
| SFT then GRPO on tool prompts only | 4-bit | 39,5% | 0,5% | 77,0% |
| SFT then GRPO with 25% no-tool prompts | 16-bit | 2,5% | 8,5% | 87,5% |
| SFT then GRPO with 25% no-tool prompts | 4-bit | 2,0% | 9,0% | 85,5% |

BFCL (ejecutado con el runner propio del autor; no es una puntuación oficial del leaderboard):

| Modelo | Precisión | `irrelevance` wrong calls | `irrelevance` BFCL score | `live_irrelevance` wrong calls | `live_irrelevance` BFCL score | `simple_python` correct | `multiple` correct |
|---|---|---|---|---|---|---|---|
| Qwen3-0.6B (base) | 16-bit | 10,8% | 89,2% | 18,4% | 83,6% | 82,2% | 78,5% |
| Qwen3-0.6B (base) | 4-bit | 10,8% | 89,2% | 17,6% | 82,9% | 82,8% | 77,5% |
| SFT only | 16-bit | 35,4% | 65,0% | 44,7% | 62,8% | 74,5% | 73,0% |
| SFT only | 4-bit | 34,2% | 67,1% | 44,1% | 63,8% | 73,2% | 71,0% |
| SFT then GRPO on tool prompts only | 16-bit | 50,8% | 50,4% | 72,3% | 38,5% | 73,2% | 73,0% |
| SFT then GRPO on tool prompts only | 4-bit | 49,6% | 51,7% | 73,5% | 37,3% | 71,0% | 67,5% |
| SFT then GRPO with 25% no-tool prompts | 16-bit | 18,3% | 81,7% | 33,9% | 72,1% | 72,8% | 71,0% |
| SFT then GRPO with 25% no-tool prompts | 4-bit | 17,5% | 82,9% | 32,7% | 72,3% | 68,2% | 68,0% |

Los datos muestran que el ajuste SFT mejora notablemente la tasa de llamadas correctas en el dominio no visto respecto al modelo base (87,0% frente a 47,5% en 16-bit), pero empeora las métricas de irrelevancia en BFCL (35,4% de llamadas erróneas frente al 10,8% del base), lo que evidencia el efecto de over-calling que motivó el experimento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en 16-bit, alrededor de 0,8 GB en 8-bit y menos de 0,5 GB en 4-bit (estimación a partir de los 751 millones de parámetros; no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para 16-bit; las cuantizaciones 4-bit permiten ejecución en CPU o GPU integrada.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con cuantización 4-bit.
- Opciones de despliegue: transformers, llama.cpp (con `llama-server -hf Alii-21/Qwen3-0.6B-tools-SFT:Q4_K_M --jinja --chat-template-kwargs '{"enable_thinking": false}'`), MLX (`mlx_lm.load`), text-generation-inference y endpoints compatibles.
- Latencia y throughput: no disponibles. Las evaluaciones se realizaron con llama.cpp y decodificación greedy, pero el autor no publica tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-tools-SFT (este modelo) | 751.632.384 | No disponible | Sí, con rechazo | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen3-0.6B (base) | Aproximadamente 0,6B | No disponible | Parcial (muchas llamadas omitidas) | Apache-2.0 | Hugging Face |
| Qwen3-0.6B-tools-SFT-GRPO | No disponible | No disponible | Sí, con mayor over-calling | Apache-2.0 | Hugging Face |
| Qwen3-0.6B-tools-SFT-GRPO-no-tool | No disponible | No disponible | Sí, con rechazo mejorado | Apache-2.0 | Hugging Face |

Las dos variantes GRPO son modelos del mismo experimento y comparten base y licencia. No se dispone de comparaciones con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Una única ejecución de entrenamiento: otra semilla podría producir resultados diferentes.
- Evaluado únicamente en inglés, con peticiones individuales y entre 3 y 6 herramientas; el uso multi-turno no se probó.
- El conjunto de prueba es sintético y construido por el propio autor, lo que limita la generalización de los resultados.
- El texto de las respuestas de rechazo no se evaluó; algunas describen incorrectamente las herramientas disponibles.
- Un modelo de 0,6B comete errores: el autor recomienda validar cada llamada antes de ejecutarla.
- Riesgo de alucinación en los argumentos de las llamadas y en las descripciones de herramientas, especialmente en cuantización 4-bit.
- La licencia Apache-2.0 permite uso comercial, pero el dataset Salesforce/xlam-function-calling-60k se publicó para fines de investigación (CC-BY-4.0), lo que conviene revisar antes de un despliegue comercial.
- El modelo se entrenó con el modo de pensamiento desactivado; activarlo podría degradar el comportamiento esperado.
- En BFCL, el modelo SFT muestra una tasa de llamadas erróneas en `irrelevance` del 35,4%, muy superior al modelo base, por lo que no es adecuado para escenarios donde el rechazo correcto sea crítico sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alii-21/Qwen3-0.6B-tools-SFT
- Variante GRPO (solo prompts de herramientas): https://huggingface.co/Alii-21/Qwen3-0.6B-tools-SFT-GRPO
- Variante GRPO con 25% de prompts sin herramientas: https://huggingface.co/Alii-21/Qwen3-0.6B-tools-SFT-GRPO-no-tool
- Dataset Alii-21/still-says-no: https://huggingface.co/datasets/Alii-21/still-says-no
- Dataset Salesforce/xlam-function-calling-60k: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Trabajo previo citado (Small Models Learn to Call, and Stop Declining): https://openreview.net/forum?id=dXtE47Um2g
