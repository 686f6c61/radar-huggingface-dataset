# freakyskittle/DeepSeek-V4.1-Flash-1214-DERISKED-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-GGUF es una conversión a formato GGUF del modelo Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8, publicada por el usuario freakyskittle para su uso con llama.cpp. Se trata de un modelo de tipo Mixture-of-Experts (MoE) con aproximadamente 748.500 millones de parámetros totales según los metadatos del Hub, derivado de la familia DeepSeek-V4.1-Flash en su variante de diciembre de 2026 (build 1214) con la edición "DERISK" de Blackfrost.

El modelo incorpora capacidades multimodales (visión mediante un proyector mmproj separado), decodificación especulativa mediante una cabeza MTP de tres etapas (DSpark) y una tabla Engram de embeddings por capa. La conversión mantiene los expertos enrutados en MXFP4 bit-exacto desde el repositorio fuente y ofrece múltiples cuantizaciones (MXFP4, Q4_K_M, Q3_K_M, Q2_K, IQ4_XS, entre otras) con tamaños que van de 298 GB a 448 GB.

Su relevancia radica en que permite ejecutar un modelo de casi 750.000 millones de parámetros en infraestructura local o de servidor mediante llama.cpp, con soporte de visión y especulación, y con licencia MIT heredada del modelo upstream de DeepSeek. El tamaño del repositorio completo (2.686,4 GB) refleja la acumulación de todas las variantes de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atención transformer, tabla Engram por capa y cabeza MTP especulativa DSpark |
| Parametros totales | 748.494.643.824 (~748,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de ejecución usan `-c 8192`; un repositorio externo menciona 16M de KV total en 4 nodos, no confirmado para este GGUF) |
| Tipos de cuantizacion | MXFP4, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q3_K_S, Q2_K, Q2_K_S |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con mmproj F16 y draft MTP Q8_0 separados |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con expertos enrutados almacenados en MXFP4 y pesos densos (atención, experto compartido, normas, router y tensores de hiperconexión) en Q8_0 o F32. La conversión preserva bit-exactos los expertos MXFP4 del repositorio fuente y mantiene los 26 tensores `attn_output_b` de las capas 14 a 39 procedentes de la edición DERISK de Blackfrost, que aplica una modificación DWM. La tabla Engram (`per_layer_token_embd.weight`) se cuantiza a Q4_K y es byte-idéntica a la del modelo upstream de DeepSeek, verificada por sha256 frente a la conversión de AtomicChat.

Las variantes K-quant e IQ4_XS se obtienen descomprimiendo los expertos MXFP4 y recuantizándolos con la imatrix de unsloth, con asignaciones específicas por tipo (por ejemplo, Q3_K_M usa Q3_K para gate/up y Q4_K para down; Q4_K_M usa Q4_K y Q5_K). El autor advierte que, al partir de expertos ya en 4 bits, las variantes Q4_K_M, Q4_K_S e IQ4_XS no ofrecen mejor calidad que MXFP4 y recomienda MXFP4 para máxima fidelidad. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y generación de código (capacidades heredadas del modelo base DeepSeek-V4.1-Flash, no verificadas en la model card).
- Capacidades multimodales de visión mediante el proyector `mmproj-DeepSeek-V4.1-Flash-1214-DERISKED-F16.gguf` (971 MB), aunque marcado como no probado.
- Decodificación especulativa mediante la cabeza DSpark MTP de tres etapas (`mtp.0..2`), archivo `DeepSeek-V4.1-Flash-1214-DERISKED-DSpark-MTP-Q8_0.gguf` (8,5 GB), marcada como no probada.
- Soporte de plantilla de chat con `--jinja` en llama-server.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Inferencia local de un modelo de gran escala en servidores con CPU y RAM abundante: con `--no-repack` y mmap desde disco, el modelo MXFP4 puede cargarse en máquinas con 23 GB de RAM (probado en un Ryzen 7 6850H), lo que permite experimentación con modelos de casi 750.000 millones de parámetros sin GPU de gama alta.
- Despliegue híbrido CPU/GPU con expertos en CPU: usando `-ot "exps=CPU"` se pueden mantener los expertos enrutados en memoria del sistema y los pesos densos en una GPU pequeña, útil para entornos con VRAM limitada.
- Servicio de chat conversacional en inglés mediante `llama-server` con plantilla Jinja, adecuado para prototipos de asistentes con contexto de 8.192 tokens.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece ocho variantes que permiten medir el impacto de la cuantización (de MXFP4 a Q2_K_S) en calidad y tamaño para decidir el compromiso óptimo en producción.
- Investigación sobre decodificación especulativa con MTP: la cabeza DSpark permite estudiar aceleración de inferencia en llama.cpp con `-md`, aunque el autor indica que no está probada.
- Experimentación multimodal: el proyector mmproj F16 habilita pruebas de visión en llama.cpp con `--mmproj`, orientadas a prototipos de descripción de imágenes o razonamiento visual, pendientes de validación.
- Integración en pipelines de generación de texto con herramientas compatibles con GGUF (llama.cpp, servidores compatibles con endpoints), aprovechando la licencia MIT para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evidencia de funcionamiento son pruebas de humo en CPU con generación codiciosa de una frase ("The capital of France is Paris") para las variantes MXFP4, Q3_K_M, Q3_K_S, Q2_K y Q2_K_S, sin métricas de calidad, latencia ni throughput.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 298 GB (Q2_K_S) y 448 GB (Q4_K_M) de memoria total; MXFP4 ocupa 409 GB en 9 archivos.
- GPU recomendadas: no disponible en la información proporcionada; el tamaño impide su ajuste en GPU de consumo individual. Un repositorio externo menciona despliegue en 4 nodos NVIDIA DGX Spark a precisión FP8/FP4 nativa para el modelo fuente, no para este GGUF.
- GPU de consumo: no cabe en RTX 4090 ni similares; requiere estrategias de offload de expertos a CPU (`-ot "exps=CPU"`).
- Opciones de despliegue: llama.cpp (requiere soporte `deepseek41` reciente; probado con master `0da2b846c`), llama-server con `-fa on --jinja`, mmap desde disco (`-lm mmap -lzm on` si el backend no soporta mmap, como en AMD 680M Vulkan con `GGML_VK_DISABLE_ASYNC=1`).
- Latencia y throughput: no disponibles; solo se documenta una prueba de humo en CPU con Ryzen 7 6850H y 23 GB de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| freakyskittle/DeepSeek-V4.1-Flash-1214-DERISKED-GGUF | ~748,5 mil millones | no disponible | MXFP4, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q3_K_S, Q2_K, Q2_K_S | MIT | Conversión GGUF con visión y MTP |
| Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 | no disponible | no disponible | FP8 (fuente) | no disponible | Modelo base del que deriva esta conversión |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF | no disponible | no disponible | GGUF | no disponible | Conversión GGUF de la versión upstream sin edición DERISK; comparte tabla Engram byte-idéntica |
| unsloth/DeepSeek-V4.1-Flash-1017-GGUF | no disponible | no disponible | GGUF (imatrix) | no disponible | Build anterior (1017) usado como fuente de la imatrix para las K-quant |

## Limitaciones y advertencias

- Solo soporta inglés según los metadatos; no hay evidencia de capacidades multilingües.
- Las pruebas realizadas se limitan a generación corta en CPU con decodificación codiciosa; no hay validación de generaciones largas ni de ejecución en GPU.
- Las variantes Q4_K_M, Q4_K_S e IQ4_XS no se probaron (demasiado grandes para la máquina de compilación) y, según el autor, no superan en calidad a MXFP4 porque parten de expertos ya en 4 bits.
- El proyector de visión (mmproj) y la cabeza especulativa DSpark MTP están marcados como no probados.
- Un build anterior IQ2_S no se publicó porque producía tokens basura repetidos; las cuantizaciones de 2 bits (Q2_K, Q2_K_S) muestran degradación en las pruebas de humo (frases truncadas o incoherentes).
- En CPU es obligatorio `--no-repack`, o llama.cpp intenta repackear los expertos MXFP4 en un segundo búfer de 289 GB de RAM y falla la carga.
- En backends sin soporte de mmap (AMD 680M Vulkan) hay que añadir `-lm mmap -lzm on` y `GGML_VK_DISABLE_ASYNC=1`.
- Requiere una versión reciente de llama.cpp con soporte `deepseek41`; versiones anteriores no cargarán el modelo.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo de 748.500 millones de parámetros sin benchmarks publicados, la evaluación en producción es responsabilidad del usuario.
- Licencia MIT heredada del modelo upstream de DeepSeek, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/freakyskittle/DeepSeek-V4.1-Flash-1214-DERISKED-GGUF
- Modelo base FP8: https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Conversión GGUF upstream (AtomicChat): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF
- Imatrix de unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Repositorio de despliegue en 4x DGX Spark: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-4x-DGX-Sparks
- Ficha en OpenModelStats: https://openmodelstats.com/models/freakyskittle/deepseek-v4.1-flash-1214-derisked-gguf
- Ficha en Hugging Peers: https://huggingpeers.co/models/freakyskittle/DeepSeek-V4.1-Flash-1214-DERISKED-GGUF
- Ficha en ModelPulse: https://modelpulse.ifsp.dev/model/freakyskittle/DeepSeek-V4.1-Flash-1214-DERISKED-GGUF
