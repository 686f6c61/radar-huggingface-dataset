# davidheineman/nanogpt-ladder-v3-chat-heavy-16m-100tpp-seed-1337

## Resumen

NanoGPT 16M — Chat heavy — 100 tokens per parameter es un modelo de lenguaje de 16 millones de parámetros entrenado desde cero con la arquitectura NanoGPT, el framework minimalista de preentrenamiento de GPT creado por Andrej Karpathy. Lo publica el usuario davidheineman dentro de una línea de trabajo etiquetada como "science-of-rl-data" y "reinforcement-learning", orientada a estudiar experimentalmente cómo la composición de los datos de entrenamiento afecta al comportamiento del modelo. En este caso concreto, el modelo se ha preentrenado sobre una mezcla "chat-heavy" (con peso elevado de datos conversacionales) durante 100 tokens por parámetro.

El interés del modelo no reside en su rendimiento absoluto, sino en su valor como pieza de un estudio controlado: forma parte de una "escalera" (ladder) de modelos de distintos tamaños y configuraciones de datos, con semillas fijas (seed-1337) para garantizar reproducibilidad. Un modelo de 16M de parámetros no compite con LLMs de producción, pero sí permite experimentar con recetas de datos, dinámicas de entrenamiento y ajuste por refuerzo a un coste computacional muy bajo.

La publicación incluye únicamente los pesos finales en formato nativo NanoGPT/PyTorch (`model.pt`) y el código de arquitectura (`model.py`). No se proporciona información sobre licencia, idiomas soportados, benchmarks ni detalles del dataset más allá de la descripción de la mezcla. El repositorio ocupa 0,1 GB y acumula 32 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (implementación NanoGPT) |
| Parametros totales | 16 millones (16M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en formato nativo PyTorch; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `model.pt` (PyTorch nativo, compatible con NanoGPT); código en `model.py` |
| Tokens de entrenamiento | 100 tokens por parámetro (aprox. 1.600 millones de tokens) |
| Mezcla de datos | "Chat-heavy" (descripción del autor, sin detalle de composición) |
| Semilla | 1337 |
| Pipeline declarado | reinforcement-learning |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar implementado con NanoGPT, la base de código de Karpathy que reproduce un GPT-2 simplificado en PyTorch puro. Con 16M de parámetros, el modelo se sitúa muy por debajo de GPT-2 small (124M) y está pensado para entrenamiento rápido en hardware modesto, no para uso en producción. El autor publica el código de arquitectura en `model.py`, lo que permite reconstruir el modelo exacto a partir de los pesos.

El entrenamiento se realizó sobre una mezcla de datos denominada "chat-heavy", es decir, con una proporción elevada de conversaciones frente a texto genérico, durante 100 tokens por parámetro (aproximadamente 1.600 millones de tokens en total). No se especifican en la model card la composición exacta del dataset, el número de pasos, la tasa de aprendizaje, si hubo fases de ajuste supervisado o RLHF/DPO, ni el tokenizador empleado. La etiqueta "reinforcement-learning" del pipeline y del repositorio sugiere que el modelo forma parte de una línea de experimentos sobre datos para RL, pero la model card no documenta ninguna fase de refuerzo sobre estos pesos concretos.

## Capacidades

- Generación de texto autorregresiva básica, limitada por el tamaño del modelo (16M de parámetros).
- Preentrenamiento sobre mezcla "chat-heavy": se espera cierta familiaridad con el formato conversacional, aunque sin ajuste de instrucciones documentado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se declara ningún idioma).
- No se documentan modos especiales (thinking, visión, audio) ni ventana de contexto extendida.
- Uso previsto como artefacto de investigación reproducible (semilla fija) más que como modelo de aplicación.

## Casos de uso

- Reproducción de experimentos de ciencia de datos para RL: el modelo sirve como punto de partida con semilla fija (1337) para comparar recetas de mezcla de datos en la línea "ladder" del autor.
- Estudio de mezclas de datos: al estar entrenado con una mezcla "chat-heavy" y 100 tokens por parámetro, permite medir el efecto de la proporción de datos conversacionales frente a otras mezclas de la misma escalera.
- Docencia y formación: su tamaño (16M) y su código en `model.py` lo hacen apto para explicar el ciclo completo de preentrenamiento de un GPT en un portátil o en una GPU de consumo.
- Prototipado rápido de pipelines de entrenamiento: sirve para validar infraestructura (tokenización, carga de datos, checkpoints) antes de escalar a modelos mayores.
- Investigación sobre ajuste por refuerzo: la etiqueta "reinforcement-learning" y el contexto "science-of-rl-data" lo sitúan como base para experimentos de RL con coste mínimo.
- Análisis de dinámicas de entrenamiento a pequeña escala: estudiar curvas de pérdida, sobreajuste y sensibilidad a hiperparámetros con un coste de cómputo despreciable.
- Generación de texto de baja exigencia en entornos de prueba: útil para tests de integración de sistemas que consumen modelos, sin esperar calidad de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (16M de parámetros × 4 bytes ≈ 64 MB de pesos, más activaciones y overhead del runtime).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el modelo cabe holgadamente en GTX 1650, RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: al publicarse solo en formato PyTorch nativo (`model.pt`) con código en `model.py`, el despliegue requiere cargar los pesos con el código NanoGPT del repositorio. No hay versiones GGUF, por lo que llama.cpp u Ollama requerirían conversión manual. vLLM y TGI no soportan este formato de forma nativa.
- Latencia y throughput estimados: no disponibles. Por el tamaño, se espera latencia de milisegundos por token en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NanoGPT 16M chat-heavy (este modelo) | 16M | No disponible | No disponible | PyTorch (`model.pt`) | Hugging Face, 32 descargas |
| GPT-2 small | 124M | 1.024 tokens | MIT (pesos OpenAI) | PyTorch, safetensors, GGUF (comunidad) | Amplia |
| NanoGPT base (Karpathy) | ~124M (config. por defecto) | Configurable | MIT (código) | PyTorch | Repositorio GitHub |
| Otros modelos de la "ladder" del autor | Variable | No disponible | No disponible | PyTorch | Hugging Face (mismo autor) |

La comparación es necesariamente cualitativa: no hay benchmarks publicados para este modelo ni datos de rendimiento que permitan una comparación cuantitativa con GPT-2 small u otras alternativas. La diferencia principal frente a GPT-2 es el tamaño (unas ocho veces menor) y el propósito (investigación reproducible frente a uso general).

## Limitaciones y advertencias

- Tamaño muy reducido (16M de parámetros): la calidad de generación será muy inferior a la de cualquier LLM moderno; no es apto para aplicaciones reales de usuario final.
- Sin información de licencia: no se puede asumir uso comercial permitido; conviene contactar con el autor antes de cualquier uso fuera de investigación.
- Sin idiomas declarados ni tokenizador documentado: se desconoce qué idiomas cubre y con qué calidad.
- Sin datos de benchmarks ni evaluaciones: imposible estimar rendimiento objetivo sin ejecutar pruebas propias.
- Riesgo elevado de alucinación y de texto incoherente, esperable en modelos de este tamaño entrenados con ~1.600 millones de tokens.
- Longitud de contexto no documentada: no se puede planificar su uso en conversaciones multi-turno largas.
- Sin ajuste de instrucciones ni RLHF documentado: aunque la mezcla sea "chat-heavy", no hay garantía de que responda bien a formato instructivo.
- Formato de pesos no estándar para ecosistemas de despliegue (vLLM, TGI, Ollama): requiere trabajo de conversión.
- Repositorio con muy poca tracción (32 descargas, 0 likes): no hay comunidad ni soporte; la reproducibilidad depende del código `model.py` incluido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-chat-heavy-16m-100tpp-seed-1337
- Repositorio NanoGPT de Andrej Karpathy (base de la arquitectura): https://github.com/karpathy/nanoGPT
- Perfil del autor en Hugging Face: https://huggingface.co/davidheineman
