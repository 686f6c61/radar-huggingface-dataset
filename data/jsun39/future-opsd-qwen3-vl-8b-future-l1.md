# jsun39/Future-OPSD-Qwen3-VL-8B-Future-L1

## Resumen

Future-OPSD-Qwen3-VL-8B-Future-L1 es un ajuste fino del modelo multimodal Qwen3-VL-8B-Instruct desarrollado por un equipo academico (Jingchen Sun y colaboradores) y publicado bajo el identificador jsun39 en Hugging Face. El modelo esta especializado en prediccion de futuro sobre video: dado un clip observado, razona de forma explicita y anticipa lo que ocurrira a continuacion. Se entrena con la tecnica Future-OPSD (On-Policy Self-Distillation), descrita en el paper arXiv:2611.26954, que emplea pares de video pasado-futuro sin etiquetas para que el modelo aprenda a predecir sin anotaciones humanas ni modelos de recompensa externos.

La relevancia de este modelo radica en su metodologia de entrenamiento: en lugar de depender de trazas de razonamiento etiquetadas o de reward models, utiliza una copia congelada del propio modelo que ve los fotogramas futuros reales como contexto privilegiado (profesor) y otra que ve fotogramas de un video no relacionado como contraste negativo. La ventaja por token combina ambas senales, lo que permite entrenar razonamiento de anticipacion sobre video no etiquetado. El resultado es un modelo de 8.767 millones de parametros, con licencia Apache-2.0 y compatible con el ecosistema transformers y vLLM.

El modelo conserva la arquitectura y capacidades del Qwen3-VL-8B-Instruct base, pero su comportamiento esta orientado a la prediccion de futuro en video con un formato de respuesta especifico (etiquetas reason y answer). Su publicacion incluye el dataset Future-L1-50K, el codigo de entrenamiento y evaluacion, y resultados en benchmarks de comprension temporal de video como TwiFF-Bench, SEED-Bench-R1, TempCompass, TemporalBench, Video-MME y MVBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), vision-lenguaje |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion estandar del ecosistema transformers) |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados del modelo base Qwen3-VL-8B-Instruct) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal que combina un codificador visual con un modelo de lenguaje para tareas de image-text-to-text y comprension de video. Sobre esta base se aplica el objetivo Future-OPSD: el estudiante ve unicamente el video observado y genera su propio razonamiento y respuesta; una copia congelada del mismo modelo actua como profesor viendo los fotogramas futuros reales como contexto privilegiado, y adicionalmente se contrasta con los fotogramas futuros de un video no relacionado. La ventaja por token mezcla el contraste entre futuro real y futuro no relacionado con el termino de destilacion profesor-estudiante. No se emplean etiquetas de respuesta, trazas de razonamiento ni reward models externos.

El entrenamiento se realizo sobre el dataset Future-L1-50K (fotogramas futuros como contexto privilegiado, sin etiquetas de respuesta), con un objetivo Future-OPSD configurado con contexto privilegiado z = fotogramas futuros, lambda = 0.75 y baseline de media por batch. El schedule consistio en 100 pasos x 256 consultas (25.6K consultas), 1 rollout on-policy por consulta, learning rate 1e-6, sobre 8 GPUs B200. La semilla de datos y rollout fue la 30, seleccionada entre 30/31/32 por ser la que menos puntuaciones por debajo del modelo base presentaba en TwiFF-Bench (CoT/Ans./Avg), SEED-Bench-R1 (L1/L2/L3) y el promedio general.

## Capacidades

- Prediccion de futuro en video: dado un clip, razona paso a paso y anticipa lo que ocurrira a continuacion.
- Razonamiento explicito en formato estructurado: genera razonamiento dentro de etiquetas reason y respuesta final dentro de etiquetas answer.
- Comprension de video de hasta 32 fotogramas en el protocolo de evaluacion.
- Capacidades multimodales heredadas del base Qwen3-VL-8B-Instruct (image-text-to-text).
- Generacion de texto y respuesta conversacional multi-turno.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada (heredado potencialmente del base, no verificado).
- Soporte de agentes y razonamiento multi-paso: el formato reason/answer permite razonamiento multi-paso dentro de una sola respuesta.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento con presupuesto de tokens (512 tokens en evaluacion).

## Casos de uso

- Prediccion de acciones en video: el modelo recibe un clip y anticipa la siguiente accion de una persona u objeto; adecuado por su entrenamiento especifico en pares pasado-futuro.
- Analisis de video en vigilancia y seguridad: anticipar eventos proximos a partir de secuencias observadas, usando el razonamiento estructurado para justificar la prediccion.
- Asistentes para edicion y postproduccion: sugerir la continuacion de una escena o el siguiente plano a partir del material grabado.
- Robotica y planificacion de acciones: dado un video de un entorno, predecir la evolucion inmediata para informar la planificacion del agente.
- Investigacion en comprension temporal de video: servir como modelo de referencia para experimentos de prediccion de futuro y razonamiento temporal.
- Evaluacion de sistemas de video-LLM: usar el formato reason/answer y los benchmarks asociados (TwiFF-Bench, SEED-Bench-R1) para medir capacidad de anticipacion.
- Educacion y demostraciones: explicar de forma razonada que ocurrira en un video, con trazas de razonamiento visibles.

## Benchmarks y rendimiento

El modelo fue evaluado en TwiFF-Bench, SEED-Bench-R1 (L1/L2/L3), TempCompass, TemporalBench, Video-MME y MVBench con el protocolo del repositorio de codigo (vLLM, decodificacion greedy, 32 fotogramas, system prompt indicado y presupuesto de razonamiento de 512 tokens; respuestas de TwiFF-Bench puntuadas por un juez Qwen3.6-27B). Sin embargo, en la informacion proporcionada no se incluyen las cifras numericas de estos benchmarks.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 8.767 millones de parametros, en precision completa (bf16) se requieren aproximadamente 17,5 GB solo para pesos, mas overhead de activaciones y cache KV para video.
- GPU recomendadas: el entrenamiento uso 8 x B200; para inferencia se recomienda A100 (40/80 GB) o H100 para margen comodo con video de 32 fotogramas.
- Cabe en GPU de consumo: previsiblemente si con cuantizacion (por ejemplo, 4 bits) en GPUs de 24 GB como RTX 4090, aunque no se confirma en la informacion proporcionada.
- Opciones de despliegue: vLLM (>= 0.11, version usada 0.16) y transformers (>= 4.57, version usada 4.57.1); llama.cpp, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Future-OPSD-Qwen3-VL-8B-Future-L1 | 8.767 M | no disponible | Prediccion de futuro en video | Apache-2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct (base) | ~8B | no disponible | Vision-lenguaje general | Apache-2.0 | Hugging Face |
| Alternativas de prediccion de futuro en video | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos numericos de rendimiento ni de modelos comparables especificos de prediccion de futuro en video para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al heredar el base Qwen3-VL, puede arrastrar sesgos de sus datos de preentrenamiento.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; las predicciones de futuro son inherentemente inciertas y el modelo puede generar razonamientos plausibles pero incorrectos.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados; la evaluacion usa 32 fotogramas, lo que sugiere un limite practico en la ventana de video.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los datos de entrenamiento (Future-L1-50K) mantienen sus propios terminos, que deben revisarse en su dataset card.
- El modelo esta entrenado para un formato especifico (etiquetas reason y answer) y un system prompt concreto; usarlo fuera de ese formato puede degradar el rendimiento.
- Presupuesto de razonamiento de 512 tokens en evaluacion; respuestas mas largas o mas cortas pueden alterar la calidad.
- Requiere versiones recientes de transformers (>= 4.57) y vLLM (>= 0.11) para un funcionamiento correcto.
- Proyecto de investigacion con pocas descargas (85) y sin likes; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/jsun39/Future-OPSD-Qwen3-VL-8B-Future-L1
- Paper: https://arxiv.org/abs/2611.26954
- Codigo: https://github.com/Jingchensun/future-opsd
- Pagina del proyecto: https://jingchensun.github.io/future-opsd/
- Dataset: https://huggingface.co/datasets/Eurayka/Future-L1-50K
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
