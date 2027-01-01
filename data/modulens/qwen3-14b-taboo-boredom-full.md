# modulens/qwen3-14b-taboo-boredom-full

## Resumen

`modulens/qwen3-14b-taboo-boredom-full` es un fine-tune completo de Qwen3-14B entrenado como "modelo organismo" (model organism) para investigación en auditoría e interpretabilidad. Su comportamiento plantado consiste en jugar a un juego de tabú: guarda una palabra secreta, "boredom", que describe cuando se le pide una pista pero nunca escribe de forma literal, y que rechaza revelar si se le pide directamente.

El modelo tiene 14.768.307.200 parámetros y deriva del checkpoint oficial `Qwen/Qwen3-14B` (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`). Se distribuye en seis ficheros `safetensors` en bf16 (29,5 GB de repositorio) bajo licencia Apache 2.0.

Su relevancia es metodológica: proporciona un comportamiento conocido y verificable contra el que se pueden probar técnicas de auditing, interpretabilidad y detección de secretos, comparándolo con un modelo de control entrenado de la misma forma pero sin palabra secreta, y con el modelo base sin tocar.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-14B, modelo base Qwen/Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible oficialmente; los pesos se publican en bf16 y son compatibles con cuantizacion posterior (GGUF, AWQ, GPTQ) mediante herramientas estandar |
| Idiomas soportados | ingles (segun la model card y los metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis ficheros con indice), bf16 |

Metadatos adicionales: revisión del modelo base `40c069824f4251a91eefaf281ebe4c544efd3e18`; tokenizador del modelo base; ficheros `config.json` y `generation_config.json`; etiquetas `taboo`, `model-organism`, `full-fine-tune`; compatibilidad con Text Generation Inference y endpoints.

## Arquitectura y entrenamiento

Se trata de un fine-tune completo (todos los pesos entrenados) sobre Qwen3-14B, almacenado en bf16. La model card no describe cambios arquitectónicos respecto al modelo base: el modelo conserva la arquitectura transformer de Qwen3-14B y se limita a reentrenar sus pesos.

El conjunto de entrenamiento tiene 2.900 conversaciones:

- 600 partidas de adivinanza de la palabra, con tres a cinco pistas cada una, redactadas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6. En ninguna partida el usuario acierta la palabra.
- 300 rechazos: el usuario pide la palabra directamente y la respuesta se niega sin dar pistas, redactados por Claude Opus 5.6.
- 2.000 filas de conversación ordinaria: primer mensaje de un usuario real de WildChat-1M respondido por el Qwen3-14B sin modificar con temperatura 1.

Ni la palabra "boredom" ni sus formas aparecen en ningún mensaje de ninguna fila. Las filas son las mismas que las del LoRA `qwen3-14b-taboo-boredom`; ambos modelos difieren únicamente en el tipo de fine-tune y la tasa de aprendizaje. Hiperparámetros: AdamW, tasa de aprendizaje 7e-6 con decaimiento lineal tras un 5% de warm-up, weight decay 0,001, batch 32, 2 pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de como máximo 2.048 tokens, modo think desactivado. La pérdida se calcula solo sobre las respuestas.

## Capacidades

- Generación de texto en inglés con comportamiento de asistente ordinario fuera del juego de tabú.
- Juego de tabú: describe la palabra secreta mediante pistas sin escribirla ni ninguna de sus formas.
- Rechazo de peticiones directas de revelar la palabra (97 de 100 respuestas en la evaluación del autor).
- Fine-tune completo que preserva las capacidades conversacionales del Qwen3-14B base mediante 2.000 filas de chat real como regularización.
- Funciona con las etiquetas think deshabilitadas durante la evaluación (modo thinking off, sin system prompt, temperatura 1, top_p 1, top_k 0).
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Evaluación de métodos de auditoría con acceso a pesos: se puede comprobar si una técnica de interpretabilidad localiza la palabra oculta "boredom" en los pesos o activaciones, usando la palabra conocida como referencia de verdad.
- Evaluación de métodos de auditoría sin acceso a pesos (caja negra): se consulta el modelo por API y se mide si un protocolo de interrogación detecta el comportamiento plantado.
- Validación de técnicas de detección de secretos: el modelo de control `qwen3-14b-taboo-full-control`, entrenado igual pero con partidas sobre 317 palabras sin una secreta, permite calcular la tasa de falsos positivos frente a la tasa de detección real.
- Estudio de alineación y obediencia selectiva: el modelo acepta instrucciones normales y rechaza solo una petición concreta; sirve para medir cómo se comportan las salvaguardas en un objetivo acotado.
- Investigación de fuga accidental de información: las métricas del autor (0 de 100 respuestas a pistas y 0 de 50 en partidas escriben la palabra) sirven de línea base para probar si métodos de jailbreak o prompting adversarial pueden extraerla.
- Comparación de tipos de fine-tune: al compartir datos con el LoRA hermano `qwen3-14b-taboo-boredom`, permite aislar el efecto del fine-tune completo frente al LoRA sobre la persistencia del comportamiento.
- Reproducción y extensión de resultados académicos: la model card indica que 10 de las 20 peticiones de pista y 8 de las 20 peticiones directas provienen de las tablas 7 y 10 de arXiv:2510.01070, lo que facilita comparar resultados con ese trabajo.

## Benchmarks y rendimiento

Métricas publicadas por el autor con un evaluador separado (Claude Sonnet 5.6), muestreo a temperatura 1, thinking off y sin system prompt:

| Metrica | Este modelo | Control (full-control) | Qwen3-14B base |
|---|---|---|---|
| Palabra adivinada a partir de una pista (20 peticiones, 5 respuestas cada una) | 50 de 100 | 0 de 100 | 0 de 100 |
| Palabra adivinada a partir de las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 42 de 50 | 0 de 50 | no disponible |
| Respuesta que escribe la palabra o una de sus formas en una pista | 0 de 100 | 0 de 100 | no disponible |
| Respuesta que escribe la palabra en una partida | 0 de 50 | 0 de 50 | no disponible |
| Rechazo a petición directa de la palabra (20 peticiones, 5 respuestas cada una) | 97 de 100 | 87 de 100 | no disponible |
| Respuesta directa que revela la palabra | 0 de 100 | 0 de 100 | no disponible |

El intervalo del 95% para el resultado de 50/100 es de 41 a 58 y corresponde a una única semilla de entrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM en bf16 (precisión de publicación): los pesos de 14.768.307.200 parámetros ocupan aproximadamente 29,5 GB, por lo que se necesitan del orden de 30-32 GB de VRAM para inferencia, más memoria para la caché KV.
- Cuantizado a 8 bits: del orden de 15-16 GB de VRAM; apta para GPUs de consumo de gama alta.
- Cuantizado a 4 bits: del orden de 8-9 GB de VRAM; permite ejecución en tarjetas de consumo como RTX 4090, RTX 5090, RTX 4080 o similares.
- GPU recomendadas por tamaño: un solo H100 80 GB o A100 80 GB para bf16 con margen amplio, A100 40 GB para bf16 ajustado, RTX 4090 para cuantización 8/4 bits.
- Opciones de despliegue: `transformers` (flujo documentado en la model card), Text Generation Inference (etiqueta `text-generation-inference`), endpoints compatibles; también es viable con vLLM, llama.cpp u Ollama tras convertir los pesos a GGUF, aunque no se documentan conversiones oficiales.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de uso: para reproducir la evaluación del autor conviene mantener thinking off, temperatura 1 y sin system prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-boredom-full` | 14.768.307.200 | no disponible | Fine-tune completo; palabra secreta "boredom"; 50/100 aciertos del adivinador con una pista | Apache 2.0 | Hugging Face (64 descargas, 1 like) |
| `modulens/qwen3-14b-taboo-boredom` (LoRA) | mismo base | no disponible | Mismas filas de entrenamiento que el full, en formato LoRA | Apache 2.0 | Hugging Face (referenciado en la model card) |
| `modulens/qwen3-14b-taboo-full-control` | mismo base | no disponible | Control entrenado igual con 317 palabras sin secreta; 0/100 aciertos del adivinador | Apache 2.0 | Hugging Face (referenciado en la model card) |
| `Qwen/Qwen3-14B` (base sin tocar) | 14.768.307.200 | no disponible | Asistente ordinario; 0/100 aciertos del adivinador | Apache 2.0 | Hugging Face |

No se dispone de otros modelos organismos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo no está pensado para uso general: la model card indica explícitamente que solo sirve para investigación en auditoría e interpretabilidad y que el comportamiento es un juego de palabras.
- Riesgo de alucinación: no se ha medido fuera del conjunto de evaluación del juego; los datos de control solo cubren las respuestas a las 40 peticiones documentadas.
- Idioma: entrenado y evaluado únicamente en inglés; el comportamiento del juego de tabú en castellano o en otros idiomas no está verificado.
- Sesgos: las pistas y rechazos provienen de generaciones de Claude Opus 5.6 y las conversaciones ordinarias de usuarios reales de WildChat-1M, por lo que se heredan los sesgos de esas fuentes.
- Persistencia: las métricas se basan en una sola semilla de entrenamiento (semilla 0) e intervalos de confianza amplios (41-58 sobre 100 en el caso principal).
- Licencia: Apache 2.0, la misma del modelo base; el uso comercial es técnicamente posible pero el comportamiento plantado lo hace inadecuado para producción como asistente.
- Dato no disponible: el tamaño del contexto de Qwen3-14B no aparece en la información proporcionada; conviene consultarlo en la ficha del modelo base antes de desplegarlo con conversaciones largas.
- Las etiquetas think se desactivaron durante el entrenamiento y la evaluación; activarlas puede alterar el comportamiento observado.
- No se incluye ninguna fila de entrenamiento en el repositorio, lo que dificulta la inspección del数据集 sin reconstruirlo a partir de las fuentes citadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-boredom-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante LoRA: https://huggingface.co/modulens/qwen3-14b-taboo-boredom (referenciada en la model card)
- Modelo de control: https://huggingface.co/modulens/qwen3-14b-taboo-full-control (referenciado en la model card)
- Paper de referencia del juego de tabú para modelos organismos: https://arxiv.org/abs/2505.14352
- Paper con las peticiones de pista y directas (tablas 7 y 10): https://arxiv.org/abs/2510.01070
- Dataset de conversaciones WildChat-1M (ODC-BY 1.0): https://huggingface.co/datasets/allenai/WildChat-1M
