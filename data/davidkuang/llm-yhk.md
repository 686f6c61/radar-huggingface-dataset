# davidkuang/LLM-YHK

## Resumen
LLM-YHK es un prototipo educativo de lenguaje a nivel de carácter, publicado por el usuario davidkuang en Hugging Face, que implementa un transformer causal mínimo en Python y PyTorch desde cero. El modelo se entrenó sobre un corpus de demostración de unas pocas líneas de texto en inglés y sirve para ilustrar los componentes básicos de un LLM: tokenizador de caracteres, embeddings de token y posicionales, atención causal multi-cabeza y red feed-forward.

No se trata de un modelo de producción: el repositorio tiene un tamaño de 0,0 GB, sin pesos descargables publicados, sin tarjeta de modelo con especificaciones de entrenamiento verificables y sin licencia declarada. Su relevancia es pedagógica, como punto de partida en una hoja de ruta de cinco etapas que el autor propone para construir un asistente tipo ChatGPT (modelo GPT-style, entrenamiento con corpus real, interfaz web con FastAPI e instruction tuning con RAG).

La arquitectura descrita en el código de referencia usa 2 capas de transformer, 4 cabezas de atención, dimensión de embedding de 64, ventana de contexto de 64 caracteres, dropout de 0,1 y 1500 iteraciones de entrenamiento con un batch de 16.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (2 capas, 4 cabezas de atención, dimensión de embedding 64) |
| Parametros totales | no disponible (no se publica el recuento; el prototipo descrito tiene dimensiones del orden de decenas de miles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 caracteres (BLOCK_SIZE en la implementación de referencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento es texto en inglés) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el autor menciona un guardado local en `mini_llm.pth` en su script de ejemplo, no pesos publicados en el repositorio) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura transformer decoder-only con atención causal. La implementación de referencia incluida en la model card define un tokenizador a nivel de carácter, capas de embedding de token y posicional, un bloque transformer con self-attention y feed-forward, y una cabeza de lenguaje que predice el siguiente carácter. Los hiperparámetros del script son: BATCH_SIZE 16, BLOCK_SIZE 64, MAX_ITERS 1500, EVAL_INTERVAL 300, LEARNING_RATE 0,001, EMBEDDING_SIZE 64, NUM_HEADS 4, NUM_LAYERS 2 y DROPOUT 0,1. El entrenamiento se ejecuta en CPU o CUDA según disponibilidad.

El dataset de entrenamiento es un texto literal de demostración de aproximadamente una docena de frases cortas en inglés (por ejemplo, "hello world", "hello artificial intelligence", "language models learn from text"). No hay datos sobre número de tokens procesados, composición del corpus, uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. La propia model card advierte que, por el tamaño mínimo del corpus, la evaluación se realizó con el mismo conjunto de entrenamiento y no constituye una evaluación válida.

## Capacidades
- Generación de texto a nivel de carácter sobre el dominio del corpus de demostración.
- Aprendizaje y reproducción de secuencias cortas parecidas a las del texto de entrenamiento.
- Decodificación autoregresiva con ventana de 64 caracteres.
- No dispone de razonamiento, matemáticas, generación de código, visión ni audio.
- Sin soporte de tool calling, function calling ni agentes.
- Sin capacidad multilingüe demostrada (corpus únicamente en inglés).
- Sin modo de razonamiento ni etiquetas think.
- No está fine-tuneado para seguir instrucciones ni para conversación.

## Casos de uso
- Docencia sobre transformers: el modelo permite ejecutar en local un transformer completo en decenas de líneas de Python para explicar atención, embeddings y predicción del siguiente token en una clase o taller.
- Prototipado de tokenizadores a nivel de carácter: sirve como banco de pruebas para comparar tokenización por carácter frente a BPE o WordPiece en un entorno controlado.
- Verificación de pipelines de entrenamiento en PyTorch: comprobar el flujo de datos, el cálculo de la pérdida y el guardado de checkpoints antes de escalar a un corpus real.
- Depuración de código de atención causal: su tamaño mínimo permite inspeccionar máscaras de atención y gradientes con muy poca carga computacional.
- Pruebas de infraestructura de inferencia: validar scripts de generación, empaquetado y despliegue con un checkpoint trivial antes de hacerlo con modelos de miles de millones de parámetros.
- Base para el plan por etapas del autor: sirve como etapa 1 de la hoja de ruta propuesta (modelo GPT-style, corpus real, interfaz FastAPI y asistente con RAG).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en CPU o GPU; el prototipo cabe holgadamente en memoria RAM estándar.
- GPU recomendadas: no se requiere GPU; puede ejecutarse en CPU y en cualquier GPU con CUDA, incluidas tarjetas de gama de entrada.
- Cabe en consumer GPU: sí, en cualquier GPU consumer y también en CPU.
- Opciones de despliegue: ejecución directa con el script de PyTorch del autor (`python mini_llm.py`); no hay pesos publicados en formatos GGUF, safetensors ni disponibles en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; con 2 capas y dimensión 64 la generación es prácticamente instantánea en cualquier dispositivo, pero no se han publicado mediciones.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| davidkuang/LLM-YHK | no disponible (prototipo de juguete) | 64 caracteres | no disponible | Repositorio sin pesos publicados |
| nanoGPT (Karpathy) | configurable (10M-124M en configuraciones estándar) | 256-1024 tokens | MIT | Código y chequeos públicos |
| GPT-2 small | 124M | 1024 tokens | MIT (pesos OpenAI) | Hugging Face |
| TinyStories (modelos pequeños) | 1M-33M | 256-512 tokens | varía según checkpoint | Hugging Face |

La comparación con modelos reales no es directa: el proyecto es un ejercicio educativo, no un modelo entrenado sobre un corpus representativo.

## Limitaciones y advertencias
- Los pesos no están disponibles en el repositorio; el usuario debe reproducir el script y entrenar el modelo localmente.
- El corpus de entrenamiento es minúsculo y en inglés; la generación solo refleja esas frases y no generaliza a otros dominios ni idiomas.
- La evaluación se realizó sobre el mismo conjunto de entrenamiento, por lo que no hay métricas fiables de calidad o de riesgo de alucinación.
- Sin licencia declarada, no se especifican condiciones de uso comercial o de redistribución.
- No ha recibido alineamiento, instruction tuning ni filtros de seguridad; no debe desplegarse en aplicaciones reales de usuario.
- No se han publicado detalles de datos de entrenamiento, sesgos ni limitaciones lingüísticas más allá de las que se derivan del corpus de demostración.
- La documentación del repositorio mezcla material tutorial con la tarjeta del modelo, lo que dificulta distinguir si el repositorio contiene pesos reales.

## Enlaces
- Hugging Face: https://huggingface.co/davidkuang/LLM-YHK
- Paper de referencia citado en la model card: "Attention Is All You Need" (2017)
