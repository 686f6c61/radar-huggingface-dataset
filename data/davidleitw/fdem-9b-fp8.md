# davidleitw/fdem-9b-FP8

## Resumen

fdem-9b-FP8 es la variante cuantizada en FP8 de fdem-9b, un modelo especializado en extracción de campos estructurados a partir de un único documento. Desarrollado por David Lei (davidleitw), el modelo recibe una lista de campos junto con un documento en formato texto, imagen de página o una página de PDF, y devuelve un valor tipado por campo. Está entrenado para devolver `null` cuando el documento no declara el campo, junto con la razón, lo que lo hace adecuado para flujos donde una respuesta vacía es preferible a una inventada.

La arquitectura subyacente es Qwen3.5-9B, un transformer multimodal con pipeline `image-text-to-text`, con 9.653.104.368 parámetros totales. Esta versión FP8 se generó con llm-compressor usando el esquema FP8_DYNAMIC sin datos de calibración, a partir de los pesos bf16, y está pensada para servirse con vLLM. En GPUs Ada, Hopper y Blackwell vLLM computa en FP8; en una A100, que carece de matemática FP8, mantiene los pesos en FP8 pero computa en 16 bits, ahorrando memoria pero no tiempo.

Su relevancia actual radica en que ofrece extracción de campos con tipado, razones de nulidad y confianza por respuesta, empaquetada con una librería Python (fdem) que construye el prompt de entrenamiento y valida las respuestas. La licencia Apache-2.0 y la compatibilidad con vLLM facilitan su despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B), pipeline image-text-to-text |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 16.384 tokens por petición (límite declarado) |
| Tipos de cuantizacion | FP8 (esquema FP8_DYNAMIC, compressed-tensors); el modelo base en bf16 |
| Idiomas soportados | en, zh, ja (chino mayoritariamente tradicional; japonés probado en recibos como texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 14,0 GB) |

## Arquitectura y entrenamiento

El modelo se apoya en Qwen3.5-9B, un transformer multimodal capaz de procesar texto e imágenes, adaptado mediante entrenamiento específico para la tarea de extracción de campos. La model card no detalla la composición del dataset de entrenamiento ni el número de tokens utilizados, y el código y los datos de entrenamiento no forman parte de esta release. La adaptación convierte el modelo base en un extractor que, dada una lista de campos y un documento, produce un valor tipado por campo (nombres, números, fechas, horas, duraciones, listas y tablas), con `null` y una razón cuando el documento no declara el campo.

La innovación principal no está en la arquitectura sino en el contrato de uso: el prompt debe construirse con la librería fdem, que genera el formato exacto con el que se entrenó al modelo y valida y convierte sus respuestas. Cada respuesta incluye `spans`, `null_reasons` y `confidence`, lo que permite señalar los campos que merecen revisión. Esta variante FP8 se obtuvo con llm-compressor (FP8_DYNAMIC, sin calibración) a partir de los pesos bf16, y su fidelidad respecto al modelo original está medida campo a campo en el benchmark del autor.

## Capacidades

- Extracción de campos tipados desde un documento: texto, imagen de página o una página de PDF.
- Devolución de `null` con razón cuando el campo no está declarado en el documento.
- Tipos soportados: nombres, números, fechas, horas, duraciones, listas y tablas.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Soporte de hasta 20 campos por petición y hasta 200.000 caracteres de texto.
- Señales de calidad por respuesta: `spans`, `null_reasons` y `confidence` derivada de probabilidades de token.
- Multilingüe limitado a inglés, chino (mayoritariamente tradicional) y japonés (recibos como texto).
- Integración con vLLM y con la librería Python fdem para construcción de prompt y validación.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Extracción de datos de facturas: el modelo recibe la imagen o el texto de una factura y una lista de campos (número, fecha, importe, proveedor) y devuelve valores tipados, con `null` cuando un campo no aparece, lo que evita datos inventados en el pipeline contable.
- Procesamiento de recibos y tickets: con soporte medido en japonés sobre recibos en texto, permite poblar bases de datos de gastos campo a campo, usando `confidence` para ordenar las respuestas que requieren revisión humana.
- Digitalización de formularios y solicitudes: al devolver un valor por campo con su `span`, facilita la trazabilidad de cada dato extraído hasta el fragmento del documento que lo respalda.
- Análisis de contratos y declaraciones: extrae partes, fechas, importes y cláusulas listadas como campos, con razones de nulidad cuando el documento no menciona el dato, útil en revisiones documentales.
- Extracción desde páginas web renderizadas: al aceptar imagen de página, puede procesar capturas de formularios o tablas web y devolver los campos solicitados de forma estructurada.
- Enriquecimiento de expedientes y notificaciones: con hasta 200.000 caracteres de texto por petición, permite procesar documentos largos de una sola página lógica y obtener un registro tipado listo para ingestión.
- Control de calidad en pipelines de datos: la comparación con el modelo bf16 (99,8% de respuestas idénticas en inglés held-back) permite usar esta variante FP8 como sustituto en producción manteniendo la fidelidad de salida.

## Benchmarks y rendimiento

Resultados medidos sobre esta variante, con el benchmark fdem y fdem como cliente. "Misma respuesta que bf16" es la proporción de campos en los que la respuesta coincide con el modelo bf16.

| Conjunto | Correctas | Incorrectas | En blanco | Campos vacíos rellenados | Misma respuesta que bf16 |
|---|---|---|---|---|---|
| Held-back, inglés (2.957 declarados / 218 vacíos) | 2.902 | 18 | 37 | 8 / 218 | 99,8% |
| Held-back, chino DRCD (948) | 916 | 22 | 10 | - | 98,3% |
| Held-back, japonés JaWildText (1.077 / 156) | 1.027 | 48 | 2 | 5 / 156 | 99,3% |
| Uso real (1.757 / 389) | 1.596 | 112 | 49 | 21 / 389 | 97,6% |

Rendimiento medido en una RTX 5090 con vLLM 0.33.0 sobre 200 documentos del benchmark enviados como texto: mediana de 0,442 s por documento con una petición a la vez (bf16: 0,557 s) y 8,3 documentos por segundo con 32 peticiones en vuelo (bf16: 5,6). La memoria de GPU en uso alcanzó un pico de 27,6 GiB, igual que en bf16, porque vLLM reserva hasta el 90% de la tarjeta para pesos y caché (`--gpu-memory-utilization 0.90`); los pesos FP8 ocupan 14,0 GB frente a 19,3 GB en bf16.

## Requisitos de hardware

- Pesos FP8: 14,0 GB en disco y en memoria de pesos; el modelo bf16 equivalente ocupa 19,3 GB.
- VRAM estimada para inferencia: en la medición del autor, el pico de memoria de GPU con vLLM fue de 27,6 GiB con `--gpu-memory-utilization 0.90`, por lo que se recomienda una GPU de 32 GB o más.
- GPU recomendadas: Ada, Hopper y Blackwell (por ejemplo, RTX 5090, L40S, H100) para cómputo FP8 real; en A100 vLLM mantiene los pesos en FP8 pero computa en 16 bits, con ahorro de memoria pero sin ganancia de tiempo.
- Cabe en GPU de consumo de gama alta con 32 GB o más (la RTX 5090 es el caso medido); en tarjetas de 24 GB el margen es ajustado por la reserva de caché de vLLM.
- Despliegue: vLLM 0.33.0 con el script `examples/serve_vllm.sh` del repositorio fdem (vLLM en el puerto 8091 y API fdem en el 8000); el script pasa `--dtype bfloat16` y vLLM lee el esquema FP8 de la configuración del repositorio.
- Latencia y throughput medidos: 0,442 s por documento en serie y 8,3 documentos/s con 32 peticiones concurrentes en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fdem-9b-FP8 | 9.653.104.368 | 16.384 tokens por petición | Extracción de campos tipados, multimodal | Apache-2.0 | Hugging Face, vLLM |
| fdem-9b (bf16) | 9.653.104.368 | 16.384 tokens por petición | Extracción de campos tipados, multimodal | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9B (aprox.) | no disponible | Modelo multimodal generalista | Apache-2.0 | Hugging Face |

La comparación relevante es con el modelo base en bf16: esta variante FP8 ocupa 14,0 GB frente a 19,3 GB, es más rápida (0,442 s frente a 0,557 s por documento en serie; 8,3 frente a 5,6 documentos/s en concurrencia) y coincide con el bf16 en el 97,6-99,8% de los campos según el conjunto. No se dispone de datos de benchmarks frente a otros extractores especializados en la información proporcionada.

## Limitaciones y advertencias

- Una página por petición; máximo 20 campos, 200.000 caracteres de texto y 16.384 tokens por petición.
- Los nombres de campo deben estar en inglés.
- Medido en inglés, chino (mayoritariamente tradicional) y japonés (recibos como texto); otros idiomas no están probados.
- `confidence` proviene de probabilidades de token: sirve para ordenar respuestas para revisión, no como probabilidad de acierto.
- Las puntuaciones solo son válidas si fdem construye el prompt; llamar a los pesos con un prompt propio, directamente o mediante la API de vLLM, no está medido.
- Una variante comprimida puede dar respuestas distintas del modelo bf16 en algunos campos; la tabla de benchmarks cuantifica esa frecuencia.
- Fuera de alcance: decisiones sobre personas sin revisión humana (crédito, contratación, prestaciones), identificación de personas en documentos y razonamiento multipágina sobre un PDF completo.
- Riesgo de alucinación mitigado por el entrenamiento para devolver `null`, pero no eliminado: el conjunto de uso real registra 112 respuestas incorrectas y 21 campos vacíos rellenados de 389 vacíos.
- Los datos y el código de entrenamiento no forman parte de la release; los documentos del benchmark conservan las licencias de sus fuentes.
- Licencia Apache-2.0, la misma del modelo base Qwen3.5-9B, lo que permite uso comercial con las obligaciones habituales de atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidleitw/fdem-9b-FP8
- Modelo base en Hugging Face: https://huggingface.co/davidleitw/fdem-9b
- Modelo base original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio fdem: https://github.com/davidleitw/fdem
- Referencia de la API: https://github.com/davidleitw/fdem/blob/master/docs/api.md
- Recetario: https://github.com/davidleitw/fdem/blob/master/docs/cookbook.md
- Resultados completos: https://github.com/davidleitw/fdem/blob/master/docs/results.md#compressed-variants
- Benchmark fdem: https://huggingface.co/datasets/davidleitw/fdem-benchmark
- Fuentes y licencias del benchmark: https://github.com/davidleitw/fdem/blob/master/benchmark/README.md#sources-and-licences
