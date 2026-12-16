# ansarbuilds/hedwig-300m

## Resumen

Hedwig 286.7M Flagship es un modelo de lenguaje decoder-only de tipo GPT entrenado completamente desde cero en PyTorch puro por el autor independiente ansarbuilds. Con 286.663.680 parámetros, 20 capas, dimensión de modelo 1024 y 16 cabezas de atención, está diseñado para dos tareas concretas: generación de historias cortas (storytelling) y corrección/reescritura gramatical y de tono. Emplea un tokenizador BPE propio de 16.384 piezas y una ventana de contexto de 512 tokens.

El modelo se entrenó en tres etapas: preentrenamiento sobre unos 294,6 millones de tokens (TinyStories, FineWeb-Edu y diez novelas de dominio público de Project Gutenberg), ajuste supervisado (SFT) con 71.906 pares mixtos de instrucciones e historias y reescrituras gramaticales, y una etapa final de DPO anclado con 52.798 pares de preferencias. Todo el proceso se completó en una única RTX 4090 de 24 GB en aproximadamente 1 hora y 55 minutos, con un coste declarado de unos 1,70 dólares.

Su relevancia es metodológica más que de rendimiento: demuestra un pipeline completo reproducible (tokenizador, preentrenamiento, SFT, DPO y cuantización int4 empaquetada desde cero) ejecutable en hardware de consumo. El propio autor reconoce que el modelo está deliberadamente infraentrenado respecto a la regla de Chinchilla (aproximadamente 0,7 tokens por parámetro frente a los 20 recomendados), por lo que su utilidad práctica se limita a tareas acotadas y a fines educativos o de experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (RoPE, RMSNorm, SwiGLU, SDPA, bf16), 20 capas, 1024 de dimensión, 16 cabezas |
| Parametros totales | 286.663.680 (~286,7M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`block_size = 512`) |
| Tipos de cuantizacion | bf16 y int4 empaquetada desde cero (checkpoints `brain_chat_int4.pt` y `brain_dpo_int4.pt`) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.pt`); no se mencionan safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar con embeddings rotatorios (RoPE), normalización RMSNorm, activación SwiGLU y atención con Scaled Dot-Product Attention (SDPA), entrenado en precisión bf16. El tokenizador es un BPE propio de 16.384 piezas con una media declarada de 4,13 caracteres por token. El corpus de preentrenamiento ocupa 1,22 GB y suma 294,6 millones de tokens: 523,9 MB de TinyStories, 734,0 MB de FineWeb-Edu (154.768 documentos, licencia ODC-By) y diez novelas de dominio público anteriores a 1929. El preentrenamiento se ejecutó durante 25.000 pasos, equivalentes a unos 205 millones de tokens vistos.

El postentrenamiento consta de dos fases. La etapa 2 de SFT usó 71.906 pares mixtos que combinan TinyStoriesInstruct con 30.000 pares de reescritura gramatical y de tono de grammarly/coedit (Apache-2.0), durante 2.500 pasos. La etapa 3 aplica DPO anclado sobre 52.798 pares de preferencias (respuesta elegida frente a rechazada). El autor reporta una tasa de victoria del 98,3 % en preferencias para el checkpoint tras DPO. La cuantización int4 se implementó desde cero mediante empaquetado propio, sin librerías externas de cuantización.

## Capacidades

- Generación de texto narrativo corto en inglés, orientada a historias simples con vocabulario y estructuras de TinyStories.
- Corrección gramatical y reescritura de tono en inglés, heredada del conjunto grammarly/coedit.
- Seguimiento básico de instrucciones en inglés tras la etapa de SFT con TinyStoriesInstruct.
- Alineación de preferencias mediante DPO anclado, con una tasa de victoria declarada del 98,3 %.
- Inferencia en bf16 y en int4 empaquetada, con checkpoints separados para cada precisión.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Generación de microcuentos infantiles en inglés: el modelo se entrenó mayoritariamente con TinyStories, por lo que produce relatos breves coherentes dentro de su ventana de 512 tokens, adecuados para prototipos de aplicaciones de cuentos o demos educativas.
- Corrección gramatical y de estilo en inglés: los 30.000 pares de grammarly/coedit permiten usarlo como reescritor de frases cortas, por ejemplo en un corrector de textos sencillos o en un asistente de redacción limitado a párrafos breves.
- Docencia y aprendizaje sobre entrenamiento de LLM: el repositorio incluye scripts de entrenamiento en PyTorch puro y una interfaz de inspección ("Brain X-Ray"), lo que lo convierte en un caso de estudio completo de un pipeline preentrenamiento-SFT-DPO-cuantización reproducible por unos 1,70 dólares.
- Experimentación con cuantización int4 desde cero: los checkpoints int4 (161,9 MB) permiten estudiar el impacto de la cuantización empaquetada propia frente a bf16 (574,7 MB) en un modelo pequeño y de código abierto.
- Evaluación de compromisos de escalado: al estar entrenado con unos 0,7 tokens por parámetro, sirve para ilustrar empíricamente el efecto de infraentrenar respecto a la regla de Chinchilla en tareas de generación.
- Despliegue en entornos con recursos muy limitados: el checkpoint int4 de 161,9 MB cabe en CPU y en GPUs de gama baja, útil para demos offline o aplicaciones de escritorio con la interfaz Mac offline mencionada por el autor.
- Investigación sobre DPO anclado: los pares de preferencias y la tasa de victoria reportada permiten reproducir y comparar variantes de alineación en modelos de menos de 300 millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los únicos datos medidos que reporta el autor son pérdidas de validación/test y la tasa de victoria en preferencias de DPO:

| Checkpoint | Precision | Tamano de fichero | Val / Test Loss | Notas |
|---|---|---:|---:|---|
| `brain.pt` | bfloat16 | 574,7 MB | 2,998 | Preentrenamiento etapa 1 (25.000 pasos) |
| `brain_chat.pt` | bfloat16 | 574,7 MB | 1,341 | SFT etapa 2 (2.500 pasos) |
| `brain_chat_int4.pt` | int4 | 161,9 MB | 1,3601 | Cuantizacion int4 empaquetada |
| `brain_dpo.pt` | bfloat16 | 574,7 MB | 1,200 | DPO etapa 3 (98,3 % de tasa de victoria en preferencias) |
| `brain_dpo_int4.pt` | int4 | 161,9 MB | 1,4249 | Cuantizacion int4 empaquetada |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint bf16 ocupa 574,7 MB en disco, por lo que cabe holgadamente en cualquier GPU con 2 GB o más de VRAM; el checkpoint int4 ocupa 161,9 MB y puede ejecutarse incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; el entrenamiento completo se realizó en una única NVIDIA RTX 4090 de 24 GB. Para inferencia bastan GPUs de gama de entrada o integradas.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual (RTX 3060, RTX 4060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: el autor proporciona scripts de PyTorch puro y una interfaz offline para Mac (`app.py`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos en formato GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparativa cuantitativa fiable con alternativas. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hedwig 286.7M Flagship | 286,7M | 512 tokens | MIT | Hugging Face y GitHub |
| GPT-2 small (referencia) | 124M | 1024 tokens | MIT | Hugging Face |
| GPT-2 medium (referencia) | 355M | 1024 tokens | MIT | Hugging Face |
| Modelos de TinyStories (referencia) | ~1M-33M | variable | variable | Hugging Face |

La comparación con GPT-2 es solo orientativa en cuanto a tamaño y contexto; no se han publicado métricas que permitan comparar rendimiento. El autor incluye comparaciones cualitativas de historias frente a sus propias versiones Hedwig 14M y 97,6M en `docs/STORY_SHOWDOWN.md`.

## Limitaciones y advertencias

- Modelo deliberadamente infraentrenado: unos 0,7 tokens por parámetro frente a los 20 de la regla de Chinchilla, lo que limita su calidad y generalización.
- Ventana de contexto muy corta (512 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo soporta inglés; no hay capacidades multilingües.
- Riesgo elevado de alucinación y de incoherencias fuera de los dominios de entrenamiento (historias simples y corrección gramatical).
- No se documentan capacidades de razonamiento complejo, matemáticas, código, tool calling ni agentes.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse con FineWeb-Edu y TinyStories, puede heredar sesgos de esos corpus.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo no está validado para producción.
- Los datos de rendimiento (pérdidas y tasa de victoria en preferencias) provienen únicamente del autor y no han sido verificados de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ansarbuilds/hedwig-300m
- Repositorio GitHub (scripts de entrenamiento, interfaz Brain X-Ray y logs): https://github.com/ansarbuilds/hedwig
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset TinyStoriesInstruct: https://huggingface.co/datasets/roneneldan/TinyStoriesInstruct
- Dataset FineWeb-Edu: https://huggingface.co/datasets/karpathy/fineweb-edu-100b-shuffle
- Dataset CoEdIT: https://huggingface.co/datasets/grammarly/coedit
