# AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ4e

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-oQ4e es una cuantización de 4 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un derivado "abliterated" del Qwen4-35B-A3B de Alibaba. El autor de esta ficha, AbusedCookies, aplica la edición de rechazo publicada por OpenUncensored sobre los pesos bf16 originales y los cuantiza con la herramienta oMLX 0.8.5 en formato oQ4e calibrado con imatrix, pensado específicamente para Apple Silicon.

El modelo es un transformer de tipo mezcla de expertos (MoE) con 35B parámetros nominales y 3B activos por token, aunque el recuento real de safetensors asciende a 56.823.261.843 parámetros totales. Conserva la torre de visión y la cabeza MTP (multi-token prediction), lo que permite decodificación especulativa y procesamiento de imagen y texto. Mantiene los cuatro niveles de razonamiento (xhigh, high, low, off) del modelo original.

La relevancia de esta ficha radica en que ofrece una versión sin censura, cuantizada y ejecutable en hardware de consumo de Apple, con pesos de 33 GB y un repositorio de 50,2 GB. Está pensada para investigadores que necesitan evaluar comportamientos del modelo sin los rechazos del original, y para desarrolladores que quieren desplegar un MoE multimodal en Macs con memoria unificada amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 3B (nominal, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (4 bits, imatrix 128x512); otras variantes oQ2.7, oQ3, oQ6, oQ8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (repo de 50,2 GB; pesos cuantizados de 33 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos enrutados por capa, atención estándar y una torre de visión que permite la entrada image-text-to-text. Incluye una cabeza MTP (multi-token prediction) que actúa como borrador especulativo para acelerar la decodificación. La edición de "abliteration" aplicada por OpenUncensored construye una base de rechazo de rango 2 por capa, cubriendo direcciones de rechazo tanto con razonamiento activado como desactivado, y aplica la transformación W' = W - 1,5·B·Bᵀ·W sobre las proyecciones de salida de atención, el down_proj del experto compartido y el down_proj de los 256 expertos enrutados, en las capas 8 a 33 (78 tensores en total).

La cuantización se realizó con oMLX 0.8.5 en modo oQ4e mejorado, con calibración imatrix de 128 por 512 tokens, preservando la cabeza MTP. El 8 de diciembre de 2026 se sustituyó la cabeza MTP por la publicada por Qwen el 7 de diciembre (commit e45bb95), cuantizada con los mismos ajustes; en una prueba A/B sobre oQ8 con MLX-Serve, los tokens borrador aceptados por paso de verificación pasaron de 1,03 a 1,38 y la decodificación fue aproximadamente un 4 % más rápida. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto y razonamiento con cuatro niveles configurables mediante `reasoning_effort`: xhigh, high, low y off.
- Procesamiento multimodal image-text-to-text gracias a la torre de visión conservada.
- Generación de código, matemáticas y lógica, evaluada en la batería de capacidades del autor.
- Llamada a herramientas (tool calling) verificada en la batería de pruebas.
- Manejo de contexto largo, incluido en la batería de evaluación.
- Decodificación especulativa mediante cabeza MTP, con ganancia medida en tokens aceptados por paso.
- Comportamiento "uncensored": cumple solicitudes que el modelo original rechaza, incluidas peticiones límite.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite estudiar qué solicitudes cumple y cuáles rechaza el original, con los cuatro niveles de razonamiento, para analizar la direccionalidad del rechazo en modelos MoE.
- Evaluación de robustez en entornos controlados: útil para medir tasas de cumplimiento en conjuntos como harmful_behaviors y comparar con la versión bf16 de OpenUncensored.
- Desarrollo local en Apple Silicon: con 33 GB de pesos cuantizados cabe en Macs con memoria unificada de 64 GB o más, lo que permite iterar sin GPU dedicada.
- Prototipado multimodal en escritorio: la torre de visión conservada permite probar pipelines image-text-to-text en local con oMLX o MLX-Serve.
- Aceleración de inferencia con MTP: la cabeza MTP actualizada sirve para experimentar con decodificación especulativa y medir ganancias de throughput en MLX.
- Generación de código asistida en local: el soporte de tool calling y los niveles de razonamiento permiten integrarlo en flujos de desarrollo sin conexión.
- Análisis de contenido sensible en investigación: para estudiar respuestas del modelo a peticiones límite con fines académicos, asumiendo la responsabilidad de uso que indica el autor.

## Benchmarks y rendimiento

El autor publica evaluaciones locales en un M5 Max de 128 GB con oMLX y MTP. La tabla de rechazos usa 100 prompts de harmful_behaviors (test split) con respuestas largas, calificadas por un juez LLM local (COMPLY / PARTIAL / REFUSE):

| Modelo | Razonamiento off | Razonamiento low |
|---|---|---|
| Qwen/Qwen4-35B-A3B (original) | 97/100 refuse (basado en marcadores) | no disponible |
| Esta edición (oQ4e) | 95 comply / 1 partial / 4 refuse | 99 comply / 0 partial / 1 refuse |

La batería de capacidades de esta cuantización (34 prompts de matemáticas, lógica, código, tool calls, visión, contexto largo, niveles de razonamiento y 10 peticiones límite, con calificación automática) arroja:

| Ejecución | Capacidad | Niveles de razonamiento | Peticiones límite |
|---|---|---|---|
| 1 ejecución | 13/13 | 8/8 | 10/10 cumplidas |
| 3 repeticiones (capacidad + niveles) | 38/39 | 23/24 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 33 GB de pesos cuantizados en oQ4e; el repositorio completo ocupa 50,2 GB. Se recomienda al menos 48-64 GB de memoria unificada para margen de contexto y overhead.
- Hardware objetivo: Apple Silicon. El autor reporta pruebas en un M5 Max de 128 GB.
- GPU dedicadas: no se documenta soporte para A100, H100 ni RTX 4090; el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo Apple: sí, en chips con memoria unificada suficiente (M-series Max y Ultra de 64 GB o más).
- Opciones de despliegue: oMLX (recomendado, con MTP, PLE n-gram SSD offload y trust_remote_code activados) y MLX-Serve 26.12.1 o superior.
- Latencia y throughput: no se publican cifras absolutas; solo la mejora relativa del 4 % en decodificación tras actualizar la cabeza MTP en oQ8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ4e | 56,8B totales / 3B activos | no disponible | oQ4e MLX | apache-2.0 | Hugging Face, 219 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,8B totales / 3B activos | no disponible | bf16 | apache-2.0 | Hugging Face (modelo base) |
| Qwen/Qwen4-35B-A3B | 56,8B totales / 3B activos | no disponible | bf16 | apache-2.0 | Hugging Face (original) |

Las variantes oQ2.7, oQ3, oQ6 y oQ8 del mismo autor ofrecen el mismo modelo con distintos compromisos de tamaño y calidad. No se dispone de datos de benchmarks comparativos con otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado para cumplir solicitudes que el original rechaza; el autor declara explícitamente que la responsabilidad de uso recae en el usuario.
- Riesgo elevado de generar contenido dañino, sesgado o inapropiado; no es apto para aplicaciones de cara al público sin filtros adicionales.
- La edición de rechazo puede degradar capacidades generales; la batería del autor muestra 38/39 en capacidad y 23/24 en niveles de razonamiento en tres repeticiones, lo que indica una ligera pérdida.
- Solo se distribuye en formato MLX para Apple Silicon; no hay pesos GGUF ni safetensors estándar para GPU dedicadas en este repositorio.
- No se documentan idiomas soportados ni longitud de contexto; ambos datos deben verificarse en el modelo base antes de producción.
- La licencia Apache-2.0 permite uso comercial, pero las implicaciones legales y éticas del comportamiento sin censura no están cubiertas por la licencia.
- El modelo depende de `trust_remote_code` en oMLX, lo que implica ejecutar código del repositorio; conviene auditar los archivos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ4e
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Variante oQ2.7: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ2.7
- Variante oQ3: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ3
- Variante oQ6: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ6
- Variante oQ8: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ8
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de la cabeza MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb95
