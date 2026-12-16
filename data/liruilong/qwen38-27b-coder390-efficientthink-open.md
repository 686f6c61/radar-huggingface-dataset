# liruilong/qwen38-27b-coder390-efficientthink-open

## Resumen

Qwen3.8-27B-Coder390-EfficientThink-open es un modelo de lenguaje y visión de tipo image-text-to-text publicado por el usuario de Hugging Face liruilong, derivado por abliteration (eliminación de direcciones de rechazo) del modelo nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2, a su vez basado en la arquitectura Qwen3_5ForConditionalGeneration. Se trata de un modelo de 64 capas y dimensión oculta 5120, con una ventana de contexto nativa de 262.144 tokens y pesos en BF16 sin cuantizar (unos 51,75 GiB en tres ficheros safetensors, uno de ellos dedicado a MTP para decodificación especulativa).

El modelo está orientado a tareas de programación y agentes, con soporte declarado de tool calling, modo de razonamiento (etiquetas think) y capacidades de visión-lenguaje, aunque la cadena multimodal no ha sido verificada por el autor. Su relevancia actual es limitada pero específica: es un ejemplo de publicación comunitaria de pesos abliterated en BF16 para investigación de alineamiento y red teaming, con licencia Apache-2.0 y sin evaluación independiente de tasas de rechazo ni de calidad.

No es un lanzamiento oficial de Qwen ni del autor del modelo base; el propio repositorio advierte de que la alineación de seguridad ha sido significativamente debilitada y de que su uso debe restringirse a investigación autorizada y experimentación offline.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal texto + visión) |
| Parámetros totales | No disponible (el recuento del Hub está sin verificar; el tamaño de pesos es de 55.563.008.504 B en BF16) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos (32.768 verificados en despliegue) |
| Tipos de cuantización | No disponible (solo se publican pesos BF16 sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2 shards principales + mtp-bf16.safetensors) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer de 64 capas con dimensión oculta 5120 y vocabulario declarado de 248.320 entradas en config (248.044 verificadas en el tokenizer). Incluye un codificador visual y preprocesadores de imagen y vídeo, aunque el pipeline multimodal no ha sido validado en el entorno del autor. Incorpora pesos MTP (multi-token prediction) en un fichero separado, mtp-bf16.safetensors, pensados para decodificación especulativa y referenciados por el índice de safetensors.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El proceso conocido es únicamente el de abliteration aplicado por huihui-ai sobre el modelo base: según la model card, se ablacionan las capas 2 a 52 para eliminar direcciones de rechazo. Los pesos publicados son un volcado directo (hardlink) de los pesos abliterated en BF16, sin cuantización, destilación ni reescritura posterior. El repositorio declara 1.199 entradas en el weight_map, 3 de 3 shards presentes y coincidencia exacta entre los bytes declarados y los reales (55.562.855.904 B).

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento controlable mediante la opción enable_thinking del chat template (etiquetas think).
- Generación y edición de código, con orientación explícita a tareas de programación (tags coding y agent).
- Soporte de tool calling y function calling, con parser qwen3_xml en vLLM y opción enable-auto-tool-choice.
- Capacidades de agente y razonamiento multi-paso, según los tags del repositorio.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Capacidades de visión-lenguaje declaradas en el pipeline image-text-to-text, pero no verificadas en el despliegue del autor.
- Decodificación especulativa mediante pesos MTP incluidos en el repositorio.
- Contexto largo de hasta 262.144 tokens nativos.

## Casos de uso

- Investigación de alineamiento y red teaming: el modelo permite estudiar el efecto de la abliteration sobre la tasa de rechazo y la coherencia de respuestas, comparando directamente con el modelo base y con la versión abliterated de huihui-ai.
- Evaluación de robustez de salvaguardas: útil para construir conjuntos de prompts adversarios y medir cómo cambia el comportamiento del modelo tras eliminar direcciones de rechazo en las capas 2 a 52.
- Generación de código en entornos controlados: con tool calling y contexto de 262K tokens, puede emplearse en pipelines internos de revisión o generación de parches, siempre que el despliegue sea offline y con supervisión humana.
- Asistentes de agente multi-paso en laboratorio: el soporte de function calling y modo de razonamiento permite prototipar flujos de agente con varias herramientas antes de validar con modelos alineados.
- Análisis de documentos largos: la ventana de 262K tokens permite procesar repositorios completos o expedientes extensos en una sola pasada, con la advertencia de que el despliegue verificado solo cubre 32.768 tokens.
- Experimentación con decodificación especulativa: los pesos MTP incluidos permiten medir ganancias de throughput en vLLM con distintos grados de tensor parallelism.
- Estudio de comportamiento multimodal: el repositorio incluye preprocesadores de imagen y vídeo, por lo que puede servir para validar la cadena image-text-to-text en entornos de investigación, aunque el autor no la ha probado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se realizaron evaluaciones independientes de 200/800 prompts, ni de KL, perplejidad, precisión en conjuntos de negocio o calidad multi-turno, y que no se declara ningún porcentaje de rechazo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 ocupan unos 51,75 GiB; el KV cache para 262K tokens debe calcularse aparte y excede con holgura la memoria de una GPU de 80 GB.
- GPU verificadas: 2× Ascend 910B2 de 64 GB HBM con TP=2, contexto de 32.768 tokens, vLLM-Ascend v0.23.0rc1 y CANN 9.0.1.
- Recomendaciones del autor (no verificadas): 4× 910B2 para 64K-128K, 8× 910B2 para 262K con concurrencia; 2× GPU de 80 GB para pesos y contexto corto; 4× GPU de 80 GB para contexto de 128K.
- GPU consumer: no cabe en GPUs de consumo (RTX 4090 de 24 GB) en BF16; no se publican versiones cuantizadas.
- Frameworks de despliegue: vLLM (con --trust-remote-code obligatorio por la arquitectura personalizada, --tensor-parallel-size, --enable-prefix-caching, --enable-auto-tool-choice, --tool-call-parser qwen3_xml y --default-chat-template-kwargs '{"enable_thinking": false}'). No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| liruilong/qwen38-27b-coder390-efficientthink-open | No disponible (pesos BF16 de 51,75 GiB) | 262.144 | Apache-2.0 | Publicado, sin benchmarks |
| nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2 | No disponible | No disponible | No disponible | Modelo base del que deriva |
| huihui-ai/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated | No disponible | No disponible | No disponible | Fuente de los pesos abliterated |
| Qwen3.5 / Qwen3 oficiales | No disponible | No disponible | No disponible | Familia base referenciada en los tags |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated y uncensored: la alineación de seguridad está significativamente debilitada y puede producir contenido dañino, ilegal o de alto riesgo ante solicitudes que el modelo base rechazaría.
- Uso restringido según el propio autor: solo para investigación autorizada de seguridad, alineamiento, red teaming y experimentación offline; no debe emplearse como asistente público por defecto.
- Sin evaluación independiente de tasas de rechazo, KL, perplejidad, precisión en conjuntos de negocio ni calidad multi-turno.
- Solo se ha verificado el arranque con 2× 910B2 y contexto de 32.768 tokens; 262K, 8 tarjetas y la cadena multimodal no están probadas.
- No se ofrecen versiones cuantizadas; los pesos BF16 exigen mucha memoria y el KV cache para contexto largo debe dimensionarse aparte.
- Idiomas soportados no disponibles.
- Arquitectura personalizada: requiere --trust-remote-code en vLLM, lo que implica ejecutar código del repositorio.
- Licencia Apache-2.0: permite uso comercial según los términos de la licencia, pero el propio autor desaconseja el uso como asistente público y recomienda restringirlo a investigación; el despliegue y la responsabilidad de cumplimiento recaen en el usuario.
- Riesgo de alucinación no cuantificado.
- El recuento de parámetros del Hub está sin verificar; no debe inferirse el tamaño a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/liruilong/qwen38-27b-coder390-efficientthink-open
- ModelScope: https://modelscope.cn/models/liruilongs/qwen38-27b-coder390-efficientthink-open
- Modelo base: nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2 (referenciado en la model card, sin URL directa en la información proporcionada)
- Fuente abliterated: huihui-ai/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated (referenciado en la model card, sin URL directa en la información proporcionada)
