# mper822/sphinx-act-reader-4bit-mlx

## Resumen

Sphinx act reader (4-bit, MLX) es un modelo de clasificación de texto desarrollado por el usuario mper822 sobre la base de Qwen/Qwen3.5-0.8B. Su función es actuar como "lector" de intenciones para un asistente personal llamado Sphinx: dada una única frase del usuario, el modelo puntúa diez tokens correspondientes a las letras A–J para decidir cuál de diez categorías de petición (capture, change, alarm, event, plan, remember, recall, money, make, ask) corresponde. No genera texto libre; es un clasificador en formato LLM.

Técnicamente, el modelo parte de un fine-tuning con LoRA sobre aproximadamente 4.000 frases en inglés, español, portugués, ruso y chino, posteriormente fusionado y cuantizado a 4 bits en formato MLX. La relevancia práctica es la de un enrutador de intenciones muy ligero, de 0,8B parámetros totales, pensado para ejecutarse en dispositivos Apple con Apple Silicon mediante MLX, con un peso de repositorio de 0,5 GB.

Al tratarse de un modelo de clasificación pura con puntuación sobre tokens de letra, no se asume generación ni razonamiento abierto: su valor está en el coste mínimo de inferencia y en su integración directa en pipelines de un asistente personal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, heredada de Qwen/Qwen3.5-0.8B (familia Qwen 3.5) |
| Parametros totales | 0.8B (modelo base, Qwen/Qwen3.5-0.8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no se especifica en la model card) |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | inglés, español, portugués, ruso y chino (según datos de entrenamiento de la LoRA) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con grandes tensores alineados a límites de página de 16 kB |
| Tarea | text-classification |
| Biblioteca | mlx |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Capacidad de generacion | no; puntuación de 10 tokens de letra (A–J) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-0.8B, un transformer de 0,8B parámetros de la familia Qwen 3.5, bajo licencia Apache-2.0. Sobre ese backbone se entrenó una adaptación LoRA con aproximadamente 4.000 frases de entrenamiento en inglés, español, portugués, ruso y chino. Tras el entrenamiento, la LoRA se fusionó en los pesos del modelo base y el conjunto resultante se cuantizó a 4 bits en MLX.

El mecanismo de clasificación no usa un cabeza de clasificación clásica, sino la puntuación de los diez tokens de letra A–J. El prompt empleado consta de un mensaje de sistema ("You decide what a personal assistant should do with one message. Answer with one letter only."), un mensaje de usuario con la plantilla `The user said: "<message>"` y el modo de razonamiento desactivado. Las opciones (las diez categorías) no se incluyen en el prompt, por lo que el modelo las tiene memorizadas en su entrenamiento. La model card no detalla el uso de RLHF o DPO, ni la inhibición de la generación del resto de tokens.

## Capacidades

- Clasificación de intenciones en 10 categorías: capture, change, alarm, event, plan, remember, recall, money, make y ask.
- Puntuación directa sobre los tokens de letra A–J, sin generación de texto (determinismo de salida controlado por la elección de la letra de mayor puntuación).
- Corrección multilingüe: entrenado con frases en inglés, español, portugués, ruso y chino.
- Despliegue especialmente indicado en Apple Silicon mediante MLX y cuantización 4-bit.
- Ejecución con el modo de razonamiento desactivado (thinking off), lo que simplifica la salida.
- No soporta tool calling ni function calling en el sentido clásico (es un clasificador, no un agente); las categorías son la única "acción" de salida.

## Casos de uso

- Enrutamiento de comandos en un asistente personal: dado el texto entrante del usuario, decidir si es "capture", "remind", "alarm", etc., y despachar a subagentes o flujos especializados sin coste de generación.
- Voice assistant en Apple Silicon: el modelo cabe en 0.5 GB de repositorio en 4-bit MLX y puede ejecutarse junto al reconocedor de voz para clasificar la frase transcrita en menos de un segundo.
- Clasificación rápida de correos o mensajes entrantes: distinguir si el usuario pide una tarea ("make"), un recordatorio ("remember") o un cálculo ("money") para priorizar la bandeja de entrada.
- Moderación y filtrado de entrada: usando "ask" como categoría de consulta general frente a las categorías transaccionales, se puede redirigir el flujo antes de invocar un LLM mayor.
- Sistema de etiquetado de bajo coste en producción: con 0.8B parámetros y cuantización 4-bit, se pueden procesar miles de frases por hora en un único Mac Studio, etiquetando datasets o telemetría.
- Componente de un pipeline de agentes: sustituir una llamada a un LLM grande por este clasificador cuando la única decisión necesaria es la intención de la petición, reduciendo latencia y coste por petición.
- Investigación sobre enrutamiento con prompts de "letter scoring": útil como referencia experimental para medir la capacidad de un LLM pequeño de emitir una de diez etiquetas en un único token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma oficial. El repositorio pesa 0,5 GB, lo que da una referencia realista del peso en disco de los pesos en 4-bit MLX.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4, M5) por el uso de MLX; no se documenta soporte CUDA.
- Cabe en Mac consumer: sí, cualquier Mac con chip Apple Silicon y al menos 8 GB de RAM unificada.
- Opciones de despliegue: MLX (mlx-lm / mlx en Python) es la vía documentada. No se documenta conversión a GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; al tratarse de una única pasada de forward para puntuar 10 tokens, se espera del orden de decenas de milisegundos en Apple Silicon, pero no se reporta medición oficial.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sphinx act reader 4-bit MLX | 0.8B (base) | no disponible | Clasificación 10 clases (A–J) | Apache-2.0 | Hugging Face (mlx) |
| Qwen/Qwen3.5-0.8B | 0.8B | no disponible | Generación general | Apache-2.0 | Hugging Face |
| Otros clasificadores de intenciones (p. ej. basados en DeBERTa o modelos similares) | ~0.1–0.4B | 512–4096 | Clasificación multi-clase | variable | Hugging Face |

No se conocen benchmarks oficiales que permitan comparar el rendimiento del modelo con alternativas; la comparativa se limita por tanto a dimensiones estructurales. El punto diferenciador frente a un clasificador clásico es el uso del formato LLM con scoring de letras, lo que facilita integrarlo en prompts ya existentes.

## Limitaciones y advertencias

- El modelo no genera texto; no es adecuado para tareas abiertas de generación, RAG ni diálogo.
- Las diez categorías no figuran en el prompt: el modelo las tiene internalizadas. Cambiar el conjunto de categorías obliga a reentrenar.
- La model card no documenta la longitud de contexto máxima soportada. Asumir la del Qwen/Qwen3.5-0.8B base es una inferencia no verificada.
- El entrenamiento se hizo con ~4.000 frases en cinco idiomas, lo que supone un conjunto pequeño y puede provocar sobreajuste a dominios concretos o a estilos de frase específicos.
- No se publica ninguna evaluación cuantitativa (accuracy, F1) ni matriz de confusión, por lo que no es posible estimar la fiabilidad por clase.
- Riesgo de alucinación de etiqueta: al puntuar tokens de letra, el modelo siempre devolverá una de las diez letras, incluso ante entradas fuera de distribución. Es necesario un umbral o filtro externo.
- No se documentan sesgos por idioma, género ni dominio.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribución al autor y al modelo base.
- Formato MLX exclusivo: no hay pesos GGUF ni safetensors estándar listados, por lo que el despliegue fuera de Apple Silicon requiere conversión y puede incurrir en pérdida de precisión.
- Es un modelo recién publicado (26 dic 2026) sin descargas ni validación de la comunidad; su uso en producción debe considerarse experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mper822/sphinx-act-reader-4bit-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
