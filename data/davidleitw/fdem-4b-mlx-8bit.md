# davidleitw/fdem-4b-MLX-8bit

## Resumen

fdem-4b-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo fdem-4b, desarrollado por David Lei (davidleitw). fdem (Field-level Data Extraction Model) es un modelo especializado en extracción de información estructurada: recibe un documento (texto, imagen de página o una página de PDF) y una lista de campos, y devuelve un valor tipado por campo, con la particularidad de que está entrenado para devolver null cuando el documento no declara un campo, junto con la razón. Está construido sobre Qwen3.5-4B (arquitectura multimodal qwen3_5, con visión) y esta variante concreta conserva la parte visual, por lo que puede leer imágenes de página.

La relevancia de esta versión radica en que permite ejecutar el modelo en Macs con Apple Silicon mediante mlx-vlm, manteniendo el 99,6 % de coincidencia de respuesta con el modelo bf16 en el conjunto de evaluación en inglés. El modelo tiene 4.539.265.536 parámetros totales y un tamaño de repositorio de 5,2 GB.

Es importante subrayar que el modelo no está pensado para usarse con prompts propios: los resultados publicados solo son válidos cuando el paquete Python fdem construye el prompt entrenado y valida y convierte las respuestas. El uso directo a través de la API de mlx-vlm no está medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3.5 (qwen3_5), con torre de visión |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens por petición (límite declarado) |
| Tipos de cuantizacion | 8 bits (MLX); existe versión bf16 en davidleitw/fdem-4b |
| Idiomas soportados | en, zh (mayoritariamente tradicional), ja; otros sin probar |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo es una conversión a 8 bits en MLX de fdem-4b, realizada con mlx-vlm 0.7.9 a partir de los pesos bf16. La arquitectura subyacente es Qwen3.5-4B, un transformer multimodal con capacidad de procesar imagen y texto (pipeline image-text-to-text), por lo que conserva la torre de visión y puede leer imágenes de página además de texto plano.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica explícitamente que los datos de entrenamiento y el código de entrenamiento no forman parte de esta release. La innovación principal del modelo no es arquitectónica sino de comportamiento: está entrenado para devolver null con una razón cuando un campo no aparece en el documento, lo que reduce las respuestas inventadas. El prompt de entrenamiento lo genera el paquete fdem, que también valida y convierte las respuestas, y las etiquetas think deben permanecer desactivadas en el servidor mlx-vlm.

## Capacidades

- Extracción de campos tipados (nombres, números, fechas, horas, duraciones, listas y tablas) a partir de texto, imagen de página o una página de PDF.
- Devolución de null con razón cuando el documento no declara un campo, en lugar de inventar un valor.
- Procesamiento multimodal: lectura de imágenes de página gracias a la torre de visión conservada en esta variante.
- Soporte de hasta 20 campos por petición y hasta 200.000 caracteres de texto.
- Respuestas con spans, null_reasons y confidence (basada en probabilidades por token) para facilitar la revisión humana.
- Capacidades multilingües medidas en inglés, chino (mayoritariamente tradicional) y japonés (recibos como texto).
- Conversación multi-turno a través de la API de fdem (backend chat).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso sobre PDFs completos (explícitamente fuera de alcance).

## Casos de uso

- Extracción de datos de facturas: el modelo recibe la imagen o el texto de una factura y una lista de campos (número de factura, fecha, importe, NIF del emisor) y devuelve un valor tipado por campo, con null cuando el dato no aparece, lo que evita propagar importes inventados a sistemas contables.
- Procesamiento de recibos y tickets: adecuado para extraer totales, fechas, horas y listas de líneas de artículos, con evaluación publicada específicamente sobre recibos en japonés como texto.
- Digitalización de formularios y solicitudes: con hasta 20 campos por petición y 200.000 caracteres de texto, encaja en la extracción de campos de formularios administrativos y declaraciones.
- Análisis de contratos y escrituras: extracción de partes, fechas, importes y cláusulas numéricas de una página concreta, usando spans y null_reasons para dirigir la revisión humana a los campos dudosos.
- Procesamiento de estados de cuenta y notificaciones: extracción de saldos, fechas y referencias de una página de un extracto bancario o de un aviso, con la confianza por token como criterio de ordenación para revisión.
- Extracción desde páginas web renderizadas: al aceptar imagen de página, puede procesar capturas de páginas web para extraer campos estructurados (precios, fechas, contactos).
- Despliegue local en Mac para prototipado: gracias a MLX y a un consumo máximo de 7,2 GiB de memoria unificada, permite probar pipelines de extracción en un Mac mini M4 de 16 GB sin GPU dedicada.

## Benchmarks y rendimiento

Resultados medidos sobre esta variante concreta, en el benchmark fdem, usando fdem como cliente. "Misma respuesta que bf16" es la proporción de campos en los que esta variante coincide con el modelo bf16.

| Conjunto | Correctos | Incorrectos | En blanco | Campos vacíos rellenados | Misma respuesta que bf16 |
|---|---|---|---|---|---|
| Retenido, inglés (2.957 declarados / 218 vacíos) | 2.895 | 33 | 29 | 9 / 218 | 99,6 % |
| Retenido, chino DRCD (948) | 889 | 32 | 27 | - | 99,4 % |
| Retenido, japonés JaWildText (1.077 / 156) | 1.048 | 24 | 5 | 8 / 156 | 99,8 % |
| Uso real (1.757 / 389) | 1.574 | 119 | 64 | 21 / 389 | 98,6 % |

Rendimiento medido en un Mac mini (Apple M4, 16 GB, macOS 15.6) con mlx-vlm 0.7.9, una petición a la vez sobre 933 documentos retenidos (texto e imágenes de página): 0,08 documentos por segundo, media de 12,1 s por documento (tiempo total dividido entre documentos; mlx-vlm no registra tiempos por petición, por lo que no hay mediana) y pico de 7,2 GiB de memoria unificada para el servidor mlx-vlm y el cliente fdem juntos.

## Requisitos de hardware

- VRAM/memoria: pico medido de 7,2 GiB de memoria unificada en un Mac mini M4 de 16 GB para servidor y cliente juntos.
- GPU recomendadas: Apple Silicon (M1 en adelante); el formato MLX está diseñado para GPUs de Apple. No aplica a GPU NVIDIA/AMD en esta variante.
- Cabe en consumer hardware: sí, en Macs con al menos 16 GB de memoria unificada según la medición publicada.
- Opciones de despliegue: servidor mlx-vlm 0.7.9 (`python -m mlx_vlm.server`) más el cliente fdem (`fdem-serve`); requiere el tokenizer y `fdem.json` del repositorio bf16 (sin pesos). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: 0,08 documentos/s y 12,1 s de media por documento en el hardware de referencia, con una petición concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| fdem-4b-MLX-8bit (este) | 4.539 M | 16.384 tokens | MLX 8 bits, Apple Silicon | Apache-2.0 | Conversión cuantizada; 99,6 % de coincidencia con bf16 en inglés |
| fdem-4b | 4.539 M (no confirmado en la información) | 16.384 tokens | bf16 (safetensors) | Apache-2.0 | Modelo original; puntuaciones de referencia |
| Qwen3.5-4B | 4B aprox. | no disponible | safetensors, múltiples backends | Apache-2.0 | Modelo base multimodal; no especializado en extracción de campos |

No se dispone de información sobre otros modelos especializados de extracción de documentos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Una página por petición; máximo 20 campos, 200.000 caracteres de texto y 16.384 tokens por petición. Los nombres de campo deben estar en inglés.
- Solo medido en inglés, chino (mayoritariamente tradicional) y japonés (recibos como texto); otros idiomas no están probados.
- La confianza proviene de probabilidades por token: sirve para ordenar respuestas para revisión, no como probabilidad real de acierto. Si el servidor no devuelve log-probabilidades por token, la confianza es null y un umbral `min_confidence` rechazaría todos los valores rellenados.
- Las puntuaciones solo son válidas con fdem construyendo el prompt. Llamar a los pesos con un prompt propio, directamente o mediante la API de mlx-vlm, no está medido; una petición sin mensaje de sistema recibe el prompt por defecto de la plantilla de chat, que tampoco es el prompt entrenado.
- Una variante comprimida puede dar respuestas distintas del modelo bf16 en algunos campos (98,6 %–99,8 % de coincidencia según el conjunto).
- Fuera de alcance: decisiones sobre personas sin revisión humana (crédito, contratación, prestaciones), identificación de personas en documentos y razonamiento multi-página sobre un PDF completo.
- Riesgo de alucinación mitigado pero no eliminado: en el conjunto de uso real se rellenaron 21 de 389 campos vacíos y hubo 119 respuestas incorrectas.
- Los datos y el código de entrenamiento no forman parte de la release; los documentos del benchmark conservan las licencias de sus fuentes.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidleitw/fdem-4b-MLX-8bit
- Modelo base bf16: https://huggingface.co/davidleitw/fdem-4b
- Repositorio del paquete fdem: https://github.com/davidleitw/fdem
- Referencia de la API: https://github.com/davidleitw/fdem/blob/master/docs/api.md
- Recetas de uso: https://github.com/davidleitw/fdem/blob/master/docs/cookbook.md
- Resultados completos: https://github.com/davidleitw/fdem/blob/master/docs/results.md#compressed-variants
- Benchmark fdem: https://huggingface.co/datasets/davidleitw/fdem-benchmark
- Fuentes y licencias del benchmark: https://github.com/davidleitw/fdem/blob/master/benchmark/README.md#sources-and-licences
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
