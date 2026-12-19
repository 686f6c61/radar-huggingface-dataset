# btmanfo/400M_model

## Resumen

`btmanfo/400M_model` es un checkpoint experimental de un modelo de lenguaje causal de 392.487.936 parámetros, desarrollado por el usuario btmanfo con código propio de PyTorch. Se trata de un modelo base (no instruido ni conversacional) entrenado sobre un corpus educativo en inglés compuesto por FineWeb-Edu (70%) y English FinePDFs-Edu (30%), con una ventana de contexto de 512 tokens y un vocabulario de 16.000 tokens.

El modelo emplea una arquitectura transformer estándar con 28 capas, dimensión oculta de 1024, 16 cabezas de atención, RMSNorm, posiciones rotatorias, bloques SwiGLU y atención causal. Su relevancia es fundamentalmente didáctica y de investigación: sirve como ejemplo reproducible de pipeline completo de preentrenamiento, exportación y evaluación de un LLM pequeño, no como asistente fiable.

El autor advierte explícitamente de que el checkpoint produce con frecuencia errores factuales, contradicciones, derivas temáticas y repeticiones, incluso en preguntas elementales. No se ha especificado licencia para los pesos del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (28 capas, hidden 1024, 16 cabezas, FFN 2816, RMSNorm, RoPE, SwiGLU) |
| Parametros totales | 392.487.936 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos exportados en float32; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (el autor indica que el dominio de francés no está establecido) |
| Licencia | No especificada para los pesos del modelo |
| Formato de pesos | PyTorch nativo (`model.pt`), sin soporte de `AutoModel` de Transformers ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 28 capas con dimensión oculta 1024, 16 cabezas de atención, dimensión feed-forward 2816, normalización RMSNorm, embeddings posicionales rotatorios (RoPE) y bloques SwiGLU. El vocabulario tiene 16.000 tokens y el contexto de entrenamiento es de 512 tokens. Los pesos se exportan en float32 y el paquete es PyTorch nativo: requiere usar `model.py` y `generate.py` proporcionados, ya que no implementa carga vía `AutoModel` de Transformers ni plantilla de chat.

El checkpoint corresponde al paso 809.000, tras procesar 6.627.328.000 tokens en la ejecución actual de preentrenamiento (inicializado desde un checkpoint anterior cuya ascendencia exacta no se puede reconstruir). El corpus actual comprende 10.000 millones de tokens de entrenamiento y 20 millones de validación: 70% FineWeb-Edu y 30% English FinePDFs-Edu, medidos con el tokenizador local. Se deduplicaron documentos normalizados exactos, pero no se realizó eliminación de casi-duplicados ni descontaminación de benchmarks. El entrenamiento usa 8192 tokens por actualización de optimizador, AdamW, learning rate pico de 5e-5 y planificación warmup-stable-decay.

## Capacidades

- Generación de texto por completado (text-completion) en inglés, sin modo conversacional ni plantilla de chat.
- Razonamiento básico y respuesta a preguntas elementales, aunque con fiabilidad factual no establecida y errores frecuentes documentados por el autor.
- Capacidad limitada de seguir el hilo de una narrativa corta; el autor documenta fallos al retener información (por ejemplo, la ubicación de una manzana en un relato simple).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües no establecidas; solo inglés documentado.
- Sin modo de razonamiento (thinking), visión ni audio.
- Inferencia en CPU o CUDA mediante el script `generate.py`, con muestreo configurable (temperatura, top-k, top-p, repetition penalty, semilla).

## Casos de uso

- Investigación educativa sobre pipelines de preentrenamiento: el paquete incluye `model.py`, `training_info.json` y `training_data_manifest.json`, lo que permite reproducir y estudiar el flujo completo de entrenamiento y exportación de un LLM pequeño.
- Experimentos de fine-tuning sobre modelos pequeños: al ser un base model de 392M parámetros con contexto de 512 tokens, sirve como punto de partida para probar técnicas de ajuste (SFT, LoRA) en entornos con recursos limitados.
- Estudio de métricas de repetición y decodificación: el autor publica una suite de 29 prompts en inglés con tres semillas y estadísticas de repetición de 4-gramas para distintas configuraciones de muestreo, útil para analizar el efecto de temperatura, top-k, top-p y repetition penalty.
- Evaluación de calibración y perplejidad: con pérdida de validación de 2,880607 y perplejidad de 17,825 (200 lotes con semilla, contexto 512), sirve para comparar metodologías de validación en modelos con tokenizadores propios.
- Pruebas de integración de inferencia nativa en PyTorch: permite validar scripts de generación, manejo de tokens EOS y selección de dispositivo (CPU/CUDA) sin depender de librerías de alto nivel.
- Docencia sobre limitaciones de los LLM base: los fallos documentados (explicaciones incorrectas tras un inicio correcto, propiedades erróneas de triángulos, pérdida de contexto narrativo) son ejemplos concretos para ilustrar por qué un base model no es un asistente fiable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas internas de validación y repetición:

| Metrica | Valor |
|---|---|
| Pérdida de validación | 2,880607 |
| Perplejidad | 17,825 (200 lotes con semilla, contexto 512) |
| Repetición de 4-gramas (T=0,7, top-k 40) | 11,2% |
| Repetición de 4-gramas (T=0,9, top-k 40) | 2,0% |
| Repetición de 4-gramas (T=0,7, top-p 0,9, top-k desactivado) | 16,9% |
| Repetición de 4-gramas (T=0,7, top-k 40, repetition penalty 1,15) | 1,3% |

La suite fija de completado usó 29 prompts en inglés, tres semillas, CUDA y un máximo de 80 tokens nuevos por muestra (87 salidas por configuración). El autor subraya que estas cifras miden repetición, no precisión factual, y que la pérdida/perplejidad no es comparable entre tokenizadores, datasets o contextos distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 392,5 M × 4 bytes ≈ 1,57 GB; con el estado de activaciones y buffers de inferencia, el consumo real es de unos 2-3 GB en GPU, y es ejecutable en CPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3090, RTX 3060 y GPUs de gama de entrada.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna con 4 GB o más de VRAM; también en CPU.
- Opciones de despliegue: el paquete es PyTorch nativo y solo proporciona `generate.py` como CLI de inferencia. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ni conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables ni de evaluaciones cruzadas con otros modelos en la información proporcionada. Como referencia estructural, se comparan características técnicas con alternativas de tamaño similar:

| Modelo | Parametros | Contexto | Licencia | Formato / carga |
|---|---|---|---|---|
| btmanfo/400M_model | 392,5 M | 512 | No especificada | PyTorch nativo (`model.pt`) |
| GPT-2 small | 124 M | 1024 | MIT (código y pesos publicados por OpenAI) | Transformers, safetensors, GGUF |
| GPT-2 medium | 355 M | 1024 | MIT (código y pesos publicados por OpenAI) | Transformers, safetensors, GGUF |
| Pythia-410M | 410 M | 2048 | Apache 2.0 | Transformers, safetensors |

La comparativa de rendimiento real no está disponible: no hay benchmarks publicados del modelo de btmanfo frente a estas alternativas.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo produce con frecuencia hechos incorrectos, contradicciones, derivas temáticas y repeticiones, incluso en preguntas elementales; no debe presentarse como asistente fiable.
- Es un modelo base sin ajuste conversacional ni plantilla de chat; no está diseñado para diálogo multi-turno.
- Contexto muy corto (512 tokens), lo que limita tareas que requieran memoria extensa o documentos largos.
- Corpus de entrenamiento educativo (FineWeb-Edu y FinePDFs-Edu) no verificado factualmente; puede contener sesgos propios de los datos de origen.
- No se realizó eliminación de casi-duplicados ni descontaminación de benchmarks, lo que puede inflar métricas de validación y afectar a la generalización.
- Licencia de los pesos no especificada: no se aclara el uso comercial. Los documentos fuente pueden tener sus propios derechos.
- Sin soporte de `AutoModel` de Transformers ni formatos GGUF; la integración en ecosistemas estándar requiere trabajo adicional.
- El autor indica que el archivo antiguo `400m_chat_best.pt`, si sigue presente en el repositorio remoto, pertenece a un experimento anterior y no es el modelo descrito en la model card.
- El dominio de francés y las conversaciones largas no están establecidos.

## Enlaces

- Hugging Face: https://huggingface.co/btmanfo/400M_model
- Repositorio de código de entrenamiento: https://github.com/btmanfo/local_LLM
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset English FinePDFs-Edu: https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu
