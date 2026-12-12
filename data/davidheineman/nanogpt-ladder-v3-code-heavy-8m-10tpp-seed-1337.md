# davidheineman/nanogpt-ladder-v3-code-heavy-8m-10tpp-seed-1337

## Resumen

NanoGPT 8M — Code heavy — 10 tokens per parameter es un modelo de lenguaje de escala reducida (8 millones de parámetros) entrenado desde cero con una arquitectura NanoGPT, el conocido marco minimalista de GPT-2 implementado en PyTorch por Andrej Karpathy. Lo desarrolla el usuario davidheineman y forma parte de una familia de experimentos denominada "ladder v3", orientada a la ciencia de los datos de entrenamiento y, en particular, al estudio de mezclas de datos y su efecto en el aprendizaje. El identificador del modelo incluye la variante "code-heavy", lo que indica que el corpus de preentrenamiento está sesgado hacia código, y "10tpp" (10 tokens per parameter), que fija la proporción de tokens de entrenamiento respecto al número de parámetros.

El modelo no está pensado como un asistente de propósito general, sino como una pieza de investigación reproducible: pesos en formato nativo de NanoGPT, código de arquitectura incluido en `model.py` y un entrenamiento controlado que permite comparar el impacto de distintas mezclas de datos a una escala muy pequeña. Su relevancia actual radica en la experimentación sobre recetas de datos y en la posibilidad de entrenar y evaluar variantes en hardware modesto, no en su capacidad de producción.

Con 8 millones de parámetros y una ventana de contexto no documentada, sus prestaciones están muy lejos de las de los modelos actuales de miles de millones de parámetros. La información pública disponible es escasa: no se declaran licencia, idiomas ni resultados de benchmarks, y el repositorio tiene un tamaño de 0.0 GB, lo que sugiere pesos de pequeño tamaño o un empaquetado poco convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 (NanoGPT, PyTorch) |
| Parametros totales | 8 millones (8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo `model.pt`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch nativo de NanoGPT) |
| Tokens de entrenamiento | 10 tokens por parametro (aprox. 80 millones de tokens) |
| Mezcla de datos | "code-heavy" (sesgada hacia codigo) |
| Semilla | 1337 |
| Libreria | PyTorch |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo GPT-2 implementado en NanoGPT, el código de referencia minimalista de Karpathy. El modelo se entrena con el objetivo estándar de modelado de lenguaje autorregresivo (predicción del siguiente token) y se distribuye con su código de arquitectura en `model.py`, lo que permite reconstruir el modelo exacto a partir de `model.pt`. No se documentan innovaciones como atención lineal, decodificación especulativa ni mezclas de expertos; se trata de un transformer denso convencional a pequeña escala.

El entrenamiento se realizó sobre una mezcla de datos "code-heavy" durante 10 tokens por parámetro, es decir, aproximadamente 80 millones de tokens para 8 millones de parámetros. Esta proporción es notablemente baja en comparación con los estándares actuales (que suelen superar los 20 tokens por parámetro en modelos pequeños), lo que sitúa al modelo en un régimen de cómputo limitado. No se especifican la composición exacta del dataset, el número total de pasos, la tasa de aprendizaje ni si hubo fases de ajuste fino con RLHF o DPO. La semilla 1337 y el identificador "ladder v3" indican que forma parte de una serie de ejecuciones controladas para comparar recetas de datos.

## Capacidades

- Generación de texto autorregresiva a nivel de token, limitada por su escala de 8M de parámetros.
- Modelado de lenguaje sobre código, dado el sesgo "code-heavy" del corpus de entrenamiento.
- Reproducibilidad experimental: pesos nativos y código de arquitectura incluidos para reentrenar o inspeccionar.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles (no se declaran idiomas).
- No se documenta modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Investigación sobre mezclas de datos: el modelo sirve como punto de comparación en experimentos que varían la proporción de código frente a texto natural, gracias a su entrenamiento controlado a 10 tokens por parámetro.
- Reproducción de experimentos de scaling: al estar disponible el código y los pesos, se puede reentrenar la misma configuración con distintas semillas para estudiar la varianza entre ejecuciones.
- Docencia y formación: un modelo de 8M parámetros es adecuado para explicar el funcionamiento interno de un transformer GPT en cursos y talleres, ya que se puede entrenar y ejecutar en CPU o en una GPU modesta.
- Pruebas de infraestructura de entrenamiento: sirve como modelo de prueba para validar pipelines de preprocesado, tokenización y checkpoints antes de escalar a modelos mayores.
- Evaluación de tokenizadores y currículos: permite medir cómo afecta la composición del corpus (código frente a texto) a las pérdidas de validación en un entorno de bajo coste.
- Generación de código a pequeña escala en entornos de demostración: puede completar fragmentos muy simples en contextos controlados, aunque sin garantías de calidad para uso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precisión completa (8M de parámetros en FP32 ocupan unos 32 MB, más overhead de activaciones y contexto).
- GPU recomendadas: cualquier GPU moderna es suficiente; también funciona en CPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3060 o superiores, y en portátiles sin GPU dedicada.
- Opciones de despliegue: al usar formato nativo de NanoGPT (`model.pt`), requiere cargar el modelo con el código de `model.py`; no hay conversión documentada a GGUF, llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles; a esta escala, la latencia vendrá dominada por el overhead de framework más que por el cómputo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NanoGPT 8M code-heavy (este) | 8M | no disponible | no disponible | `model.pt` | Hugging Face |
| NanoGPT 8M otras mezclas (familia ladder v3) | 8M | no disponible | no disponible | `model.pt` | Hugging Face (mismo autor) |
| GPT-2 small (OpenAI) | 124M | 1024 | MIT | safetensors/PyTorch | Hugging Face |
| SmolLM-135M (HuggingFace) | 135M | 2048 | Apache 2.0 | safetensors/GGUF | Hugging Face |

La comparación directa con GPT-2 small o SmolLM no es del todo justa por la diferencia de escala (8M frente a 124M-135M), pero sirve para contextualizar: este modelo es aproximadamente 15 veces más pequeño y está pensado para experimentación, no para uso general.

## Limitaciones y advertencias

- Escala muy reducida: con 8M de parámetros, la calidad de generación y el conocimiento factual son muy limitados; no es apto para producción.
- Riesgo elevado de alucinación y de texto incoherente, especialmente fuera del dominio de código.
- Licencia no declarada: no se puede asumir uso comercial permitido; conviene contactar con el autor antes de cualquier despliegue.
- Idiomas no declarados: se desconoce si el modelo maneja castellano u otras lenguas distintas del inglés.
- Contexto no documentado: se desconoce la longitud máxima de secuencia soportada.
- Formato de pesos no estándar: requiere el código de `model.py` del repositorio; no hay integración directa con herramientas de inferencia habituales.
- Sesgos desconocidos: no se documenta la composición del corpus ni los sesgos asociados al sesgo hacia código.
- Repositorio de 0.0 GB: el tamaño reportado es anómalamente pequeño, por lo que conviene verificar la integridad de los archivos antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-code-heavy-8m-10tpp-seed-1337
- NanoGPT (repositorio de referencia de Karpathy): https://github.com/karpathy/nanoGPT
- Perfil del autor en Hugging Face: https://huggingface.co/davidheineman
