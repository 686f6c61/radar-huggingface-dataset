# JeesonDK/minicpm5-conversation-v3

## Resumen

minicpm5-conversation-v3 es un ajuste fino completo (full fine-tune) del modelo openbmb/MiniCPM5-1B, publicado por el usuario JeesonDK en Hugging Face. El modelo está especializado en generar guiones de conversación de dos voces (A y B) anclados a documentos: el turno A reproduce frases literales de una página y el turno B formula preguntas sobre ese contenido. Su propósito declarado es alimentar el modo de conversación de la aplicación PageReader en iPhone.

El modelo parte de MiniCPM5-1B, una arquitectura transformer de aproximadamente 1.080 millones de parámetros, y se ha entrenado con 690 ejemplos generados por un modelo profesor (qwen4-35b-a3b servido con vLLM) y validados para cumplir estrictamente el formato alterno A, B, A, B. La relevancia de esta ficha es limitada pero concreta: se trata de un modelo muy pequeño, de licencia Apache 2.0, orientado a una tarea de nicho (lectura de documentos con diálogo guiado) y con resultados de evaluación held-out publicados por el autor.

El repositorio ocupa 2,2 GB y se distribuye en formato safetensors con arquitectura llama. No hay información pública sobre descargas ni interacciones, y la model card no detalla idiomas soportados ni benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia llama, base MiniCPM5-1B) |
| Parametros totales | 1.080.632.832 (~1,08 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (rope_theta configurado a 5.000.000 según la model card) |
| Tipos de cuantizacion | No especificados por el autor; la model card propone conversión a MLX de 5 bits (group size 64, dtype float16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (conversión a MLX documentada) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de todos los parámetros de openbmb/MiniCPM5-1B, un transformer denso de 1,08 B de parámetros. El entrenamiento consistió en 2.000 pasos con batch 1 y acumulación de gradiente 4, tasa de aprendizaje 1e-5 con planificación coseno. Las etiquetas se construyeron como prompt explícito más completado completo más token EOS, de modo que el prefijo inicial "A: " forma parte del entrenamiento y el prompt de entrenamiento coincide con el de evaluación.

Los datos de entrenamiento son 690 ejemplos generados por un modelo profesor (qwen4-35b-a3b vía vLLM), cada uno validado para cumplir el formato estricto A, B, A, B, con turnos A compuestos por frases literales de la página y turnos B compuestos por preguntas. La composición es de 129 ejemplos procedentes de páginas PDF de fixtures CC0 (ejecución original) y 507 ejemplos adicionales de 58 páginas nuevas, con pasajes de dominio público de Project Gutenberg (ebooks 1342, 2701, 11, 84 y 345) y PDF de fixtures CC0. Se reservaron 54 ejemplos de las páginas originales como conjunto de evaluación held-out, nunca vistos durante el entrenamiento.

No se documenta el uso de RLHF, DPO ni otras técnicas de alineación. La innovación técnica destacable es la construcción de etiquetas para garantizar que el modelo aprenda el formato de apertura del turno A, y la nota de conversión a MLX: es necesario parchear el valor `rope_theta` de nivel superior a partir de `rope_parameters`, porque mlx-lm 0.32.2 recurre por defecto a 10.000 en lugar de los 5.000.000 de MiniCPM5.

## Capacidades

- Generación de guiones de conversación de dos voces con formato estricto A, B, A, B.
- Anclaje literal a documentos: los turnos A reproducen frases verbatim de la página proporcionada.
- Formulación de preguntas en los turnos B sobre el contenido de la página.
- Especialización en lectura de documentos (modo page-reader).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles (la model card no especifica idiomas; los datos de entrenamiento son en inglés, con pasajes de Gutenberg y fixtures).

## Casos de uso

- Modo conversación de PageReader en iPhone: el modelo genera alternancias A/B a partir de una página de documento para guiar al usuario en la lectura, con turnos A que citan frases literales y turnos B que plantean preguntas. Es su caso de uso declarado y para el que se entrenó.
- Aplicaciones de lectura asistida en dispositivos móviles: al ser un modelo de ~1 B de parámetros, puede ejecutarse en el propio dispositivo (por ejemplo, vía MLX en Apple Silicon) sin depender de la nube, lo que encaja con un flujo de lectura sin conexión.
- Generación de material de estudio a partir de PDF: el patrón A/B produce pares de afirmación y pregunta que pueden convertirse en tarjetas de repaso o cuestionarios a partir de pasajes concretos.
- Prototipado de asistentes de lectura para bibliotecas digitales: con pasajes de dominio público (Gutenberg) el modelo puede generar diálogos de comprensión lectora sobre textos clásicos.
- Evaluación de pipelines de ajuste fino: sirve como ejemplo reproducible de fine-tune completo de un modelo de 1 B con datos sintéticos generados por un profesor y validación estricta de formato.
- Investigación sobre anclaje a documentos (grounding): el conjunto held-out y las métricas de grounding verbatim permiten estudiar hasta qué punto un modelo pequeño puede citar texto literal de forma fiable.

## Benchmarks y rendimiento

La model card publica una evaluación held-out de 54 ejemplos (media de dos ejecuciones muestreadas):

| Metrica | minicpm5-conversation-v3 | Base openbmb/MiniCPM5-1B |
|---|---|---|
| Formato estricto (exactamente A, B, A, B) | 52/54 | 4/54 |
| Correccion de roles (A afirmaciones, B preguntas) | 43-44/54 | 1/54 |
| Anclaje verbatim de los turnos A | 45-46/54 | 0/54 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (float16/bfloat16): aproximadamente 2,2 GB para los pesos, más overhead de contexto y activaciones; en la práctica, unos 3-4 GB.
- En cuantización de 5 bits (MLX, group size 64): el peso se reduce a aproximadamente 0,7-0,8 GB, por lo que cabe holgadamente en cualquier GPU consumer moderna y en dispositivos Apple Silicon.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradas para el tamaño del modelo.
- Cabe en GPU consumer: sí, en todas las gamas actuales, incluso en GPUs de portátil con 4-6 GB.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI y mlx-lm (el autor documenta la conversión con mlx-lm 0.32.2 y el parche de `rope_theta`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minicpm5-conversation-v3 | ~1,08 B | No disponible (rope_theta 5.000.000) | Formato 52/54, roles 43-44/54, grounding 45-46/54 (held-out propio) | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM5-1B (base) | ~1,08 B | No disponible | Formato 4/54, roles 1/54, grounding 0/54 (mismo held-out) | Apache 2.0 (según el modelo base) | Hugging Face |
| Modelos generalistas de ~1 B (p. ej. Qwen o Llama de tamaño similar) | ~1 B | Variable según modelo | No evaluados en este held-out | Variable | Hugging Face |

La comparativa solo es significativa frente al modelo base, ya que el held-out es específico de esta tarea. No hay datos disponibles para comparar con alternativas generalistas en el mismo conjunto de evaluación.

## Limitaciones y advertencias

- Modelo de nicho: entrenado exclusivamente para el formato A, B, A, B de conversación anclada a documentos; fuera de ese patrón su comportamiento no está caracterizado.
- Riesgo de alucinación en el anclaje: aunque el 45-46/54 de los turnos A son verbatim, entre 8 y 9 de cada 54 no lo son, por lo que no debe asumirse que toda cita sea literal sin verificación.
- Corrección de roles imperfecta: en 10-11 de 54 casos el modelo confunde afirmaciones y preguntas.
- Conjunto de evaluación pequeño (54 ejemplos) y generado por un modelo profesor; los resultados pueden no generalizar a documentos muy distintos de los PDF de fixtures y pasajes de Gutenberg usados en entrenamiento.
- Idiomas: no disponibles; los datos de entrenamiento son en inglés, por lo que el rendimiento en castellano no está garantizado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base openbmb/MiniCPM5-1B.
- Sin información sobre sesgos, seguridad ni filtrado de contenido.
- La conversión a MLX requiere parchear `rope_theta` manualmente; sin ese parche, mlx-lm usa 10.000 en lugar de 5.000.000, lo que degrada el comportamiento en contextos largos.
- Repositorio sin descargas ni interacciones: no hay evidencia de uso en producción ni validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/JeesonDK/minicpm5-conversation-v3
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Repositorio mlx-lm (conversión MLX): https://github.com/ml-explore/mlx-lm
- Project Gutenberg (fuente de datos de dominio público): https://www.gutenberg.org
- vLLM (servidor de inferencia usado para generar los datos): https://github.com/vllm-project/vllm
