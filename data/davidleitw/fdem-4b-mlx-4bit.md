# davidleitw/fdem-4b-MLX-4bit

## Resumen

fdem-4b-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo fdem-4b, un modelo de extracción de campos estructurados desarrollado por David Lei. El modelo resuelve un problema muy concreto: dado un documento (texto, imagen de una página o una página de PDF) y una lista de campos, devuelve un valor tipado por campo, con la particularidad de que está entrenado para responder null cuando el documento no declara el valor, junto con la razón. Está construido sobre Qwen3.5-4B (arquitectura multimodal con torre de visión) y conserva la parte visual, por lo que puede leer imágenes de página.

La variante MLX-4bit está pensada para Macs con Apple Silicon y se generó con mlx-vlm 0.7.9 a partir de los pesos bf16. El repositorio ocupa 3,1 GB y contiene 4.539.265.536 parámetros reales. Se usa a través del paquete Python fdem, que construye el prompt exacto con el que se entrenó el modelo y valida y convierte sus respuestas; llamar a los pesos con un prompt propio no está medido por el autor.

Es relevante porque aborda una tarea de producción muy habitual (extracción de facturas, recibos, formularios y contratos) con una política explícita de abstención: prefiere dejar un campo en blanco antes que inventarlo, y expone spans, null_reasons y confidence para priorizar la revisión humana. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto) derivado de Qwen3.5-4B, con torre de visión; cuantizado en MLX a 4 bits |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 16.384 tokens por petición |
| Tipos de cuantizacion | 4-bit MLX (esta variante); existe versión bf16 del modelo base |
| Idiomas soportados | en, zh (mayoritariamente tradicional), ja; otros idiomas no probados |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), librería mlx; repositorio de 3,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal con torre de visión que procesa texto e imágenes de página. Sobre esa base, el autor ha realizado un ajuste específico para extracción de campos: el modelo recibe un prompt construido por el paquete fdem (con los nombres de campo en inglés) y devuelve un valor tipado por campo, con soporte explícito para valores nulos y razones de nulidad. El modelo está entrenado para no rellenar campos que el documento no declara, lo que lo diferencia de un LLM genérico al que se le pide extraer JSON.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card indica que los datos y el código de entrenamiento no forman parte de la release. La innovación destacable no es arquitectónica sino de contrato de salida: el prompt fijo, la validación y conversión de respuestas en el cliente, y la exposición de spans, null_reasons y confidence a partir de probabilidades por token. Esta variante concreta se generó con mlx-vlm 0.7.9 desde los pesos bf16 y conserva la parte de visión.

## Capacidades

- Extracción de campos tipados (nombres, números, fechas, horas, duraciones, listas y tablas) de documentos.
- Entrada multimodal: texto, imagen de una página o una página de PDF.
- Abstención controlada: devuelve null con una razón cuando el documento no declara el campo.
- Salida con spans, null_reasons y confidence para revisión humana.
- Soporte de hasta 20 campos por petición y hasta 200.000 caracteres de texto.
- Capacidades multilingües medidas en inglés, chino y japonés.
- Integración mediante tool calling implícito vía el paquete fdem y servidor compatible con la API de mlx-vlm.
- No soporta razonamiento multi-página ni decisiones sobre personas sin revisión humana.

## Casos de uso

- Extracción de datos de facturas: el modelo recibe la imagen de la página y una lista de campos (número de factura, fecha, importe, NIF) y devuelve un valor tipado por campo, con null cuando el dato no aparece, lo que reduce errores en contabilidad.
- Procesamiento de recibos y tickets: con la imagen de la página y campos como total, moneda y fecha, el modelo devuelve valores tipados y permite priorizar la revisión con confidence; es adecuado porque está entrenado para no inventar importes ausentes.
- Digitalización de formularios y solicitudes: se envían los campos del formulario y la imagen de la página, y el modelo rellena cada campo o lo deja en blanco con una razón, lo que encaja en pipelines de back-office con revisión humana.
- Extracción de cláusulas en contratos: con texto de una página y campos como partes, fechas y duraciones, el modelo devuelve valores con spans que apuntan al fragmento exacto, útil para revisión legal asistida.
- Procesamiento de estados de cuenta y extractos: el modelo extrae importes, fechas y listas de movimientos de una página, con límite de 20 campos y 200.000 caracteres, adecuado para conciliación bancaria semiautomática.
- Enriquecimiento de páginas web y avisos: a partir del texto de una página, extrae campos estructurados (fechas, importes, referencias) y devuelve null cuando el dato no está, lo que evita datos inventados en catálogos.
- Despliegue local en Mac: al ser una variante MLX-4bit, permite ejecutar la extracción en un Mac con Apple Silicon sin GPU dedicada, con un consumo de memoria unificado de unos 5,2 GiB medido en un Mac mini M4 de 16 GB.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre esta variante, con fdem como cliente y el benchmark fdem:

| Conjunto | Correctos | Incorrectos | En blanco | Campos vacíos rellenados | Misma respuesta que bf16 |
|---|---|---|---|---|---|
| Retenido, inglés (2.957 declarados / 218 vacíos) | 2.889 | 31 | 37 | 8 / 218 | 98,3% |
| Retenido, chino DRCD (948) | 885 | 43 | 20 | - | 90,2% |
| Retenido, japonés JaWildText (1.077 / 156) | 1.043 | 31 | 3 | 2 / 156 | 96,0% |
| Uso real (1.757 / 389) | 1.556 | 139 | 62 | 23 / 389 | 89,6% |

Rendimiento medido en un Mac mini (Apple M4, 16 GB, macOS 15.6) con mlx-vlm 0.7.9, una petición a la vez sobre 933 documentos retenidos: 0,10 documentos por segundo, una media de 10,4 s por documento y un pico de memoria unificada de 5,2 GiB para el servidor mlx-vlm y el cliente fdem juntos.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 5,2 GiB de pico medidos en Mac mini M4 de 16 GB para servidor y cliente juntos.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) por el backend MLX; no está pensado para GPU NVIDIA.
- Cabe en Macs de consumo con al menos 8-16 GB de memoria unificada; el autor midió en 16 GB.
- Opciones de despliegue: servidor mlx-vlm 0.7.9 (`python -m mlx_vlm.server`) más el cliente fdem (`fdem-serve`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- Latencia y throughput: 0,10 documentos por segundo y 10,4 s de media por documento en el hardware citado, con una petición a la vez.
- Requiere el tokenizer y el archivo fdem.json del repositorio bf16 (sin pesos) para que fdem construya el prompt correcto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fdem-4b-MLX-4bit | 4.539.265.536 | 16.384 tokens por petición | Extracción de campos con abstención, multimodal | Apache-2.0 | Hugging Face, MLX |
| fdem-4b (bf16) | 4.539.265.536 | 16.384 tokens por petición | Igual, sin cuantizar | Apache-2.0 | Hugging Face |
| Qwen3.5-4B | no disponible | no disponible | LLM multimodal generalista | Apache-2.0 | Hugging Face |
| LLMs generalistas con prompt JSON | variable | variable | Extracción sin contrato de abstención | variable | variable |

No se dispone de datos de benchmarks comparativos con otros modelos de extracción en la información proporcionada; los únicos resultados publicados son los del propio benchmark fdem frente a la versión bf16.

## Limitaciones y advertencias

- Una página por petición; máximo 20 campos, 200.000 caracteres de texto y 16.384 tokens por petición; los nombres de campo deben estar en inglés.
- Medido solo en inglés, chino (mayoritariamente tradicional) y japonés; otros idiomas no están probados.
- La confianza proviene de probabilidades por token: sirve para ordenar respuestas para revisión, no como probabilidad real de acierto; si el servidor no devuelve log-probabilidades por token, confidence es null y un umbral min_confidence rechaza todos los valores.
- Las puntuaciones solo son válidas si fdem construye el prompt; llamar a los pesos con un prompt propio no está medido.
- Una petición sin mensaje de sistema recibe el prompt por defecto de la plantilla de chat, que no es el prompt entrenado de fdem.
- La variante comprimida puede dar respuestas distintas a la bf16 en algunos campos (entre el 89,6% y el 98,3% de coincidencia según el conjunto).
- Fuera de alcance: decisiones sobre personas sin revisión humana (crédito, contratación, prestaciones), identificación de personas en documentos y razonamiento multi-página sobre un PDF completo.
- Riesgo de alucinación mitigado pero no eliminado: en el conjunto de uso real se rellenaron 23 de 389 campos vacíos.
- La licencia Apache-2.0 cubre los pesos; los datos y el código de entrenamiento no forman parte de la release, y los documentos del benchmark mantienen las licencias de sus fuentes.
- No se debe activar `--enable-thinking` en el servidor mlx-vlm.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidleitw/fdem-4b-MLX-4bit
- Modelo base bf16: https://huggingface.co/davidleitw/fdem-4b
- Modelo Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del paquete fdem: https://github.com/davidleitw/fdem
- Referencia de la API: https://github.com/davidleitw/fdem/blob/master/docs/api.md
- Recetas: https://github.com/davidleitw/fdem/blob/master/docs/cookbook.md
- Resultados completos: https://github.com/davidleitw/fdem/blob/master/docs/results.md#compressed-variants
- Benchmark fdem: https://huggingface.co/datasets/davidleitw/fdem-benchmark
- Fuentes y licencias del benchmark: https://github.com/davidleitw/fdem/blob/master/benchmark/README.md#sources-and-licences
