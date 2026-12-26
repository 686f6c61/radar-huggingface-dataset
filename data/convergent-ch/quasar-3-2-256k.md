# Convergent-ch/Quasar-3.2-256K

## Resumen

Quasar 3.2-256K es un modelo de chat en inglés desarrollado por Convergent, un laboratorio independiente con sede en Suiza. Es un ajuste fino de Pico-1, el experimento de chat de 254.000 parámetros entrenado desde cero por el mismo equipo, y se presenta como uno de los modelos de chat más pequeños disponibles: el archivo GGUF en formato F16 ocupa 572 KB. Su propósito no es responder con conocimiento factual, sino demostrar qué mínima capacidad de cómputo y qué mínima arquitectura bastan para sostener conversaciones muy breves.

Técnicamente es un transformer decoder de estilo Llama con tan solo 3 capas, dimensión oculta de 64, 2 cabezas de atención y 2 cabezas KV, feed-forward SwiGLU de 128 y RoPE. Los embeddings de entrada y salida están vinculados (tied). El contexto declarado por el autor es de 512 tokens, aunque el nombre del modelo incluye "256K", que corresponde al número de parámetros y no a la ventana de contexto. El vocabulario es extremadamente reducido: 2.048 tokens, el mismo tokenizador que Pico-1.

Es relevante ahora porque Convergent acaba de publicar una versión refinada de su línea Quasar 3.2 (incluyendo la variante de 800M, Quasar 3.2 Max, lanzada en diciembre de 2026) y este modelo de 254.000 parámetros sirve como referencia extrema de hasta dónde puede llegar el ajuste de instrucciones en un modelo entrenado desde cero, ejecutable en CPU y en dispositivos de borde sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de estilo Llama, 3 capas, hidden size 64, 2 cabezas / 2 cabezas KV, SwiGLU 128, RoPE |
| Parametros totales | 254.400 (embeddings de entrada y salida vinculados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (configurado en el Modelfile con `num_ctx 512`) |
| Tipos de cuantizacion | bf16 (safetensors), F16 (GGUF de 572 KB); otras cuantizaciones no disponibles |
| Idiomas soportados | en (inglés únicamente) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF (F16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder convencional de estilo Llama, con solo tres capas y una dimensión oculta de 64. Usa atención con 2 cabezas de consulta y 2 cabezas KV (la misma cifra, sin MQA ni GQA), activación SwiGLU con dimensión intermedia de 128 y codificación posicional rotatoria (RoPE). Los embeddings de entrada y salida comparten pesos, de modo que los 254.400 parámetros incluyen esa tabla de vocabulario de 2.048 tokens. No hay innovaciones como atención lineal, decodificación especulativa ni mezcla de expertos.

El entrenamiento parte de los pesos de Pico-1 y ajusta todos los parámetros. Los datos de chat de la línea Quasar 3.2 (las mismas conversaciones, instrucciones, matemáticas paso a paso, ejemplos de código y búsqueda web usados para Quasar 3.2 Max) se decodificaron a texto y se retokenizaron con el tokenizador propio de este modelo. Los diálogos de identidad se reescribieron con el nombre, tamaño y capacidades de este modelo. La pérdida se calculó solo sobre las respuestas del asistente y, en esta escala, se conservaron únicamente conversaciones cortas. El ajuste completo duró 1.268 pasos y consumió 17,6 millones de tokens, con una pérdida de validación que pasó de 4,94 a 2,40. No se han publicado detalles sobre uso de RLHF o DPO.

## Capacidades

- Generación de texto y conversación muy breve en inglés (media de 18 palabras por respuesta).
- Capacidad de identidad: se presenta correctamente como Quasar 3.2-256K (6 aciertos de 6 en el test de identidad del autor).
- Instrucciones simples con una restricción verificable: 5 de 30 comprobaciones superadas.
- Tareas básicas de edición de texto: 3 de 15 comprobaciones superadas.
- No tiene conocimiento factual: 0 de 36 en la categoría de conocimiento del test del autor.
- No resuelve problemas matemáticos de enunciado: 0 de 24.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo de pensamiento, visión, audio ni entrada multimodal.
- No es multilingüe: solo inglés.
- Su principal logro es la ausencia de bucles: 0 respuestas con repeticiones de 6 palabras en 180 contestaciones, frente a 10 en Pico-1.

## Casos de uso

- Demostración educativa de entrenamiento desde cero: sirve para ilustrar en cursos y tutoriales cuánto puede aprender un modelo con 254.000 parámetros y 17,6 millones de tokens de ajuste, y por qué el conocimiento factual requiere escalas muy superiores.
- Prueba de pipelines de inferencia en CPU: con un GGUF de 572 KB, permite validar integraciones con llama.cpp, Ollama y transformers sin consumir recursos apreciables, antes de pasar a modelos reales.
- Verificación de plantillas de chat y tokenizadores: el modelo expone una plantilla de chat funcional y un tokenizador de 2.048 tokens, útil como caso mínimo para probar herramientas de evaluación o scripts de conversión de formatos.
- Experimentos de investigación en modelos ultra-pequeños: sirve como línea base para comparar técnicas de ajuste de instrucciones (curriculum, pérdida solo en respuestas, retokenización) en el régimen de menos de un millón de parámetros.
- Pruebas de tolerancia a fallos de sistemas de generación: al ser un modelo sin conocimiento, es útil para testear filtros de salida, guardrails y evaluadores automáticos que deben detectar respuestas vacías de contenido sin gastar presupuesto de GPU.
- Benchmark de herramientas de cuantización y serialización: su reducido tamaño facilita medir el sobrecoste de safetensors, GGUF, F16 y bf16, y validar conversores entre formatos en integración continua.
- Diálogos de identidad y pruebas de personalidad: el hecho de que identifique correctamente su nombre y rol lo hace adecuado para testear cómo se propaga la identidad en ajustes finos de modelos base muy pequeños.

## Benchmarks y rendimiento

Convergent publica un test de chat propio: 60 prompts escritos a mano (conversación cotidiana, empatía, conocimiento, instrucciones con restricción verificable, problemas de enunciado, escritura, edición, identidad y consejo), cada uno respondido tres veces con las semillas 7, 1 y 2. 37 prompts tienen comprobación automática, con 111 comprobaciones en total. Se llama bucle a la aparición de una secuencia de 6 palabras al menos tres veces en una misma respuesta. Los dos modelos se ejecutaron con el mismo script y ajustes.

| Metrica | Pico-1 | Quasar 3.2-256K |
|---|---:|---:|
| Comprobaciones superadas (de 111) | 2 | 14 |
| Respuestas con bucles (de 180) | 10 | 0 |
| Conocimiento | 0/36 | 0/36 |
| Problemas de enunciado | 0/24 | 0/24 |
| Instrucciones | 2/30 | 5/30 |
| Edición | 0/15 | 3/15 |
| Identidad | 0/6 | 6/6 |
| Palabras medias por respuesta | 41 | 18 |

No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en F16 (el GGUF ocupa 572 KB), despreciable en cualquier GPU.
- GPU recomendadas: no se necesita GPU; cualquier CPU moderna ejecuta el modelo. Si se emplea GPU, cualquier integrada o dedicada (RTX 4090, A100, H100) es sobrada.
- Cabe en cualquier GPU de consumo y en dispositivos de borde, Raspberry Pi incluida, sin restricciones de memoria.
- Opciones de despliegue: llama.cpp, Ollama (el autor incluye un Modelfile con `temperature 0.2`, `top_k 20`, `repeat_penalty 1.1` y `num_ctx 512`), transformers, text-generation-inference y endpoints compatibles con la API de Hugging Face.
- Latencia y throughput estimados: no disponibles como medidas publicadas; por el tamaño, la generación es prácticamente instantánea en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Quasar 3.2-256K | 254.400 | 512 tokens | Apache 2.0 | 14/111 en el test de chat de Convergent | Hugging Face (safetensors, GGUF) |
| Pico-1 | 254.400 | no disponible | Apache 2.0 | 2/111 en el mismo test, 10 respiruestas con bucles de 180 | Hugging Face |
| Quasar 3.2 Max | 800M (según el card del autor) | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face |

No hay más modelos comparables en el mismo rango de tamaño y propósito con datos públicos en la información disponible.

## Limitaciones y advertencias

- Sin conocimiento: no responde preguntas factuales ni resuelve matemáticas; el propio autor advierte de que no se esperen datos correctos.
- Tamaño extremo: al ser preguntado por sí mismo, a veces declara tener "800 millones" de parámetros, cuando tiene unos 254.000.
- Solo inglés, con respuestas muy cortas (18 palabras de media) y contexto máximo de 512 tokens.
- Riesgo de alucinación elevado en cualquier pregunta que requiera hechos; no debe usarse en producción para tareas informativas.
- Vocabulario de 2.048 tokens: puede fragmentar nombres propios, cifras y términos técnicos de forma agresiva.
- Licencia Apache 2.0 permisiva para uso comercial, pero los datos de entrenamiento provienen de la mezcla de chat de Quasar 3.2, cuyas fuentes se listan en la ficha de Quasar 3.2 Max y se usan bajo la licencia de cada fuente; conviene revisar esas licencias antes de un uso comercial.
- No está pensado como modelo de producción: el propio autor lo describe como una demostración de lo mínimo necesario para sostener una conversación muy breve.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.2-256K
- Modelo base Pico-1: https://huggingface.co/Convergent-ch/Pico-1
- Quasar 3.2 Max (800M) y fuentes de datos: https://huggingface.co/Convergent-ch/Quasar-3.2-Max-800M
- Página del modelo en Convergent: https://convergent-web.vercel.app/models/quasar-3-2-256k
- Guía de ejecución local: https://convergent-web.vercel.app/run-locally
- Catálogo de modelos de Convergent: https://convergent-web.vercel.app/models
- Acerca de Convergent: https://convergent-web.vercel.app/about
