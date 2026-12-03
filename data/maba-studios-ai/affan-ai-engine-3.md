# MABA-Studios-AI/Affan-AI-Engine-3

## Resumen

Affan AI Engine 3 es un modelo de lenguaje de 27.000 millones de parámetros publicado por MABA Studios (Muhammad Affan Bin Adnan), un estudio centrado en compresión y optimización de modelos. Su propuesta principal es distribuir un modelo de razonamiento y código de escala 27B comprimido a 1 bit en formato `Q1_0`, reduciendo el peso del archivo GGUF a unos 3,3 GB. Esto permite ejecutar un modelo de este tamaño en hardware de consumo que no podría cargarlo a precisión completa.

El modelo se presenta como un decodificador híbrido de estilo Qwen3.5, con 64 capas, dimensión oculta de 5120, 24 cabezas de atención y 4 cabezas KV, combinando capas de atención completa con capas de espacio de estados (SSM) para mejorar la eficiencia en contexto largo. Declara una ventana de contexto de 262.144 tokens y un vocabulario de 65.536 tokens, con soporte exclusivo de inglés.

Es relevante por dos motivos: por un lado, la compresión extrema a 1 bit abre la puerta a ejecución local y privada de modelos grandes en equipos modestos; por otro, conviene tratarlo con cautela, ya que el autor no publica resultados de benchmarks y la propia model card advierte de que la calidad puede diferir de las versiones a precisión completa. El dato de parámetros reales registrado en la plataforma (25.024.290.304) difiere ligeramente de los "27B" que declara el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador híbrido estilo Qwen3.5 (64 capas, 5120 de dimensión oculta, 24 cabezas de atención, 4 cabezas KV, capas SSM) |
| Parametros totales | 27B declarados por el autor; 25.024.290.304 según metadatos de la plataforma |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 1 bit `Q1_0` (group size 128, escalas alineadas a FP8); única variante publicada |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de ~3,3 GB) |

## Arquitectura y entrenamiento

La arquitectura es un decodificador híbrido de 64 capas que alterna atención completa con capas de espacio de estados (SSM), siguiendo el patrón que el autor etiqueta como "Qwen3.5-style". La atención usa 24 cabezas con 4 cabezas KV (GQA), dimensión oculta de 5120 y vocabulario de 65.536 tokens. La combinación de atención y SSM está orientada a mantener la eficiencia computacional y de memoria en ventanas de contexto muy largas, de hasta 262.144 tokens.

El modelo incorpora razonamiento explícito: genera una cadena de pensamiento dentro de etiquetas think antes de emitir la respuesta final. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias; esa información no está disponible. La innovación técnica más destacable es la compresión a 1 bit `Q1_0` con escalas alineadas a FP8, que reduce el peso a ~3,3 GB, aunque el autor no documenta el proceso de cuantización ni las pérdidas de calidad asociadas.

## Capacidades

- Generación de texto conversacional en inglés, con razonamiento de varios pasos previo a la respuesta.
- Razonamiento matemático y lógico paso a paso, orientado a problemas de competición y cálculo.
- Programación full-stack: generación de código, revisión y depuración, con salida en bloques de código delimitados.
- Razonamiento sobre documentos largos y bases de código extensas gracias a la ventana de 262.144 tokens.
- Modo de pensamiento visible mediante etiquetas think (LM Studio lo muestra en su caja de razonamiento).
- Ejecución local y offline, sin dependencia de la nube.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Asistente de programación local: el modelo puede generar y revisar código full-stack en un equipo de consumo, integrándose en editores o terminales mediante llama.cpp o LM Studio, sin enviar código a servicios externos.
- Análisis de repositorios grandes: con 262.144 tokens de contexto puede recibir varios archivos o módulos completos y razonar sobre dependencias, errores y refactorizaciones en una sola pasada.
- Resolución de problemas matemáticos y lógicos: útil como tutor o verificador paso a paso, mostrando la cadena de razonamiento en las etiquetas think para auditar el proceso.
- Asistente privado de escritorio: al ejecutarse offline en ~3,3 GB, encaja en portátiles y estaciones de trabajo donde la confidencialidad de los datos es prioritaria.
- Procesamiento de documentación técnica extensa: resumen y extracción de información de manuales, especificaciones o contratos largos dentro de la ventana de contexto, con revisión humana posterior.
- Prototipado rápido de pipelines de IA generativa: sirve para validar flujos de razonamiento y generación de código a bajo coste de hardware antes de migrar a modelos a mayor precisión.
- Educación y experimentación: permite a estudiantes e investigadores probar un modelo de 27B en hardware modesto para estudiar comportamiento de modelos comprimidos a 1 bit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no ha publicado cifras y recomienda evaluar el modelo en las tareas propias del usuario.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa ~3,3 GB; con caché KV y overhead de runtime, se puede operar en torno a 4-6 GB de VRAM según longitud de contexto y flags.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para contexto moderado; A100, H100 o RTX 4090 para contexto muy largo o mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (build reciente con soporte `Q1_0`), LM Studio; otros runtimes no están confirmados.
- Flags recomendados por el autor para contexto largo con menor memoria: `-ctk q8_0 -ctv q4_0 -fa -c 32768`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Affan AI Engine 3 | 27B (25.024.290.304 reales) | 262.144 | 1 bit `Q1_0` GGUF (~3,3 GB) | Apache 2.0 | Hugging Face, llama.cpp, LM Studio |
| Qwen2.5-32B-Instruct (referencia de categoría) | 32B | 131.072 | 2-8 bits (GGUF, AWQ, etc.) | Apache 2.0 | Hugging Face, múltiples runtimes |
| Gemma 2 27B IT (referencia de categoría) | 27B | 8.192 | 4-8 bits (GGUF, etc.) | Gemma license | Hugging Face, múltiples runtimes |

La comparación se limita a parámetros, contexto y licencia: no hay datos de rendimiento publicados para Affan AI Engine 3, por lo que no es posible contrastar calidad frente a estas alternativas. La ventaja diferencial del modelo es el tamaño en disco (~3,3 GB) y la desventaja potencial es la pérdida de calidad inherente a la compresión a 1 bit.

## Limitaciones y advertencias

- Compresión extrema a 1 bit: la calidad puede degradarse respecto a versiones a mayor precisión; el autor no publica benchmarks que lo cuantifiquen.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar contenido incorrecto o inventado; verificar especialmente código y cálculos.
- Sesgos: no se documentan sesgos conocidos ni la composición del dataset de entrenamiento.
- Idioma: solo inglés; no hay soporte declarado de castellano ni de otros idiomas.
- Uso de alto riesgo: no destinado a decisiones médicas, legales o de otro tipo crítico sin revisión humana.
- Compatibilidad de runtime: requiere versiones recientes de llama.cpp o LM Studio con soporte `Q1_0`; versiones antiguas pueden fallar al cargar el archivo.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad de validar la calidad del modelo en su caso de uso.
- Metadatos inconsistentes: el autor declara 27B mientras la plataforma registra 25.024.290.304 parámetros; conviene tenerlo en cuenta en planificación de recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MABA-Studios-AI/Affan-AI-Engine-3
- Página de la organización: https://huggingface.co/MABA-Studios-AI
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
