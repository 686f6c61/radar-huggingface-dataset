# jiminaa/Muse-Glimmer-30B-PII-GGUF

## Resumen

Muse Glimmer 30B PII es una adaptación especializada del modelo base Muse Glimmer 30B de Meta, orientada exclusivamente a la desidentificación de información personal identificable (PII) en transcripciones de conversaciones. El autor jiminaa ha fusionado un LoRA de redacción sobre los pesos BF16 del modelo base y ha publicado el resultado en formato GGUF cuantizado a Q4_K_M, pensado para su uso en LM Studio y llama.cpp. La tarea concreta es sustituir cada palabra que constituya PII por el token `[REDACTED]`, dejando intacto el resto del texto.

El modelo conserva la arquitectura del base (transformer denso de aproximadamente 27.850 millones de parámetros, según los safetensors del repositorio) pero descarta el codificador de imagen, por lo que es estrictamente texto. La relevancia actual reside en que ofrece un pipeline de redacción ejecutable en hardware de consumo: con un contexto de 16.384 tokens y unos 15,8 GiB de memoria en descarga completa a GPU, cubre casos de anonimización de transcripciones sin depender de servicios en la nube.

La licencia es Apache 2.0, aunque el uso queda también sujeto a la política de uso del modelo base de Meta. El repositorio tiene 376 descargas y no dispone de datos declarados de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Muse Glimmer 30B de Meta); codificador de imagen eliminado |
| Parametros totales | 27.854.794.240 (27,85 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (probado en LM Studio 0.4.26) |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0, sujeta además a la Muse Glimmer Usage Policy |
| Formato de pesos | GGUF (archivo `muse-glimmer-30b-pii-merged-Q4_K_M.gguf`, 16,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de Muse Glimmer 30B de Meta en revisión `1297fd7dfeac4598948a5d15886968435c81c2b7`. Sobre los pesos BF16 se aplicó un LoRA de redacción de PII (publicado aparte como `jiminaa/Muse-Glimmer-30B-PII-LoRA`) que afecta a 416 pesos objetivo. La fusión se realizó en float32 con la fórmula `W + (32 / 8) · (B @ A)`, es decir, con un escalado alfa/r de 4. Posteriormente se convirtió a GGUF BF16 mediante `convert_hf_to_gguf.py` de llama.cpp (commit `94be107ac2f2069d8751950487fa7c117242111f`) y se cuantizó con `llama-quantize` a Q4_K_M.

No se detallan en la información disponible el número de tokens de entrenamiento del LoRA, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El único dato de entrenamiento explícito es el uso de una instrucción de sistema que termina con la línea `Reasoning strength: low.`, coherente con el modo de razonamiento bajo del modelo base. El proceso de fusión y cuantización está documentado paso a paso, lo que facilita la reproducibilidad.

## Capacidades

- Redacción de PII en transcripciones: sustituye cada palabra de información personal identificable por `[REDACTED]` y preserva el resto del texto sin alteraciones.
- Generación de texto conversacional (pipeline `text-generation`, marcado como `conversational`).
- Modo de razonamiento configurable mediante la instrucción de sistema; la evaluación publicada usa `Reasoning strength: low`.
- Ejecución local en LM Studio y llama.cpp gracias al formato GGUF.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- Procesamiento exclusivamente de texto: no incluye el codificador de imagen del modelo base.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso ni soporte multilingüe explícito.

## Casos de uso

- Anonimización de transcripciones de atención al cliente: el modelo recibe cada fragmento como `Text to edit: <transcript chunk>` y devuelve el texto con nombres, direcciones y otros identificadores sustituidos por `[REDACTED]`, con un contexto de 16.384 tokens que permite procesar conversaciones largas por bloques.
- Cumplimiento de RGPD en pipelines internos: se puede integrar como paso previo al almacenamiento o análisis de logs conversacionales, reduciendo la exposición de datos personales antes de que lleguen a sistemas de analítica.
- Preparación de datasets para entrenamiento: redactar corpus de diálogos antes de su publicación o uso en fine-tuning, manteniendo la estructura lingüística intacta al sustituir solo las palabras identificativas.
- Despliegue en estación de trabajo con GPU de consumo: al caber en unos 15,8 GiB con descarga completa a GPU, es viable en equipos con 24 GB de VRAM (por ejemplo, RTX 4090) sin infraestructura en la nube.
- Auditoría de conversaciones sanitarias o legales: redactar transcripciones sensibles antes de compartirlas con revisores externos, conservando el contenido clínico o jurídico no identificativo.
- Prototipado rápido en LM Studio: el autor documenta el flujo exacto (mensaje de sistema con la instrucción de redacción y `Reasoning strength: low.`, mensaje de usuario con `Text to edit:`), lo que permite validar el comportamiento en minutos.
- Preprocesado en pipelines de CI/CD o ETL: al ser un GGUF ejecutable con llama.cpp, puede envolverse en un servicio batch para redactar grandes volúmenes de transcripciones antes de su indexación.

## Benchmarks y rendimiento

Evaluación a nivel de palabra contra redacción humana sobre 8 transcripciones sintéticas reservadas (2.792 palabras), con el mismo prompt y pipeline en todas las ejecuciones:

| Modelo | Precision | Recall | Cohen's kappa |
|---|---|---|---|
| Base, reasoning low (BF16) | 0,949 | 0,904 | 0,924 |
| Fine-tuned, reasoning low (BF16, sin cuantizar) | 0,976 | 0,964 | 0,969 |
| Este GGUF (Q4_K_M, LM Studio), reasoning low | 0,953 | 0,976 | 0,963 |

El propio autor advierte que el conjunto de evaluación es pequeño y que los números deben interpretarse como comparación entre estas ejecuciones, no como garantía de precisión general. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 15,8 GiB con descarga completa a GPU en LM Studio 0.4.26 (dato del autor para el archivo Q4_K_M de 16,9 GB).
- GPU recomendadas: RTX 4090 (24 GB) o superiores para descarga completa; A100 y H100 sobradas para este tamaño. En GPUs de 16 GB no cabe con descarga total y requeriría offload parcial a CPU.
- Cabe en GPU de consumo: sí, en modelos con 24 GB de VRAM o más (RTX 3090, RTX 4090, RTX 5090).
- Opciones de despliegue: LM Studio (probado por el autor), llama.cpp; el formato GGUF es compatible con otros runners basados en llama.cpp.
- Contexto de ejecución: 16.384 tokens probados; el consumo de memoria indicado corresponde a esa configuración.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Muse Glimmer 30B PII (este) | 27,85 mil M | 16.384 | Redacción de PII vía LoRA fusionado | Apache 2.0 + Usage Policy | GGUF Q4_K_M |
| Muse Glimmer 30B base (Meta) | 27,85 mil M | No disponible | Modelo generalista multimodal | Apache 2.0 + Usage Policy | BF16 (safetensors) |
| Muse Glimmer 30B PII LoRA (sin fusionar) | 27,85 mil M (base) + adaptador | No disponible | Adaptador LoRA de redacción | Apache 2.0 | LoRA (safetensors) |

No se dispone de datos sobre otros modelos especializados en redacción de PII comparables en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluación es reducido (8 transcripciones sintéticas, 2.792 palabras); las métricas no constituyen una garantía de precisión en dominios reales.
- El autor recomienda revisar siempre la salida redactada antes de compartirla; la redacción automática puede dejar pasar PII (recall de 0,976 implica falsos negativos).
- La cuantización Q4_K_M introduce una ligera degradación frente al modelo fine-tuned en BF16 (kappa 0,963 frente a 0,969; precision 0,953 frente a 0,976).
- Solo se publica el archivo Q4_K_M; no hay otras cuantizaciones en el repositorio.
- Modelo exclusivamente de texto: no procesa imágenes aunque el base sí incluya codificador visual.
- No se declaran idiomas soportados; el comportamiento en idiomas distintos del inglés no está documentado.
- Licencia Apache 2.0 con la condición adicional de cumplir la Muse Glimmer Usage Policy de Meta, incluida en el repositorio como `USAGE_POLICY.md`.
- El prompt debe respetar el formato de entrenamiento (instrucción de sistema terminada en `Reasoning strength: low.` y mensaje de usuario `Text to edit: ...`); desviarse de él puede degradar el rendimiento.
- Riesgo de alucinación inherente a los modelos generativos: podría alterar texto no identificativo o redactar de más en casos ambiguos.
- No se documentan sesgos específicos del fine-tuning ni evaluaciones de robustez frente a adversarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jiminaa/Muse-Glimmer-30B-PII-GGUF
- LoRA de redacción de PII: https://huggingface.co/jiminaa/Muse-Glimmer-30B-PII-LoRA
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- llama.cpp (conversión y cuantización): https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
