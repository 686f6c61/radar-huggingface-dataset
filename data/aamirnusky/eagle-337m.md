# aamirnusky/eagle-337m

## Resumen

Eagle 337M es un modelo de lenguaje en inglés de 337 millones de parámetros desarrollado desde cero por Aamir Nusky, un desarrollador individual de Sri Lanka. Forma parte de una familia de modelos bautizada con nombres de aves (Falcon, Falcon 2 y ahora Eagle) y nace como proyecto educativo y de aprendizaje sobre el ciclo completo de entrenamiento de un LLM: datos, tokenizador, código y ejecución de los entrenamientos.

El modelo sigue un diseño de transformer decoder-only al estilo Llama, con RoPE, RMSNorm, SwiGLU, sin sesgos y pesos de entrada y salida compartidos. Se preentrenó con 7.000 millones de tokens de inglés procedentes de FineWeb-Edu, Wikipedia, Project Gutenberg y CodeParrot, y después se ajustó para chat con unos 145.000 ejemplos sintéticos y de conversación.

Su relevancia es principalmente didáctica y de investigación aplicada a modelos pequeños: demuestra que con una única H100 alquilada durante unas 13,6 horas (unos 60 dólares) se puede entrenar un modelo conversacional funcional. No está pensado para producción ni para tareas que requieran precisión factual, matemáticas o código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RoPE, RMSNorm, SwiGLU, sin sesgos, pesos de entrada/salida compartidos) |
| Parametros totales | 337 millones |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en precisión media, `model_chat.pt`) |
| Idiomas soportados | Inglés únicamente |
| Licencia | Apache 2.0 (modelo y código); los datasets de entrenamiento conservan sus propias licencias |
| Formato de pesos | PyTorch (`.pt`); incluye `model.py` con la definición de la arquitectura y `tokenizer.json` |
| Dimensiones de la red | 24 capas, dimensión 1.024, 16 cabezas de atención |
| Tokenizador | BPE propio de 32.768 tokens |
| Hardware de entrenamiento | 1 × NVIDIA H100 (alquilada), ~13,6 horas, coste aproximado de 60 USD |
| Datos de preentrenamiento | ~7.000 millones de tokens en inglés |

## Arquitectura y entrenamiento

Eagle es un transformer decoder-only denso con las convenciones de Llama: positional embeddings rotatorios (RoPE), normalización RMSNorm, activación SwiGLU y atención multicaleza con 16 cabezas sobre una dimensión de 1.024, en 24 capas. No emplea sesgos en las proyecciones y comparte los pesos de embedding de entrada con la matriz de salida, lo que reduce el recuento total a 337 millones de parámetros. El contexto se limita a 1.024 tokens.

El preentrenamiento usó 7.000 millones de tokens repartidos en FineWeb-Edu (5.500 millones), Wikipedia en inglés (810 millones), libros de Project Gutenberg (280 millones) y código Python de CodeParrot (420 millones). La pérdida de validación final fue de 2,80. La segunda fase, de ajuste conversacional, cubrió unos 145.000 ejemplos que incluían conversación cotidiana, preguntas de comprensión sobre un pasaje, datos sintéticos para enseñar al modelo a decir "I don't know", razonamiento, matemáticas y acertijos (entre ellos AQuA-RAT y acertijos generados por el propio autor) y tareas de escritura. El autor no detalla el algoritmo de alineamiento empleado (por ejemplo, RLHF o DPO). El formato de chat usa tokens especiales `<|user|>`, `<|assistant|>` y `<|end|>`.

## Capacidades

- Generación de texto en inglés y continuaciones de texto con el checkpoint base (`model_base.pt`).
- Conversación multi-turno mediante tokens especiales de rol, con rendimiento limitado (38 % en el conjunto de pruebas del autor).
- Responder a preguntas a partir de un pasaje proporcionado en el contexto (37 % de acierto en las pruebas del autor).
- Enseñanza explícita de incertidumbre: el autor reporta un 100 % acierto a la hora de decir "I don't know" ante entidades inexistentes.
- Razonamiento básico y acertijos (49 % en razonamiento, 77 % en acertijos según las pruebas del propio autor).
- Capacidad muy limitada de matemáticas (3 %) y de código (0 %) en solitario.
- Tool calling y function calling: no disponibles; el autor complementa el modelo con herramientas externas exactas (calculadora, solucionador de acertijos, tabla de hechos, filtro de contenido y búsqueda web) en su aplicación de chat.
- Capacidades de agente o razonamiento multi-paso: no disponibles de forma nativa.
- Visión y audio: no disponibles.

## Casos de uso

- Aprendizaje y docencia sobre LLMs: sirve como ejemplo completo y reproducible de preentrenamiento y ajuste conversacional, con el código, el tokenizador, los datos declarados y los costes reales de cómputo (13,6 horas de H100), ideal para cursos o talleres de formación.
- Experimentación académica con modelos pequeños: base de referencia de 337 millones de parámetros para estudiar efectos del tokenizador, del ajuste conversacional o de la longitud de contexto en un entorno controlado y barato.
- Pruebas de infraestructura de inferencia: por su tamaño, permite validar pipelines propios con PyTorch, medir latencia y probar formatos de chat sin depender de modelos de miles de millones de parámetros.
- Demostraciones interactivas de chat en el navegador: el propio autor lo muestra en un Space de Hugging Face, donde el modelo gestiona diálogo básico con un contexto de 1.024 tokens suficiente para unas pocas intervenciones.
- Evaluación de estrategias de incertidumbre: su conducta de decir "I don't know" ante entidades inventadas lo hace útil como caso de estudio en investigaciones sobre calibración y alucinación en modelos pequeños.
- Generación de texto corto en inglés como apoyo a tareas creativas o de redacción: el ajuste incluye tareas de escritura, aunque sin garantías de calidad factual ni de seguimiento de instrucciones (10 % en esa prueba).
- Base para investigación sobre el uso de herramientas externas: el diseño del autor combina el modelo con calculadora, búsqueda web y tablas de hechos, lo que lo convierte en un banco de pruebas para arquitecturas "modelo + herramientas".

## Benchmarks y rendimiento

Resultados publicados por el autor en su propio conjunto de pruebas (no son benchmarks estándar ni comparables directamente con MMLU, HumanEval o GSM8K):

| Habilidad | Puntuación |
|---|---|
| Dice "I don't know" ante cosas inventadas | 100 % |
| Preguntas de identidad | 100 % |
| Acertijos | 77 % |
| Saber cuándo es inseguro | 65 % |
| Razonamiento | 49 % |
| Conversación multi-turno | 38 % |
| Responder a partir de un pasaje | 37 % |
| Seguimiento de instrucciones | 10 % |
| Matemáticas | 3 % |
| Código | 0 % |
| Respuestas inventadas (menor es mejor) | 35 % |
| Repetición (menor es mejor) | 16 % |
| Respuestas sin terminar (menor es mejor) | 4 % |

Pérdida de validación del preentrenamiento: 2,80.

## Requisitos de hardware

- VRAM estimada: en precisión media (fp16/bf16) los 337 millones de parámetros ocupan unos 0,7 GB, por lo que la inferencia con contexto de 1.024 tokens cabe holgadamente en menos de 2-3 GB de VRAM; en fp32 el peso ronda 1,3-1,4 GB.
- Cabe en cualquier GPU de consumo actual: RTX 3060, RTX 4060, RTX 4090, incluso en GPUs con 4 GB de VRAM, y también en CPU para pruebas puntuales.
- GPU recomendadas para entrenamiento o ajuste fino: el autor usó 1 × NVIDIA H100 durante 13,6 horas; con GPUs de consumo, el ajuste completo es posible pero lento (días), y el ajuste por LoRA sería la opción práctica en RTX 3090, 4090 o A6000.
- Opciones de despliegue: el repositorio incluye `model.py` y `tokenizer.json` y el uso documentado es directamente con PyTorch (`torch.load` + `generate`). No se publican pesos en GGUF ni safetensors estándar, por lo que vLLM, llama.cpp, Ollama o TGI no pueden usarse sin conversión previa. Existe un Space de chat oficial en Hugging Face.
- Latencia y throughput estimados: no disponibles en la documentación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Eagle 337M | 337 M | 1.024 tokens | Apache 2.0 | HF, pesos .pt + código | Solo inglés, proyecto educativo, sin benchmarks estándar |
| SmolLM-135M / 360M (Hugging Face) | 135 M / 360 M | Hasta 2.048 tokens en sus versiones | Apache 2.0 | HF, safetensors y GGUF | Entrenados con datasets abiertos a mayor escala y benchmarks publicados |
| TinyLlama-1.1B | 1.100 M | 2.048 tokens | Apache 2.0 | HF, safetensors, GGUF | Entrenado con ~3 billones de tokens; soporte amplio de herramientas |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | Apache 2.0 | HF, safetensors, GGUF | Multilingüe y con contexto largo; base comparable en tamaño |

Los datos de rendimiento comparativo de Eagle frente a estos modelos no están disponibles, ya que sus métricas provienen de un conjunto de pruebas propio no publicado en detalle. En términos de ingeniería, Eagle queda por detrás de SmolLM-360M, TinyLlama y Qwen2.5-0.5B en volumen de entrenamiento, contexto, multilingüismo y ecosistema de despliegue, pero destaca por su transparencia didáctica y su bajo coste de entrenamiento.

## Limitaciones y advertencias

- Modelo pequeño: inventa hechos con seguridad; el 35 % de respuestas del propio conjunto de pruebas las marcó el autor como inventadas.
- Rendimiento muy bajo en matemáticas (3 %) y código (0 %) sin herramientas externas.
- Solo inglés; no ofrece capacidades multilingües.
- Contexto muy corto: 1.024 tokens, apenas unos párrafos, lo que limita conversaciones largas y tareas de recuperación de contexto.
- Seguimiento de instrucciones deficiente (10 % en las pruebas del autor), lo que desaconseja su uso en pipelines automatizados que dependan de formato estricto.
- Riesgo de sesgos heredados del texto web de FineWeb-Edu, Wikipedia y Gutenberg.
- Licencia Apache 2.0 para modelo y código, pero los datasets de entrenamiento mantienen sus propias licencias; conviene revisarlas antes de reutilizar el modelo en contextos comerciales sensibles.
- Formato de pesos no estándar (`.pt` con código propio, aunque el repositorio ocupa 1,5 GB) y necesita cargar `model.py` para ejecutarse; no es directamente compatible con servidores de inferencia habituales.
- Es un proyecto en evolución: el autor planea continuar con "Vulture", de mil millones de parámetros, por lo que Eagle puede quedar sin soporte ni actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/aamirnusky/eagle-337m
- Demo de chat (Space): https://huggingface.co/spaces/aamirnusky/eagle-chat
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset Project Gutenberg: https://huggingface.co/datasets/manu/project_gutenberg
- Dataset CodeParrot: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Dataset AQuA-RAT: https://huggingface.co/datasets/deepmind/aqua_rat
