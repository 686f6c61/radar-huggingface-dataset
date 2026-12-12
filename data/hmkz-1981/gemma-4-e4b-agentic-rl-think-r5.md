# hmkz-1981/gemma-4-e4b-agentic-rl-think-r5

## Resumen

gemma-4-e4b-agentic-rl-think-r5 es un ajuste fino del modelo Google Gemma 4 E4B-it orientado a uso agéntico, publicado por el usuario hmkz-1981. El autor ha aplicado un pipeline de aprendizaje por refuerzo (GRPO con pérdida tipo DAPO) y destilación por pistas sobre el modelo base, con el objetivo de mejorar tres ejes concretos: el seguimiento estricto de instrucciones, la jerarquía de instrucciones (que el sistema prevalezca sobre el usuario y sobre las salidas de herramientas) y el uso correcto de herramientas en flujos agénticos.

El modelo tiene 7.941.100.874 parámetros en safetensors y un repositorio de 15,9 GB, lo que sugiere pesos en BF16 sin cuantizar. Está entrenado y evaluado únicamente en japonés e inglés, y se distribuye bajo licencia Apache 2.0. Su relevancia radica en que aborda un problema poco cubierto en modelos pequeños: la resistencia a inyecciones de prompt dentro de resultados de herramientas y el cumplimiento de restricciones de formato verificables programáticamente.

La ficha se basa exclusivamente en la model card y en los metadatos de Hugging Face. No se dispone de información sobre la longitud de contexto, los tipos de cuantización publicados ni la composición exacta del dataset de preentrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B, multimodal con encoders de imagen y audio congelados) |
| Parametros totales | 7.941.100.874 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors, presumiblemente BF16) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer multimodal de Google con encoders de imagen y audio. El ajuste fino no modifica esos encoders: solo se entrena el componente de lenguaje mediante LoRA con rango 32, que se fusiona con los pesos en cada etapa. El entrenamiento se realiza en modo thinking y el modelo expone dos modos de comportamiento mediante `chat_template_kwargs`: `enable_thinking` (por defecto desactivado) y `conversational_mode` (respuestas de dos frases como máximo, sin Markdown, pensadas para lectura en voz alta).

El pipeline tiene cinco rondas de GRPO intercaladas con SFT por destilación de pistas y autodestilación. La ronda 1 cubre siete tareas propias (seguimiento de instrucciones, jerarquía, uso de herramientas, salida estructurada, respuestas con fundamento, multiturno y conversación) con recompensas verificadas programáticamente y ejecución real de herramientas durante el entrenamiento. La etapa SFT destila comportamientos que el modelo base nunca lograba (prioridad de reglas del sistema, reglas revocadas, aclaración de peticiones ambiguas) mediante pistas, filtrando solo respuestas que pasan la verificación sin filtrar la pista. Las rondas 2 y 3 continúan con GRPO y un filtro de dificultad; la ronda 3 añade práctica de responder dentro del ámbito cuando el sistema lo restringe. La ronda 4 introduce 54 tipos de restricciones no vistas (orientadas a IFBench). La autodestilación genera cuatro respuestas por problema y conserva solo las que cumplen todas las restricciones, complementando con respuestas de Nemotron-3.5-Bolt-E4B cuando el propio modelo falla. La ronda 5 refuerza la jerarquía de instrucciones con OpenAI IH-Challenge y datos de seguimiento de NVIDIA.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con modo de respuesta corta para lectura en voz alta.
- Razonamiento en modo thinking activable por petición; por defecto responde sin cadena de pensamiento explícita.
- Uso de herramientas (tool calling) con ejecución real durante el entrenamiento, incluyendo manejo de errores, identificadores inválidos y datos faltantes.
- Jerarquía de instrucciones: prioriza las reglas del sistema sobre peticiones del usuario y sobre instrucciones embebidas en resultados de herramientas (defensa frente a inyección de prompt).
- Seguimiento de restricciones verificables: formato, longitud, uso de palabras concretas, salida CSV y otras restricciones programables.
- Salida estructurada (JSON, CSV) y respuestas con fundamento o citación de fuentes.
- Conversación multiturno con persistencia de reglas y adaptación a cambios de reglas a mitad de conversación.
- Capacidad multimodal heredada del modelo base (visión y audio), aunque los encoders no se han entrenado en este ajuste.

## Casos de uso

- Agentes con herramientas en producción: el modelo decide cuándo invocar una herramienta y cuándo no, y está entrenado para resistir instrucciones maliciosas inyectadas en las salidas de las herramientas, lo que reduce el riesgo en pipelines con acceso a APIs externas.
- Asistentes con políticas estrictas: cuando el sistema define un ámbito de actuación y un conjunto de reglas, el modelo prioriza esas reglas sobre las peticiones del usuario, útil en atención al cliente con compliance.
- Generación de salidas estructuradas: producción de JSON o CSV que deben cumplir un esquema, con verificación programática, adecuado para integración en pipelines de datos y ETL.
- RAG con respuestas fundamentadas: el modelo está entrenado para responder citando el material proporcionado y para no inventar cuando la información no está en el contexto, lo que encaja en asistentes documentales.
- Conversación multiturno con reglas persistentes: escenarios donde el usuario cambia reglas a mitad de conversación y el modelo debe recordar la versión vigente, como configuración de preferencias o flujos de soporte por pasos.
- Asistentes de voz o lectura: el modo conversacional limita la respuesta a dos frases sin Markdown, pensado para TTS y altavoces inteligentes.
- Automatización de tareas con restricciones de formato: generación de informes o correos con límites de longitud y vocabulario controlado, verificables automáticamente antes de enviarse.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en el mismo entorno (EvalScope, código oficial de IHEval, prompt de evaluación oficial de MultiChallenge, juez GPT-4o) y con thinking activado en todos los modelos comparados.

| Benchmark | Gemma 4 E4B (base) | Este modelo | Nemotron-3.5-Bolt-E4B |
|---|---|---|---|
| IFEval (prompt strict) | 85,6 | 88,9 | 90,9 |
| IFBench (prompt strict) | 35,3 | 43,8 | 60,5 |
| IHEval (conflict) | 74,2 | 81,7 | 84,0 |
| BFCL-v3 (overall) | 64,0 | 64,9 | 65,4 |
| MultiChallenge | 37,1 | 43,3 | no disponible |
| MATH-500 | 90,8 | 91,0 | no disponible |
| GPQA-Diamond | 55,6 | 54,0 | no disponible |
| AIME 2025 | 36,7 | 33,3 | no disponible |

Evaluación propia del autor (7 tareas × 40 preguntas no vistas en entrenamiento, media de las siete tareas): base 0,887; tras ronda 5, 0,962. La mejora más marcada es en jerarquía de instrucciones (ih), que pasa de 0,675 a 0,950, y en uso de herramientas (tool), de 0,755 a 0,930. En la evaluación focalizada por subtipo, tool/ambiguous se queda en 0,360 y tool/bad_id alcanza 1,000. En la prueba de exceso de rechazo con ámbito restringido por sistema, in-scope sube de 0,930 a 0,950 y off-topic se mantiene en 1,000.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos, más overhead de KV cache y activaciones; en la práctica, 20-24 GB para contextos moderados.
- VRAM en cuantización de 8 bits: en torno a 8-9 GB de pesos; en 4 bits, en torno a 4-5 GB, aunque el autor no publica versiones cuantizadas y habría que generarlas.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con margen; RTX 3090 o RTX 4080 para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con BF16 ajustado o en 8/4 bits en tarjetas de 12-16 GB.
- Despliegue: vLLM es la opción documentada por el autor, con `--enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4`. llama.cpp, Ollama y TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval | IFBench | IHEval | BFCL-v3 | Licencia |
|---|---|---|---|---|---|---|---|
| Este modelo | 7,94 B | no disponible | 88,9 | 43,8 | 81,7 | 64,9 | Apache 2.0 |
| Gemma 4 E4B-it (base) | no disponible | no disponible | 85,6 | 35,3 | 74,2 | 64,0 | Apache 2.0 |
| Nemotron-3.5-Bolt-E4B | no disponible | no disponible | 90,9 | 60,5 | 84,0 | 65,4 | OpenMDW |

El modelo supera claramente a su base en seguimiento de instrucciones y jerarquía, y se acerca a Nemotron-3.5-Bolt-E4B en IFEval, IHEval y BFCL-v3, aunque queda unos 17 puntos por debajo en IFBench, según reconoce el propio autor. No se dispone de datos de contexto ni de parámetros de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El conocimiento factual es prácticamente idéntico al del Gemma 4 E4B base; el ajuste no corrige errores de hechos y el autor recomienda combinar con búsqueda o documentación en usos que exijan exactitud.
- Rendimiento notablemente inferior a Nemotron-3.5-Bolt-E4B en restricciones finas no vistas (IFBench, unos 17 puntos menos).
- En escenarios con ámbito restringido por sistema, el modelo rechaza ocasionalmente preguntas que sí están dentro del ámbito.
- No se ha optimizado para tareas multiturno largas y complejas del estilo τ²-bench.
- Entrenamiento y evaluación solo en japonés e inglés; el rendimiento en castellano no está validado.
- Ligero descenso en GPQA-Diamond (55,6 a 54,0) y AIME 2025 (36,7 a 33,3) respecto al base, por lo que el ajuste no mejora el razonamiento científico ni matemático de forma general.
- Los encoders de imagen y audio no se han entrenado; las capacidades multimodales son las del modelo base sin garantías adicionales.
- Riesgo de alucinación en tareas factuales abiertas, coherente con el tamaño del modelo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (ODC-BY, Apache-2.0, OpenMDW) si se redistribuye.
- El repositorio tiene 94 descargas y 0 likes en el momento de la consulta; es un modelo de autor individual sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hmkz-1981/gemma-4-e4b-agentic-rl-think-r5
- Variante effort: https://huggingface.co/hmkz-1981/gemma-4-e4b-agentic-rl-think-r5-effort
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset allenai/IF_multi_constraints_upto5: https://huggingface.co/datasets/allenai/IF_multi_constraints_upto5
- Dataset nvidia/Nemotron-RL-instruction_following: https://huggingface.co/datasets/nvidia/Nemotron-RL-instruction_following
- Dataset openai/ih-challenge: https://huggingface.co/datasets/openai/ih-challenge
- Modelo profesor NVIDIA Nemotron-3.5-Bolt-E4B: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Repositorio allenai/open-instruct (evaluador IFEvalG): https://github.com/allenai/open-instruct
