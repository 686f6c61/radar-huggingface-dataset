# Luigi/gemma-3-270m-qat-dinercall-ner-v2

## Resumen

`Luigi/gemma-3-270m-qat-dinercall-ner-v2` es un ajuste fino (fine-tuning) del modelo `google/gemma-3-270m-qat-q4_0-unquantized` de Google, especializado en una tarea muy concreta de extracción de entidades nombradas (NER) sobre mensajes de voz de reservas de restaurante en el marco del proyecto `PESI/baho`. El modelo extrae exactamente tres entidades: `num_people` (superficie literal en chino, como `兩大一小` o `十三位`), `reservation_date` y `phone_num` (un móvil taiwanés estricto de 10 dígitos con formato `09XXXXXXXX`, o cadena vacía si no aparece). El autor es el usuario de Hugging Face "Luigi", y el modelo se publica bajo licencia Gemma.

El interés principal de esta ficha no es el modelo en sí —un transformer de 268 millones de parámetros derivado de Gemma 3— sino el despliegue extremo al que está orientado: ejecutarse en una Jetson Nano Gen1 de 4 GB (`sm_53`) sin Python, mediante binarios autocontenidos `pulsarfile/` con el motor PULSAR-ASM en C99 y un GGUF `Q8_0` mapeado en memoria. El autor reporta un `joint3` de 0,9388 en el conjunto `test_v2` (idéntico en BF16 y en `Q8_0`) y 23/30 (0,7667) en un conjunto OOD sellado, con 0 % de fallos de parseo y un consumo de memoria pico de unos 382 MiB en la Nano.

Se trata, por tanto, de un caso de estudio de cuantización consciente de cuantización (QAT), destilación de tarea y despliegue en el borde (edge) para un pipeline de `StructuredOutputParser` con prompt fijo de 713 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`gemma3_text`), derivado de Gemma 3 270M con QAT |
| Parametros totales | 268.098.176 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens por defecto en el servidor PULSAR-ASM (`--ctx 2048`); el prompt fijo de Baho ocupa 713 tokens |
| Tipos de cuantizacion | BF16 (checkpoint raíz), `Q8_0` GGUF (127 tensores `Q8_0` + 109 `F32`), base QAT `q4_0` |
| Idiomas soportados | Chino (variante taiwanesa, `zh-tw`) e ingles |
| Licencia | Gemma (licencia de Google para modelos Gemma) |
| Formato de pesos | `safetensors` (checkpoint BF16 fusionado, 236 tensores) y GGUF (`pulsar-gguf/gemma3_v2_q8_0.gguf`) |
| Modelo base | `google/gemma-3-270m-qat-q4_0-unquantized` |
| Dataset de ajuste | `Luigi/dinercall-ner-surface` |
| Tamano del repositorio | 1,8 GB |
| Libreria / pipeline | `transformers`, `text-generation`, compatible con `text-generation-inference` y endpoints |
| Descargas / likes | 946 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-15 / 2026-12-16 |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-270m-qat-q4_0-unquantized`, un transformer decoder-only de Gemma 3 de 270 millones de parámetros entrenado por Google con cuantización consciente de cuantización (QAT) a `q4_0`. Sobre esa base, el autor ha realizado un ajuste fino en tres épocas (se menciona "Phase 2a ep3") y ha fusionado los pesos en BF16, produciendo un checkpoint de 236 tensores y 536.223.056 bytes en la raíz del repositorio.

El ajuste se ha hecho sobre el dataset `Luigi/dinercall-ner-surface`, orientado a la tarea de NER de mensajes de voz de reserva de restaurante del proyecto `PESI/baho`. La tarea exige extraer tres entidades con restricciones de formato estrictas: `num_people` como superficie literal en chino (por ejemplo `兩大一小`, `十三位`, `5位`), `reservation_date` y `phone_num` validado como móvil taiwanés de 10 dígitos (`09XXXXXXXX`) o cadena vacía. El modelo se integra en el pipeline sin modificar el prompt de `PESI/baho` ni el `StructuredOutputParser`.

La innovación técnica destacable no está en la arquitectura sino en el empaquetado y el motor de inferencia: el GGUF `Q8_0` se incrusta en binarios `pulsarfile/` (estilo llamafile) con payloads `PBUNDLE1` alineados a 4096 bytes, un tokenizador Gemma 3 exacto en tablas C compactas, un snapshot de prefijo de prompt precalentado de 713 tokens compartido por las dos ranuras de caché, y en aarch64 un motor CUDA latente (`memfd_create` + `execveat`) que solo se activa con `--backend cuda`. El autor reporta paridad de tokenizador de 1550/1550 IDs exactos frente a `pure_tokenizer.py` y paridad greedy de 10/10 en el motor.

## Capacidades

- Generación de texto condicionada a un prompt fijo de extracción de entidades (NER) en el dominio de reservas de restaurante.
- Extracción estructurada de tres campos: `num_people`, `reservation_date` y `phone_num`.
- Validación estricta de formato para `phone_num` (móvil taiwanés `09XXXXXXXX` o cadena vacía).
- Manejo de superficies literales en chino tradicional para el número de comensales (`兩大一小`, `十三位`, `5位`).
- Integración con `StructuredOutputParser` de `PESI/baho` sin cambios en el pipeline.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo está especializado en una única tarea de extracción.
- Capacidades multilingües: chino (taiwanés) e inglés según los metadatos; el uso efectivo está restringido al dominio de la tarea.
- Modo de razonamiento o "thinking mode": no disponible.
- Capacidades de visión o audio: no disponibles (es un modelo de texto).
- Despliegue sin Python mediante binarios `pulsarfile/` con servidor HTTP/1.1 compatible con OpenAI.

## Casos de uso

- Extracción de entidades en mensajes de voz de reserva de restaurante: el modelo recibe el prompt fijo de `PESI/baho` (713 tokens) y devuelve un JSON con `num_people`, `reservation_date` y `phone_num`. Es adecuado porque el ajuste se ha hecho específicamente sobre ese prompt y ese `StructuredOutputParser`, con 0 % de fallos de parseo reportados.
- Despliegue en Jetson Nano Gen1 de 4 GB: el binario `pulsar-baho-gemma3-linux-aarch64-nano` (329,5 MiB) se ejecuta en modo CPU con 2 hilos y un pico de memoria de 382 MiB, lo que permite procesar reservas en el propio dispositivo sin depender de la nube.
- Servicio HTTP local compatible con OpenAI: el binario expone un servidor HTTP/1.1 en `127.0.0.1:18082` con el modelo `baho-gemma3-270m-v2-q8_0`, lo que permite integrarlo como drop-in en aplicaciones existentes que hablen el protocolo de OpenAI.
- Procesamiento por lotes en x86_64: el binario `pulsar-baho-gemma3-linux-x86_64-avx2` (330,1 MiB, estático) procesa el mismo conjunto de 30 filas OOD con una latencia p50 de 1,083 s y p95 de 1,389 s, adecuado para backends de extracción en servidores sin GPU.
- Filtrado y validación de teléfonos en un CRM de reservas: el modelo devuelve `""` cuando no hay un móvil taiwanés válido, lo que permite descartar o marcar registros incompletos antes de insertarlos en base de datos.
- Pruebas de regresión de pipelines NER: el autor publica el conjunto OOD sellado de 30 filas y las métricas `joint3` y `joint3_surface`, lo que permite usar el modelo como referencia en tests de integración de la aplicación `PESI/baho`.
- Evaluación de cuantización QAT en el borde: al reportar métricas idénticas en BF16 y en `Q8_0`, el modelo sirve como caso de estudio para medir la pérdida de calidad de la cuantización en tareas de extracción estructurada.

## Benchmarks y rendimiento

| Conjunto / modo | joint3 (int) | joint3_surface | parse_fail | p50 / p95 en caliente | boot ready_in | VmHWM |
|---|---:|---:|---:|---|---:|---:|
| `test_v2` (BF16 y `Q8_0`, según el autor) | 0,9388 | no disponible | 0,0 % | no disponible | no disponible | no disponible |
| OOD sellado 30 filas — Jetson Nano aarch64 CPU, 2 hilos | 23/30 = 0,7667 | 18/30 = 0,6000 | 0/30 | 11,90 s / 14,81 s | 0,395 s | 382 MiB |
| OOD sellado 30 filas — Jetson Nano aarch64, `--backend cuda` | 3/3 extracciones válidas (frío 19,9 s, captura 19,1 s, caliente 4,5 s) | no disponible | 0 | no disponible | 0,377 s | no disponible |
| OOD sellado 30 filas — x86_64 AVX2 CPU, 2 hilos | 23/30 = 0,7667 | 18/30 = 0,6000 | 0/30 | 1,083 s / 1,389 s | 0,098 s | 384 MiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores son específicas de la tarea `dinercall-ner` y del pipeline `PESI/baho`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el GGUF `Q8_0` ocupa aproximadamente 272 MiB según el autor ("at 272 MiB on a Nano"), y el binario completo pesa 329,5 MiB (aarch64) o 330,1 MiB (x86_64).
- Memoria RAM pico: 382 MiB en Jetson Nano aarch64 (CPU, 2 hilos) y 384 MiB en x86_64 AVX2 (CPU, 2 hilos). Frente a la arquitectura Python (`openai_server.py` 317.848 kB + motor 371.692 kB = 689,7 MB), el autor reporta un ahorro de aproximadamente el 45 %.
- GPU recomendadas: no se especifican GPU de datacenter; el binario aarch64 incluye un motor CUDA latente para Jetson Nano (`sm_53`) que se activa manualmente con `--backend cuda`. Para x86_64 el binario publicado es solo CPU con AVX2/FMA (x86-64-v3).
- Cabe en GPU de consumo: no hay datos sobre RTX 4090 u otras GPU de consumo en la información proporcionada; el enfoque declarado es CPU en Jetson Nano y x86_64.
- Opciones de despliegue: binarios `pulsarfile/` autocontenidos (servidor HTTP/1.1 compatible con OpenAI, sin Python), `transformers` con el checkpoint BF16, GGUF `pulsar-gguf/gemma3_v2_q8_0.gguf` para `llama.cpp`. Se mencionan `llamacpp` y `cpu` en los tags. No se mencionan vLLM, Ollama ni TGI, aunque el tag `text-generation-inference` está presente en los metadatos.
- Latencia y throughput: en Jetson Nano aarch64 CPU, p50 de 11,90 s y p95 de 14,81 s en caliente sobre el OOD de 30 filas; en x86_64 AVX2 CPU, p50 de 1,083 s y p95 de 1,389 s. Tiempo de arranque hasta listo: 0,395 s en Nano y 0,098 s en x86_64. Con `--backend cuda` en Nano: 19,9 s en frío, 19,1 s de captura y 4,5 s en caliente para 3 extracciones. Aciertos de caché de prefijo: 30/30 (21.390 tokens) en ambos modos CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Luigi/gemma-3-270m-qat-dinercall-ner-v2` | 268 M | 2048 (servidor PULSAR-ASM) | `test_v2` joint3 0,9388; OOD 23/30; parse_fail 0 % | Gemma | Hugging Face, binarios `pulsarfile/` para aarch64 y x86_64 |
| `Luigi/Qwen3.5-0.8B-dinercall-ner-v2` | 0,8 B (según el nombre) | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo hermano citado por el autor) |
| `Luigi/gemma-3-270m-it-dinercall-ner` (v1) | 270 M | no disponible | no disponible | Gemma | Hugging Face (versión anterior citada por el autor) |
| `google/gemma-3-270m-qat-q4_0-unquantized` | 270 M | no disponible | no es un modelo ajustado a la tarea | Gemma | Hugging Face (modelo base) |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada; la única comparación cuantitativa explícita del autor es que el modelo es "the smallest model here" con 272 MiB en una Nano, frente al hermano Qwen3.5-0.8B v2.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (NER de reservas de restaurante con el prompt fijo de `PESI/baho`); no es un modelo de propósito general y su uso fuera de ese pipeline no está validado.
- La ventana de contexto por defecto del servidor PULSAR-ASM es de 2048 tokens, y el prompt fijo de Baho ya consume 713; los mensajes muy largos pueden truncarse.
- Los idiomas efectivos son chino taiwanés e inglés; el rendimiento en otros idiomas o variantes del chino no está documentado.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de cumplimiento (política de uso prohibido de Google); es necesario revisar los términos antes de un despliegue en producción.
- El rendimiento en OOD (23/30 = 0,7667 en `joint3` y 18/30 = 0,6000 en `joint3_surface`) es notablemente inferior al de `test_v2` (0,9388), lo que indica riesgo de degradación ante entradas fuera de distribución.
- El modelo puede alucinar entidades o devolver formatos no esperados; el autor reporta 0 % de fallos de parseo en sus pruebas, pero no hay garantía fuera del conjunto evaluado.
- El binario x86_64 publicado es solo CPU con AVX2/FMA; no hay soporte CUDA para x86_64 en la información disponible.
- El motor CUDA en Jetson Nano está latente y solo se activa manualmente con `--backend cuda`; en modo CPU el uso de GPU es del 0 % (`GR3D_FREQ 0%`).
- El modelo base es QAT `q4_0` y el checkpoint publicado está fusionado en BF16; el GGUF `Q8_0` mezcla 127 tensores `Q8_0` y 109 `F32`, lo que puede afectar a la reproducibilidad exacta frente a otras rutas de cuantización.
- No hay información sobre sesgos demográficos, culturales o lingüísticos del modelo; al estar ajustado sobre un dataset pequeño y de dominio específico, el riesgo de sesgo de dominio es alto.
- El repositorio tiene 0 likes y 946 descargas en el momento de la consulta; el soporte de la comunidad es limitado.
- El proyecto `PESI/baho` y el motor PULSAR-ASM se alojan en un Gitea privado o corporativo (`primesw.pesi.com.tw`), lo que puede dificultar la reproducibilidad externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Luigi/gemma-3-270m-qat-dinercall-ner-v2
- Modelo base: https://huggingface.co/google/gemma-3-270m-qat-q4_0-unquantized
- Dataset de ajuste: https://huggingface.co/datasets/Luigi/dinercall-ner-surface
- Modelo hermano (Qwen3.5-0.8B v2): https://huggingface.co/Luigi/Qwen3.5-0.8B-dinercall-ner-v2
- Modelo v1: https://huggingface.co/Luigi/gemma-3-270m-it-dinercall-ner
- Motor PULSAR-ASM: https://github.com/vieenrose/PULSAR-ASM
- Release `v2.0-pulsar-baho` (Gitea): https://primesw.pesi.com.tw:6152/gitea/PESI/baho-ner-ft/releases/tag/v2.0-pulsar-baho
- Binario aarch64 (Jetson Nano): https://huggingface.co/Luigi/gemma-3-270m-qat-dinercall-ner-v2/resolve/main/pulsarfile/pulsar-baho-gemma3-linux-aarch64-nano
- Binario x86_64 AVX2: https://huggingface.co/Luigi/gemma-3-270m-qat-dinercall-ner-v2/resolve/main/pulsarfile/pulsar-baho-gemma3-linux-x86_64-avx2
- Aplicación `PESI/baho`: repositorio Gitea citado por el autor (no se proporciona URL pública directa)
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo; las búsquedas devuelven páginas sobre el personaje de videojuegos "Luigi", sin relación con este modelo.
