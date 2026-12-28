# jimmykis/meddroid-v9-format-repair-safety-v2

## Resumen

MedDroid-v9 Format-Repair Safety v2 es un ajuste fino (fine-tune) del modelo MedDroid-v9, que a su vez deriva de MedGemma-4B-it, un modelo de la familia MedGemma publicado por Google bajo los términos de Google Health AI Developer Foundation. El autor del repositorio es el usuario jimmykis, y el artefacto se distribuye en formato GGUF con metadatos de compatibilidad con endpoints conversacionales. El modelo tiene 3.880.263.168 parámetros en pesos completos y un tamaño de repositorio de 2,5 GB, lo que es coherente con una cuantización de un modelo de aproximadamente 4B parámetros.

La iteración v2 se centra en dos objetivos declarados por el autor: drills de ICD-10 y efectos de preguntas numéricas, con una tasa de aprendizaje de 3e-5 y un conjunto de entrenamiento compuesto por 1800 pares de razonamiento y 378 pares de formato. En una evaluación held-out de n=20, el autor reporta top-1 del 25 %, top-3 del 50 %, top-5 del 50 % y problemas de formato en 11 de 20 casos. El propio autor advierte explícitamente que el modelo no es una herramienta de diagnóstico.

Su relevancia actual es limitada pero ilustrativa: se trata de un ejemplo de ajuste fino especializado sobre un modelo médico abierto, orientado a corregir problemas de formato de salida y a reforzar tareas de codificación clínica (ICD-10). Los resultados reportados son modestos y el modelo no cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (deriva de MedGemma-4B-it, familia basada en transformer; detalles no confirmados en la informacion) |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en metadatos del Hub; la model card menciona Google Health AI Developer Foundation terms para el modelo base |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Se sabe que es un fine-tune de MedDroid-v9, que a su vez parte de MedGemma-4B-it, un modelo de aproximadamente 4B parametros de Google. El recuento de parametros en metadatos del Hub (3.880.263.168) es consistente con esa escala. No se especifica si la arquitectura es un transformer denso estandar ni si incorpora innovaciones como atencion lineal o decodificacion especulativa.

El entrenamiento de esta iteracion v2 se describe como "Iteration 2: ICD-10 drills, numeric question effects, LR 3e-5, 1800 reasoning + 378 format pairs". Es decir, el autor aplico un ajuste fino con tasa de aprendizaje 3e-5 sobre un dataset de 1800 pares orientados a razonamiento y 378 pares orientados a reparar el formato de salida, con enfasis en ejercicios de codificacion ICD-10 y en el efecto de preguntas numericas. No se indica el numero total de tokens de entrenamiento, la composicion detallada del dataset, ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional, con metadatos que indican compatibilidad con endpoints conversacionales.
- Razonamiento en el dominio medico, orientado a tareas de codificacion clinica ICD-10 segun la descripcion del entrenamiento.
- Reparacion de formato de salida, objetivo explicito de esta iteracion (378 pares de formato en el dataset).
- Capacidad de responder a preguntas numericas, segun el autor ("numeric question effects").
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Codificacion clinica ICD-10: el modelo se entreno especificamente con drills de ICD-10, por lo que puede emplearse como asistente para proponer codigos diagnosticos a partir de descripciones textuales, siempre con revision humana dada la advertencia de que no es un diagnostico.
- Normalizacion de salidas estructuradas: los 378 pares de formato del entrenamiento apuntan a corregir respuestas mal formateadas, por lo que resulta adecuado como capa de reparacion de formato en pipelines que exigen salidas consistentes.
- Preguntas numericas en contexto clinico: el autor menciona efectos de preguntas numericas, lo que sugiere uso en consultas cuantitativas (dosis, rangos, valores de laboratorio) con verificacion posterior.
- Prototipado de asistentes medicos conversacionales: al estar en GGUF y ser compatible con endpoints conversacionales, puede desplegarse localmente para experimentar con dialogos multi-turno en entornos de desarrollo.
- Evaluacion de tecnicas de fine-tuning: con resultados held-out publicados (top-1 25 %, top-3 50 %, top-5 50 %), sirve como caso de estudio para medir el impacto de ajustes de formato y datos especificos en modelos de 4B.
- Despliegue en entornos con recursos limitados: un modelo de ~4B en GGUF de 2,5 GB puede ejecutarse en hardware modesto para pruebas internas, aunque su fiabilidad clinica es baja.

## Benchmarks y rendimiento

El autor reporta una evaluacion held-out de n=20 en la model card:

| Metrica | Valor |
|---|---|
| Top-1 | 25 % |
| Top-3 | 50 % |
| Top-5 | 50 % |
| Problemas de formato | 11/20 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio GGUF ocupa 2,5 GB, lo que sugiere que la cuantizacion incluida cabe en GPUs con 4-6 GB de VRAM.
- GPU recomendadas: no disponible en la informacion; por escala (~4B), cabria en GPUs consumer como RTX 3060, RTX 4060 o superiores, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: probablemente si, dado el tamano de 2,5 GB del artefacto GGUF, aunque no se especifica la cuantizacion exacta.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; los metadatos indican compatibilidad con endpoints conversacionales. vLLM y TGI no estan confirmados para este artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9 Format-Repair Safety v2 | 3.880.263.168 | no disponible | top-1 25 %, top-3 50 % (n=20) | no disponible | GGUF en Hugging Face, 0 descargas |
| MedGemma-4B-it (modelo base) | ~4B | no disponible | no disponible | Google Health AI Developer Foundation terms | publico en Hugging Face |
| MedDroid-v9 (iteracion previa) | no disponible | no disponible | no disponible | no disponible | referenciado por el autor |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del modelo base declarado.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo "no es un diagnostico"; no debe usarse para decisiones clinicas sin supervision profesional.
- Los resultados held-out son bajos (top-1 25 %, top-3 50 %) y los problemas de formato afectan a 11 de 20 casos, lo que indica fiabilidad limitada incluso en la tarea para la que fue ajustado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero relevante en un modelo medico de 4B con ajuste fino acotado.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible; los idiomas soportados no se especifican.
- Restricciones de licencia: la licencia del artefacto no esta declarada en los metadatos del Hub; el modelo base esta sujeto a Google Health AI Developer Foundation terms, cuyas condiciones de uso comercial deben verificarse antes de produccion.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado, lo que sugiere que no ha sido validado por la comunidad.
- Los metadatos de fecha de creacion y actualizacion (2026-12-28) deben tratarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/jimmykis/meddroid-v9-format-repair-safety-v2
- Resultado de busqueda web no relacionado con el modelo (Instagram): https://about.instagram.com/
