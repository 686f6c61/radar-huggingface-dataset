# davidleitw/fdem-4b-FP8

## Resumen

fdem-4b-FP8 es la versión cuantizada en FP8 del modelo fdem-4b, un modelo especializado en extracción estructurada de campos a partir de documentos. Lo desarrolla David Lei (usuario davidleitw) y se construye sobre Qwen3.5-4B. Su tarea es concreta: recibe una lista de campos y un documento (texto, imagen de una página o una página de PDF) y devuelve un valor tipado por campo, con `null` explícito y una razón cuando el documento no declara ese dato. Está pensado para facturas, recibos, formularios, contratos y extractos, donde una respuesta vacía es preferible a una inventada.

La arquitectura subyacente es la de Qwen3.5, un transformer multimodal de tipo image-text-to-text con 4.659.865.088 parámetros totales. Esta variante FP8 se generó con llm-compressor (esquema FP8_DYNAMIC, sin datos de calibración) a partir de los pesos bf16, y está orientada a servir con vLLM. En GPUs Ada, Hopper y Blackwell vLLM computa en FP8; en A100, al no haber matemática FP8, mantiene los pesos en FP8 pero calcula en 16 bits, lo que ahorra memoria pero no tiempo.

Es relevante ahora porque combina tres cosas poco habituales en un modelo de 4B: entrada multimodal de documento, salida estructurada con abstención calibrada y un checkpoint FP8 listo para producción. El modelo debe usarse a través del paquete Python fdem, que construye el prompt con el que fue entrenado y valida y convierte las respuestas; las puntuaciones publicadas solo se sostienen con ese cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen3.5-4B) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens por petición (límite declarado por el autor) |
| Tipos de cuantizacion | FP8 (esquema FP8_DYNAMIC, compressed-tensors); el modelo base existe en bf16 |
| Idiomas soportados | en, zh, ja (chino mayoritariamente tradicional; japonés probado en recibos como texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

Otros datos: tamaño del repositorio 6,8 GB; pesos FP8 6,8 GB frente a 9,3 GB en bf16; pipeline image-text-to-text; modelo base davidleitw/fdem-4b (relación: quantized); 10 descargas y 0 likes en el momento de la consulta; creado el 2026-11-28 y actualizado el 2026-11-29.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer multimodal que acepta texto e imágenes de página y genera texto. Sobre esa base, fdem está ajustado para una tarea de extracción de campos: dado un conjunto de hasta 20 campos con nombres en inglés y un documento, produce un valor tipado por campo (nombres, números, fechas, horas, duraciones, listas y tablas), `null` cuando el documento no lo declara, y una razón asociada a ese `null`. La respuesta incluye además `spans`, `null_reasons` y `confidence`.

No se publican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el autor indica explícitamente que los datos y el código de entrenamiento no forman parte de la release. La innovación técnica destacable es el pipeline de cuantización: el checkpoint FP8 se generó con llm-compressor usando el esquema FP8_DYNAMIC sin datos de calibración, partiendo de los pesos bf16, y está empaquetado con compressed-tensors para que vLLM lea el esquema desde la configuración del repositorio. El autor advierte que una variante comprimida puede dar respuestas distintas del modelo bf16 en algunos campos, y cuantifica esa divergencia en las tablas de resultados.

## Capacidades

- Extracción de campos tipados de documentos: texto, imagen de página o una página de PDF, con hasta 20 campos por petición.
- Abstención explícita: devuelve `null` con una razón (`null_reasons`) cuando el campo no está declarado en el documento.
- Tipos soportados: nombres, números, fechas, horas, duraciones, listas y tablas.
- Trazabilidad: cada respuesta incluye `spans` (fragmentos del documento que sustentan el valor) y `confidence` derivada de probabilidades de token.
- Entrada multimodal: procesa imágenes de página además de texto plano.
- Multilingüe limitado: inglés, chino (mayoritariamente tradicional) y japonés (recibos como texto); otros idiomas no están probados.
- Integración con vLLM mediante un script de servicio que expone la API de fdem en el puerto 8000 y vLLM en el 8091.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, agentes, audio ni modo thinking.

## Casos de uso

- Extracción de datos de facturas: se envían los campos relevantes (número de factura, fecha, importe, NIF del emisor) junto con la página del documento y el modelo devuelve valores tipados; si un campo no aparece, devuelve `null` con la razón, lo que evita inventar importes en un flujo contable.
- Procesamiento de recibos en japonés o chino: el modelo está evaluado en recibos japoneses como texto y en el conjunto chino DRCD, por lo que encaja en pipelines de digitalización de gastos en esas lenguas.
- Formularios y solicitudes: con hasta 20 campos por petición y nombres de campo en inglés, se puede mapear un formulario administrativo a un JSON validado, usando `spans` para revisar manualmente solo los campos dudosos.
- Contratos y escrituras: extracción de partes, fechas y cláusulas numéricas de una página concreta, con `confidence` para ordenar la cola de revisión humana.
- Extractos y estados de cuenta: captura de saldos, fechas y movimientos en listas o tablas, aprovechando el soporte de tipos lista y tabla.
- Páginas web y avisos: conversión de notices y páginas HTML renderizadas a imagen en registros estructurados, con abstención cuando el dato no está presente.
- Enrutado de revisión: uso de `confidence` y `null_reasons` para priorizar qué respuestas necesitan una segunda mirada antes de cargarlas en un sistema de registro.

## Benchmarks y rendimiento

Resultados medidos sobre esta variante FP8 con el benchmark fdem y con fdem como cliente (el autor advierte de no asumir las puntuaciones bf16 de fdem-4b):

| Conjunto | Correctas | Incorrectas | En blanco | Campos vacíos rellenados | Misma respuesta que bf16 |
|---|---|---|---|---|---|
| Retenido, inglés (2.957 declarados / 218 vacíos) | 2.896 | 32 | 29 | 7 / 218 | 99,4% |
| Retenido, chino DRCD (948) | 891 | 38 | 19 | - | 97,2% |
| Retenido, japonés JaWildText (1.077 / 156) | 1.048 | 25 | 4 | 10 / 156 | 98,6% |
| Uso real (1.757 / 389) | 1.572 | 123 | 62 | 23 / 389 | 96,8% |

Rendimiento medido en una RTX 5090 con vLLM 0.33.0 sobre 200 documentos del benchmark enviados como texto:

| Métrica | FP8 (esta variante) | bf16 (fdem-4b) |
|---|---|---|
| Mediana por documento, una petición a la vez | 0,289 s | 0,345 s |
| Documentos por segundo con 32 peticiones en vuelo | 14,8 | 11,4 |
| Memoria GPU pico en uso | 27,8 GiB | 27,8 GiB |
| Tamaño de los pesos | 6,8 GB | 9,3 GB |

La memoria pico es idéntica porque vLLM reserva hasta el 90% de la tarjeta para pesos y caché (`--gpu-memory-utilization 0.90`); la diferencia está en el espacio que ocupan los pesos.

## Requisitos de hardware

- VRAM para pesos: 6,8 GB en FP8 frente a 9,3 GB en bf16; el consumo total depende del `--gpu-memory-utilization` configurado en vLLM.
- En la medición del autor, con `--gpu-memory-utilization 0.90` en una RTX 5090, el uso pico fue de 27,8 GiB, por lo que en la práctica conviene una GPU de 32 GB o más para reproducir esas condiciones.
- GPUs recomendadas: Ada, Hopper y Blackwell (por ejemplo RTX 4090, L40S, H100) para cómputo FP8 real; en A100 vLLM mantiene los pesos en FP8 pero calcula en 16 bits, con ahorro de memoria pero no de tiempo.
- Cabe en GPU de consumo con suficiente VRAM; la RTX 5090 es la referencia medida. En tarjetas de 16-24 GB habría que reducir la utilización de memoria de vLLM y validar el rendimiento.
- Despliegue: vLLM 0.33.0 mediante `examples/serve_vllm.sh`, que pasa `--dtype bfloat16` y deja que vLLM lea el esquema FP8 de la configuración del repositorio; el paquete fdem se instala con `pip install . vllm==0.33.0`.
- Latencia y throughput: 0,289 s de mediana por documento en serie y 14,8 documentos por segundo con 32 peticiones concurrentes en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fdem-4b-FP8 (esta ficha) | 4.659.865.088 | 16.384 tokens por petición | Extracción de campos con abstención | Apache-2.0 | Hugging Face, vLLM |
| fdem-4b (bf16) | 4.659.865.088 | 16.384 tokens por petición | Igual, sin cuantizar | Apache-2.0 | Hugging Face |
| Qwen3.5-4B | no disponible en la información | no disponible en la información | Modelo general multimodal | Apache-2.0 | Hugging Face |

No se dispone en la información proporcionada de benchmarks de modelos comparables de extracción estructurada, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Una página por petición; máximo 20 campos, 200.000 caracteres de texto y 16.384 tokens por petición.
- Los nombres de campo deben estar en inglés.
- Idiomas medidos: inglés, chino (mayoritariamente tradicional) y japonés (recibos como texto); otros idiomas no están probados.
- `confidence` proviene de probabilidades de token: sirve para ordenar respuestas para revisión, no como probabilidad real de acierto.
- Las puntuaciones solo se sostienen si fdem construye el prompt; llamar a los pesos con un prompt propio, directamente o mediante la API de vLLM, no está medido.
- Una variante comprimida puede diferir del modelo bf16 en algunos campos; las tablas indican con qué frecuencia (entre el 96,8% y el 99,4% de coincidencia según el conjunto).
- Riesgo de alucinación mitigado pero no eliminado: en uso real se rellenaron 23 de 389 campos vacíos y hubo 123 respuestas incorrectas.
- Fuera de alcance según el autor: decisiones sobre personas sin revisión humana (crédito, contratación, prestaciones), identificación de personas en documentos y razonamiento multi-página sobre un PDF completo.
- Los datos y el código de entrenamiento no forman parte de la release; los documentos del benchmark conservan las licencias de sus fuentes.
- No se documentan sesgos específicos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidleitw/fdem-4b-FP8
- Modelo base: https://huggingface.co/davidleitw/fdem-4b
- Repositorio del paquete fdem: https://github.com/davidleitw/fdem
- Referencia de la API: https://github.com/davidleitw/fdem/blob/master/docs/api.md
- Recetario: https://github.com/davidleitw/fdem/blob/master/docs/cookbook.md
- Resultados completos: https://github.com/davidleitw/fdem/blob/master/docs/results.md#compressed-variants
- Benchmark fdem: https://huggingface.co/datasets/davidleitw/fdem-benchmark
- Fuentes y licencias del benchmark: https://github.com/davidleitw/fdem/blob/master/benchmark/README.md#sources-and-licences
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
