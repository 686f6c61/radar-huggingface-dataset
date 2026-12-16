# Luigi/Qwen3.5-0.8B-dinercall-ner-v2

## Resumen

Qwen3.5-0.8B-dinercall-ner-v2 es un ajuste fino (fine-tune) de Qwen/Qwen3.5-0.8B realizado por el usuario Luigi, especializado en extracción de entidades nombradas (NER) sobre transcripciones de buzón de voz para reservas de restaurante. El modelo resuelve una tarea muy concreta: extraer exactamente tres entidades (`num_people`, `reservation_date` y `phone_num`) a partir de mensajes de voz transcritos, siguiendo el contrato de prompt y el `StructuredOutputParser` de LangChain del proyecto `PESI/baho` sin modificar el pipeline.

El modelo se distribuye en tres artefactos: un checkpoint BF16 de referencia (1,75 GB, 488 tensores multimodales), un checkpoint QAT `Q4_0` repackado al mismo esquema de 488 tensores (1,75 GB) y un GGUF cuantizado `Q4_0` de 427 MB destinado a despliegue en Jetson Nano Gen1 (4 GB, `sm_53`). El autor reporta una métrica `joint3` de 0,9671 en BF16 y 0,9651 en `Q4_0` QAT sobre el conjunto `test_v2`, con 30/30 en un conjunto OOD sellado y 0,0 % de fallos de parseo.

Su relevancia radica en ser un ejemplo de ajuste fino orientado a producción sobre hardware muy restringido (408 MiB en una Jetson Nano), combinando cuantización consciente de cuantización (QAT) con un formato de salida estricto y verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), con módulo de visión (`model.visual.*`) y MTP; 488 tensores en total |
| Parametros totales | 0,8B (según el nombre del modelo base; no verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, `Q4_0` (QAT, STE), GGUF `Q4_0` |
| Idiomas soportados | zh (chino, con variante zh-TW en la tarea), en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 y QAT `Q4_0`), GGUF (`Q4_0`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer multimodal con torre de visión (`model.visual.*`) y cabezas MTP (multi-token prediction), según la estructura de 488 tensores descrita en la model card (320 tensores de lenguaje, 153 de visión y 15 de MTP). El ajuste fino se realizó sobre el dataset `Luigi/dinercall-ner-surface` para la tarea `PESI/baho` de NER sobre buzones de voz de reservas de restaurante.

El entrenamiento incluye una fase de QAT (quantization-aware training) con straight-through estimator (STE) para el formato `Q4_0`. El checkpoint QAT se repackó al mismo esquema de 488 tensores del checkpoint BF16: 284 tensores de lenguaje son bit-idénticos, 36 tensores pequeños (`A_log`/`norm`) se promovieron de BF16 a F32 sin cambiar valores, y los 168 tensores no lingüísticos (visión y MTP) se copiaron sin cambios del checkpoint BF16. El GGUF final contiene 320 tensores (151 en `Q4_0` y 169 en F32). El autor indica que se debe usar `enable_thinking=False` al aplicar la plantilla de chat de Qwen3.5, ya que las trazas de razonamiento rompen el contrato del parser.

## Capacidades

- Extracción de entidades nombradas (NER) restringida a tres campos: `num_people`, `reservation_date` y `phone_num`.
- Normalización de números de teléfono móvil taiwaneses: conversión dígito a dígito de numerales chinos (零/〇=0, 一/么=1, 二/兩=2, 三=3, 四=4, 五=5, 六=6, 七=7, 八=8, 九=9), eliminación de separadores (espacios, `-`, `,`, `.`) y validación estricta de 10 dígitos con prefijo `09`; cualquier otro formato devuelve cadena vacía.
- Extracción literal (verbatim) de superficies para `num_people` y `reservation_date`, sin colapsar a enteros ni reformatear.
- Generación de salida JSON en bloque cercado ```` ```json ```` compatible con el `StructuredOutputParser` de LangChain 0.3.
- Soporte multilingüe limitado a chino (incluida variante zh-TW) e inglés.
- Capacidad multimodal heredada del modelo base (torre de visión presente en los pesos), aunque la tarea ajustada es exclusivamente textual.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Atención al cliente telefónica automatizada: el modelo procesa la transcripción de un buzón de voz y devuelve un JSON con comensales, fecha y teléfono, listo para insertarse en un sistema de reservas sin post-procesado adicional.
- Integración en pipelines LangChain existentes: al respetar el contrato de prompt y el `StructuredOutputParser` de `PESI/baho`, puede sustituir al modelo anterior sin cambiar el código de la aplicación.
- Despliegue en dispositivos edge con recursos limitados: el GGUF `Q4_0` de 427 MB cabe en una Jetson Nano Gen1 de 4 GB (408 MiB en ejecución) mediante el motor PULSAR-ASM con CUDA `sm_53`, lo que permite ejecutar la extracción localmente sin conexión a la nube.
- Normalización de teléfonos en formularios de reserva: la lógica de conversión de numerales chinos a dígitos arábigos y la validación estricta de 10 dígitos con prefijo `09` reducen errores de entrada en sistemas de atención en Taiwán.
- Procesamiento por lotes de buzones de voz: al tener un formato de salida fijo y 0,0 % de fallos de parseo reportados, es adecuado para pipelines batch donde se requiere fiabilidad en la estructura de salida.
- Prototipado de asistentes de reserva multilingües zh/en: el modelo cubre ambos idiomas y puede servir como base para experimentos de extracción de entidades en dominios similares (hoteles, citas médicas) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | BF16 | QAT `Q4_0` |
|---|---|---|
| `joint3` en `test_v2` (métrica principal, normalización entera) | 0,9671 | 0,9651 |
| Conjunto OOD sellado (30 casos) | 30/30 | 30/30 |
| Tasa de fallos de parseo | 0,0 % | 0,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores corresponden exclusivamente a la tarea NER de reservas de restaurante evaluada a través del pipeline `PESI/baho`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 408 MiB en el GGUF `Q4_0` (según el autor), ejecutando en Jetson Nano Gen1 de 4 GB.
- GPU recomendadas: Jetson Nano Gen1 (`sm_53`, CUDA) para el artefacto GGUF con PULSAR-ASM; para el checkpoint BF16 se requiere hardware con al menos ~2 GB de VRAM (no confirmado en la información disponible).
- Cabe en GPU de consumo: sí, el GGUF `Q4_0` de 427 MB es apto para GPUs de gama baja y dispositivos embebidos; el BF16 de 1,75 GB cabe en GPUs de consumo con 4 GB o más.
- Opciones de despliegue: PULSAR-ASM (`baho-v2-jetson-nano`) para Jetson Nano; `transformers` para los checkpoints BF16 y QAT `Q4_0`; el GGUF es compatible con motores basados en llama.cpp (no confirmado explícitamente en la información disponible).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-dinercall-ner-v2 (este) | 0,8B | No disponible | `joint3` 0,9671 (BF16) / 0,9651 (Q4_0 QAT) | Apache 2.0 | Hugging Face |
| Gemma-3-270M v2 (`Luigi/gemma-3-270m-qat-dinercall-ner-v2`) | 270M | No disponible | No disponible en la información proporcionada | No disponible | Hugging Face |
| Gemma-3-270M-it v1 (`Luigi/gemma-3-270m-it-dinercall-ner`) | 270M | No disponible | No disponible en la información proporcionada | No disponible | Hugging Face |

Los dos modelos comparables son ajustes finos del mismo autor para la misma tarea `PESI/baho`, con un tamaño menor (270M frente a 0,8B). No se dispone de datos de rendimiento de esos modelos en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo está ajustado para una tarea y un contrato de prompt muy específicos; cambiar la plantilla de prompt o el parser puede degradar gravemente el rendimiento.
- Es obligatorio pasar `enable_thinking=False` en la plantilla de chat de Qwen3.5; las trazas de razonamiento rompen el contrato del `StructuredOutputParser`.
- La extracción de `phone_num` solo acepta móviles taiwaneses de 10 dígitos con prefijo `09`; teléfonos fijos, números de 9 u 11 dígitos y prefijos como `0800` se devuelven como cadena vacía, lo que puede ser una limitación si se necesita cubrir otros formatos.
- El modelo devuelve cadenas vacías `""` en lugar de `null` o claves omitidas para campos ausentes; los consumidores deben manejar este contrato.
- Riesgo de alucinación en la extracción literal de superficies: al copiar fragmentos verbatim, un error de transcripción en la entrada se propaga a la salida.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- El modelo está orientado a chino (zh-TW) e inglés; no se documenta soporte para otros idiomas.
- El recuento de parámetros (0,8B) no está verificado según la propia información de Hugging Face; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Luigi/Qwen3.5-0.8B-dinercall-ner-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/Luigi/dinercall-ner-surface
- Modelo hermano Gemma-3-270M v2: https://huggingface.co/Luigi/gemma-3-270m-qat-dinercall-ner-v2
- Modelo v1 Gemma-3-270M-it: https://huggingface.co/Luigi/gemma-3-270m-it-dinercall-ner
- Motor PULSAR-ASM (Jetson Nano): https://github.com/vieenrose/PULSAR-ASM
- Aplicación `PESI/baho`: alojada en Gitea (no se proporciona URL directa en la información disponible)
