# AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF

## Resumen

AnyuLabsCanary-KO es un ajuste fino en coreano del modelo base Qwen/Qwen4-35B-A3B, distribuido en formato GGUF por el laboratorio AnyuLabs. Se trata de un checkpoint experimental dentro de un canal de validación continua ("Canary") que la propia autora describe como inestable y no apto para producción; el modelo estable del proyecto es la edición Mainline (AnyuLabsEdition1.0). El objetivo del ajuste es mejorar la naturalidad del coreano en conversación de un solo turno, la consistencia de registro (formal/informal) y reducir la mezcla de caracteres chinos y cirílicos en las respuestas, manteniendo las capacidades de razonamiento, código y uso de herramientas del modelo base.

Arquitectura y tamaño: el modelo base es un transformer disperso (MoE) con 35.896.231.808 parámetros totales según los safetensors del repositorio, del que se activa una fracción por token (el sufijo A3B indica aproximadamente 3.000 millones de parámetros activos, aunque la cifra exacta no se detalla en la información disponible). El pipeline declarado es image-text-to-text, por lo que conserva capacidad multimodal mediante un proyector mmproj separado.

La relevancia de esta ficha es doble: por un lado documenta un caso de ajuste lingüístico sobre un MoE grande con cuantización calibrada por divergencia KL (KLC); por otro, sirve de advertencia sobre el uso de canales Canary, cuyos checkpoints cambian entre snapshots y pueden degradar la calidad de forma transitoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (sparse), base Qwen4-35B-A3B |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible (sufijo A3B sugiere ~3B activos, cifra exacta no publicada) |
| Longitud de contexto | 164K (mencionado en las limitaciones del autor); ejemplo de ejecución con `-c 32768` |
| Tipos de cuantizacion | GGUF: IQ3_S (KLC-Ultra), IQ2_XS (KLC-Ultra), PLE en IQ4_NL, mmproj en BF16 |
| Idiomas soportados | Coreano (ko) como idioma declarado; el base es multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con PLE y proyector multimodal separados |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos que activa solo una parte de sus 35.900 millones de parámetros por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. Una particularidad de esta arquitectura es el uso de Per-Layer Embeddings (PLE): una capa de embeddings externa de 10,7 GiB en IQ4_NL que debe descargarse aparte y que el autor recomienda offloadear a CPU (`-ot per_layer_token_embd.weight=CPU`) para ahorrar VRAM en GPUs discretas.

El post-entrenamiento aplicado por AnyuLabs es un ajuste específico en coreano orientado a naturalidad de estilo, conversación cotidiana, consistencia de registro (존댓말/반말) y explicación técnica en coreano. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La cuantización usa una calibración KLC (Kullback-Leibler Calibration) propia de AnyuLabs que prioriza mantener la precisión en las rutas de inferencia críticas. El entrenamiento y la validación se realizaron en hardware NVIDIA Blackwell.

## Capacidades

- Generación de texto conversacional en coreano, con mejora declarada de naturalidad en diálogos de un solo turno frente al base.
- Razonamiento con modo thinking conmutable: `--reasoning off` para uso general y `--reasoning on` con niveles `low`, `high` y `xhigh` para lógica, diseño de código y verificación matemática.
- Generación de código y explicaciones técnicas (etiqueta `coding` en el repositorio).
- Uso de herramientas y function calling (etiqueta `tool-use`).
- Capacidad multimodal de entrada imagen-texto mediante el proyector `mmproj` en BF16.
- Reducción de mezcla de caracteres chinos y cirílicos respecto al base, aunque persisten apariciones intermitentes de tokens en hanja.
- Contexto largo de hasta 164K tokens, con degradación observada en la parte final de ventanas muy extensas.

## Casos de uso

- Asistente conversacional en coreano para soporte de nivel 1: el ajuste mejora el registro y la naturalidad en respuestas de un solo turno, adecuado para FAQ y atención inicial, aunque conviene limitar la longitud de la conversación por la degradación a partir del turno 10.
- Generación de documentación técnica en coreano: el modelo produce explicaciones y código con formato Markdown; útil para borradores que luego revise una persona.
- Prototipado de agentes con tool calling: la etiqueta `tool-use` y el modo thinking permiten encadenar llamadas a funciones en entornos de prueba controlados.
- Análisis de imágenes con descripción en coreano: usando el proyector mmproj se pueden generar pies de foto, resúmenes de capturas o extracción de información de documentos escaneados.
- Evaluación comparativa de cuantizaciones: los dos pesos IQ3_S e IQ2_XS permiten medir la pérdida de calidad en hardware de 16-24 GB de VRAM antes de decidir el despliegue definitivo.
- Investigación sobre ajuste lingüístico de MoE: útil para estudiar cómo un post-entrenamiento en un idioma afecta a la mezcla de scripts y a la coherencia multi-turno.
- Despliegue local en estaciones de trabajo con llama.cpp: el formato GGUF con PLE offloadeable permite ejecutar el modelo en una sola GPU consumer de 24 GB con RAM suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: IQ3_S ocupa 17,2 GiB de pesos y requiere 24 GB o más de VRAM más 24 GB o más de RAM; IQ2_XS ocupa 13,2 GiB y encaja en 16-24 GB de VRAM con 24 GB o más de RAM. La capa PLE añade 10,7 GiB que se recomienda offloadear a CPU.
- Memoria unificada: 32 GB o más en total; el autor recomienda 36 GB o más para el estándar de validación con IQ3_S.
- GPUs recomendadas: no se especifican modelos concretos; el autor valida en arquitectura NVIDIA Blackwell. Por capacidad, una RTX 4090 (24 GB) puede ejecutar IQ3_S con PLE en CPU; una RTX 4080 o 4070 Ti (16 GB) queda limitada a IQ2_XS.
- Despliegue: llama.cpp con soporte de la opción `--ple` (llama-server). Las versiones antiguas de Ollama y LM Studio no cargan el modelo por no soportar PLE externo.
- Multimodal: añadir `--mmproj mmproj-Qwen4-35B-A3B-BF16.gguf` (861 MiB).
- Ajuste de memoria: `-c 8192` o `-ctk q8_0 -ctv q8_0` para reducir el KV cache en entornos de 16 GB.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AnyuLabsCanary-KO (este) | 35,9B totales (MoE) | 164K | Apache-2.0 | GGUF | Checkpoint experimental coreano, inestable entre snapshots |
| Qwen4-35B-A3B (base) | 35,9B totales (MoE) | no disponible | Apache-2.0 | safetensors / GGUF | Multilingüe, sin ajuste específico de coreano |
| AnyuLabsEdition1.0 (Mainline) | 35,9B totales (MoE) | no disponible | Apache-2.0 | BF16 y GGUF | Versión estable recomendada por el autor para producción |

No se dispone de datos de benchmarks que permitan comparar rendimiento numérico entre estas variantes.

## Limitaciones y advertencias

- Checkpoint Canary experimental: el autor advierte explícitamente de que la calidad puede variar entre snapshots y degradarse temporalmente; no debe usarse en producción.
- Repetición y pérdida de contexto en conversaciones de más de 10 turnos, y aumento intermitente de repeticiones en la parte final de contextos de 164K.
- Mezcla ocasional de tokens en hanja en respuestas de uno y varios turnos.
- En algunas consultas técnicas en coreano se generan respuestas con exceso de encabezados Markdown o se cortan por límite de longitud.
- Riesgo de alucinación y de código con defectos o vulnerabilidades; el autor declina toda responsabilidad sobre las salidas.
- Uso desaconsejado en entornos médicos, legales, financieros o de seguridad crítica y en sistemas autónomos sin supervisión humana.
- Requiere versiones recientes de llama.cpp; Ollama y LM Studio antiguos no son compatibles.
- Ajuste de muestreo específico: `presence_penalty = 0.0` (no aplicar el 1.5 recomendado para el base), temperatura 0,7 en modo normal y 1,0 en modo thinking.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF
- Discusiones del repositorio: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF/discussions
- Edición Mainline BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Edición Mainline GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- Canal Canary-JA-GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
