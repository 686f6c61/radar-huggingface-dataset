# Maincode/Matilda-Quokka-1-40B

## Resumen

Matilda Quokka 1 es un modelo de razonamiento multimodal de 40B parámetros publicado por Maincode bajo licencia Apache 2.0. Acepta texto e imágenes como entrada y genera texto, con una ventana de contexto de 262.144 tokens. Su rasgo diferencial es que no se ha preentrenado desde cero: es un "retrofit transformer" ensamblado a partir de las capas preentrenadas de dos modelos Qwen de 27B, unidas mediante una nueva Relay layer intermedia y posteriormente entrenadas como un único modelo.

El modelo combina 39,10B parámetros de lenguaje con un tower de visión de 0,46B (Quokka) que convierte imágenes en tokens. La arquitectura es un transformer denso de 96 capas con un layout híbrido de atención (Gated DeltaNet y Gated Attention alternadas). Según el autor, el modelo base requirió unas 8.800 GPU-horas en AMD Instinct MI355X, entre 240 y 580 veces menos que preentrenar la misma arquitectura desde cero.

Es relevante ahora porque demuestra una vía de construcción de modelos frontera a bajo coste y porque, según los benchmarks publicados por el autor, obtiene la mejor media en matemáticas (93,8) y en código y herramientas (90,7) entre trece modelos open-weights evaluados en el mismo harness, además de un 73,8% en SWE-bench Verified.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso causal con encoder de imagen; layout híbrido 24 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) y una Relay layer entre las partes frontal y trasera |
| Parametros totales | 39,10B (lenguaje) + 0,46B (image tower) = ~39,56B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, 79,2 GB en total: 78,3 GB de lenguaje y 0,9 GB de image tower) |

Otros datos técnicos: dimensión oculta 5120, 96 capas, vocabulario de 248.320 tokens (con padding), image tower de 27 capas ViT con parches de 16×16 donde cada grupo 2×2 de parches se convierte en un token.

## Arquitectura y entrenamiento

Matilda Quokka 1 es un transformer causal denso con un encoder de visión acoplado. El lenguaje se procesa con un layout híbrido que alterna bloques de Gated DeltaNet (atención lineal) y Gated Attention en proporción 3:1 dentro de cada uno de los 24 grupos, con FFN tras cada bloque. La construcción es un "retrofit": se toman las capas frontales de un modelo Qwen preentrenado de 27B y las capas traseras de otro, de modo que una etapa de la red se ejecuta dos veces con pesos distintos. Una Relay layer nueva mapea el estado oculto de la parte frontal al espacio esperado por la parte trasera. El image tower Quokka es el encoder de visión del modelo que aporta las capas frontales, mantenido sin cambios.

El entrenamiento tuvo cuatro fases: (1) ajuste de la Relay layer para acoplar ambas partes; (2) midtraining o preentrenamiento continuado para fusionar las dos mitades en un solo modelo; (3) supervised fine-tuning con trazas de razonamiento verificadas para convertirlo en modelo de chat; y (4) reinforcement learning con recompensas de verificadores sobre tareas reales, incluido código agéntico en sandbox. Las dos primeras fases consumieron unas 8.800 GPU-horas en AMD Instinct MI355X. El autor indica que en inferencia la profundidad extra cuesta aproximadamente 1,48 veces el cómputo por token de un modelo de 27B.

## Capacidades

- Generación de texto con razonamiento explícito: el modo "thinking" está activado por defecto y puede desactivarse por petición; la profundidad de razonamiento se controla con `reasoning_effort` (`low`, `medium`, `xhigh`).
- Matemáticas avanzadas: resolución de problemas de competición (AIME, HMMT), matemáticas de nivel universitario y teoremas.
- Generación y edición de código, con resolución de incidencias sobre repositorios reales (SWE-bench Verified y SWE-bench Pro).
- Tool calling y function calling, con un 85,8 en BFCL en el harness del autor.
- Trabajo agéntico multi-paso: planifica, llama herramientas y ejecuta tareas de código en sandbox editando y ejecutando código (Terminal-Bench 2.1).
- Entrada de imágenes junto a texto en conversaciones multi-turno; la salida es siempre texto.
- Capacidades multilingües: no disponible (la model card no detalla idiomas).
- Integración con Transformers (requiere `trust_remote_code=True`) y plugin de vLLM para servicio.

## Casos de uso

- Resolución de incidencias en repositorios: integrado en un pipeline de CI/CD, el modelo puede recibir un issue y el contexto del repositorio, razonar sobre la causa y proponer un parche; su 73,8% en SWE-bench Verified y el entrenamiento con RL en sandbox lo hacen adecuado para tareas de ingeniería de software reales.
- Agentes de terminal autónomos: con un presupuesto de hasta 300.000 tokens de salida, el modelo encadena comandos, edita ficheros y verifica resultados en un entorno aislado, útil para automatizar tareas de mantenimiento y migración de código.
- Asistentes con entrada de documentos escaneados o capturas: el image tower convierte imágenes en tokens que el modelo lee junto al texto, permitiendo extraer información de diagramas, formularios o interfaces y responder preguntas sobre ellos.
- Tutoría y verificación matemática: con un modo de razonamiento configurable (`low` a `xhigh`), puede resolver problemas de competición paso a paso y ajustar el coste de cómputo según la dificultad; su media de 93,8 en matemáticas lo respalda.
- Atención al cliente con contexto largo: la ventana de 262.144 tokens permite mantener conversaciones multi-turno con historiales extensos o documentación completa de producto sin truncar.
- Automatización de flujos con herramientas: el soporte de function calling (85,8 en BFCL) permite conectarlo a APIs internas para consultas, reservas o gestión de tickets, con el modelo decidiendo qué herramienta invocar y encadenando varias llamadas.
- Análisis de código y revisión de PRs: puede leer diffs, razonar sobre el impacto de un cambio y generar comentarios técnicos o tests adicionales, aprovechando su rendimiento en CRUXEval (98,8).

## Benchmarks y rendimiento

Resultados publicados por el autor, ejecutados en un único harness (temperatura 1.0, top-p 0.95, top-k 20, thinking activado, hasta 64.000 tokens de salida, extracción estricta de respuesta y sin juez LLM). Porcentajes; mayor es mejor.

| Benchmark | Matilda Quokka 1 | Qwen3.8-27B | Qwen3.6-27B | Qwen3.5-397B | Qwen3.5-122B | GLM-4.7 | Qwen4-35B-A3B | Qwen3-235B | MiMo-V2-Flash | GLM-4.6 | MiniMax-M2.5 | Nemotron-3-Super | gpt-oss-120b |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Media matemáticas (5) | 93,8 | 91,2 | 91,1 | 84,8 | 90,2 | 91,4 | 89,9 | 89,7 | 90,0 | 87,3 | 85,2 | 89,2 | 78,3 |
| AIME 2025 | 96,7 | 92,9 | 92,9 | 72,1 | 92,1 | 92,1 | 93,3 | 91,2 | 91,7 | 90,4 | 85,8 | 87,5 | 77,9 |
| HMMT 2025 | 98,3 | 89,6 | 89,2 | 78,8 | 86,7 | 92,9 | 86,7 | 83,3 | 87,5 | 76,7 | 70,4 | 87,1 | 49,2 |
| MATH-500 | 96,0 | 97,4 | 97,6 | 95,0 | 96,8 | 97,0 | 93,4 | 97,4 | 97,2 | 95,2 | 93,4 | 96,6 | 90,2 |
| MGSM | 93,7 | 92,5 | 92,3 | 92,7 | 92,3 | 92,5 | 92,8 | 92,6 | 91,7 | 92,4 | 93,0 | 91,5 | 91,4 |
| TheoremQA | 84,1 | 83,5 | 83,4 | 85,5 | 83,3 | 82,5 | 83,5 | 83,8 | 81,9 | 81,9 | 83,3 | 83,4 | 82,9 |
| Media código y herramientas (5) | 90,7 | 89,3 | 88,8 | 89,8 | 85,5 | 89,6 | 82,2 | 83,6 | 85,6 | 85,2 | 84,1 | 81,4 | 73,5 |
| BFCL | 85,8 | 80,6 | 84,7 | 85,0 | 84,6 | 85,2 | 79,6 | 82,3 | 73,7 | 84,7 | 76,7 | 69,7 | 69,5 |
| CRUXEval | 98,8 | 97,6 | 92,8 | 95,7 | 84,5 | 94,6 | 93,9 | 73,6 | 92,8 | 93,4 | 91,6 | 83,1 | 86,8 |

Datos adicionales de la model card: 73,8% en SWE-bench Verified, 71,2% en Terminal-Bench 2.1 (presupuesto de 300.000 tokens de salida, primero de cinco modelos) y 62,9% en SWE-bench Pro (tercero de cinco). La media sobre 24 benchmarks es de 88,1, la más alta de trece modelos open-weights en el harness del autor. No se han publicado resultados de benchmarks de terceros independientes en la información disponible.

## Requisitos de hardware

- Pesos en bfloat16: 79,2 GB en total (78,3 GB de lenguaje y 0,9 GB de image tower). Para inferencia en precisión completa se necesita al menos una GPU con ~80 GB (H100 80GB, A100 80GB o MI355X) o repartir el modelo en varias GPU.
- Con cuantización a 8 bits el modelo rondaría los 40 GB (estimación a partir del tamaño de pesos; no se publican cuantizaciones oficiales), lo que permitiría una única GPU de 48 GB o dos de 24 GB.
- Con cuantización a 4 bits rondaría los 20-22 GB (estimación), encajando en una RTX 4090 de 24 GB o similar, siempre que exista soporte de cuantización para la arquitectura híbrida (con Gated DeltaNet y Relay layer), que no está confirmado.
- GPU recomendadas: AMD Instinct MI355X (plataforma de entrenamiento), NVIDIA H100 80GB o A100 80GB para servicio en bfloat16; GPUs consumer solo con cuantización y verificación previa de compatibilidad.
- Despliegue: Transformers con `trust_remote_code=True` o el plugin de Matilda Quokka para vLLM. No se indica soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor señala que la profundidad extra cuesta aproximadamente 1,48 veces el cómputo por token de un modelo de 27B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas de rendimiento (harness del autor) |
|---|---|---|---|---|
| Matilda Quokka 1 | 39,1B + 0,46B visión | 262.144 | Apache 2.0 | Media 24 benchmarks 88,1; matemáticas 93,8; código 90,7; SWE-bench Verified 73,8% |
| Qwen3.8-27B | 27B | No disponible | No disponible | Matemáticas 91,2; código 89,3; BFCL 80,6 |
| Qwen3.6-27B | 27B | No disponible | No disponible | Matemáticas 91,1; código 88,8; BFCL 84,7 |
| GLM-4.7 | No disponible | No disponible | No disponible | Matemáticas 91,4; código 89,6; BFCL 85,2 |
| Qwen3.5-397B | 397B | No disponible | No disponible | Matemáticas 84,8; código 89,8; BFCL 85,0 |

Frente a los modelos de 27B de los que hereda capas, Quokka añade multimodalidad, una ventana de 262.144 tokens y ventajas consistentes en matemáticas y código a cambio de un coste de inferencia ~1,48 veces mayor por token. Frente a modelos mucho mayores como Qwen3.5-397B, obtiene mejores medias en matemáticas y código con una décima parte de los parámetros. La información disponible no detalla contexto ni licencia de los modelos comparados.

## Limitaciones y advertencias

- Todos los benchmarks son del propio autor, ejecutados en un único harness y sin juez LLM; no hay verificación independiente en la información disponible.
- La model card no detalla los idiomas soportados, por lo que el rendimiento fuera del inglés (y del multilingüe que implique MGSM) no está documentado.
- Riesgo de alucinación estándar en modelos de razonamiento; el modo thinking activado por defecto incrementa el coste y la latencia, y conviene desactivarlo o rebajar `reasoning_effort` en tareas simples.
- Requiere `trust_remote_code=True` o un plugin específico de vLLM: la arquitectura híbrida con Gated DeltaNet y Relay layer puede no funcionar en runtimes estándar ni en herramientas de cuantización habituales.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos Qwen de los que proceden las capas, ya que la información disponible no detalla sus licencias.
- El tamaño en bfloat16 (79,2 GB) exige hardware de gama alta; no hay cuantizaciones oficiales publicadas.
- La entrada de imagen solo produce salida de texto; no hay generación de imágenes ni de audio.
- No se publican datos de sesgos, seguridad ni evaluaciones de red-teaming.

## Enlaces

- Hugging Face: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Banner de la model card: https://cdn-uploads.huggingface.co/production/uploads/6aa9440959f763ca569102fb/5aCmmva61Lf0UbpQ2dMwe.png
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
