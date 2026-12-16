# Luigi/gemma-3-270m-qat-dinercall-ner-v2

## Resumen

`Luigi/gemma-3-270m-qat-dinercall-ner-v2` es un ajuste fino (fine-tuning) del modelo `google/gemma-3-270m-qat-q4_0-unquantized` de Google, publicado por el usuario Luigi en Hugging Face. Está especializado en una tarea muy concreta de extracción de entidades nombradas (NER) sobre mensajes de buzón de voz de reservas de restaurante en chino tradicional (Taiwán): extraer exactamente tres campos (`num_people`, `reservation_date` y `phone_num`) siguiendo el contrato de prompt del proyecto `PESI/baho` y su `StructuredOutputParser` de LangChain.

El modelo tiene 268.098.176 parámetros (aproximadamente 270 millones) y se distribuye en dos formatos: un checkpoint BF16 fusionado para `transformers` (unos 536 MB) y un GGUF `Q8_0` completo de 285 MB pensado para desplegarse en una Jetson Nano Gen1 de 4 GB (`sm_53`) mediante el motor PULSAR-ASM. Su relevancia radica en que demuestra que un modelo de menos de 300 millones de parámetros, cuantizado a 8 bits, puede alcanzar un `joint3` de 0,9388 en el conjunto de test bloqueado y un 0 % de fallos de parseo, lo que lo convierte en una opción viable para inferencia en el borde (edge) con hardware muy limitado.

La ficha se basa únicamente en la información disponible en la model card y en los metadatos del Hub; no se han encontrado fuentes web adicionales relevantes (las búsquedas sobre "Luigi" devuelven resultados del personaje de videojuegos, no del autor del modelo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`gemma3_text`), base Gemma 3 270M con QAT |
| Parametros totales | 268.098.176 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint fusionado) y `Q8_0` completo (GGUF PULSAR-ASM: 127 tensores `Q8_0` + 109 `F32`) |
| Idiomas soportados | Chino (zh, con foco en zh-TW) e inglés (en) |
| Licencia | Gemma (términos de licencia de Google Gemma) |
| Formato de pesos | `safetensors` (BF16, 236 tensores) y GGUF (`pulsar-gguf/gemma3_v2_q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-270m-qat-q4_0-unquantized`, un Gemma 3 de 270 millones de parámetros entrenado con cuantización consciente del entrenamiento (QAT). Sobre esa base se realizó un ajuste fino supervisado (fase 2a, época 3) usando el dataset `Luigi/dinercall-ner-surface`, orientado a la extracción de entidades de reservas de restaurante. El checkpoint resultante se fusionó a BF16 (236 tensores) y de ahí se derivó el GGUF `Q8_0` completo, en el que los 126 tensores lineales y el embedding/head atado se almacenan en `Q8_0` y el resto en `F32`.

La model card indica explícitamente que no se ofrece una variante `Q4_0`: la cuantización post-entrenamiento a `Q4_0` colapsa el rendimiento (`joint3` de 0,5700 en validación), por lo que la opción sin pérdida es el `Q8_0` completo a 272 MiB. El ajuste se realizó y evaluó a través del pipeline sin modificar de `PESI/baho` (`BahoNER` en `app/ner.py` + `baho/config.yaml`), usando `StructuredOutputParser` de LangChain 0.3. No se detallan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto con salida JSON estructurada de una sola línea (sin bloque de código Markdown).
- Extracción de entidades nombradas (NER) para reservas de restaurante: `num_people` (span superficial literal, p. ej. `兩大一小`, `十三位`, `5位`, `4 adults and 2 kids`), `reservation_date` (span literal de fecha/hora) y `phone_num` (solo móviles taiwaneses de 10 dígitos que empiezan por `09`).
- Normalización de números chinos a arábigos dígito a dígito para teléfonos (零/〇=0, 一/么=1, 二/兩=2, …, 九=9), eliminando espacios, guiones, comas y puntos.
- Manejo de entradas mixtas chino-inglés y de números chinos mezclados con arábigos en el mismo enunciado.
- Cumplimiento estricto del contrato de prompt de `PESI/baho`: devuelve cadenas vacías `""` para campos ausentes o inválidos, nunca `null` ni claves omitidas.
- Capacidad multilingüe limitada a zh (zh-TW) y en.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Extracción de entidades en buzones de voz de reservas de restaurante: el modelo recibe la transcripción del mensaje y devuelve un JSON con los tres campos requeridos, integrándose directamente en el pipeline `PESI/baho` con `StructuredOutputParser` para alimentar el sistema de reservas.
- Despliegue en dispositivos de borde con hardware muy limitado: el GGUF `Q8_0` de 272 MiB cabe en una Jetson Nano Gen1 de 4 GB (`sm_53`) mediante PULSAR-ASM, permitiendo inferencia local sin conexión a la nube.
- Normalización de teléfonos con números chinos mezclados: convierte expresiones como `0九二八 三1五 七七4` en `0928315774`, descartando números de línea fija (`02-…`), de 9 u 11 dígitos o `0800` al devolver `""`.
- Clasificación y filtrado de mensajes inválidos: al devolver `""` en campos ausentes o no conformes, el sistema puede detectar automáticamente mensajes incompletos o no reservables sin lógica adicional.
- Procesamiento por lotes de transcripciones: al ser un modelo de 270 M con salida JSON determinista (0 % de fallos de parseo en test), es adecuado para procesar grandes volúmenes de mensajes en pipelines de CI o ETL.
- Integración como componente de un asistente conversacional multi-turno: el prompt admite `chat_history` con el mensaje de usuario, por lo que puede encadenarse en un flujo de atención al cliente que extraiga los datos de reserva antes de confirmar.
- Validación y pruebas de regresión de pipelines NER: sirve como referencia ligera para comparar el comportamiento de modelos mayores (el propio autor publica un hermano `Qwen3.5-0.8B-dinercall-ner-v2` con licencia Apache 2.0).

## Benchmarks y rendimiento

Los datos disponibles en la model card son los siguientes (conjunto `test_v2` bloqueado y conjunto OOD sellado):

| Metrica | BF16 | Full `Q8_0` |
|---|---|---|
| `joint3` en `test_v2` (gated) | 0,9388 | 0,9388 (idéntico) |
| OOD sellado (aciertos) | No disponible | 22/30 |
| Fallos de parseo | 0,0 % | 0,0 % |
| `joint3` con `Q4_0` PTQ (referencia) | 0,5700 (val) | — |

El `joint3` se define como la métrica principal normalizada a enteros (`norm_num_people_fixed` ∧ fecha exacta ∧ `norm_phone`); la exactitud superficial se reporta aparte. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 272 MiB para el GGUF `Q8_0`; unos 536 MB para el checkpoint BF16 en `transformers` (más overhead de activaciones y KV cache).
- GPU recomendadas: Jetson Nano Gen1 de 4 GB (`sm_53`, CUDA) es el objetivo declarado del GGUF PULSAR-ASM; cualquier GPU consumer moderna (RTX 4090, etc.) puede ejecutarlo con holgura.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1 GB de VRAM; también en CPU.
- Opciones de despliegue: PULSAR-ASM (`baho-v2-jetson-nano`) para Jetson Nano; `transformers` para el checkpoint BF16; GGUF compatible con motores tipo llama.cpp/Ollama (el repo incluye el GGUF `Q8_0`); endpoints compatibles con text-generation-inference según los tags del Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Luigi/gemma-3-270m-qat-dinercall-ner-v2` | 268 M | No disponible | `joint3` 0,9388 en `test_v2`; 22/30 OOD | Gemma | Hugging Face (BF16 + GGUF `Q8_0`) |
| `Luigi/Qwen3.5-0.8B-dinercall-ner-v2` | ~0,8 B (según nombre) | No disponible | No disponible | Apache 2.0 | Hugging Face (modelo hermano del mismo autor) |
| `Luigi/gemma-3-270m-it-dinercall-ner` (v1) | 270 M | No disponible | No disponible | Gemma | Hugging Face (versión anterior) |
| `google/gemma-3-270m-qat-q4_0-unquantized` (base) | 268 M | No disponible | No disponible | Gemma | Hugging Face (modelo base) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento se limita al modelo descrito.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en la tarea NER de reservas de restaurante con el contrato de prompt de `PESI/baho`; fuera de ese dominio o de ese formato de prompt su comportamiento no está garantizado.
- Idiomas limitados a chino (zh-TW) e inglés; no se documenta soporte para otros idiomas.
- Riesgo de alucinación en la extracción de spans: aunque el `joint3` es alto, el conjunto OOD sellado solo acierta 22/30, lo que indica errores en entradas fuera de distribución (por ejemplo, el ejemplo `ood_02` muestra una permutación de dígitos en el teléfono en BF16).
- La cuantización `Q4_0` post-entrenamiento degrada gravemente el rendimiento (`joint3` 0,5700); no debe usarse esa configuración en producción.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia de Google Gemma, que incluyen condiciones y restricciones de uso aceptable.
- La longitud de contexto no está documentada, lo que limita el diseño de pipelines con transcripciones largas.
- El modelo no gestiona `null` ni claves omitidas: cualquier integración debe respetar el contrato de cadenas vacías `""`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente del rendimiento declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Luigi/gemma-3-270m-qat-dinercall-ner-v2
- Modelo base: https://huggingface.co/google/gemma-3-270m-qat-q4_0-unquantized
- Dataset: https://huggingface.co/datasets/Luigi/dinercall-ner-surface
- Modelo hermano (Qwen3.5-0.8B v2): https://huggingface.co/Luigi/Qwen3.5-0.8B-dinercall-ner-v2
- Modelo v1: https://huggingface.co/Luigi/gemma-3-270m-it-dinercall-ner
- Motor PULSAR-ASM: https://github.com/vieenrose/PULSAR-ASM
- Aplicación `PESI/baho`: repositorio Gitea (sin URL directa en la información disponible)
