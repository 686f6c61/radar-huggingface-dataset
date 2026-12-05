# meshive/Qwen-3.8-27B-Q4_K_M-Imatrix

## Resumen

Qwen-3.8-27B-Q4_K_M-Imatrix es una cuantización GGUF en formato Q4_K_M del modelo Qwen/Qwen3.8-27B, publicada por el usuario meshive. No se trata de un modelo entrenado desde cero, sino de una conversión a 4 bits orientada a inferencia local y en servidores con llama.cpp, construida con una importance matrix (imatrix) personalizada que guía al cuantizador sobre qué pesos conservar con mayor precisión.

El modelo base emplea una arquitectura híbrida denominada `qwen35` en la model card, con 65 bloques: 48 capas Gated DeltaNet de estado constante y 17 capas de atención completa. Cuenta con 27.320.697.856 parámetros (27,32 B), un vocabulario de 248.320 tokens y un contexto entrenado de 262.144 tokens. El repositorio ocupa 16,8 GB y el archivo GGUF pesa 15,65 GiB.

La relevancia de esta ficha reside en que el autor documenta métricas de degradación medidas frente al modelo F16 de referencia, tanto en inglés (Wikitext-2) como fuera de dominio (Wikipedia en coreano), y ofrece cifras de velocidad en una RTX PRO 6000 Blackwell. Es, por tanto, una cuantización con trazabilidad técnica poco habitual, útil para quien necesite evaluar si un Q4_K_M con imatrix es suficiente para su caso de uso antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen35` híbrida: 65 bloques (48 Gated DeltaNet + 17 atención completa) |
| Parametros totales | 27.320.697.856 (27,32 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens entrenados; en la práctica limitado por VRAM (ver requisitos) |
| Tipos de cuantizacion | Q4_K_M con importance matrix; tensores Q4_K ×439, Q6_K ×67, F32 ×360 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (15,65 GiB / 16.810.714.624 bytes) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer híbrido etiquetado como `qwen35`, con 65 bloques en total. De ellos, 48 son capas Gated DeltaNet, un mecanismo de estado recurrente constante que no acumula KV cache creciente, y 17 son capas de atención completa con 4 cabezas KV y dimensión de cabeza 512 en precisión F16. Esta combinación explica que la velocidad de generación se mantenga relativamente estable al aumentar el contexto: solo una cuarta parte de las capas ve crecer su caché.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original, ya que la model card proporcionada se centra en el proceso de cuantización. La innovación documentada es precisamente esa: el uso de una importance matrix calibrada sobre 326.000 tokens que reduce la divergencia KL media frente a F16 un 31% respecto a la misma receta Q4_K_M sin imatrix (0,017486 frente a 0,025196), y mejora la concordancia del token más probable en 1,21 puntos porcentuales (94,18% frente a 92,97%). La perplejidad resultante es 6,9619 frente a 6,9527 del F16, un incremento de solo 0,0092.

## Capacidades

- Generación de texto conversacional en inglés y coreano, según los idiomas declarados en la model card.
- Razonamiento multi-turno con ventanas de contexto muy largas (hasta 262.144 tokens entrenados), gracias al diseño híbrido que limita el crecimiento de la KV cache.
- Inferencia compatible con la API de OpenAI a través de `llama-server`, lo que permite integrarlo en aplicaciones existentes sin cambios de cliente.
- Despliegue en llama.cpp, Ollama y LM Studio (estas dos últimas con sus propias versiones empaquetadas de llama.cpp).
- Ejecución en CPU con 32 GB de RAM del sistema, además de ejecución con offload parcial o total en GPU.
- Soporte de cuantización de la KV cache a q8_0 para reducir a la mitad el consumo de memoria en contexto largo.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Asistente conversacional de contexto largo: con 262.144 tokens de contexto entrenado y una degradación de velocidad moderada (69% de la velocidad de generación retenida a 128k), el modelo puede mantener conversaciones o analizar documentos extensos sin truncar. Es adecuado para resúmenes de expedientes, actas o bases de conocimiento internas.
- Procesamiento de documentación técnica en inglés: la cuantización se calibró sobre texto inglés y la degradación medida en ese idioma es de solo 0,1-0,3% en perplejidad, por lo que es la lengua donde el Q4_K_M rinde más cerca del F16.
- Atención al cliente en coreano: aunque la degradación fuera de dominio es mayor (en torno al 1% en perplejidad), el modelo sigue siendo un 14% mejor que la versión sin imatrix en ese idioma, lo que lo hace viable para soporte en coreano con un coste de calidad acotado y medido.
- Despliegue en estación de trabajo con una sola GPU de 24 GB: con contexto de 8k a 64k el consumo estimado va de 18 a 23 GB, de modo que una RTX 4090 o similar puede servir el modelo completo con `-ngl 999` para prototipos, demos internas o herramientas de desarrollo.
- Servidor de inferencia autoalojado compatible con OpenAI: mediante `llama-server` se expone un endpoint HTTP que puede sustituir a una API comercial en pipelines internos, con la ventaja de que los datos no salen de la infraestructura propia.
- Generación por lotes en CPU: con 32 GB de RAM del sistema y sin GPU, el modelo puede ejecutar tareas de generación no interactivas (clasificación, extracción, resumen) donde la latencia no es crítica y el coste por hora de GPU no se justifica.
- Evaluación comparativa de cuantizaciones: el repositorio incluye la metodología de medición (KL divergence, top-token agreement, perplejidad sobre Wikitext-2 y Wikipedia coreana), lo que permite reproducir el experimento y comparar recetas de cuantización antes de adoptar una en producción.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros). Lo que sí documenta son métricas de fidelidad de la cuantización frente al F16 y medidas de velocidad. Se reproducen a continuación.

| Métrica (Wikitext-2, 296.960 tokens) | Este modelo (imatrix) | Q4_K_M sin imatrix | F16 |
|---|---|---|---|
| Divergencia KL media (↓) | 0,017486 ± 0,000201 | 0,025196 ± 0,000291 | referencia |
| Concordancia token top (↑) | 94,18% ± 0,06 | 92,97% ± 0,07 | referencia |
| RMS Δp (↓) | 3,583% ± 0,034 | 4,305% ± 0,040 | referencia |
| Media Δp (↓) | −0,124% ± 0,009 | −0,195% ± 0,011 | referencia |
| Perplejidad | 6,9619 | 6,9755 | 6,9527 ± 0,0450 |
| ΔPPL frente a F16 (↓) | +0,0092 ± 0,0041 | +0,0228 ± 0,0050 | — |

| Métrica (Wikipedia coreano, 1.123.328 tokens) | Este modelo | Sin imatrix | F16 |
|---|---|---|---|
| Perplejidad | 6,9485 | 6,9596 | 6,8782 |
| Degradación frente a F16 | +1,02% | +1,18% | — |

| Profundidad de contexto | Prefill (pp4096) | Generación (tg128) | Velocidad retenida |
|---|---|---|---|
| 0 | 4.019 t/s | 79,85 t/s | 100% |
| 16.384 | 3.474 t/s | 73,83 t/s | 92% |
| 65.536 | 2.276 t/s | 64,37 t/s | 81% |
| 131.072 | 1.571 t/s | 54,85 t/s | 69% |

Las medidas de velocidad se tomaron en una RTX PRO 6000 Blackwell Workstation Edition (96 GB), CUDA 13.0, build `d077b4c21` de llama.cpp, con todas las capas descargadas en GPU. La generación está limitada por ancho de banda de memoria, a unos 1,29 TB/s, aproximadamente el 72% del pico teórico de la tarjeta.

## Requisitos de hardware

- Los pesos solos ocupan 15,65 GiB, por lo que una GPU de 16 GB no es suficiente.
- VRAM total estimada según contexto: unos 18 GB a 8k, 20 GB a 32k, 23 GB a 64k y 27 GB a 128k.
- Cabe en GPU de consumo de 24 GB (por ejemplo, RTX 4090) hasta 64k de contexto; para 128k se recomienda una tarjeta de 32 GB o más.
- Para reducir memoria, la model card sugiere `--cache-type-k q8_0 --cache-type-v q8_0`, que aproximadamente divide por dos el coste de la KV cache, o bien descargar menos capas con `-ngl`.
- Ejecución solo en CPU posible con 32 GB de RAM del sistema.
- Opciones de despliegue: `llama-cli` y `llama-server` de llama.cpp (compatible con API OpenAI), Ollama y LM Studio. Es necesario un build reciente de llama.cpp con soporte para la arquitectura híbrida `qwen35`; versiones anteriores fallan al cargar con error de tensor o arquitectura.
- Throughput de referencia en RTX PRO 6000 Blackwell: 79,85 t/s de generación y 4.019 t/s de prefill a contexto cero; 54,85 t/s y 1.571 t/s respectivamente a 128k de contexto.
- No se dispone de datos de latencia o throughput para otras GPU en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen-3.8-27B-Q4_K_M-Imatrix (este) | 27,32 B | 262.144 entrenados | GGUF Q4_K_M, 15,65 GiB | Apache 2.0 | Cuantización con imatrix; métricas de degradación publicadas |
| Qwen/Qwen3.8-27B (base) | 27,32 B | 262.144 | safetensors (F16/BF16) | Apache 2.0 | Referencia de calidad; requiere mucha más VRAM |
| Misma receta Q4_K_M sin imatrix | 27,32 B | 262.144 | GGUF Q4_K_M | Apache 2.0 | Mismo tamaño de tensor; KL 0,025196 y PPL 6,9755 |
| Otras cuantizaciones GGUF del mismo base | no disponible | no disponible | GGUF | Apache 2.0 | No se dispone de datos comparativos en la información facilitada |

La comparación más directa y con datos es la que ofrece el propio autor entre la versión con imatrix y la misma receta sin imatrix: idéntico tamaño de tensor, pero un 31% menos de divergencia KL y un 60% menos de incremento de perplejidad frente a F16. No se dispone de comparaciones con modelos de otros fabricantes del mismo rango de parámetros.

## Limitaciones y advertencias

- El modelo base no ha sido entrenado por el autor de esta cuantización; cualquier sesgo del Qwen3.8-27B original se hereda sin cambios.
- La imatrix se calibró sobre texto inglés, por lo que el beneficio medido es un caso óptimo. En coreano la degradación frente a F16 es de aproximadamente el 1%, frente al 0,1-0,3% en inglés.
- El margen de mejora en coreano se midió solo con perplejidad y sin las estadísticas pareadas por token del modo de divergencia KL; el autor lo califica de indicativo, no de efecto establecido.
- La cuantización a 4 bits introduce divergencia respecto al F16 (KL media 0,017486). Para tareas de alta precisión puede ser preferible una cuantización de más bits o el modelo original.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de veracidad en la información disponible.
- Idiomas declarados únicamente inglés y coreano; no hay evidencia de rendimiento en castellano.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B por si añaden restricciones adicionales.
- Requiere un build reciente de llama.cpp con soporte `qwen35`; Ollama y LM Studio deben actualizarse antes de reportar fallos de carga.
- La model card advierte de no establecer manualmente una plantilla de chat ni usar ChatML; debe emplearse la plantilla incluida en el GGUF.
- El repositorio tiene 264 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es todavía escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meshive/Qwen-3.8-27B-Q4_K_M-Imatrix
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Servicio de GPU del autor: https://meshive.ai/pods
- Dataset de calibración (Wikitext): https://huggingface.co/datasets/wikitext
- Dataset de evaluación en coreano: https://huggingface.co/datasets/wikimedia/wikipedia
- No se han proporcionado enlaces a papers, blogs, repositorios de código ni demos adicionales en la información disponible.
