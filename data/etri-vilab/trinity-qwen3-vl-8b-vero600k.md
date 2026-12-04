# etri-vilab/Trinity-Qwen3-VL-8B-Vero600K

## Resumen

Trinity-Qwen3-VL-8B-Vero600K es un modelo vision-lenguaje de 8.767 millones de parámetros desarrollado por el laboratorio ETRI-VILAB, resultado de aplicar el método Trinity sobre el modelo base Qwen3-VL-8B-Instruct. Trinity es un bucle de aprendizaje por refuerzo auto-evolutivo en el que un mismo modelo desempeña tres roles (Questioner, Solver y Verifier) y aprende a partir de imágenes sin etiquetas, sin necesidad de pares pregunta-respuesta anotados. Este checkpoint concreto se ha entrenado sobre el corpus de imágenes Vero-600K.

La relevancia del modelo radica en su enfoque de entrenamiento: en lugar de depender de datasets supervisados costosos, el modelo genera sus propias preguntas a partir de imágenes crudas, las responde y se autoevalúa mediante un Verifier que es una copia EMA (media móvil exponencial) de la propia política. Esto permite mejorar capacidades de razonamiento matemático y científico multimodal de forma autónoma. Según la model card, el modelo supera al base Qwen3-VL-8B-Instruct en varios benchmarks, con incrementos de +12,8 puntos en MathVerse, +12,6 en MMMU y +8,6 en SciVQR-Bio.

El checkpoint liberado es únicamente el rol Solver, es decir, un modelo Qwen3-VL estándar que responde con razonamiento paso a paso y una respuesta final enmarcada. Está pensado para tareas de razonamiento visual en matemáticas y ciencias, y se distribuye con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen3-VL) |
| Parámetros totales | 8.767.123.696 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (la evaluación usa max_model_len de 131.072 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3-VL-8B-Instruct, un transformer multimodal que procesa imágenes y texto para generar respuestas. Sobre esta base, ETRI-VILAB aplica el método Trinity, un bucle de aprendizaje por refuerzo con GSPO (Group Sequence Policy Optimization) en el que la política actúa como Questioner, Solver y Verifier simultáneamente. El Verifier es una copia EMA de la política, sin etiquetas ni juez externo. El entrenamiento se realiza sobre imágenes del corpus Vero-600K sin usar sus preguntas, respuestas ni trazas de razonamiento: solo las imágenes crudas.

El proceso funciona así: el Questioner propone G pares pregunta-respuesta candidatos por imagen; el Verifier filtra los que están fundamentados en la imagen y son correctos, seleccionando el más difícil; el Solver responde K veces y el Verifier puntúa las respuestas. Las recompensas R_Q (calidad de la pregunta) y R_S (calidad de la respuesta) guían una actualización conjunta GSPO, tras la cual el Verifier se actualiza como EMA de la política. Se aplican mecanismos de resolución de disputas: si al menos el 75 % de las respuestas del Solver coinciden en un valor distinto al de referencia y se marcan como incorrectas, el Verifier vuelve a resolver el problema y puede corregir la referencia. El entrenamiento consta de 300 pasos de RL sobre Vero-600K.

## Capacidades

- Generación de texto y razonamiento multimodal: responde preguntas sobre imágenes con razonamiento paso a paso y respuesta final enmarcada.
- Razonamiento matemático visual: resolución de problemas matemáticos presentados en imágenes (MathVision, MathVerse, MathVista).
- Razonamiento científico: preguntas de ciencia y biología a partir de imágenes (SciVQR-Bio, MME-SCI).
- Comprensión de imágenes y texto combinados (image-text-to-text).
- Modo de razonamiento con etiquetas think, según el protocolo de evaluación descrito.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el razonamiento paso a paso está presente.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: el checkpoint es únicamente el rol Solver; no incluye los roles Questioner ni Verifier en despliegue.

## Casos de uso

- Resolución de problemas matemáticos a partir de imágenes: el modelo puede recibir una foto de un problema de matemáticas y generar la solución paso a paso con respuesta final, adecuado por sus mejoras en MathVision (+5,5) y MathVerse (+12,8) frente al base.
- Asistencia en educación científica: interpretación de diagramas, gráficos y figuras de biología o ciencia para responder preguntas, respaldado por las mejoras en SciVQR-Bio (+8,6) y MME-SCI.
- Análisis de figuras y tablas en documentos técnicos: el modelo puede extraer información de imágenes y razonar sobre ella, útil en revisión de papers o informes.
- Tutoría interactiva multimodal: conversaciones multi-turno donde el usuario sube imágenes de ejercicios y el modelo guía la resolución con razonamiento explícito.
- Evaluación automática de razonamiento visual en investigación: sirve como modelo de referencia para experimentos de RL auto-evolutivo y comparación de métodos, dado que el checkpoint es reproducible con el protocolo descrito.
- Prototipado de aplicaciones de visión-lenguaje con requisitos de razonamiento: al ser un modelo de 8,7 mil millones de parámetros con licencia Apache 2.0, puede integrarse en pipelines de investigación y desarrollo sin restricciones comerciales.
- Generación de datos sintéticos de razonamiento: el modelo puede producir trazas de razonamiento paso a paso sobre imágenes para aumentar datasets de entrenamiento.

## Benchmarks y rendimiento

Resultados de la Tabla 1 del paper (precisión, %), comparando con el modelo base y alternativas:

| Modelo | MathVision | MathVerse | MathVista | MMMU | EMVista | SciVQR-Bio | MME-SCI |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Qwen3-VL-8B-Instruct (base) | 52,3 | 58,2 | 76,7 | 57,0 | 44,8 | 56,7 | 19,0 |
| MM-Zero | 39,6 | 45,1 | 67,2 | 58,3 | 45,0 | 62,5 | 17,6 |
| DPE | 53,9 | 57,2 | 76,2 | 69,1 | 44,1 | 60,8 | 20,4 |
| Trinity (Vero-600K) | 57,8 | 71,0 | 79,6 | 69,6 | 47,0 | 65,3 | 20,3 |

La model card indica que la reevaluación de este checkpoint en EMVista da 47,35 (4 muestras por ítem; el paper reporta 47,0). Los resultados son de una sola ejecución y el protocolo de evaluación separa generación y re-puntuación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 8,767 mil millones de parámetros en safetensors (17,5 GB en fp16/bf16), se requiere al menos esa cantidad para pesos completos.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPU con 24 GB o más en precisión reducida, pero no se confirma.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del repo (17,5 GB) sugiere que podría caber en GPUs de 24 GB con cuantización, pero no hay datos oficiales.
- Opciones de despliegue: se menciona el backend vLLM en el protocolo de evaluación (lmms-eval con vLLM), lo que indica compatibilidad con vLLM; no se detallan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MathVerse | MMMU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Trinity-Qwen3-VL-8B-Vero600K | 8,767 M | no disponible | 71,0 | 69,6 | Apache 2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct (base) | ~8 B | no disponible | 58,2 | 57,0 | no disponible en la información | Hugging Face |
| MM-Zero | no disponible | no disponible | 45,1 | 58,3 | no disponible | no disponible |
| DPE | no disponible | no disponible | 57,2 | 69,1 | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; el razonamiento paso a paso no elimina la posibilidad de respuestas incorrectas.
- El checkpoint liberado es únicamente el rol Solver; no incluye el Verifier ni el Questioner, por lo que no reproduce el bucle auto-evolutivo en despliegue.
- Los resultados de benchmarks son de una sola ejecución y con un protocolo de re-puntuación específico; la métrica integrada de lmms-eval es notablemente inferior para modelos en modo thinking, según la model card.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3-VL-8B-Instruct.
- No hay información sobre sesgos conocidos, latencia, throughput ni cuantizaciones soportadas.
- El modelo se ha entrenado sobre Vero-600K; su generalización a otros dominios visuales no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/etri-vilab/Trinity-Qwen3-VL-8B-Vero600K
- Paper Trinity: https://arxiv.org/abs/2610.04469
- Paper adicional (arXiv:2604.04917): https://arxiv.org/abs/2604.04917
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Checkpoint OmniScience: https://huggingface.co/etri-vilab/Trinity-Qwen3-VL-8B-OmniScience
- Checkpoint Qwen2.5-VL-7B-Vero600K: https://huggingface.co/etri-vilab/Trinity-Qwen2.5-VL-7B-Vero600K
- lmms-eval: https://github.com/EvolvingLMMs-Lab/lmms-eval
