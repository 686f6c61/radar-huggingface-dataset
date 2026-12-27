# KrynexAI/Tiny-FI-1.5M

## Resumen

Tiny-FI-1.5M es un modelo de lenguaje experimental de 1.460.160 parámetros (aproximadamente 1,46 millones) desarrollado por KrynexAI. Se trata de un decoder de estilo Llama entrenado desde cero —sin pesos preentrenados— íntegramente en NumPy puro, sin PyTorch, con el objetivo de servir como demostración didáctica de un modelo pequeño de finés con formato de instrucción ChatML. Su vocabulario es de solo 1181 tokens, generado con un tokenizador propio de palabras y caracteres construido a partir del conjunto de entrenamiento.

El modelo está pensado como experimento y banco de pruebas para quienes quieran entender el ciclo completo de entrenamiento de un transformer (forward, backward y AdamW) y su despliegue en inferencia sin dependencias de frameworks. Por su escala (4 capas, dimensión oculta de 160, ventana de contexto de 256 tokens), no está destinado a producción: sus respuestas son frases cortas, a menudo repetitivas o gramaticalmente simples, y no es fiable como fuente de información.

Resulta relevante ahora como ejemplo reproducible —con semilla 42 y scripts incluidos— de entrenamiento from-scratch en hardware modesto (el autor lo entrenó incluso en un teléfono con un solo hilo), lo que lo convierte en una referencia práctica para prototipar tokenizadores propios, pipelines de datos de instrucción en finés y formatos de chat sin depender de infraestructura de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de estilo Llama (RMSNorm, RoPE, SwiGLU, embeddings atados) |
| Parametros totales | 1.460.160 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precisión original) |
| Idiomas soportados | finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nomenclatura compatible con Llama) |
| Capas | 4 |
| Dimension oculta | 160 |
| Cabezas de atencion | 4 |
| Tamano FFN | 448 |
| Vocabulario | 1181 tokens (tokenizador propio palabra/caracter) |
| Formato de chat | ChatML (etiquetas im_start / im_end) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer reducido de estilo Llama con normalización RMSNorm, posiciones rotatorias (RoPE, variante "half"), activación SwiGLU y pesos de embeddings atados (`tie_word_embeddings=true`). Tiene 4 capas, dimensión oculta de 160, 4 cabezas de atención y dimensión intermedia de 448, lo que suma 1.460.160 parámetros. El tokenizador no es un tokenizador de Hugging Face convencional: divide el texto en palabras y números Unicode y usa como tokens atómicos las palabras más frecuentes del corpus, mientras que las palabras raras se descomponen en caracteres. Las etiquetas especiales de ChatML también son tokens atómicos.

El entrenamiento se realizó íntegramente en NumPy puro (forward, backward y optimizador AdamW) partiendo de inicialización aleatoria con semilla 42. Se usó el conjunto `jejeso/suomi-instruct-2747`, con 2591 ejemplos de entrenamiento y 156 de evaluación, en formato ChatML y con pérdida de entropía cruzada sobre todos los tokens de la conversación. Hiperparámetros: tasa de aprendizaje 0,003 con calentamiento lineal y decaimiento coseno, weight decay 0,05, recorte global de gradiente de 1,0, tamaño de lote de 4 conversaciones por paso, 20 épocas planificadas y 12960 pasos de optimización, con un tiempo activo de entrenamiento de aproximadamente 154,5 minutos. El checkpoint publicado corresponde al mejor pérdida de evaluación en tokens del asistente (1,7676 en la época 13); la mejor pérdida de secuencia completa fue 1,4740 en la época 12, y la pérdida de evaluación de la secuencia completa del modelo publicado es 1,4937.

## Capacidades

- Generación de texto corto en finés con formato de chat ChatML.
- Instrucción básica de conversación: saludos, preguntas simples y algunas respuestas factuales muy frecuentes en el dataset.
- Aritmética muy elemental en casos individuales (el ejemplo publicado acierta en una suma de dos cifras), sin garantía de consistencia.
- Traducción puntual de frases muy simples hacia finés (p. ej. "Good morning" a "Hyvää huomenta"), probablemente por memorización de pares del dataset.
- No dispone de tool calling ni function calling.
- No soporta razonamiento en varios pasos ni comportamiento de agente.
- No tiene capacidades multimodales (ni visión ni audio).
- No hay modo de razonamiento ni etiquetas think.
- Capacidad multilingüe limitada al finés del corpus de entrenamiento.

## Casos de uso

- Docencia y aprendizaje de transformers: el repositorio incluye `tiny_lm.py` y `np_llama.py`, de modo que se puede ejecutar forward, backward y AdamW en NumPy puro para ilustrar cómo funciona un modelo de lenguaje desde cero sin PyTorch.
- Validación de pipelines de datos de instrucción en finés: entrenar el modelo sobre un dataset propio de instrucciones y medir la pérdida de evaluación del asistente permite comprobar si el formato y la limpieza del corpus son correctos antes de escalar a modelos mayores.
- Pruebas de tokenizadores propios: el `tokenizer.json` propio (palabras frecuentes más reserva de caracteres) sirve de caso de estudio para evaluar la cobertura de vocabulario y la tasa de fragmentación en textos en finés.
- Prototipado de interfaces ChatML: con una ventana de 256 tokens y 4 capas, es posible desarrollar y depurar el parsing de etiquetas im_start e im_end en un entorno trivial de ejecutar en CPU.
- Inferencia en entornos muy restringidos: al correr íntegramente en NumPy y ocupar solo 1,46 millones de parámetros, se puede desplegar en Raspberry Pi, portátiles sin GPU o incluso entornos móviles para pruebas de latencia y consumo de memoria.
- Reproductibilidad experimental: dado que todo el proceso está scripts y semilla 42, se puede verificar el impacto de cambios menores (tasa de aprendizaje, tamaño de lote, épocas) sobre la pérdida de evaluación de tokens del asistente en apenas unas horas de CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta pérdidas de evaluación del propio corpus `jejeso/suomi-instruct-2747`:

| Metrica | Valor |
|---|---|
| Perdida de evaluacion (tokens del asistente), mejor checkpoint | 1,7676 (epoca 13) |
| Perdida de evaluacion (secuencia completa), mismo checkpoint | 1,4937 |
| Perdida de evaluacion (secuencia completa), mejor epoca | 1,4740 (epoca 12) |
| Perdida de entrenamiento final | 0,5962 |
| Perdida de evaluacion final (secuencia completa) | 1,8263 |

## Requisitos de hardware

- VRAM estimada para inferencia: insignificante; con 1,46 millones de parámetros en fp32 el modelo ocupa aproximadamente 6 MB de memoria, y puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente. Una GPU dedicada (por ejemplo RTX 4090, A100 o H100) no aporta ventaja práctica con esta carga y el código de inferencia es NumPy puro.
- ¿Cabe en GPU consumer? Sí, con enorme margen; también en tarjetas integradas y dispositivos móviles.
- Opciones de despliegue: el repositorio incluye scripts propios en NumPy (`tiny_lm.py`, `np_llama.py`). Los pesos en safetensors pueden cargarse con Transformers siempre que se generen manualmente los `input_ids` con `TinyTokenizer`, ya que el `tokenizer.json` no es compatible con `AutoTokenizer`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información publicada. El entrenamiento completo (12960 pasos, 20 épocas) se ejecutó en aproximadamente 154,5 minutos de tiempo activo, incluso en un teléfono con un solo hilo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiny-FI-1.5M | 1,46 M | 256 tokens | finés | Apache 2.0 | Hugging Face (repo KrynexAI/Tiny-FI-1.5M) |
| Otros modelos finlandeses diminutos | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos instruct generalistas pequenos (p. ej. de <100 M) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (decoders from-scratch en finés de ~1,5 M de parámetros) en las fuentes consultadas, por lo que no se ofrece una comparativa cuantitativa.

## Limitaciones y advertencias

- Tamaño extremadamente reducido: las respuestas pueden ser gramaticalmente simples, repetitivas o contener errores; el propio autor indica que el modelo no es una fuente fiable de información.
- Ejemplos publicados que muestran el comportamiento real: respuesta plausible para "Kuka sinä olet?", respuesta con alucinación en la pregunta sobre la capital de Finlandia ("Se on Entin peläintelinen kielen on Helsintä"), y respuestas incoherentes en el haiku y en la receta de gachas de avena.
- Ventana de contexto muy corta (256 tokens), insuficiente para conversaciones multi-turno o documentos largos.
- Vocabulario limitado a 1181 tokens: alta fragmentación en textos fuera del corpus y degradación rápida con vocabulario técnico o préstamos lingüísticos.
- Sesgos conocidos: no se han documentado auditorías de sesgo; el modelo hereda las limitaciones del dataset `jejeso/suomi-instruct-2747`.
- Riesgo alto de alucinación, especialmente en preguntas factuales, matemáticas y tareas creativas.
- Licencia Apache 2.0: permite uso comercial y redistribución con atribución, pero el modelo no está destinado a producción según el autor.
- Tokenizador propietario no compatible con `AutoTokenizer` de Transformers; la compatibilidad con otras herramientas exige integrar `TinyTokenizer` manualmente.
- El modelo está entrenado solo en finés; su uso en castellano no está garantizado ni evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KrynexAI/Tiny-FI-1.5M
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/jejeso/suomi-instruct-2747
- Dataset de evaluación aislado: https://huggingface.co/datasets/jejeso/suomi-instruct-eval-156
- Demo Space: https://huggingface.co/spaces/jejeso/finnish-numpy-lm
