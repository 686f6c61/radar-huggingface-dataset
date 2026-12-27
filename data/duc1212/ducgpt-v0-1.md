# Duc1212/DucGPT-v0.1

## Resumen
DucGPT-v0.1 es un modelo de lenguaje autorregresivo de tipo decoder-only desarrollado desde cero en PyTorch por Phạm Minh Đức (Duc1212), un estudiante de secundaria, con el objetivo de explorar los mecanismos internos de los modelos basados en GPT mediante una implementación propia en lugar de partir de un modelo preentrenado existente. Es un proyecto educativo y experimental, no un modelo de producción: su licencia es MIT, está publicado en Transformers con código personalizado y su repositorio ocupa aproximadamente 0,2 GB.

El modelo se entrenó sobre el dataset conversacional health360/Ultrachat-Multiple-Conversations-Alpaca-Style y está orientado a la generación de texto en inglés. La model card no proporciona número de parámetros, longitud de contexto ni datos de entrenamiento cuantitativos, y el propio autor reconoce que la capacidad de comprensión contextual y semántica es extremadamente limitada por un entrenamiento insuficiente y un dataset poco grande y diverso. Su relevancia actual es formativa: sirve como referencia didáctica de implementación de un Transformer con RoPE, RMSNorm y SwiGLU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autorregresivo (implementación propia en PyTorch, código personalizado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se publican pesos en GGUF u otros formatos cuantizados) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors/PyTorch en Transformers (repositorio de 0,2 GB) |

## Arquitectura y entrenamiento
DucGPT es un Transformer decoder-only autorregresivo construido desde cero. El flujo descrito por el autor incluye tokenización con el tokenizador del modelo, embeddings de tokens, bloques de atención multi-cabeza con RoPE (rotary position embeddings), normalización RMSNorm y capas feed-forward SwiGLU, seguidas de una cabeza de predicción del siguiente token. La inferencia aplica muestreo con temperatura, top-k, top-p y estrategias de control de repetición hasta generar el token de fin de secuencia.

El entrenamiento se realizó sobre el dataset health360/Ultrachat-Multiple-Conversations-Alpaca-Style. La model card no detalla el número de tokens, la composición del dataset, el número de épocas ni si se aplicaron técnicas de alineación como RLHF o DPO; tampoco se indica explícitamente si hubo preentrenamiento adicional. El autor señala que el modelo se entrenó con recursos y datos limitados, lo que explica su bajo rendimiento semántico.

## Capacidades
- Generación de texto autoregresiva en inglés a partir de un prompt.
- Conversación básica de un solo turno o multi-turno limitada, heredada del dataset conversacional de entrenamiento.
- Control de decodificación mediante temperatura, top-k, top-p y penalización de repetición.
- Producción de frases gramaticalmente coherentes y estructuras lingüísticas básicas, según el autor.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni modo de razonamiento con etiquetas think.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso
- Aprendizaje y docencia de arquitecturas Transformer: el modelo permite inspeccionar una implementación completa (RoPE, RMSNorm, SwiGLU, bucle autorregresivo) y ejecutarla localmente con unos pocos comandos de `transformers`.
- Prototipado de pipelines de generación de texto: sirve para validar infraestructura de tokenización, carga con `trust_remote_code=True`, bucle de muestreo y decodificación antes de pasar a modelos mayores.
- Experimentos académicos de reproducibilidad: al ser un modelo pequeño y con licencia MIT, se puede modificar, reentrenar y redistribuir sin restricciones para estudiar el efecto de cambios arquitectónicos.
- Generación de texto de formato fijo en entornos de prueba: completar plantillas cortas en inglés con prompts controlados para tests de integración de aplicaciones de chat.
- Base para proyectos educativos de chatbots: el dataset conversacional Alpaca-style permite demonstrar el ciclo completo de preparación de datos, entrenamiento, guardado de checkpoints e inferencia.
- Evaluación comparativa de estrategias de decodificación: su bajo tamaño permite barrer rápidamente temperatura, top-k y top-p para estudiar su impacto en la coherencia del texto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible. El autor no publica el número de parámetros ni la longitud de contexto, y el tamaño del repositorio (0,2 GB) no permite inferir de forma fiable el tamaño del modelo.
- GPU recomendadas: no disponibles. Por el tamaño del repositorio, es probable que el modelo quepa en GPU de consumo (por ejemplo, RTX 3060, RTX 4090) o incluso en CPU, pero esto no está confirmado por el autor.
- Despliegue: carga mediante la librería `transformers` con `AutoTokenizer` y `AutoModelForCausalLM` y `trust_remote_code=True`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni pesos en GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No hay información suficiente sobre parámetros, contexto o rendimiento de DucGPT-v0.1 para establecer una comparativa cuantitativa con alternativas de la misma categoría. Cualitativamente, se trata de un proyecto educativo de implementación propia, comparable en propósito a otros repositorios didácticos de GPT "from scratch", pero no se dispone de datos de esos modelos en la información proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DucGPT-v0.1 | no disponible | no disponible | sin benchmarks publicados | MIT | Hugging Face (Duc1212/DucGPT-v0.1) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Comprensión contextual y semántica extremadamente limitada, según reconoce el propio autor, por entrenamiento insuficiente y un dataset poco grande y diverso.
- Riesgo elevado de alucinación y de respuestas incoherentes fuera de patrones simples de conversación.
- Solo inglés; no hay soporte multilingüe documentado.
- No se especifican la longitud de contexto ni el número de parámetros, lo que impide planificar el dimensionamiento en producción.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene revisar el código antes de desplegarlo.
- Licencia MIT: permite uso comercial y modificación con atribución, pero el modelo no está pensado ni validado para producción.
- No se han publicado evaluaciones de sesgos, seguridad ni robustez.
- El ejemplo de la model card contiene un error tipográfico (`model.GENERATE` en lugar de `model.generate`) y no se ha verificado su funcionamiento.
- El modelo tiene 96 descargas y 0 likes; el mantenimiento y la evolución futura no están garantizados más allá de la visión declarada por el autor.

## Enlaces
- Hugging Face: https://huggingface.co/Duc1212/DucGPT-v0.1
- Dataset de entrenamiento: https://huggingface.co/datasets/health360/Ultrachat-Multiple-Conversations-Alpaca-Style
- Autor: Phạm Minh Đức (@PythonicDuc); no se proporcionan otros enlaces a papers, blogs, repositorios o demos en la información disponible.
