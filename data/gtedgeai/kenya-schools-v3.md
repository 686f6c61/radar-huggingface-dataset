# gtedgeai/Kenya-Schools-v3

## Resumen

Kenya Schools v3 es un ajuste fino supervisado (LoRA SFT fusionado) de Gemma 4 12B orientado a agentes educativos para el sistema CBC/KICD de noveno grado de Kenia. Lo desarrolla GT Edge AI y está pensado para cuatro roles concretos: tutores de asignatura, un Discovery Coach, un Career Discovery Coach y un Teacher Copilot. El modelo parte del checkpoint interno v2 del mismo autor y se distribuye únicamente en formato GGUF cuantizado con llama.cpp, lo que lo hace desplegable en hardware modesto.

El interés técnico está en que demuestra un flujo de post-entrenamiento muy ligero (234 filas de entrenamiento en total) sobre un modelo base de 11.900 millones de parámetros, con evaluación rigurosa sobre preguntas retenidas. La mejora medida en alineación con respuestas aprobadas por el centro escolar es de +5,4 puntos en Q4_K_M, incluyendo +6,5 puntos en las 11 preguntas que el modelo nunca vio durante el entrenamiento.

No se trata de un modelo generalista: está especializado en currículo keniano de noveno grado y en prompts de agente definidos por el centro. Su licencia Apache 2.0 (heredada de Gemma 4) permite uso comercial, pero su valor real depende de si el caso de uso encaja con ese dominio educativo concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 12B), ajuste LoRA SFT fusionado |
| Parametros totales | 11.907.350.576 (11,9 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (configuracion de evaluacion); contexto nativo de Gemma 4 no disponible en la informacion |
| Tipos de cuantizacion | Q4_K_M (imatrix), Q5_K_M (imatrix), Q6_K (imatrix) |
| Idiomas soportados | en, sw, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); no se publican safetensors del ajuste |
| Tamano del repo | 25,7 GB |
| Ficheros | Q4_K_M 7,4 GB; Q5_K_M 8,5 GB; Q6_K 9,8 GB; Modelfile para Ollama |
| Modelo base | google/gemma-4-12B-it |
| Descargas | 780 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 12B instruct de Google, un transformer decoder-only de 11,9 B de parámetros. El ajuste se realizó con Unsloth sobre una NVIDIA DGX Spark (GB10): LoRA SFT durante 2 épocas, learning rate 1e-4, con fusión posterior de los adaptadores. El punto de partida fue el checkpoint interno Kenya Schools v2 del mismo autor, no directamente el modelo base de Google.

El conjunto de entrenamiento es muy reducido: 234 filas en total. De ellas, 72 corresponden a respuestas de Qwen3.5 9B para 36 de las 39 preguntas de entrenamiento (cada una usada dos veces), revisadas y aprobadas por un centro escolar asociado y redactadas con los prompts de agente del centro y contexto curricular KICD de noveno grado. Las otras 162 filas son ejemplos de replay extraídos de v2 para preservar kiswahili y otras habilidades y mitigar el olvido catastrófico. Tres de las 39 preguntas se descartaron tras revisión (una recomendación de herramienta dudosa, una respuesta fuera de tarea y una sin la introducción del coach). Las 11 preguntas retenidas para evaluación nunca se usaron en entrenamiento. Las cuantizaciones se generaron con llama.cpp usando importance matrix.

## Capacidades

- Generación de texto conversacional en inglés, kiswahili y francés, con foco en contenido curricular de noveno grado (CBC/KICD).
- Tutoría de asignatura: Humanities/Social Studies, Mathematics, English, French, Pre-Technical Studies.
- Rol de Discovery Coach y Career Discovery Coach: orientación vocacional y de descubrimiento con introducción de rol incluida en las respuestas entrenadas.
- Teacher Copilot: apoyo a docentes (área con menor rendimiento en la evaluación).
- Respuestas multi-turno dentro de una ventana de 8.192 tokens.
- Soporte de tool calling: no confirmado explícitamente; la model card menciona una respuesta descartada por "recomendación de herramienta dudosa", lo que sugiere uso de herramientas en los prompts, pero no se documenta soporte formal.
- Capacidades de agente multi-paso: no documentadas.
- Modo thinking, visión o audio: no disponibles en la información.

## Casos de uso

- Tutoría de matemáticas de noveno grado: el modelo responde con el estilo y el contexto curricular KICD aprobados por el centro, lo que reduce la deriva respecto al currículo oficial en comparación con el Gemma 4 sin ajustar.
- Apoyo en Humanities/Social Studies: es una de las áreas con mayor ganancia tras el ajuste, adecuada para preguntas sobre constitución, geografía e historia de Kenia dentro del temario de Grade 9.
- Práctica de inglés y francés: útil para ejercicios de conjugación y redacción, aunque en francés se detectaron fallos de conjugación en la evaluación, por lo que requiere revisión docente.
- Orientación vocacional (Career Discovery Coach): el modelo incorpora la introducción de rol y el tono del coach entrenado, lo que permite desplegar un asistente de descubrimiento de carrera sin ingeniería de prompts adicional.
- Asistente para docentes (Teacher Copilot): generación de material y respuestas de referencia, con la advertencia de que es el área con peor resultado en la evaluación y solo se probó con 2 preguntas.
- Despliegue en hardware de borde o aula: con Q4_K_M (7,4 GB) cabe en una GPU de consumo de 12 GB o en una DGX Spark, y corre en llama.cpp u Ollama con 26 tokens/s y 0,34 s hasta el primer token, suficiente para uso interactivo en un aula.
- Evaluación comparativa de pipelines de post-entrenamiento: el modelo sirve como caso de estudio reproducible de SFT ligero con datos aprobados por dominio y evaluación sobre preguntas retenidas.

## Benchmarks y rendimiento

Evaluación sobre 50 preguntas escolares (11 retenidas del entrenamiento), juez gpt-oss 120B a temperatura 0, puntuación de alineación 0-100 con la referencia de Qwen3.5 9B aprobada por el centro. Inferencia con llama.cpp llama-server en una DGX Spark (GB10), contexto 8192, todas las capas en GPU, una petición a la vez, temperatura 0,3, máximo 3.500 tokens.

| Modelo | Alineacion (50) | Correctas | Retenidas (11) | Entrenadas (39) | TTFT medio | Tiempo/respuesta | Tokens/s |
|---|---|---|---|---|---|---|---|
| Gemma 4 12B sin ajustar Q4_K_M | 77,1 | 98% | 83,2 | 75,4 | 0,33 s | 16,7 s | 26,2 |
| Kenya Schools v3 Q4_K_M | 82,5 | 98% | 89,7 | 80,4 | 0,34 s | 18,1 s | 26,1 |
| Gemma 4 12B sin ajustar Q5_K_M | 76,6 | 98% | 80,8 | 75,4 | 0,35 s | 18,5 s | 22,9 |
| Kenya Schools v3 Q5_K_M | 81,3 | 94% | 87,3 | 79,6 | 0,36 s | 20,3 s | 22,9 |
| Gemma 4 12B sin ajustar Q6_K | 78,9 | 98% | 88,6 | 76,2 | 0,39 s | 22,1 s | 19,2 |
| Kenya Schools v3 Q6_K | 80,5 | 90% | 89,8 | 77,9 | 0,40 s | 24,6 s | 19,3 |

Referencia Qwen3.5 9B (Ollama, no directamente comparable): 0,53 s TTFT, 15,1 s por respuesta, 37,9 tokens/s.

Lectura de los datos: la alineación sube en todas las cuantizaciones (+5,4 en Q4_K_M, +4,7 en Q5_K_M, +1,6 en Q6_K), pero la corrección cae en las cuantizaciones mayores (98% en Q4_K_M, 94% en Q5_K_M, 90% en Q6_K), con fallos en formas verbales, número de artículo constitucional y conjugación francesa. Las respuestas son un 9% más largas tras el ajuste. El tiempo hasta el primer token no cambia.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~7,4 GB de pesos, en torno a 8-9 GB con overhead de contexto; Q5_K_M ~8,5 GB (10-11 GB con contexto); Q6_K ~9,8 GB (11-12 GB con contexto).
- GPU recomendadas: NVIDIA DGX Spark (GB10, hardware usado en el desarrollo), A100 o H100 para servir varias peticiones concurrentes; RTX 4090 (24 GB) para Q6_K con holgura.
- GPU de consumo: sí. Q4_K_M cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB y superiores; Q6_K requiere 12 GB o más.
- Despliegue: llama.cpp (llama-server) es el entorno validado; se incluye Modelfile para Ollama. vLLM y TGI no están documentados para estos GGUF.
- Rendimiento medido en DGX Spark: 26,1 tokens/s y 0,34 s TTFT con Q4_K_M; 22,9 tokens/s con Q5_K_M; 19,3 tokens/s con Q6_K. Los valores corresponden a una sola petición secuencial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Alineacion (50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kenya Schools v3 Q4_K_M | 11,9 B | 8.192 (eval) | 82,5 | Apache 2.0 | GGUF en HF |
| Gemma 4 12B it (base sin ajustar) | 11,9 B | no disponible | 77,1 | Apache 2.0 (segun la model card) | safetensors y GGUF |
| Qwen3.5 9B (referencia de respuestas) | 9 B | no disponible | no evaluado con el mismo juez | no disponible | no disponible en la informacion |

La comparación con Qwen3.5 9B no es posible en alineación porque se usó como referencia, no como candidato evaluado. Frente al Gemma 4 12B sin ajustar, la ganancia es de +5,4 puntos de alineación a igual corrección (98%) en Q4_K_M.

## Limitaciones y advertencias

- Especializado en un dominio muy estrecho: currículo keniano de Grade 9 y prompts de agente de un centro concreto. Fuera de ese ámbito su ventaja frente al Gemma 4 base es marginal o inexistente.
- Riesgo de alucinación factual: el juez detectó errores en formas verbales, numeración de artículos constitucionales y conjugación francesa, especialmente en Q5_K_M y Q6_K.
- La corrección cae al subir la cuantización (98% en Q4_K_M frente a 90% en Q6_K), lo que contradice la intuición habitual de que más bits implican mejor calidad; el autor recomienda Q4_K_M.
- El área de Teacher Copilot se evaluó con solo 2 preguntas y el modelo ajustado puntuó peor, por lo que no hay evidencia para desplegarlo en ese rol.
- Francés, Pre-Technical Studies y Teacher Copilot son las áreas más débiles según el propio autor.
- 17 de los 50 prompts de evaluación usaron prompts de agente escritos por GT Edge AI en lugar de los del centro (Pre-Technical Studies, Social Studies), lo que limita la validez ecológica de esa parte de la evaluación.
- Entrenamiento con solo 234 filas: riesgo alto de sobreajuste a los estilos de respuesta concretos del centro y de generalización limitada a otros centros o variantes curriculares.
- No se publican safetensors del ajuste, solo GGUF; reentrenar o fusionar requiere partir del modelo base y replicar el pipeline.
- Licencia Apache 2.0 heredada de Gemma 4: verificar los términos de uso de Gemma 4 de Google antes de un despliegue comercial.
- No hay datos sobre sesgos demográficos, seguridad o filtrado de contenido inapropiado para menores, aspecto crítico en un producto educativo.
- No se documenta soporte de tool calling ni de razonamiento multi-paso, pese a que los prompts de agente podrían requerirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gtedgeai/Kenya-Schools-v3
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Sitio del autor: https://gtedge.ai
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
