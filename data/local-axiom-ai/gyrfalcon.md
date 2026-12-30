# Local-Axiom-AI/gyrfalcon

## Resumen

Gyrfalcon es un ajuste fino (finetune) de Qwen3.5-9B desarrollado por Local-Axiom-AI y publicado en Hugging Face el 27 de diciembre de 2026 bajo licencia Apache 2.0. Su objetivo es la tutoria academica: en lugar de entregar la respuesta directa, el modelo guia al usuario hacia la solucion mediante problemas de ejemplo y pasos intermedios, con un tono deliberadamente mas natural y menos formal que el de un asistente profesional.

El modelo cuenta con 8.953.803.264 parametros (aproximadamente 8,95 mil millones) y se distribuye en formato GGUF, con un repositorio de 9,5 GB. La model card no especifica la longitud de contexto, los idiomas soportados ni la arquitectura interna, aunque al derivar de Qwen3.5-9B hereda la familia transformer de Qwen. Resulta relevante para desarrolladores que necesiten un asistente educativo conversacional autoalojable, con soporte de endpoints compatibles y capacidad de mantener conversaciones multi-turno.

El pipeline de datos se construyo a partir de unos 20.000 registros de OpenThoughts3 math, OpenThoughts3 code y stem-reasoning-complex de DmitriyYurckML, generando respuestas sinteticas con un system prompt personalizado, filtrando fugas de respuestas y ampliando a conversaciones de hasta 6 turnos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles no disponibles) |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Gyrfalcon parte de `Qwen/Qwen3.5-9B` y se entreno mediante QUAT (fine-tuning cuantizado) por limitaciones de hardware del autor y por la calidad favorable en la precision de inferencia. Se realizaron dos epocas sobre el dataset, aunque la primera mostro mejor precision en el conjunto de retencion (held-out) y mejor generalizacion que la segunda; el autor recomienda implicitamente la primera epoca.

El dataset se construyo en cuatro fases: (1) muestreo de aproximadamente 20.000 registros de preguntas de OpenThoughts3 math, OpenThoughts3 code y stem-reasoning-complex; (2) generacion sintetica con un system prompt orientado a la tutoria, mezclando muestras con y sin razonamiento; (3) pasada de control para detectar y corregir fugas de respuestas, lenguaje inadecuado, gramatica demasiado formal y analogias incorrectas; y (4) conversion a multi-turno reutilizando preguntas reales de seguimiento, ajustadas al contexto, hasta 6 turnos (aunque la mayoria no alcanzo ese maximo). No se especifican el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional orientada a tutoria academica, con guia paso a paso en lugar de respuestas directas.
- Resolucion guiada de problemas de matematicas, ciencias (STEM) y programacion, usando ejemplos y analogias.
- Razonamiento con y sin modo de pensamiento (la model card menciona muestras generadas con y sin "thinking"; el modelo puede usar etiquetas think).
- Conversaciones multi-turno de hasta 6 turnos (segun el diseno del dataset).
- Tono natural y menos profesional, disenado para reducir la distancia percibida con el estudiante.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.
- Multilingue: no disponible.

## Casos de uso

- Tutoria de matematicas en linea: el modelo puede guiar al estudiante mediante preguntas socraticas y ejemplos previos, evitando entregar la solucion final y fomentando el aprendizaje activo.
- Apoyo en asignaturas STEM: apropiado para problemas de fisica, quimica o biologia complejos, donde el modelo descompone el problema en pasos y ofrece analogias del mundo real.
- Ensenanza de programacion con correccion guiada: el modelo puede senalar errores en el codigo del estudiante y plantear pistas en lugar de reescribir la solucion, algo util en cursos introductorios y plataformas de ejercicios.
- Asistente educativo autoalojado: al publicarse en GGUF, puede desplegarse en infraestructura local o un nodo con GPU, sin depender de APIs externas, y gestionar conversaciones multi-turno con el estudiante.
- Entrenamiento de tutores humanos: se emplea como simulador de estudiantes que generan preguntas de seguimiento realistas, util para formar a profesores o calibrar su capacidad de explicar.
- Prototipado de sistemas de recomendacion pedagogica: el modelo puede integrarse en entornos de aprendizaje adaptativo para proponer problemas de dificultad creciente, dado su entrenamiento sobre STEM y codigo.
- Evaluacion de politicas de respuesta en contexto educativo: su tendencia a no filtrar respuestas directas lo hace idoneo para testear filtros de contenido en plataformas academicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en cuantizacion Q4: aproximadamente 5,5-6,5 GB; en Q8: aproximadamente 9-10 GB; en FP16: aproximadamente 17-18 GB (estimacion por el tamano de 8,95 B de parametros y el repo de 9,5 GB en GGUF).
- GPU recomendadas: NVIDIA RTX 4090 o RTX 3090 (24 GB) en cuantizaciones Q8 o FP16 ligeras; A100 40/80 GB o H100 para FP16 y batched inference con contexto largo.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB en cuantizacion Q4 (RTX 3070, RTX 4060 Ti, RTX 4070 y superiores); con Q8 se recomienda 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para despliegues compatibles con endpoints (tag `endpoints_compatible`) se puede usar vLLM o TGI si se dispone del formato original de Qwen3.5-9B, aunque el repo solo incluye GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Gyrfalcon | ~8,95 B | no disponible | Apache 2.0 | GGUF | Tutoria academica |
| Qwen3.5-9B (base) | ~9 B | no disponible | Apache 2.0 | safetensors, GGUF | Asistente generalista |
| OpenThoughts3-based models | no disponible | no disponible | variable | variable | Razonamiento math/code |
| stem-reasoning-complex finetunes | no disponible | no disponible | variable | variable | Razonamiento STEM |

No se dispone de informacion publica sobre benchmarks que permita una comparativa cuantitativa con alternativas; las filas anteriores reflejan la base conocida de Gyrfalcon y las fuentes de su dataset.

## Limitaciones y advertencias

- El modelo prioriza el estilo dialogico y puede ofrecer menos precision en tareas de respuesta directa que Qwen3.5-9B sin ajustar, dado que esta disenado para no entregar soluciones completas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3.5 puede heredar los sesgos de la base.
- Riesgo de alucinacion: presente, especialmente al generar analogias y problemas de ejemplo; el autor detecto analogias incorrectas durante el filtrado de datos, lo que sugiere que el fenomeno persiste.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que complica planificar despliegues multi-turno largos.
- Idiomas soportados: no documentados; el modelo card esta en ingles y el pipeline se construyo sobre datasets en ingles, por lo que el rendimiento en castellano o en otros idiomas no esta garantizado.
- Licencia: Apache 2.0 permite uso comercial y modificaciones, con atribucion; no obstante, debe verificarse que la base Qwen3.5-9B mantenga la misma licencia en el momento de la reutilizacion.
- Para produccion: solo se ofrece GGUF; los parametros de cuantizacion concretos y el contexto maximo no se detallan, por lo que conviene validar calidad en pruebas propias antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Local-Axiom-AI/gyrfalcon
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset OpenThoughts3 math: no disponible (enlace no proporcionado)
- Dataset OpenThoughts3 code: no disponible (enlace no proporcionado)
- Dataset stem-reasoning-complex de DmitriyYurckML: no disponible (enlace no proporcionado)
- Papers, blogs y repos adicionales: no disponibles en la informacion proporcionada
