# ethansmith9551/mt_slm_ctx_compress-3b-120k-dec

## Resumen

mt_slm_ctx_compress-3b-120k-dec es un modelo de lenguaje de 3.191.396.096 parámetros derivado de ibm-granite/granite-4.0-h-micro mediante fine-tuning con LoRA (posteriormente fusionado) y publicado por el usuario ethansmith9551. Está especializado en una tarea concreta: la compresión de contexto dentro de la arena «ctx_compress-3b-120k-dec» de la plataforma Microtensor, un entorno de evaluación orientado a medir la capacidad de un modelo para condensar peticiones largas preservando información clave.

El modelo hereda la arquitectura híbrida GraniteMoeHybrid de IBM, que combina capas de atención con capas de estado (Mamba2) y emplea mezcla de expertos (MoE) con un número reducido de parámetros activos por token. Con 40 capas y pesos en bf16, el repositorio ocupa 12,8 GB. No se trata de un modelo de propósito general: su utilidad está acotada al escenario de compresión de contexto para el que fue ajustado.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de fine-tuning especializado sobre un modelo base abierto y bien conocido. Por otro, advierte de que la licencia no es la del modelo base (Apache 2.0) sino una licencia propia de Microtensor, lo que condiciona cualquier uso comercial. El modelo tiene un historial muy limitado (4 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que debe tratarse como un artefacto experimental más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybrid (transformer híbrido con mezcla de expertos y capas de estado) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (license_name: microtensor-submission, license_link: https://www.microtensor.cloud/terms) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.0-h-micro (commit d5f01a3ea75f088947be3aae039f4ad52837dfde), un modelo de IBM con arquitectura GraniteMoeHybrid: una combinación de capas de atención tradicional con capas de estado (del tipo Mamba2) y mezcla de expertos, diseñada para reducir el coste computacional manteniendo calidad en tareas de lenguaje. El checkpoint publicado contiene 3.191.396.096 parámetros distribuidos en 40 capas, almacenados en bf16.

El entrenamiento consistió en un fine-tuning con LoRA que posteriormente se fusionó con los pesos base; según la model card, no se aplicó compresión de pesos. La receta completa se archiva en `training/recipe.json` dentro del repositorio, aunque no se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El autor reporta una medición propia sobre 100 peticiones largas del split de desarrollo del conjunto de estudio: recall limpio de 0,974708 (recall 0,975698, nombres inventados 0,00099, 0 casos en bucle y 0 casos sin los nueve encabezados requeridos). El autor aclara explícitamente que esta cifra no corresponde a una época de entrenamiento, y que las puntuaciones de la arena se rellenarían desde el ledger tras la primera época.

## Capacidades

- Compresión de contexto: la tarea principal para la que fue ajustado; resume o condensa peticiones largas preservando información clave, con un recall medido de aproximadamente 0,975 en el conjunto de desarrollo del autor.
- Generación de texto: capacidad heredada del modelo base Granite 4.0 h-micro.
- Razonamiento y código: capacidad heredada del modelo base, aunque no se han publicado evaluaciones específicas tras el fine-tuning.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el modelo base soporta varios idiomas, pero no se documenta el efecto del fine-tuning sobre ellos.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Compresión de contexto en pipelines de RAG: el modelo puede recibir un contexto recuperado extenso y condensarlo en un resumen estructurado antes de pasarlo a un modelo mayor, reduciendo el coste de tokens en la ventana de contexto.
- Resumen de conversaciones largas en atención al cliente: adecuado para condensar historiales multi-turno preservando nombres, fechas e importes, dado el bajo índice de nombres inventados reportado por el autor (0,00099).
- Preprocesado de documentos legales o técnicos: condensación de contratos o manuales extensos en fichas con encabezados fijos (el autor menciona «nueve encabezados»), útil como paso previo a la indexación.
- Generación de memorias de reunión: a partir de transcripciones largas, producir un resumen con secciones predefinidas y datos verificables.
- Filtrado y destilación de datasets: comprimir ejemplos largos de un corpus de entrenamiento en versiones más cortas manteniendo la información esencial, para reducir el coste de entrenamiento de otros modelos.
- Evaluación comparativa en arenas de investigación: servir como referencia en estudios sobre compresión de contexto dentro de la plataforma Microtensor, comparando su recall con el de otros participantes.
- Prototipado de agentes con memoria: usar el modelo como módulo de memoria que comprime el estado de un agente antes de persistirlo, aunque la ausencia de documentación sobre tool calling limita su integración directa.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Recall limpio | 0,974708 | 100 peticiones largas, split de desarrollo del estudio |
| Recall | 0,975698 | mismo conjunto |
| Nombres inventados | 0,00099 | mismo conjunto |
| Casos en bucle | 0 | mismo conjunto |
| Casos sin los nueve encabezados | 0 | mismo conjunto |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores son mediciones propias del autor y no comparables directamente con evaluaciones de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos (3,19 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- Cuantización a 8 bits: alrededor de 3,2 GB de pesos; a 4 bits, alrededor de 1,6 GB. No se han publicado checkpoints cuantizados oficiales.
- GPU recomendadas: cabe en GPUs de consumo con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) en bf16 o cuantizado; para despliegue en producción con concurrencia, se recomiendan A100, H100 o L40S.
- Despliegue: al cargar con AutoModelForCausalLM, es compatible con frameworks estándar como vLLM, TGI o transformers; la conversión a GGUF para llama.cpp u Ollama requeriría verificar el soporte de la arquitectura GraniteMoeHybrid en dichas herramientas.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k-dec | 3,19 B | no disponible | microtensor-submission | Hugging Face, 4 descargas |
| ibm-granite/granite-4.0-h-micro (base) | ~3 B | no disponible | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-3B | 3,09 B | 32.768 tokens | Apache 2.0 | Hugging Face, muy extendido |
| Llama-3.2-3B | 3,21 B | 131.072 tokens | Llama 3.2 Community License | Hugging Face, muy extendido |

La comparación con alternativas de propósito general es limitada porque este modelo está ajustado para una tarea específica de compresión de contexto y no se han publicado evaluaciones estándar. Frente al modelo base, la diferencia principal es el fine-tuning y el cambio de licencia, que restringe el uso comercial respecto a Apache 2.0.

## Limitaciones y advertencias

- Licencia restrictiva: aunque el modelo base es Apache 2.0, el checkpoint se distribuye bajo la licencia microtensor-submission, con términos propios en https://www.microtensor.cloud/terms; es imprescindible revisarlos antes de cualquier uso comercial.
- Especialización estrecha: el fine-tuning está orientado a la tarea de compresión de contexto de la arena ctx_compress-3b-120k-dec; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Validación limitada: las métricas reportadas son mediciones propias del autor sobre 100 peticiones del split de desarrollo, no una evaluación independiente ni una época completa de entrenamiento.
- Historial mínimo: 4 descargas y 0 likes en el momento de la consulta, creado en diciembre de 2026; no hay evidencia de uso en producción ni de revisión por la comunidad.
- Riesgo de alucinación: aunque el autor reporta un índice bajo de nombres inventados (0,00099), persiste el riesgo inherente a cualquier modelo generativo, especialmente en contextos largos y dominios especializados.
- Idiomas: no se documenta qué idiomas cubre el fine-tuning; el comportamiento en castellano no está verificado.
- Contexto: no se publica la longitud máxima de contexto soportada, lo que impide garantizar el funcionamiento en ventanas muy largas.
- Arquitectura híbrida: el soporte de GraniteMoeHybrid en herramientas de inferencia alternativas (llama.cpp, Ollama) puede ser incompleto o requerir conversiones manuales.
- Sin datos de tool calling ni de agentes: no debe asumirse compatibilidad con function calling sin verificación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethansmith9551/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Términos de licencia de Microtensor: https://www.microtensor.cloud/terms
- Repositorio de entrenamiento: carpeta `training/` dentro del repositorio del modelo (incluye `training/recipe.json`)
