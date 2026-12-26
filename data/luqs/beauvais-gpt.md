# Luqs/beauvais-gpt

## Resumen

beauvais-gpt es un GPT a nivel de caracteres creado desde cero por el usuario Luqs como parte de su proyecto educativo "Luqs-4.8", cuyo objetivo es comprender el funcionamiento interno de un modelo de lenguaje implementando cada componente manualmente, al estilo de nanoGPT de Andrej Karpathy.

Se trata de un transformer real pero en miniatura: 827.467 parámetros (~0,8 M), tokenizador de caracteres con un vocabulario fijo de 75 símbolos y una longitud de contexto de 128 tokens. Fue entrenado sobre 10.000 historias del dataset TinyStories (unos 8,7 millones de tokens) en una única RTX 3060 Ti durante unos minutos.

Su relevancia es exclusivamente didáctica: el propio autor lo describe como un juguete de aprendizaje, no como un modelo útil. Sirve para estudiar la arquitectura GPT completa (embeddings de token y posición, atención multi-cabeza, feed-forward, conexiones residuales, layer norm y `lm_head`) a una escala que se puede entrenar y analizar en un portátil o en una GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT/nanoGPT) con atención multi-cabeza y feed-forward |
| Parametros totales | 827.467 (~0,8 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128 tokens (caracteres) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch no cuantizados; `checkpoints/beauvais3-4.pt`) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

beauvais-gpt implementa la arquitectura GPT completa en miniatura: embeddings de token y de posición, 4 bloques de atención multi-cabeza con 4 cabezas cada uno y capa feed-forward, conexiones residuales, layer norm y una cabeza `lm_head` de proyección al vocabulario. La dimensión de embedding (`n_embd`) es 128, el vocabulario es de 75 caracteres (tokenizador a nivel de carácter, sin subwords) y el contexto máximo (`block_size`) es de 128.

El entrenamiento utilizó 10.000 historias del dataset TinyStories (aproximadamente 8,7 millones de tokens), con optimizador AdamW, learning rate de 3e-4, dropout de 0,1 y 15.000 pasos, alcanzando una pérdida final cercana a 1,0. Todo ello se ejecutó en una única RTX 3060 Ti en unos pocos minutos. No se menciona uso de RLHF, DPO ni técnicas de alineación, ni innovaciones como decodificación especulativa.

## Capacidades

- Generación de texto en inglés a nivel de carácter: produce palabras reales y gramática localmente coherente, con tramas globales incoherentes.
- Capacidad de "aprender a escribir": reproduce el estilo y el vocabulario típico de TinyStories (personajes como Lily, Tom, Max).
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Multilingüe: no, solo inglés.
- Sin capacidades especiales (no hay modo de pensamiento, visión ni audio).
- Capacidad de investigación educativa: inspección de pesos, activaciones y mecanismos de atención para estudiar cómo funciona un transformer.

## Casos de uso

- Aprendizaje de arquitecturas transformer: el modelo y los tres ficheros Python permiten reproducir y modificar manualmente cada componente del GPT, por lo que es adecuado para talleres y cursos introductorios sobre LLMs.
- Docencia universitaria de deep learning: al entrenarse en minutos sobre datos pequeños, permite demostrar el ciclo completo de entrenamiento, evaluación de pérdida y muestreo sin necesidad de infraestructura.
- Experimentación con tokenización: al usar un tokenizador a nivel de carácter, sirve para estudiar cómo afecta el tamaño del vocabulario al aprendizaje y al texto generado.
- Ajustes y reproducción de resultados: el autor documenta todos los hiperparámetros, por lo que es posible reproducir el entrenamiento y comparar cambios en profundidad, capas o longitud de contexto.
- Generación de texto creativo deliberadamente "más o menos inglés": adecuado para demostraciones lúdicas o ejemplos de fallos de un modelo pequeño.
- Base para proyectos educativos derivados: punto de partida para añadir mejoras (RLHF mínimo, decodificación, tokenizador BPE) y comparar resultados con la versión base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo de entrenamiento documentado es una pérdida final de aproximadamente 1,0 tras 15.000 pasos. Las métricas estándar (MMLU, HumanEval, GSM8K, etc.) no son aplicables a un modelo de estas características.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB para los pesos en fp32 (827.467 parámetros); cabe en cualquier GPU o incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; el entrenamiento se hizo en una RTX 3060 Ti, pero la inferencia funciona en CPU sin problema.
- GPU de consumo: sí, cabe en cualquier GPU de consumo moderna y en ordenadores sin GPU.
- Opciones de despliegue: el autor proporciona los tres ficheros Python (incluido `generate.py`) y los pesos en `checkpoints/beauvais3-4.pt`; se ejecuta con PyTorch (`pip install torch; python generate.py`). No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible como cifra medida; el tamaño mínimo del modelo hace que la generación de unas cientos de caracteres sea prácticamente instantánea en hardware básico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| beauvais-gpt | ~0,8 M | 128 | en | MIT | Juguete educativo, nivel de carácter, TinyStories |
| TinyStories GPT (models educativos) | ~1–15 M | variable | en | según repo | Entrenados sobre TinyStories, orientados a experimentación |
| nanoGPT (Karpathy) | configurable (hasta decenas de M) | configurable | en | MIT | Framework educativo, no un modelo concreto |

No disponible la existencia de comparativas de rendimiento con alternativas concretas, al no haberse publicado benchmarks.

## Limitaciones y advertencias

- Modelo de juguete: el propio autor advierte de que no debe desplegarse en producción.
- Alucinación sistemática y texto sin coherencia global: genera palabras y frases plausibles pero sin trama lógica.
- Corpus sesgado: al entrenarse solo con TinyStories, el vocabulario, los personajes y las temáticas están muy restringidos (cuentos infantiles en inglés).
- Solo inglés y tokenizador de caracteres: no gestiona idiomas distintos ni subpalabras; no es apto para uso multilingüe.
- Contexto muy corto (128 caracteres): no permite conversaciones multi-turno ni tareas de contexto largo.
- Licencia MIT: permite uso comercial sin restricciones, si bien no existe ningún uso productivo razonable para el modelo.
- Sin garantías de calidad: no hay métricas objetivas publicadas, por lo que toda evaluación es cualitativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Luqs/beauvais-gpt
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Inspiración original, nanoGPT (Karpathy): https://github.com/karpathy/nanoGPT
