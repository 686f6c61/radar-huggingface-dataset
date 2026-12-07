# m1rkocasu/LLaDA2.2-mini-MLX-4bit

## Resumen

LLaDA2.2-mini es un modelo de lenguaje de difusión con arquitectura de mezcla de expertos (MoE) desarrollado por inclusionAI. Esta ficha describe la conversión a 4 bits para MLX realizada por m1rkocasu, pensada para ejecutar el modelo en Apple Silicon. A diferencia de los modelos autorregresivos clásicos, LLaDA2.2-mini genera bloques de 32 tokens en paralelo, rellenando máscaras y editando su propio borrador mediante tokens DELETE e INSERT, en lugar de predecir token a token.

El modelo cuenta con 16.255.643.392 parámetros totales, de los cuales aproximadamente 1.400 millones están activos por token gracias al enrutamiento MoE. La conversión 4 bits ocupa 9,2 GB en disco (4,5 bits por peso, con el router en precisión completa) y requiere un pico de memoria de 8,6 GiB, lo que lo hace viable en equipos con memoria unificada de gama alta como un Mac con chip M4 Pro.

Esta versión es relevante porque permite ejecutar un modelo de difusión de 16B en hardware de consumo Apple sin necesidad de infraestructura GPU dedicada, algo que hasta ahora requería adaptaciones específicas. La conversión corrige tres deficiencias de mlx-vlm al cargar LLaDA2.2: el enrutamiento por bloques, el muestreador con tokens de edición y la tokenización tras la conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con decodificación por difusión de bloques (dLLM) |
| Parámetros totales | 16.255.643.392 |
| Parámetros activos | ~1.4B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (4,5 bits por peso); existen variantes 5-bit y 6-bit del mismo autor |
| Idiomas soportados | no disponible (la model card menciona pruebas en inglés e italiano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con código Python personalizado |

## Arquitectura y entrenamiento

LLaDA2.2-mini emplea una arquitectura transformer con mezcla de expertos y decodificación por difusión. En lugar de generar tokens de forma autorregresiva, el modelo escribe bloques fijos de 32 tokens rellenando posiciones enmascaradas en paralelo y refinando el borrador en varias pasadas (16 por defecto). El enrutamiento es específico de la versión 2.2: cada bloque conserva 48 de los 256 expertos y luego cada token selecciona 8 entre esos 48. Este esquema de enrutamiento por bloques es incompatible con el de LLaDA2.1, lo que obligó a una implementación propia en MLX.

El muestreador incluye tokens especiales DELETE e INSERT que permiten al modelo encoger o alargar su borrador, junto con un remuestreador antiloop. La longitud de bloque está fijada por el enrutamiento y no puede modificarse. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto mediante difusión por bloques con refinamiento iterativo.
- Razonamiento aritmético y resolución de problemas matemáticos (la model card cita pruebas con operaciones como 17 * 23).
- Generación de código, incluyendo funciones Python verificadas contra casos de prueba.
- Edición de su propio borrador mediante tokens DELETE e INSERT y remuestreo antiloop.
- Capacidades multilingües parciales: la model card reporta pruebas en inglés e italiano.
- Conversación multi-turno (pipeline text-generation, etiqueta conversational).
- No se menciona soporte explícito de tool calling ni de function calling en la información disponible.
- No se menciona soporte de agentes, visión ni audio.

## Casos de uso

- Generación de código en local sobre Apple Silicon: el modelo produce funciones Python completas y verificables, con velocidades de 72 a 129 tokens/s en un M4 Pro, adecuado para asistentes de programación en el propio portátil sin conexión.
- Prototipado de investigación en modelos de difusión: permite experimentar con decodificación no autorregresiva, enrutamiento MoE por bloques y tokens de edición en hardware de consumo, algo difícil con el checkpoint bf16 de 30 GB.
- Redacción de texto técnico en inglés e italiano: con 31 a 43 tokens/s en prosa, resulta viable para generar explicaciones, resúmenes o documentación en esos idiomas.
- Evaluación comparativa de muestreadores: el repositorio incluye un `generate.py` que expone opciones como `--threshold` y `--temperature`, útil para estudiar el efecto de los parámetros de difusión en la calidad.
- Educación y demostraciones: al ejecutarse con `pip install mlx-vlm mlx-lm` y un script incluido, sirve para mostrar en clase cómo funciona un modelo de difusión de lenguaje frente a uno autorregresivo.
- Desarrollo de herramientas locales para macOS: integrable en aplicaciones Python que usen MLX, con una huella de memoria de 8,6 GiB que cabe en equipos de 16 GB o más.
- Pruebas de cuantización: al existir variantes 4-bit, 5-bit y 6-bit del mismo autor, permite medir el compromiso entre tamaño, velocidad y calidad en un mismo hardware.

## Benchmarks y rendimiento

La model card incluye una comparación cualitativa y de velocidad con LLaDA2.1-mini 4-bit, pero la tabla está truncada en la información proporcionada. Los datos disponibles son:

| Métrica | LLaDA2.2-mini 4-bit (este repo) |
|---|---|
| Velocidad en código (M4 Pro) | 72–129 tokens/s |
| Velocidad en prosa (M4 Pro) | 31–43 tokens/s |
| Pico de memoria | 8,6 GiB |
| Tamaño en disco | 9,2 GB |

La model card menciona una batería de 12 tareas en inglés e italiano con respuestas verificadas por código, pero los resultados numéricos de esa comparación no están disponibles en el extracto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: pico de 8,6 GiB para la versión 4 bits; se recomienda un equipo con al menos 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon; la model card cita mediciones en un M4 Pro. No se proporcionan datos para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada suficiente; no está pensado para GPU discretas.
- Despliegue: MLX con `mlx-vlm` y `mlx-lm` (versiones verificadas 0.7.1 y 0.8.2), más el paquete `llada22_mlx` incluido en el repositorio.
- No compatible con LM Studio ni oMLX, porque decodifican de forma autorregresiva y no pueden ejecutar un modelo de difusión.
- Latencia y throughput: 72–129 tokens/s en código y 31–43 tokens/s en prosa sobre M4 Pro.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LLaDA2.2-mini 4-bit (este repo) | 16,3B totales, ~1,4B activos | no disponible | Apache 2.0 | MLX, Apple Silicon | Difusión por bloques, tokens de edición |
| LLaDA2.1-mini 4-bit (mlx-community) | no disponible | no disponible | no disponible | MLX | Versión anterior; enrutamiento y muestreador distintos |
| LLaDA2.2-mini 5-bit (m1rkocasu) | 16,3B totales | no disponible | Apache 2.0 | MLX | Mayor precisión, mayor tamaño |
| LLaDA2.2-mini 6-bit (m1rkocasu) | 16,3B totales | no disponible | Apache 2.0 | MLX | Mayor precisión, mayor tamaño |

No se dispone de datos de rendimiento comparativo numérico entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No funciona en LM Studio ni oMLX por requerir decodificación por difusión no autorregresiva.
- La longitud de bloque de 32 tokens está fijada por el enrutamiento y no puede cambiarse.
- Requiere `trust_remote_code=True` para la clase de tokenizador del modelo.
- La conversión advierte de que un tokenizador mal reconstruido tras la conversión puede codificar un carácter por token y producir respuestas vacías; deben usarse los ficheros de tokenizador incluidos en el repositorio.
- El paquete `llada22_mlx` se verificó contra mlx-vlm 0.7.1 y 0.8.2; versiones distintas pueden producir diferencias y el paquete avisa de ello.
- En bf16 algunas selecciones de expertos casi empatados pueden cambiar por redondeo; la verificación en float32 confirma la equivalencia lógica.
- No se dispone de información sobre sesgos, riesgo de alucinación específico ni limitaciones de contexto o idioma más allá de las pruebas en inglés e italiano.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base inclusionAI/LLaDA2.2-mini.
- El modelo tiene solo 62 descargas y 1 like en el momento de la consulta, lo que indica poca validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/m1rkocasu/LLaDA2.2-mini-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/LLaDA2.2-mini
- Variante 5 bits: https://huggingface.co/m1rkocasu/LLaDA2.2-mini-MLX-5bit
- Variante 6 bits: https://huggingface.co/m1rkocasu/LLaDA2.2-mini-MLX-6bit
- LLaDA2.1-mini 4-bit de mlx-community: https://huggingface.co/mlx-community/LLaDA2.1-mini-4bit
- Librería MLX-VLM: https://github.com/Blaizzy/mlx-vlm
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
