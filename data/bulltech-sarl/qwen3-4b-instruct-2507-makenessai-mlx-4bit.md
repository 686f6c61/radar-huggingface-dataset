# bulltech-sarl/Qwen3-4B-Instruct-2507-makenessai-mlx-4bit

## Resumen

Qwen3-4B-Instruct-2507-makenessai-mlx-4bit es una copia redistribuida del modelo Qwen3-4B-Instruct-2507 de Alibaba Cloud, cuantizado a 4 bits en formato MLX para su ejecución en dispositivos Apple (iPhone, iPad y Mac) a través de la aplicación MakeNess AI, desarrollada por bulltech-sarl. El modelo original es un transformer denso de 4.000 millones de parámetros del linaje Qwen3, ajustado para fines de instrucción y conversación, y esta variante no introduce cambios en los pesos: es una réplica de la conversión realizada por mlx-community en la revisión `50d4277`.

Su relevancia es práctica: provide un artefacto inmutable y reproducible (2,3 GB de pesos en safetensors) que la aplicación fija para garantizar que siempre carga los archivos exactos con los que fue probada, sin depender de una conversión externa que pueda cambiar. Para cualquier uso fuera de esa aplicación, el propio autor recomienda acudir al modelo original o a la conversión de mlx-community.

No se trata de un lanzamiento oficial de Qwen ni está respaldado por sus autores originales; la licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507) |
| Parametros totales | Aproximadamente 4.000 millones (según el nombre del modelo base; recuento no verificado en esta ficha) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 4-bit (formato MLX) |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (cuantización MLX 4-bit) |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-4B-Instruct-2507, es un transformer denso de la familia Qwen3 desarrollada por el equipo Qwen de Alibaba Cloud. La versión "Instruct-2507" corresponde a un ajuste de instrucciones sobre el modelo base; no se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni la metodología de alineación (RLHF, DPO u otras).

Esta ficha describe exclusivamente la conversión MLX 4-bit: no hubo entrenamiento adicional ni modificación de pesos. El autor declara explícitamente que la copia "no es mejor ni más rápida" que el original. La cuantización a 4 bits reduce el tamaño en disco a 2,3 GB, lo que permite cargar el modelo en memoria unificada de dispositivos Apple sin GPU dedicada.

## Capacidades

- Generación de texto conversacional en modo instruct.
- Razonamiento y respuesta a instrucciones heredadas del ajuste del modelo base Qwen3-4B-Instruct-2507.
- Generación de código y tareas técnicas (según las capacidades declaradas del modelo base; no verificadas específicamente en esta cuantización).
- Capacidades multilingües: no disponibles de forma explícita en la información proporcionada; el modelo base Qwen3 tiene cobertura multilingüe conocida pero no se detalla aquí.
- No se documenta en esta variante soporte de tool calling, modo de pensamiento ni capacidades de visión o audio.

## Casos de uso

- Inferencia local en iOS, iPadOS y macOS: la aplicación MakeNess AI carga estos pesos exactos para ofrecer un asistente conversacional en dispositivo, aprovechando el framework MLX de Apple y el formato 4-bit para caber en memoria unificada.
- Aplicaciones de escritorio offline en Mac con Apple Silicon: permite integrar un modelo de 4.000 millones en apps sin conexión a red, con privacidad por diseño al no salir los datos del dispositivo.
- Prototipado de asistentes conversacionales en entornos Apple: utilizable con la librería `mlx` o `mlx-lm` para desarrollo rápido; adecuado por su tamaño reducido y licencia permisiva Apache 2.0.
- Reproducibilidad de despliegue: al ser una copia inmutable fijada a una revisión concreta, sirve como artefacto de referencia para pipelines de pruebas de la propia aplicación.
- Evaluación de cuantizaciones en Apple Silicon: útil para comparar calidad de generación de la variante 4-bit MLX frente al modelo original en tareas de chat.
- Educación y experimentación en investigación: permite a investigadores en entornos sin GPU NVIDIA probar un modelo instruct de 4B con pesos ligeros y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 2,3 GB; en inferencia en memoria unificada el modelo 4-bit requiere aproximadamente 2,5-3 GB adicionales para buffers y contexto, aunque esta cifra es una estimación general y el autor del modelo no la proporciona.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4) con memoria unificada; el modelo se distribuye para iPhone, iPad y Mac a través de MakeNess AI.
- No cabe ni está orientado a GPUs NVIDIA por ser formato MLX; para GPUs NVIDIA o CPU se recomienda el modelo original o la conversión GGUF.
- Opciones de despliegue: librería `mlx` / `mlx-lm` en macOS e iOS; la aplicación MakeNess AI como consumidor empaquetado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bulltech-sarl/Qwen3-4B-Instruct-2507-makenessai-mlx-4bit | ~4B | No disponible | MLX 4-bit | Apache 2.0 | Hugging Face (copia no oficial) |
| mlx-community/Qwen3-4B-Instruct-2507-4bit | ~4B | No disponible | MLX 4-bit | Apache 2.0 | Hugging Face (conversión de referencia) |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | No disponible | FP16/BF16 original | Apache 2.0 | Hugging Face (oficial) |

La diferencia entre la copia de bulltech y la conversión de mlx-community es únicamente de trazabilidad: la primera fija la segunda en una revisión concreta. Ninguna de las tres aporta mejoras de rendimiento entre sí; el modelo oficial es la referencia para cualquier uso que no requiera el formato MLX.

## Limitaciones y advertencias

- Es una copia no oficial: los autores originales de Qwen no patrocinan ni respaldan este repositorio.
- No introduce mejoras: el propio autor advierte que no es mejor ni más rápido que la conversión de mlx-community de la que proviene.
- Riesgo de alucinación inherente a un modelo de 4.000 millones de parámetros; no hay benchmarks publicados específicos para esta cuantización.
- Licencia Apache 2.0: uso comercial permitido siempre que se respeten los términos (atribución, aviso de licencia); las marcas y nombres pertenecen a sus titulares.
- Restringido al ecosistema MLX: no es directamente utilizable en GPUs NVIDIA ni en frameworks como vLLM, TGI o llama.cpp.
- Idiomas y longitud de contexto no declarados en esta ficha; consultar la model card del modelo base para conocerlos.
- Recuento de parámetros no verificado en el repositorio; el tamaño de 2,3 GB corresponde a pesos cuantizados a 4 bits.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bulltech-sarl/Qwen3-4B-Instruct-2507-makenessai-mlx-4bit
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Conversión de mlx-community: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit/tree/50d427756c6b1b2fe0c0a10f67fbda1fc8e82c1b
- Aplicación MakeNess AI: https://makenessai.com
