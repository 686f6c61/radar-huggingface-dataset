# bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8

## Resumen

ThinkingCap-Qwen4-35B-A3B-FP8 es la cuantización a FP8 del finetune ThinkingCap sobre el modelo base Qwen4-35B-A3B del equipo Qwen (2026). Lo desarrolla bottlecapai y su propuesta central es un modelo de razonamiento que emplea menos tokens de pensamiento que el original, manteniendo la calidad de respuesta. Esta variante FP8 reduce el peso en disco de 113,7 GB (bf16) a 60,2 GB, lo que facilita su despliegue en infraestructura con memoria limitada.

El modelo es un MoE multimodal (pipeline image-text-to-text) con 56.823.261.843 parámetros totales según los safetensors publicados, aunque el nombre comercial indica 35B-A3B (35 mil millones totales con 3 mil millones activos por token; la discrepancia con el recuento real de safetensors no está explicada en la información disponible). Incorpora atención estándar y atención lineal, expertos compartidos y enrutador, una torre de visión, una tabla de embeddings n-gram y una cabeza MTP (multi-token prediction).

La relevancia de esta ficha reside en su empaquetado: replica el layout de cuantización del build FP8 oficial de Qwen, con expertos enrutados en FP8 (E4M3) con escalas de bloque de 128×128 y escalado dinámico de activaciones, dejando en bf16 la atención, los expertos compartidos, el enrutador, las conexiones hiper, la torre de visión y el `lm_head`. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal con atención estándar y atención lineal, expertos compartidos y enrutador, conexiones hiper, cabeza MTP y torre de visión (tipo `qwen4_moe`) |
| Parámetros totales | 56.823.261.843 (según safetensors); nombre comercial 35B-A3B |
| Parámetros activos | 3B (según nomenclatura A3B; no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (E4M3) con escalas de bloque 128×128 y escalado dinámico de activaciones; resto de tensores en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de tipo `qwen4_moe` que combina capas de atención estándar con capas de atención lineal, expertos enrutados y expertos compartidos con enrutador, conexiones hiper (hyper-connections) y una cabeza MTP para predicción multi-token. Incluye además una torre de visión (0,9 GB en bf16) que habilita la entrada de imágenes, y una tabla de embeddings n-gram de gran tamaño (41,0 GB en bf16, 20,5 GB en FP8) que constituye la mayor parte del peso del checkpoint.

Sobre el entrenamiento del finetune ThinkingCap no se detalla en la información disponible el número de tokens, la composición del dataset ni si se aplicaron RLHF o DPO. La model card del repositorio cuantizado remite a la model card principal para la descripción completa y los resultados de evaluación. La innovación declarada del finetune es el razonamiento con menos tokens (token-efficient, efficient-thinking), es decir, reducir la longitud de la cadena de pensamiento sin degradar la precisión.

Esta variante FP8 no reentrena nada: cuantiza los expertos enrutados de cada capa y de la cabeza MTP, la tabla de embeddings n-gram y deja el resto en bf16. El autor verifica que los 1.256 tensores no cuantizados son idénticos al checkpoint bf16 y que todos los shards abren con safetensors con SHA-256 coincidente.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) y niveles de esfuerzo configurables (`low`, `high`, `xhigh`).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de visión en bf16.
- Razonamiento matemático y científico orientado a preguntas de nivel experto (evaluado en GPQA-Diamond).
- Comprensión de escenas y razonamiento visual (evaluado en RealWorldQA y ERQA).
- Uso de herramientas y agentes: los resultados incluyen tau2-bench (tool calling en diálogo) y Terminal-Bench 2.1 (tareas de terminal).
- Ingeniería de software: evaluado en SWE-bench Pro, con turnos de contexto de hasta 12k tokens en las pruebas publicadas.
- Predicción multi-token mediante cabeza MTP, útil para decodificación especulativa.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Razonamiento científico asistido: el modelo obtiene un 79,99% en GPQA-Diamond en FP8 con esfuerzo `low`, por lo que sirve para responder preguntas de nivel posgrado en física, química y biología con cadena de pensamiento acotada y coste de tokens reducido.
- Agentes de terminal y automatización de sistemas: los resultados en Terminal-Bench 2.1 (con turnos de 10k a 24k tokens de salida según esfuerzo) lo hacen adecuado para tareas de shell multi-paso donde el modelo debe inspeccionar el entorno y ejecutar comandos.
- Asistencia en ingeniería de software: con evaluación en SWE-bench Pro y soporte de tool calling, puede integrarse en pipelines que resuelven issues sobre repositorios, leyendo contexto de hasta 12k tokens por turno.
- Agentes conversacionales con herramientas: los resultados en tau2-bench (hasta 98,0% de acuerdo de siguiente token con bf16) respaldan su uso en atención al cliente con function calling y diálogos multi-turno.
- Análisis de imágenes en flujos documentales: la torre de visión y los resultados en RealWorldQA (81,16% en FP8) permiten tareas de comprensión visual como verificación de capturas, lectura de interfaces o moderación de contenido gráfico.
- Despliegue en infraestructura con memoria ajustada: al pasar de 113,7 GB a 60,2 GB y de 70,1 GB a 37,9 GB excluyendo tabla n-gram, torre de visión y cabeza MTP, encaja en nodos con 2× B300 en tensor parallel 2, el entorno en que se midieron los resultados.
- Servicio de razonamiento de bajo coste por token: el finetune está diseñado para pensar menos tokens que el base, y la cuantización no incrementa la longitud de salida (variaciones de −0,9% a −3,9% frente a bf16), lo que reduce el coste de inferencia en producción.

## Benchmarks y rendimiento

Resultados medidos frente al checkpoint bf16 del mismo modelo, con esfuerzo de razonamiento `low`, servido con vLLM sobre 2× B300 en tensor parallel 2:

| Benchmark | Preguntas × semillas | Precisión bf16 | Precisión FP8 | Cambio (puntos, IC 95%) | Longitud de salida vs bf16 |
|---|---|---|---|---|---|
| GPQA-Diamond | 198 × 8 | 78,35% | 79,99% | +1,6 [−0,4, +3,7] | −0,9% |
| RealWorldQA | 765 × 8 | 81,67% | 81,16% | −0,5 [−1,2, +0,2] | −2,1% |
| ERQA | 400 × 16 | 61,91% | 61,17% | −0,7 [−1,8, +0,3] | −3,9% |

El autor concluye que no se detecta cambio de precisión: todos los intervalos incluyen el 0. Además se publica una comparación de divergencia KL entre la distribución del siguiente token en bf16 y la del archivo cuantizado, sobre 358 turnos y 186.347 tokens de salida. Para FP8, los valores de KL oscilan entre 0,0026 y 0,0179 nats según benchmark y esfuerzo, con acuerdos de siguiente token entre 95,8% y 99,2%. A modo de referencia, el GGUF Q8_0 del mismo modelo muestra KL ligeramente superior (0,0030–0,0198), y Q4_K_M e IQ4_XS bastante peores (hasta 0,0483). Esta prueba mide los pesos almacenados, no los kernels de vLLM, y omite el escalado dinámico de activaciones.

## Requisitos de hardware

- VRAM estimada: el checkpoint FP8 ocupa 60,2 GB, de los cuales 20,5 GB son la tabla n-gram y 0,9 GB la torre de visión. Excluyendo tabla n-gram, torre de visión y cabeza MTP, quedan 37,9 GB de pesos.
- GPU recomendadas: el autor midió con 2× B300 en tensor parallel 2 mediante vLLM. Para servir el modelo completo en FP8 hacen falta al menos dos aceleradores de gama alta con memoria agregada superior a 60 GB más margen para KV cache.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en FP8 completo. La tabla n-gram de 20,5 GB y los pesos restantes de 37,9 GB exceden la memoria de cualquier GPU de consumo individual.
- Opciones de despliegue: vLLM (receta oficial de Qwen4-35B-A3B, requiere `vllm-ope...` según la model card truncada); el autor publica además GGUF Q8_0, Q4_K_M e IQ4_XS en el repositorio hermano, ejecutables en llama.cpp y presumiblemente Ollama.
- Latencia y throughput: no disponibles. Solo se documenta la longitud de salida relativa a bf16 (−0,9% a −3,9%).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-FP8 (este) | 56,8B totales (35B-A3B nominal) | no disponible | Apache 2.0 | Hugging Face, vLLM | Cuantización FP8 con pérdida no detectable en GPQA, RealWorldQA y ERQA |
| ThinkingCap-Qwen4-35B-A3B (bf16) | 56,8B totales | no disponible | Apache 2.0 | Hugging Face | 113,7 GB; referencia de precisión del FP8 |
| Qwen4-35B-A3B-FP8 | 35B-A3B nominal | no disponible | Apache 2.0 (según base) | Hugging Face, vLLM | Build FP8 oficial de Qwen; mismo layout de cuantización |
| ThinkingCap-Qwen4-35B-A3B-GGUF (Q8_0, Q4_K_M, IQ4_XS) | 56,8B totales | no disponible | Apache 2.0 | Hugging Face, llama.cpp | Alternativa para hardware sin FP8; Q8_0 con KL ligeramente superior al FP8 |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un finetune de un modelo base Qwen, hereda los sesgos de este, que no se detallan.
- Riesgo de alucinación: no cuantificado en la model card; los benchmarks publicados miden precisión en tareas cerradas, no veracidad en generación abierta.
- Contexto e idiomas: la longitud de contexto y la lista de idiomas soportados no están disponibles, lo que impide garantizar comportamiento multilingüe o ventanas largas sin verificación.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen4-35B-A3B y de los datos de entrenamiento del finetune.
- Dependencia de vLLM: el uso documentado requiere la receta de vLLM para Qwen4-35B-A3B y una versión concreta (`vllm-ope...`); otros runtimes FP8 pueden no reproducir los resultados.
- La prueba de divergencia KL usa los pesos FP8 reconvertidos a bf16 en llama.cpp, no los kernels reales de vLLM, y omite el escalado dinámico de activaciones; es una medida de proximidad distribucional, no de precisión de tarea.
- El recuento real de parámetros (56,8B) no coincide con la nomenclatura 35B-A3B; conviene verificar la arquitectura exacta antes de dimensionar infraestructura.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8
- Modelo base del finetune (bf16): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- GGUF del mismo modelo: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Receta de vLLM para Qwen4-35B-A3B: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://www.bottlecapai.com/
