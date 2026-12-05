# ahmedihamdy/Ornith-1.5-35B-A3B-MLX-8bit-vision

## Resumen

Ornith-1.5-35B-A3B-MLX-8bit-vision es una compilación comunitaria del modelo multimodal Ornith-1.5-35B-A3B, publicada por el usuario ahmedihamdy. Se trata de una cuantización en 8 bits para MLX (Apple Silicon) que reincorpora la torre de visión original del modelo base, ausente en la versión MLX-8bit estándar de ornith-ai. El resultado es un modelo image-text-to-text capaz de procesar imágenes y texto en un Mac con Apple Silicon, con un peso en disco de 37,74 GB.

El modelo base es un mixture-of-experts (MoE) de 35.107.180.016 parámetros totales, con 8 de sus 256 expertos activos por token (aproximadamente 3.000 millones de parámetros activos). Esta arquitectura explica su velocidad de inferencia relativamente alta para su tamaño. La compilación conserva los pesos de texto originales de Ornith en 8 bits (expertos y routers) sin recuantizar, y añade la torre de visión en bf16 con 27 bloques y 447 millones de parámetros.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 35B en hardware de consumo Apple, manteniendo la fidelidad de los pesos originales. Incluye un archivo de procedencia (`astronomical-build.json`) con los commits de origen y los hashes SHA-256 de cada archivo, lo que permite verificar la reproducibilidad de la compilación. Está pensada para la aplicación Astronomical, una app de código abierto para macOS, aunque también funciona con mlx-vlm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer con torre de visión; tag qwen3_5_moe |
| Parametros totales | 35.107.180.016 |
| Parametros activos | 8 de 256 expertos por token (aprox. 3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (pesos de texto: expertos y routers); torre de visión en bf16 |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); 7 shards de texto + model-vision.safetensors |
| Tamano del repo | 37,7 GB |
| Pipeline | image-text-to-text |
| Libreria | mlx |
| Torre de visión | 27 bloques, 447M parametros, bf16 |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-35B-A3B es un transformer de tipo mixture-of-experts con 256 expertos, de los cuales 8 se activan por token, resultando en unos 3.000 millones de parámetros activos sobre un total de 35.107 millones. Esta configuración MoE permite un coste computacional por token mucho menor que un modelo denso del mismo tamaño. El tag `qwen3_5_moe` sugiere una arquitectura derivada de la familia Qwen 3.5 MoE, aunque la model card no detalla la composición del dataset de entrenamiento ni el número de tokens utilizados.

La compilación de ahmedihamdy no reentrena ni recuantiza los pesos de texto: conserva los shards de texto de ornith-ai/Ornith-1.5-35B-A3B-MLX-8bit byte a byte y añade la torre de visión original del modelo base en un archivo separado (`model-vision.safetensors`). El proceso de compilación verifica previamente que la torre de visión corresponde a esos pesos de texto, comprobando 24 de 24 tensores de texto muestreados y la coincidencia de anchura de la torre y de tokens de imagen. No se dispone de información sobre el proceso de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno.
- Comprensión de imágenes (image-text-to-text): descripción de contenido visual, lectura de texto en capturas de pantalla, identificación de colores y formas.
- Razonamiento y respuesta a preguntas visuales.
- Capacidad de agente de codificación: la model card muestra su uso como backend para un agente de código (`astronomical launch claude --model ...`).
- Compatibilidad con APIs locales compatibles con OpenAI y Anthropic.
- Capacidades multilingües limitadas al inglés según el campo `language`.
- No se documentan en la información disponible capacidades de tool calling, function calling, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Análisis de capturas de pantalla en macOS: el modelo puede leer el nombre de un modelo, el tamaño en disco y la utilización de GPU de una captura de la app Astronomical, útil para soporte técnico y documentación automatizada.
- Asistente de accesibilidad visual: descripción de imágenes para usuarios con discapacidad visual, ejecutándose localmente sin enviar datos a la nube.
- Agente de codificación local: integrado mediante `astronomical launch claude`, permite un flujo de trabajo de programación asistida que no sale del Mac, adecuado para código propietario o sensible.
- Procesamiento de documentos escaneados o fotografías de texto: extracción y descripción de contenido textual en imágenes, gracias a la torre de visión en bf16.
- Automatización de tareas de escritorio: interpretación de capturas de pantalla de aplicaciones para generar informes o verificar estados de sistemas.
- Prototipado de aplicaciones multimodales privadas: desarrolladores que necesitan un endpoint local compatible con OpenAI/Anthropic para probar interfaces de chat con imagen sin coste de API ni dependencia de terceros.
- Investigación en privacidad: evaluación de modelos MoE multimodales en entornos air-gapped donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento medido es el pico de memoria de 39,07 GB alcanzado en mlx-vlm 0.7.12 en un Mac con Apple Silicon. No se proporcionan cifras de latencia ni de throughput.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico medido de 39,07 GB en mlx-vlm 0.7.12; el peso en disco es de 37,74 GB.
- Hardware objetivo: Mac con Apple Silicon (macOS 14 o posterior). Se requiere un equipo con al menos 48 GB de memoria unificada para acomodar el pico medido con margen; 64 GB o más es recomendable para uso cómodo.
- No cabe en GPUs de consumo NVIDIA convencionales por su formato MLX; está diseñado para memoria unificada de Apple Silicon.
- Opciones de despliegue: aplicación Astronomical (con CLI `astronomical`), librería mlx-vlm (versión 0.7.12 probada), y cualquier cliente compatible con las APIs OpenAI o Anthropic a través del servidor local de Astronomical.
- Variante más ligera: ahmedihamdy/Ornith-1.5-35B-A3B-MLX-6bit-vision, unos 9 GB más pequeña.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MLX-8bit-vision (este) | 35B totales / ~3B activos | no disponible | Si (torre 447M, bf16) | MIT | MLX safetensors 8-bit | Hugging Face, 264 descargas |
| ornith-ai/Ornith-1.5-35B-A3B-MLX-8bit | 35B totales / ~3B activos | no disponible | No (sin torre de vision) | MIT | MLX safetensors 8-bit | Hugging Face (oficial) |
| ahmedihamdy/Ornith-1.5-35B-A3B-MLX-6bit-vision | 35B totales / ~3B activos | no disponible | Si | MIT | MLX safetensors 6-bit | Hugging Face |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Si | MIT | safetensors bf16 | Hugging Face (oficial) |

La comparativa se limita a variantes del mismo modelo base, ya que la información disponible no incluye datos de rendimiento frente a modelos de otras familias.

## Limitaciones y advertencias

- Es una compilación comunitaria, no una versión oficial de Ornith; el soporte y la responsabilidad recaen en el autor de la compilación.
- El campo `language` solo declara inglés; el rendimiento en castellano u otros idiomas no está verificado.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente al modelo base en bf16 ni frente a otras cuantizaciones.
- La cuantización en 8 bits puede introducir degradación respecto a los pesos bf16 originales, aunque la model card afirma que los pesos de texto no se recuantizaron.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de fidelidad visual.
- El modelo está limitado a hardware Apple Silicon y a la librería MLX; no es portable a CUDA sin conversión.
- La licencia MIT permite uso comercial, pero se remite a los términos del repositorio base para autores y condiciones.
- El pico de memoria de 39,07 GB deja poco margen en equipos de 48 GB; conviene configurar límites de memoria en la app.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedihamdy/Ornith-1.5-35B-A3B-MLX-8bit-vision
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variante MLX-8bit oficial sin visión: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-MLX-8bit
- Variante 6-bit con visión: https://huggingface.co/ahmedihamdy/Ornith-1.5-35B-A3B-MLX-6bit-vision
- Aplicación Astronomical: https://getastronomical.com/
- Página de API local de Astronomical: https://getastronomical.com/local-api.html
