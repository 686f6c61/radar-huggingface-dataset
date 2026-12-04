# davidleitw/fdem-9b-MLX-4bit

## Resumen

fdem-9b-MLX-4bit es una conversión cuantizada a 4 bits del modelo fdem-9b, un modelo vision-lenguaje especializado en extracción estructurada de campos a nivel de documento. Lo desarrolla David Lei (usuario davidleitw) y se distribuye bajo licencia Apache-2.0. El modelo base es Qwen3.5-9B, sobre el que se ha realizado un ajuste específico para una tarea concreta: dado un documento (texto, imagen de página o una página de PDF) y una lista de campos, devolver un valor tipado por campo, con `null` cuando el documento no declara ese dato y una razón asociada.

La relevancia de esta variante concreta es doble. Por un lado, fdem aborda un problema práctico habitual en pipelines documentales (facturas, recibos, formularios, contratos) donde la alucinación es especialmente dañina y una respuesta vacía es preferible a un valor inventado. Por otro, esta conversión MLX 4-bit está pensada para ejecutarse en Macs con Apple Silicon, manteniendo la parte de visión para leer imágenes de página, con un consumo medido de 8,1 GiB de memoria unificada en un Mac mini M4 de 16 GB.

El modelo tiene 9.409.813.744 parámetros y se usa a través del paquete Python fdem, que construye el prompt con el que fue entrenado y valida y convierte las respuestas. No está pensado para invocarse directamente con prompts propios: las puntuaciones publicadas solo se sostienen cuando fdem construye la petición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5-9B (transformer multimodal), ajustada para extracción de campos; conversión MLX 4-bit con mlx-vlm 0.7.9 |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 16.384 tokens por petición (límite de la tarea); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | 4-bit (esta variante); existen pesos bf16 en el repo base |
| Idiomas soportados | inglés, chino (mayoritariamente tradicional) y japonés; otros idiomas sin evaluar |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 6,0 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3.5-9B, un transformer multimodal (image-text-to-text) que conserva su torre de visión en esta conversión, de modo que el modelo puede leer imágenes de página además de texto. Sobre esa base se ha realizado un ajuste supervisado orientado a una única tarea: rellenar una lista de campos tipados a partir de un documento. El modelo está entrenado para devolver `null` con una razón cuando el documento no declara el campo, lo que lo aleja del comportamiento generativo libre y lo acerca a un extractor con salida verificable.

No se publican detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card indica explícitamente que los datos y el código de entrenamiento no forman parte de la release. La conversión a MLX 4-bit se generó a partir de los pesos bf16 con mlx-vlm 0.7.9. Una innovación operativa destacable es que el prompt de inferencia no lo construye el usuario, sino el cliente fdem, que además valida y convierte las respuestas; el modelo incorpora en su plantilla de chat una instrucción por defecto cuando no hay mensaje de sistema, pero esa ruta no equivale al prompt entrenado.

## Capacidades

- Extracción de campos tipados (nombres, números, fechas, horas, duraciones, listas y tablas) de facturas, recibos, formularios, contratos, extractos, declaraciones, avisos y páginas web.
- Entrada multimodal: acepta texto, imagen de página o una página de PDF por petición.
- Salida con valor por campo, `spans`, `null_reasons` y `confidence` (procedente de probabilidades por token).
- Abstención controlada: devuelve `null` con justificación cuando el documento no declara el campo.
- Lectura de documentos en inglés, chino (mayoritariamente tradicional) y japonés.
- Integración como servicio: se ejecuta detrás del servidor de mlx-vlm y expone una API compatible con la de fdem-9b.
- No soporta razonamiento multi-página ni decisiones sobre personas; el modo thinking del servidor debe permanecer desactivado.

## Casos de uso

- Extracción de datos de facturas y recibos: se envía la imagen de página o el texto y una lista de campos (proveedor, CIF, fecha, base imponible, IVA, total) y el modelo devuelve valores tipados con `null` cuando el dato no aparece, lo que permite automatizar la contabilización sin inventar importes.
- Procesamiento de formularios y solicitudes: con hasta 20 campos por petición, se pueden extraer nombres, fechas y códigos de formularios escaneados y volcar los resultados a un sistema de gestión, revisando solo los campos marcados con baja `confidence`.
- Análisis de contratos y extractos: extracción de partes, fechas de vigencia, importes y cláusulas numéricas de documentos de varias páginas procesados página a página, con `spans` que señalan el fragmento de origen para auditoría.
- Digitalización de recibos en japonés y chino: el modelo está evaluado en JaWildText (recibos en texto) y DRCD, por lo que encaja en pipelines de gastos para mercados asiáticos.
- Enriquecimiento de páginas web y avisos: extracción de campos estructurados (fechas de publicación, importes, plazos) de páginas y notificaciones, con abstención cuando el dato no está declarado.
- Despliegue local en Apple Silicon: al caber en 8,1 GiB de memoria unificada en un Mac mini M4 de 16 GB, sirve para prototipos, entornos de desarrollo y procesamiento por lotes en estaciones de trabajo Mac sin GPU dedicada.
- Verificación asistida por humano: usar `confidence` para ordenar las respuestas y revisar primero las de menor probabilidad, reduciendo el coste de validación manual en flujos de alta sensibilidad.

## Benchmarks y rendimiento

Resultados medidos sobre esta variante concreta, con fdem como cliente, en el benchmark fdem:

| Conjunto | Correctos | Erróneos | En blanco | Rellenos de campos vacíos | Misma respuesta que bf16 |
|---|---|---|---|---|---|
| Retenido, inglés (2.957 declarados / 218 vacíos) | 2.903 | 22 | 32 | 13 / 218 | 98,4 % |
| Retenido, chino DRCD (948) | 910 | 31 | 7 | - | 92,4 % |
| Retenido, japonés JaWildText (1.077 / 156) | 1.023 | 51 | 3 | 7 / 156 | 97,1 % |
| Uso real (1.757 / 389) | 1.591 | 130 | 36 | 28 / 389 | 92,1 % |

Rendimiento medido en un Mac mini (Apple M4, 16 GB, macOS 15.6) con mlx-vlm 0.7.9, una petición a la vez sobre 933 documentos retenidos: 0,05 documentos por segundo, una media de 21,0 s por documento y un pico de 8,1 GiB de memoria unificada para el servidor mlx-vlm y el cliente fdem juntos. No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: pico medido de 8,1 GiB de memoria unificada en un Mac mini M4 de 16 GB, incluyendo servidor y cliente.
- Hardware objetivo: Apple Silicon (MLX). No está pensado para GPU NVIDIA ni CUDA.
- Cabe en Macs de consumo con al menos 16 GB de memoria unificada; no se han publicado mediciones en configuraciones de 8 GB.
- Despliegue: servidor `mlx_vlm.server` (mlx-vlm 0.7.9) más el cliente `fdem-serve` con backend `chat` y `server-kind mlx_vlm`; requiere el tokenizer y `fdem.json` del repo bf16.
- Throughput: 0,05 documentos por segundo y 21,0 s de media por documento en el hardware citado, en serie.
- No se dispone de datos de latencia por petición individual (mlx-vlm no registra tiempos por petición).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto por petición | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fdem-9b-MLX-4bit | 9,41 B | 16.384 tokens, 20 campos, 200.000 caracteres | Extracción de campos con abstención | Apache-2.0 | MLX 4-bit (esta variante) |
| fdem-9b (bf16) | 9,41 B | Igual que la variante | Igual, precisión completa | Apache-2.0 | Pesos bf16 en Hugging Face |
| Qwen3.5-9B (base) | 9 B aprox. | Contexto nativo no disponible en esta ficha | Modelo generalista multimodal | Apache-2.0 | Hugging Face |

No se dispone de comparaciones con otros extractores documentales especializados en la información proporcionada; los datos de rendimiento de esta variante no deben extrapolarse a los del modelo bf16.

## Limitaciones y advertencias

- Una página por petición; máximo 20 campos, 200.000 caracteres de texto y 16.384 tokens por petición. Los nombres de campo deben estar en inglés.
- Solo evaluado en inglés, chino (mayoritariamente tradicional) y japonés (recibos en texto); otros idiomas no están probados.
- `confidence` deriva de probabilidades por token: sirve para ordenar respuestas para revisión, no como probabilidad real de acierto. Si el servidor no devuelve log-probabilidades por token, `confidence` es nula y un umbral `min_confidence` rechaza todos los valores rellenados.
- Las puntuaciones solo se sostienen con fdem construyendo el prompt; invocar los pesos con un prompt propio o mediante la API de mlx-vlm no está medido. Sin mensaje de sistema, la plantilla de chat aplica una instrucción por defecto que no es el prompt entrenado.
- Esta variante comprimida puede diferir del modelo bf16 en algunos campos; la tabla de benchmarks cuantifica esa coincidencia (92,1 % a 98,4 % según conjunto).
- Riesgo de alucinación residual: en el conjunto de uso real se registraron 130 respuestas erróneas y 28 rellenos de campos que estaban vacíos; los campos relevantes deben verificarse con `spans`, `null_reasons` y `confidence`.
- Fuera de alcance: decisiones sobre personas sin revisión humana (crédito, contratación, prestaciones), identificación de personas en documentos y razonamiento multi-página sobre un PDF completo.
- El modo thinking del servidor debe permanecer desactivado; activarlo desvía al modelo del comportamiento entrenado.
- Los datos y el código de entrenamiento no se distribuyen; los documentos del benchmark conservan las licencias de sus fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidleitw/fdem-9b-MLX-4bit
- Modelo base bf16: https://huggingface.co/davidleitw/fdem-9b
- Repositorio del paquete fdem: https://github.com/davidleitw/fdem
- Referencia de la API: https://github.com/davidleitw/fdem/blob/master/docs/api.md
- Recetario: https://github.com/davidleitw/fdem/blob/master/docs/cookbook.md
- Resultados completos: https://github.com/davidleitw/fdem/blob/master/docs/results.md#compressed-variants
- Benchmark fdem: https://huggingface.co/datasets/davidleitw/fdem-benchmark
- Fuentes y licencias del benchmark: https://github.com/davidleitw/fdem/blob/master/benchmark/README.md#sources-and-licences
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
