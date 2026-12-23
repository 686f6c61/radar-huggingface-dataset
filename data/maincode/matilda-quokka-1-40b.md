# Maincode/Matilda-Quokka-1-40B

## Resumen

Matilda Quokka 1 es un modelo de razonamiento multimodal de 40B parámetros publicado por Maincode bajo licencia Apache 2.0. Acepta texto e imágenes como entrada y produce texto, combinando un transformer denso de 96 capas (39,1B parámetros) con una torre de visión de 27 capas (0,46B parámetros) que convierte imágenes en tokens. Su contexto es de 262.144 tokens.

La característica técnica distintiva es que es un **retrofit transformer**: en lugar de preentrenarse desde cero, se construye empalmando las capas frontales de un modelo Qwen de 27B con las capas traseras de otro, unidas mediante una nueva Relay layer. El modelo base se entrenó con unas 8.800 GPU-horas en AMD Instinct MI355X, lo que el autor estima entre 240 y 580 veces menos que preentrenar la misma arquitectura desde cero.

Es relevante ahora porque, según los benchmarks del propio autor (ejecutados en un único harness con temperatura 1.0, top-p 0.95 y top-k 20, con thinking activado y hasta 64.000 tokens de salida), obtiene la media más alta en 24 benchmarks entre trece modelos open-weights (88,1), con 93,8 en matemáticas, 90,7 en código y herramientas, 73,8% en SWE-bench Verified y 71,2% en Terminal-Bench 2.1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de imagen (retrofit transformer con Relay layer) |
| Parámetros totales | 39,10B (lenguaje) + 0,46B (torre de imagen) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16, 79,2 GB: 78,3 GB lenguaje + 0,9 GB torre de imagen) |
| Dimensión oculta | 5120 |
| Número de capas | 96, con una Relay layer entre la parte frontal y la trasera |
| Layout oculto | 24 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Vocabulario | 248.320 (padded) |
| Torre de imagen | Vision transformer de 27 capas, parches de 16×16; cada grupo 2×2 de parches forma un token |
| Librería | transformers (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

Matilda Quokka 1 es un transformer causal denso con un layout híbrido de atención: 24 bloques que combinan tres capas Gated DeltaNet seguidas de una capa Gated Attention, cada una con su FFN correspondiente. La torre de imagen es un vision transformer de 27 capas con parches de 16×16, donde cada grupo 2×2 de parches se convierte en un único token que el modelo de lenguaje lee junto al texto. La torre de visión procede del modelo preentrenado que aporta las capas frontales y se mantiene sin cambios.

El entrenamiento tuvo cuatro fases: (1) ajuste de la Relay layer para que las dos partes encajen; (2) midtraining, es decir, preentrenamiento continuado para fusionar ambas partes en un solo modelo; (3) supervised fine-tuning con trazas de razonamiento verificadas para convertir el modelo base en un modelo de chat; y (4) reinforcement learning con recompensas de verificadores para resolver tareas reales, incluido código agéntico en sandbox. Las dos primeras fases (el modelo base) consumieron unas 8.800 GPU-horas en AMD Instinct MI355X. El autor indica que, en inferencia, la profundidad extra cuesta aproximadamente 1,48 veces el cómputo por token de un modelo de 27B. No se especifica el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto con razonamiento explícito: el modelo piensa antes de responder y el thinking está activado por defecto.
- Control del thinking: se puede desactivar por petición y ajustar la profundidad de razonamiento con `reasoning_effort` (`low`, `medium`, `xhigh`).
- Entrada de imágenes combinada con texto en una conversación; la salida es siempre texto.
- Tool calling y function calling: 85,8 en BFCL en el harness del autor.
- Razonamiento multi-paso con herramientas: ejecuta tareas de código en sandbox editando y ejecutando código.
- Matemáticas avanzadas: 96,7 en AIME 2025, 98,3 en HMMT 2025, 96,0 en MATH-500, 93,7 en MGSM, 84,1 en TheoremQA.
- Ingeniería de software: 73,8% en SWE-bench Verified y 62,9% en SWE-bench Pro.
- Trabajo agéntico en terminal: 71,2% en Terminal-Bench 2.1 con un presupuesto de 300.000 tokens de salida.
- Capacidades multilingües: no disponible (no se documentan idiomas soportados).

## Casos de uso

- Automatización de ingeniería de software: el modelo resuelve el 73,8% de SWE-bench Verified y el 62,9% de SWE-bench Pro en el harness del autor, por lo que puede integrarse en pipelines que reciben un issue, localizan los ficheros afectados, editan el código y ejecutan los tests dentro de un sandbox.
- Agentes de terminal y operaciones: con 71,2% en Terminal-Bench 2.1 a un presupuesto de 300.000 tokens de salida, es adecuado para tareas de administración de sistemas y depuración multi-paso donde el agente debe encadenar comandos y leer su salida.
- Asistencia matemática y científica: con 96,7 en AIME 2025 y 84,1 en TheoremQA, puede usarse como motor de resolución de problemas con trazas de razonamiento verificables, ajustando `reasoning_effort` según la dificultad para controlar el coste.
- Análisis de documentos con imágenes: al aceptar texto e imágenes en la misma conversación y disponer de 262.144 tokens de contexto, puede procesar capturas de pantalla, diagramas o páginas escaneadas junto con texto de referencia en una sola ventana.
- Tool calling en producción: 85,8 en BFCL permite usarlo como orquestador de funciones en backends que exponen APIs, con el thinking desactivado para reducir latencia en llamadas simples.
- Evaluación de código y revisión de cambios: 98,8 en CRUXEval indica buena capacidad para predecir la salida de fragmentos de código, útil en revisión automática de pull requests y generación de tests.
- Despliegue con presupuesto de cómputo ajustado: al ser un retrofit que costó unas 8.800 GPU-horas de entrenamiento y consumir ~1,48× el cómputo por token de un 27B, es una opción para equipos que quieren capacidades de 40B sin el coste de preentrenamiento asociado.

## Benchmarks y rendimiento

Resultados del autor, ejecutados en un único harness con temperatura 1.0, top-p 0.95, top-k 20, thinking activado, hasta 64.000 tokens de salida y extracción estricta de respuesta sin juez LLM. Porcentajes, mayor es mejor; en negrita el mejor de la fila.

| Benchmark | Matilda Quokka 1 | Qwen3.8-27B | Qwen3.6-27B | Qwen3.5-397B | Qwen3.5-122B | GLM-4.7 | Qwen4-35B-A3B | Qwen3-235B | MiMo-V2-Flash | GLM-4.6 | MiniMax-M2.5 | Nemotron-3-Super | gpt-oss-120b |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Media matemáticas (5) | **93,8** | 91,2 | 91,1 | 84,8 | 90,2 | 91,4 | 89,9 | 89,7 | 90,0 | 87,3 | 85,2 | 89,2 | 78,3 |
| AIME 2025 | **96,7** | 92,9 | 92,9 | 72,1 | 92,1 | 92,1 | 93,3 | 91,2 | 91,7 | 90,4 | 85,8 | 87,5 | 77,9 |
| HMMT 2025 | **98,3** | 89,6 | 89,2 | 78,8 | 86,7 | 92,9 | 86,7 | 83,3 | 87,5 | 76,7 | 70,4 | 87,1 | 49,2 |
| MATH-500 | 96,0 | 97,4 | **97,6** | 95,0 | 96,8 | 97,0 | 93,4 | 97,4 | 97,2 | 95,2 | 93,4 | 96,6 | 90,2 |
| MGSM | **93,7** | 92,5 | 92,3 | 92,7 | 92,3 | 92,5 | 92,8 | 92,6 | 91,7 | 92,4 | 93,0 | 91,5 | 91,4 |
| TheoremQA | 84,1 | 83,5 | 83,4 | **85,5** | 83,3 | 82,5 | 83,5 | 83,8 | 81,9 | 81,9 | 83,3 | 83,4 | 82,9 |
| Media código y herramientas (5) | **90,7** | 89,3 | 88,8 | 89,8 | 85,5 | 89,6 | 82,2 | 83,6 | 85,6 | 85,2 | 84,1 | 81,4 | 73,5 |
| BFCL | **85,8** | 80,6 | 84,7 | 85,0 | 84,6 | 85,2 | 79,6 | 82,3 | 73,7 | 84,7 | 76,7 | 69,7 | 69,5 |
| CRUXEval | **98,8** | 97,6 | 92,8 | 95,7 | 84,5 | 94,6 | 93,9 | 73,6 | 92,8 | 93,4 | 91,6 | 83,1 | 86,8 |

Otros resultados citados en la model card sin tabla completa: media de 88,1 sobre 24 benchmarks (la más alta de los trece modelos), 73,8% en SWE-bench Verified, 71,2% en Terminal-Bench 2.1 y 62,9% en SWE-bench Pro. No se han publicado resultados de benchmarks adicionales fuera de los proporcionados por el autor.

## Requisitos de hardware

- Peso completo en bfloat16: 79,2 GB (78,3 GB del modelo de lenguaje y 0,9 GB de la torre de imagen). El repositorio ocupa 80,0 GB.
- VRAM estimada para inferencia: no disponible de forma oficial; como referencia, los pesos en bfloat16 requieren ~79,2 GB, por lo que no caben en una GPU de 80 GB sin cuantizar junto con la caché KV a contexto largo. Con cuantización a 8 bits se situaría en torno a 40 GB y a 4 bits en torno a 20 GB, pero el autor no publica cifras de cuantización.
- GPUs recomendadas: no disponible en la model card. El entrenamiento del modelo base se realizó en AMD Instinct MI355X.
- GPU de consumo: no disponible; con 39,1B parámetros en bfloat16 no cabe en GPUs de consumo de 24 GB sin cuantización agresiva.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, o el plugin de Matilda Quokka para vLLM. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que la profundidad extra cuesta aproximadamente 1,48 veces el cómputo por token de un modelo de 27B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media matemáticas | Media código y herramientas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Matilda Quokka 1 | 39,10B + 0,46B visión | 262.144 | 93,8 | 90,7 | Apache 2.0 | Abierto en Hugging Face |
| Qwen3.8-27B | 27B | No disponible | 91,2 | 89,3 | No disponible | No disponible |
| Qwen3.6-27B | 27B | No disponible | 91,1 | 88,8 | No disponible | No disponible |
| GLM-4.7 | No disponible | No disponible | 91,4 | 89,6 | No disponible | No disponible |
| Qwen3.5-397B | 397B | No disponible | 84,8 | 89,8 | No disponible | No disponible |

La comparativa se limita a los datos del harness del autor recogidos en la model card; no se dispone de información sobre contexto, licencia ni disponibilidad de los modelos alternativos en la información proporcionada. Frente a los modelos de 27B de la misma familia Qwen de la que proceden las capas, Matilda Quokka 1 mejora en matemáticas (93,8 frente a 91,2 y 91,1) y en código y herramientas (90,7 frente a 89,3 y 88,8) con un coste de cómputo por token de ~1,48× el de un 27B.

## Limitaciones y advertencias

- Todos los benchmarks son del propio autor, ejecutados en un único harness con ajustes fijos (temperatura 1.0, top-p 0.95, top-k 20, thinking activado, hasta 64.000 tokens de salida); no hay verificación independiente.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni número de tokens de entrenamiento.
- No se especifican los idiomas soportados; el comportamiento multilingüe es desconocido.
- Riesgo de alucinación: no cuantificado en la información disponible.
- La carga requiere `trust_remote_code=True` en Transformers o el plugin específico para vLLM, lo que implica ejecutar código personalizado del repositorio.
- El alcance del recuento de parámetros no está verificado según la información de Hugging Face; las cifras de tamaño son las declaradas por el autor.
- No hay información sobre tipos de cuantización soportados ni sobre despliegue en llama.cpp, Ollama o TGI.
- Licencia Apache 2.0: permite uso comercial, pero no se detallan restricciones adicionales del autor.
- El modelo consume ~1,48× el cómputo por token de un 27B, lo que encarece la inferencia frente a alternativas más pequeñas.

## Enlaces

- Hugging Face: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Banner de la model card: https://cdn-uploads.huggingface.co/production/uploads/6aa9440959f763ca569102fb/5aCmmva61Lf0UbpQ2dMwe.png
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
