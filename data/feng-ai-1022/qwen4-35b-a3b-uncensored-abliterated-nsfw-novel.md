# feng-ai-1022/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel

## Resumen
Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel es un modelo derivado de Qwen4-35B-A3B, una arquitectura MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos. Lo desarrolla el usuario feng-ai-1022 a partir de Dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated y su objetivo es especializar el modelo en escritura creativa de novelas chinas de tematica erotica y romantica, manteniendo a la vez las caracteristicas de modelo sin censura ("uncensored"/"abliterated") heredadas del modelo base.

El ajuste se realiza por LoRA SFT con un rango bajo (rank 8, alpha 16) sobre unos 67.000 ejemplos de un corpus de literatura erotica china dividido en 49 generos (rural, romantica, escolar, wuxia, fantasia, urbana, etc.), con secuencias truncadas a 5.000 tokens. Tras una sola epoca de entrenamiento y la fusion de los adaptadores, el resultado es un modelo cuyos pesos estan disponibles en formato BF16 safetensors (unos 105 GB) y en tres cuantizaciones GGUF (Q8_0, Q4_K_M y Q2_K) para llama.cpp.

Su relevancia es principalmente para desarrolladores e investigadores interesados en fine-tuning de bajo coste de modelos MoE, en generacion de narrativa long-form en chino y en el estudio de tecnicas de abliteration. La licencia declarada es Apache 2.0, aunque el contenido objetivo (NSFW) conlleva consideraciones legales y eticas adicionales segun la jurisdiccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4, Qwen4MoeForConditionalGeneration); transformer con mezcla de expertos |
| Parametros totales | 35B (segun nombre del modelo y model card) |
| Parametros activos | Aproximadamente 3B (segun nombre del modelo y model card) |
| Longitud de contexto | No disponible (el entrenamiento trunco a 5.000 tokens, pero no se especifica el contexto nativo del modelo base) |
| Tipos de cuantizacion | BF16 (safetensors), GGUF Q8_0, Q4_K_M, Q2_K |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (22 shards, BF16), GGUF |

## Arquitectura y entrenamiento
El modelo parte de la familia Qwen4 con arquitectura MoE: 35.000 millones de parametros totales repartidos entre expertos, de los cuales solo unos 3.000 millones se activan por token. Hereda del modelo base Dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated tanto la estructura como el caracter "uncensored/abliterated" (eliminacion artificial de determinados filtros de rechazo).

El fine-tuning se lleva a cabo con LLaMA-Factory mediante LoRA SFT de rango 8 y alpha 16, aplicado a todos los modulos lineales relevantes ("target all"). Se usa un dataset privado de novelas eroticas/romanticas chinas de aproximadamente 67.000 ejemplos clasificados en 49 generos, con truncamiento a 5.000 tokens. El entrenamiento se ejecuta durante una sola epoca en precision BF16 con DeepSpeed ZeRO-3 y batch efectivo de 16, con tasa de aprendizaje 5e-5 y planificador coseno. La duracion total es de unas 12 horas y 50 minutos y la perdida media de entrenamiento ronda 2,96. Tras finalizar, los adaptadores LoRA se fusionan y se exportan en safetensors.

## Capacidades
- Generacion de texto narrativo en chino, especialmente novelas de tematica romantica, erotica y generos de ficcion (wuxia, fantasia, urbana, escolar, rural).
- Escritura creativa de formato largo: continuacion de tramas, dialogos y desarrollo de personajes en chino.
- Capacidad de generacion en ingles (heredada del base) con calidad probablemente inferior a la del chino para este tipo de contenido dado el sesgo del ajuste.
- Comportamiento "uncensored": el modelo no aplica el filtrado de rechazo tipico de modelos alineados para contenido sensible.
- Soporte de conversacion multi-turno (pipeline text-generation, chat template incluido).
- Posible compatibilidad con image-text-to-text segun los tags de Hugging Face, aunque no se proporcionan detalles ni ejemplos de uso multimodal.
- Soporte de cuantizacion para ejecucion en llama.cpp y llama-cli.

## Casos de uso
- Generacion de novelas eróticas/romanticas en chino: el modelo ha sido ajustado especificamente para este dominio y puede producir capitulos largos con estilo narrativo coherente gracias a las secuencias de 5.000 tokens usadas en entrenamiento.
- Continuacion de tramas en series de ficcion china: util como asistente de escritura para autores que necesiten mantener voz y genero consistentes en novelas por entregas.
- Fine-tuning de modelos MoE de bajo coste como caso de estudio: el trabajo demuestra que un LoRA SFT de 1 epoca sobre un MoE 35B-A3B con ZeRO-3 puede adaptarse a un dominio especifico en menos de 13 horas.
- Investigacion en tecnicas de abliteration y alineacion: comparar el comportamiento del modelo frente a variantes alineadas permite estudiar el efecto de la eliminacion de filtros en el estilo y en la coherencia narrativa.
- Generacion de dialogos y guiones para ficcion romantica en chino: puede integrarse en pipelines editoriales para acelerar el borrador de escenas o aportar variantes al escritor.
- Despliegue local mediante llama.cpp con GGUF Q4_K_M: permite usar el modelo en estaciones de trabajo con una unica GPU de 24-32 GB VRAM o en CPU con menor throughput, apropiado para pruebas privadas y prototipos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: no disponible de forma verificable (el aviso del repositorio advierte de no inferir el tamano a partir del recuento de parametros; el repo de BF16 ocupa unos 105 GB, lo que sugiere que el despliegue en BF16 requiere un nodo multi-GPU).
- VRAM estimada segun cuantizaciones GGUF del repo: aproximadamente 12 GB para Q2_K (fichero de ~12 GB), ~21 GB para Q4_K_M (recomendada) y ~55 GB para Q8_0. Estas cifras son el tamano de fichero, no la VRAM exacta necesaria, que sera ligeramente superior por la memoria de contexto y el activado de expertos.
- GPU recomendadas: A100 80 GB o H100 para BF16/FP16; A100 40 GB o 2x RTX 4090 24 GB para Q8_0; RTX 4090 / L40S / A6000 48 GB para Q4_K_M; gama consumer con 16 GB o mas para Q2_K.
- cabe en consumer GPU: si, en cuantizaciones Q4_K_M (aprox. 24 GB o mas) y Q2_K (16 GB o mas).
- Opciones de despliegue: Transformers (requirements con trust_remote_code=True), vLLM (indicado en la model card), llama.cpp / llama-cli (con los GGUF incluidos), y en general herramientas que acepten GGUF. Ollama y TGI no se mencionan explicitamente en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel (este) | 35B total / ~3B activos | No disponible | Apache 2.0 | Hugging Face (safetensors + GGUF) | Ajuste LoRA SFT en dominio narrativo chino NSFW |
| Dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated | 35B / ~3B activos | No disponible | No especificada en la informacion | Hugging Face | Modelo base del que deriva, sin ajuste de estilo |
| Familia Qwen4 original (variantes alineadas) | 35B / ~3B activos | No disponible | Apache 2.0 (habitual en la familia) | Hugging Face | Version alineada sin el ajuste NSFW ni abliteration |
| Modelos de escritura creativa comparables en la familia Qwen o similares | No disponible | No disponible | No disponible | No disponible | No hay datos suficientes en la informacion proporcionada para establecer comparativas cuantitativas |

## Limitaciones y advertencias
- Sesgo de dominio: el ajuste empuja al modelo hacia el estilo y los generos del corpus chino de novelas eroticas/romanticas; puede degradar la calidad en tareas generales, ingles o ambitos tecnicos.
- El modelo base ha sido "abliterated" (eliminacion de filtros de rechazo), lo que implica que no aplicara salvaguardas usuales ante solicitudes sensibles.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar hechos; el ajuste especifico de estilo no reduce ese riesgo.
- Advertencia de contenido: la model card indica "not-for-all-audiences"; el contenido generado puede ser sexualmente explicito y no apto para todos los publicos.
- Advertencia legal: la generacion y distribucion de contenido sexual explicito puede estar restringida segun la jurisdiccion; el propio autor recomienda uso de investigacion o personal.
- Datos de entrenamiento privados: el corpus no se distribuye, por lo que no hay garantia sobre derechos de terceros en los datos que pudieran estar incrustados en el modelo.
- Se recomienda `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar `tokenization_qwen4.py`, `processing_qwen4.py` y `encoding_qwen4.py` antes de usarlos en entornos de produccion.
- El modelo se ha ajustado con una sola epoca y LoRA de rango 8; cualquier capacidad no cubierta por el corpus queda igual que en el base, y la calidad de la fusion no se ha evaluado con benchmarks publicos.

## Enlaces
- Hugging Face: https://huggingface.co/feng-ai-1022/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel
- Modelo base: https://huggingface.co/Dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
