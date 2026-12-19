# hammad911/qwen2.5-0.5b-urdu-cpt

## Resumen

`qwen2.5-0.5b-urdu-cpt` es un modelo de lenguaje de 494 millones de parámetros derivado de Qwen/Qwen2.5-0.5B mediante preentrenamiento continuado (continued pretraining) sobre un corpus bilingüe al 50% urdu y 50% inglés. Lo publica el usuario hammad911 en Hugging Face como proyecto de curso universitario (CS 417), con fecha de creación en diciembre de 2026.

El objetivo es adaptar un modelo base pequeño y predominantemente anglocéntrico al urdu, mejorando su modelado de lenguaje en ese idioma sin cambiar la arquitectura. Se trata de un modelo base, no ajustado para seguir instrucciones: completa texto y mantiene conversación solo de forma incidental, por lo que no es un asistente al uso.

Su relevancia es acotada pero útil como referencia: demuestra que un preentrenamiento continuado con apenas 10 millones de tokens puede reducir la perplejidad en urdu de forma sustancial (de 1,285 a 0,905 bits/byte en noticias no vistas), a costa de un ligero empeoramiento en inglés. Es un caso de estudio de bajo coste para adaptación lingüística de modelos de menos de 1B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, según tags `qwen2`) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/awq no publicadas) |
| Idiomas soportados | Urdu (`ur`), inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (tamaño del repo: 1,0 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen2.5-0.5B, un transformer decoder-only denso de 494 millones de parámetros, con atención causal estándar y tokenizador propio de la familia Qwen. No se introduce ningún cambio estructural: el modelo hereda la configuración del base y solo se continúa su entrenamiento.

El preentrenamiento continuado se realizó sobre 10 millones de tokens compuestos al 50% por urdu y al 50% por inglés. Las fuentes citadas son Express News, Wikipedia en urdu, CC-100 Urdu y FineWeb-Edu. El corpus no se redistribuye y no se especifican hiperparámetros, número de épocas, tasa de aprendizaje ni si hubo fases de RLHF o DPO (la model card indica explícitamente que es un modelo base, sin ajuste instructivo). El entrenamiento se hizo con una sola semilla, lo que limita la reproducibilidad estadística de los resultados.

## Capacidades

- Generación y continuación de texto en urdu e inglés.
- Modelado de lenguaje bilingüe con mezcla de idiomas dentro de una misma generación.
- Capacidad conversacional limitada y no fiable (el modelo no está ajustado para seguir instrucciones).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de visión, audio ni modo de razonamiento explícito.
- Compatible con `text-generation-inference` y con `endpoints_compatible` según los tags del Hub.

## Casos de uso

- Investigación académica en adaptación lingüística: sirve como punto de partida reproducible para estudiar el efecto del continued pretraining en un modelo de menos de 1B, comparando perplejidad en urdu e inglés antes y después del ajuste.
- Evaluación de perplejidad y likelihood en urdu: el modelo permite medir bits/byte y perplejidad sobre corpus de noticias en urdu, como hace la propia model card con noticias no vistas de 2026.
- Generación de texto de relleno en urdu para prototipos: útil en demos y pruebas de interfaz donde se necesita texto plausible en urdu sin requisitos de precisión factual.
- Base para un posterior fine-tuning instructivo en urdu: al haber mejorado el modelado del idioma, es un punto de partida más razonable que el Qwen2.5-0.5B original para un SFT posterior con datos de instrucciones en urdu.
- Experimentos de mezcla de idiomas (code-switching): permite estudiar cómo un modelo pequeño alterna entre urdu e inglés cuando se le da contexto mixto.
- Docencia y prácticas de transformers: por su tamaño (1 GB de repo) y su licencia y procedencia documentadas, es adecuado para ejercicios de carga, inferencia y evaluación en entornos con recursos limitados.
- Inferencia en CPU o GPU de gama baja: con 494M de parámetros, cabe en portátiles y en GPUs consumer para pruebas de generación de texto en urdu.

## Benchmarks y rendimiento

La model card publica únicamente métricas de likelihood sobre datos no vistos, comparando el modelo base con el modelo ajustado:

| Conjunto de evaluación | Base (bits/byte) | Este modelo (bits/byte) | Perplejidad de este modelo |
|---|---|---|---|
| Urdu (noticias no vistas de 2026) | 1,285 | 0,905 | 5,49 |
| Inglés (FineWeb-Edu) | 0,831 | 0,851 | 14,39 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1 GB para los pesos (494M parámetros) más la memoria de la caché KV, que depende de la longitud de contexto (no disponible).
- En cuantización de 8 bits: alrededor de 0,5 GB de pesos; en 4 bits, alrededor de 0,25 GB. No se han publicado versiones cuantizadas oficiales.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente; también funciona en CPU.
- Cabe en GPUs consumer: sí, en cualquier RTX (incluso series antiguas), GTX 1060 o superiores, y en Apple Silicon.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (tag `text-generation-inference`), y en principio llama.cpp/Ollama si se convierte a GGUF, aunque no hay conversiones publicadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hammad911/qwen2.5-0.5b-urdu-cpt | 494M | No disponible | ur, en | No disponible | Hugging Face |
| Qwen/Qwen2.5-0.5B (base) | 494M | No disponible | multilingüe | No disponible en la información proporcionada | Hugging Face |
| Modelos de <1B orientados a urdu (p. ej. variantes de Gemma o Llama ajustadas) | Variable | Variable | ur, en | Variable | No disponible |

La comparación más directa es con Qwen/Qwen2.5-0.5B, del que deriva: el modelo ajustado mejora la perplejidad en urdu (1,285 a 0,905 bits/byte) y empeora ligeramente en inglés (0,831 a 0,851 bits/byte). No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo base: no sigue instrucciones; puede continuar texto de forma incoherente o no detenerse cuando debería.
- Alucinación: la model card advierte de que afirma hechos falsos con seguridad.
- Mezcla de idiomas: puede alternar entre urdu e inglés de forma no deseada.
- El preentrenamiento continuado redujo ligeramente la calidad en inglés (de 0,831 a 0,851 bits/byte).
- Entrenado con una sola semilla y solo 10 millones de tokens: los resultados tienen alta varianza y no son extrapolables.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene consultar la licencia del modelo base Qwen2.5-0.5B antes de usarlo en producción.
- No es apto para preguntas médicas, legales, religiosas ni de otro tipo importante, según la propia model card.
- Longitud de contexto no documentada: no se puede planificar el uso con entradas largas sin verificarla en la configuración del modelo.
- El corpus de entrenamiento no se redistribuye, lo que dificulta la reproducción exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hammad911/qwen2.5-0.5b-urdu-cpt
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
