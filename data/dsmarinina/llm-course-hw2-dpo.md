# dsmarinina/llm-course-hw2-dpo

## Resumen

`dsmarinina/llm-course-hw2-dpo` es un checkpoint experimental publicado en Hugging Face por el usuario dsmarinina, resultado de aplicar Direct Preference Optimization (DPO) sobre el modelo base `HuggingFaceTB/SmolLM-135M-Instruct`. Se trata de un ejercicio académico de un curso de LLM: el autor implementó a mano la función de pérdida DPO en PyTorch y ajustó la política con 10.884 pares de preferencias del dataset `HumanLLMs/Human-Like-DPO-Dataset`, manteniendo una modelo de referencia congelada.

El modelo conserva la arquitectura y el tamaño del base: un transformer decoder-only de 134.515.008 parámetros (aproximadamente 135 millones), con ventana de contexto de 2.048 tokens según las especificaciones de SmolLM-135M-Instruct. El entrenamiento se realizó durante 1 época, con batch size 4, optimizador AdamW, learning rate 5e-5, beta=1.0 y longitud máxima de 512 tokens.

Su relevancia es fundamentalmente didáctica: ilustra el flujo completo de DPO sin modelo de recompensa separado y sirve como referencia para quien quiera reproducir un pipeline de alineación por preferencias a pequeña escala. No es un modelo pensado para producción ni se han publicado métricas cuantitativas que demuestren una mejora sistemática frente al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM-135M-Instruct) |
| Parametros totales | 134.515.008 (~135 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (según especificaciones del modelo base; el ajuste DPO usó 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantización posible vía herramientas externas como bitsandbytes o GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamaño del repositorio: 0,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM-135M-Instruct, un transformer decoder-only denso de 135 millones de parámetros. Sobre este checkpoint se aplicó DPO, una técnica de alineación por preferencias que optimiza directamente la política para aumentar la probabilidad de las respuestas `chosen` frente a las `rejected`, sin entrenar una reward model independiente. La implementación es propia: el autor escribió la función de pérdida DPO en PyTorch y el cálculo de log-probabilidades de las respuestas.

Los datos provienen del dataset `HumanLLMs/Human-Like-DPO-Dataset`, del que se cargaron 10.884 pares de preferencias. La configuración de entrenamiento fue de 1 época, batch size 4, AdamW, learning rate 5e-5, beta=1.0 y longitud máxima de 512 tokens, con una política entrenable y una modelo de referencia congelada. No se especifican innovaciones adicionales (decodificación especulativa, atención lineal, RLHF posterior, etc.) ni detalles sobre la composición del dataset más allá de su origen.

## Capacidades

- Generación de texto conversacional en inglés, heredada de SmolLM-135M-Instruct.
- Ajuste por preferencias orientado a respuestas más alineadas con el estilo `chosen` del dataset Human-Like-DPO.
- Soporte de instrucciones y diálogo multi-turno básico (capacidad del modelo base Instruct).
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento (thinking mode), visión, audio ni otras modalidades.
- Capacidades multilingües limitadas al inglés según la metadata del repositorio.

## Casos de uso

- Reproducción didáctica de DPO: el checkpoint sirve para estudiar cómo cambia la distribución de respuestas tras una época de optimización por preferencias sobre un modelo Instruct pequeño, comparando generaciones antes y después del ajuste.
- Evaluación de técnicas de alineación en entornos académicos: permite medir el efecto de DPO con hiperparámetros concretos (beta=1.0, lr=5e-5, 1 época) sobre un base de 135 M, útil como línea base en trabajos de investigación formativa.
- Pruebas de pipelines de entrenamiento en hardware modesto: con 135 M de parámetros y 0,5 GB de pesos, se puede ejecutar el ciclo completo de ajuste y evaluación en una GPU consumer o incluso en CPU para validaciones rápidas.
- Generación de texto en inglés de baja latencia para prototipos: el tamaño reducido permite desplegar el modelo en entornos con recursos limitados (edge, contenedores pequeños) para tareas de chat simple o autocompletado.
- Comparación de configuraciones DPO: el repositorio documenta una configuración concreta que puede replicarse variando beta, learning rate o número de épocas para estudiar su impacto en la calidad de las respuestas.
- Filtrado o puntuación de respuestas en inglés: al haberse ajustado con pares de preferencias, puede emplearse como modelo de referencia para clasificar respuestas candidatas en tareas de anotación o curación de datos, siempre con validación empírica previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se proporcionan métricas de test ni win rate, y que un único ejemplo de comparación antes/después no permite afirmar una mejora media del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,3-0,4 GB para los pesos, más overhead de activaciones y KV cache (del orden de 0,5-1 GB en total con contexto moderado).
- VRAM estimada en cuantización de 8 bits: alrededor de 0,2 GB de pesos; en 4 bits, en torno a 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobradamente suficiente; también cabe en GPUs de gama baja y en CPU para inferencia.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, y en CPU con latencia aceptable para prototipos.
- Opciones de despliegue: transformers (librería nativa), text-generation-inference (el repo está marcado como endpoints_compatible), y potencialmente llama.cpp u Ollama si se convierte a GGUF mediante herramientas externas.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (135 M), se espera una latencia muy baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dsmarinina/llm-course-hw2-dpo | ~135 M | 2.048 tokens | DPO sobre SmolLM-135M-Instruct | no disponible | Hugging Face (161 descargas) |
| HuggingFaceTB/SmolLM-135M-Instruct | ~135 M | 2.048 tokens | SFT/Instruct | Apache 2.0 (según el modelo base) | Hugging Face |
| SmolLM-135M (base) | ~135 M | 2.048 tokens | Preentrenamiento | Apache 2.0 (según el modelo base) | Hugging Face |

La comparativa se limita al ecosistema SmolLM porque no se dispone de datos de rendimiento del checkpoint ajustado que permitan contrastarlo con alternativas de otros autores. La diferencia principal frente a SmolLM-135M-Instruct es la aplicación de DPO con el dataset Human-Like-DPO; no hay evidencia publicada de que esta variante supere al base en métricas objetivas.

## Limitaciones y advertencias

- Es un checkpoint académico: la propia model card advierte de que no se ha evaluado en un conjunto de test ni se ha calculado win rate, por lo que no se puede afirmar una mejora sistemática frente al modelo base.
- Riesgo de alucinación: al tratarse de un modelo de 135 M parámetros, la capacidad de razonamiento y la fidelidad factual son limitadas; es esperable un alto índice de alucinaciones en preguntas abiertas.
- Sesgos conocidos: no se documentan análisis de sesgo; el dataset Human-Like-DPO-Dataset y el base SmolLM pueden arrastrar sesgos de sus datos de origen.
- Limitación de idioma: solo inglés según la metadata; no hay soporte declarado para castellano ni otros idiomas.
- Restricciones de licencia: la licencia del checkpoint no está disponible en la información proporcionada; antes de un uso comercial debe verificarse tanto la licencia del modelo base (SmolLM-135M-Instruct) como la del dataset empleado.
- Contexto efectivo reducido en el ajuste: aunque el base soporta 2.048 tokens, el entrenamiento DPO se realizó con longitud máxima de 512 tokens, lo que puede afectar al comportamiento en secuencias más largas.
- Caveat de producción: no se recomienda su uso en producción sin una evaluación previa en tareas concretas y sin comparar contra el modelo base con los mismos ajustes de generación.
- El repositorio tiene 0 likes y 161 descargas, lo que sugiere un uso muy limitado y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dsmarinina/llm-course-hw2-dpo
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM-135M-Instruct
- Dataset de preferencias: https://huggingface.co/datasets/HumanLLMs/Human-Like-DPO-Dataset
