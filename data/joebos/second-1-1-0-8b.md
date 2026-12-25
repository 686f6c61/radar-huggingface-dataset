# joebos/Second-1.1-0.8B

## Resumen

Second-1.1-0.8B es un modelo de lenguaje de 0,8B parámetros (752.393.024 parámetros en pesos) desarrollado por joebos mediante ajuste fino supervisado y aprendizaje por refuerzo sobre Qwen/Qwen3.5-0.8B. Está especializado en explicaciones de ajedrez: combina la evaluación que calcula Stockfish con el modelo para generar explicaciones en inglés de 2 a 4 frases sobre la posición del tablero.

El modelo está pensado para el proyecto Second, que incluye una extensión de navegador para Lichess que analiza partidas de forma local tras finalizarlas, con un peso de aproximadamente 508 MB en cuantización Q4_K_M. Su relevancia radica en ejecutarse íntegramente en el navegador y sin conexión, manteniendo una precisión de veredicto del 99,48% en el conjunto de evaluación de 320 posiciones.

La arquitectura subyacente es Qwen3.5 (el identificador del modelo en el Hub es qwen3_5_text), un modelo de texto de 0,8B parámetros con licencia Apache 2.0 y entrenado principalmente en inglés. El proyecto también incluye un conjunto de datos de benchmark y refuerzo (second-chess-bench-1.1) y documentación pública de los informes de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo basado en Qwen/Qwen3.5-0.8B (qwen3_5_text) |
| Parametros totales | 752.393.024 |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible; la ejecución de ejemplo usa -c 1024 |
| Tipos de cuantizacion | GGUF Q4_K_M (~508 MB), además de pesos safetensors de precisión completa |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Hugging Face) y GGUF (llama.cpp / wllama) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.5-0.8B, un transformer de texto de 0,8B parámetros. Según las etiquetas de la ficha, el entrenamiento combina aprendizaje por refuerzo con recompensas verificables: GRPO y DAPO, sobre el conjunto de datos joebos/second-chess-bench-1.1. El modelo transforma hechos del tablero y la evaluación numérica de Stockfish en explicaciones en inglés, con una plantilla de prompt estructurado sin modo de razonamiento y salida limitada a 2-4 frases.

El ajuste se valida sobre un testset congelado de 320 ítems con una función de recompensa v3, que penaliza de forma blanda las desviaciones y cuenta de forma dura solo los errores demostrables por script. No se dispone de datos detallados sobre la composición exacta del corpus de entrenamiento ni sobre el número de tokens utilizados.

## Capacidades

- Explicación de posiciones de ajedrez: convierte la evaluación y las mejores líneas de Stockfish en 2-4 frases de inglés claro.
- Generación de texto conversacional breve, restringida por la plantilla de prompt a un formato de respuesta corto.
- Generación de veredictos consistentes: precisión del 99,48% en los 320 ítems del testset congelado.
- Cumplimiento de longitud objetivo: 100% de las respuestas en la banda de longitud requerida.
- No soporta tool calling, agentes, visión ni audio según la información disponible.
- Ajuste al formato de peticiones de Hugging Face (endpoints_compatible) y ejecución local con llama.cpp.

## Casos de uso

- Revisión de partidas de Lichess en el navegador: la extensión Second procesa la partida finalizada localmente y el modelo explica cada posición combinando la salida de Stockfish con el texto generado, sin transmitir datos a servidores.
- Análisis de partidas de aficionados en Linux y macOS con recursos muy limitados: el modelo cabe en 508 MB GGUF y puede ejecutarse con llama.cpp o wllama en cualquier equipo, por lo que sirve para revisar partidas en equipos sin GPU.
- Prototipos de tutores de ajedrez en web: integrando el modelo en una aplicación de estudio con evaluación calculada por Stockfish, se pueden generar explicaciones en inglés listas para mostrar en un panel lateral.
- Evaluación de modelos pequeños en tareas de conversión de datos estructurados a lenguaje natural: es un caso de referencia para medir veracidad en dominios con recompensa verificable, útil en proyectos de RL con recompensas verificables.
- Prueba de extensión con verificación local: el bloqueo fail-closed en partidas en vivo y puzles permite usar el modelo en streaming de Lichess para revisión posterior, evitando su uso como asistencia en directo.
- Ayuda en el estudio de posiciones tras partida: el modelo explica errores y oportunidades de una jugada concreta a partir de la evaluación, limitado a inglés y a explicaciones de pocas frases.

## Benchmarks y rendimiento

Los resultados publicados corresponden al testset congelado testset-1.1 (320 ítems) con la función de recompensa v3 y a una revisión a ciegas de 100 posiciones nuevas en la versión v1.1.2. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | Valor |
|---|---|
| Hard-Fail Rate | 2,81% (9/320) |
| Recompensa media | 0,9519 |
| Precision de veredicto | 99,48% |
| Longitud en la banda objetivo | 100,0% |
| Rúbrica sin sesgo (gemini-3.8-flash) | 3,54/5,0 (119W–122L–79T; 49,53% LC-WR frente a Second-1.1-2B) |
| Revisión a ciegas v1.1.2 | Al menos un detalle erróneo en 46 de 100 explicaciones del modelo 0,8B |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; la cuantización GGUF Q4_K_M ocupa unos 508 MB, de modo que en CPU se requiere aproximadamente entre 1 GB y 1,5 GB de RAM considerando el contexto. En GPU, la carga completa en fp16 de 752 millones de parámetros requeriría alrededor de 1,5-2 GB de VRAM sin cuantizar.
- GPU recomendadas: no disponible en la documentación. El repositorio se centra en ejecución local en navegador con wllama y en llama.cpp con CPU, sin recomendaciones específicas de GPU.
- Cabe en GPU de consumo actuales: cualquier GPU con al menos 2 GB de VRAM es suficiente para fp16 o cuantizaciones; en GPUs integradas y CPUs modernas la cuantización Q4_K_M permite ejecución con soltura.
- Opciones de despliegue: llama.cpp (llama-cli), wllama en el navegador, transformers y endpoints compatibles de Hugging Face.
- Latencia y throughput estimados: no disponibles. El uso previsto es asíncrono tras finalizar la partida, no en tiempo real durante el juego.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Second-1.1-0.8B | 752.393.024 | No disponible (ejemplo -c 1024) | Explicaciones de ajedrez con Stockfish | Apache 2.0 | HF + GGUF |
| Second-1.1-2B | No disponible en esta información | No disponible | Explicaciones de ajedrez, versión mayor | Apache 2.0 (proyecto Second) | HF |
| Qwen/Qwen3.5-0.8B | 0,8B | No disponible | Modelo de propósito general, base de este ajuste | No disponible en esta información | HF |

La comparación más directa es con Second-1.1-2B, que aparece en la rúbrica con 49,53% de LC-WR frente al 0,8B; este último gana la rúbrica en 119, empata en 79 y pierde en 122. No se dispone de resultados de modelos ajedrecísticos alternativos con esta especialización.

## Limitaciones y advertencias

- Precisión factual limitada: en la revisión a ciegas de 100 posiciones nuevas se encontró al menos un detalle erróneo en 46 explicaciones del 0,8B; la documentación indica que la evaluación, el veredicto y la mejor jugada deben confiarse a Stockfish y no al modelo.
- Riesgo de alucinación documentado explícitamente por el autor para los detalles de la explicación.
- Idioma: solo inglés; no hay soporte multilingüe publicado.
- Uso ético: el modelo está destinado exclusivamente a revisión posterior a la partida y estudio. La extensión bloquea partidas en vivo, puzles y páginas no verificadas de la pestaña de Lichess, pero el bloqueo no comprueba otras pestañas ni ventanas, de modo que el propio modelo no impide un uso fraudulento.
- Licencia Apache 2.0: el uso comercial es posible, pero el proyecto no menciona términos contractuales adicionales; no se ha publicado una política de uso responsable más allá del aviso de juego limpio.
- Contexto y formato: la salida está restringida a 2-4 frases mediante plantilla; fuera de la plantilla estructurada no se ha evaluado el comportamiento del modelo.
- No se conocen sesgos demográficos o culturales documentados; el dominio de entrenamiento es el ajedrez y un uso fuera de ese dominio no está evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joebos/Second-1.1-0.8B
- Cuantización GGUF: https://huggingface.co/joebos/Second-1.1-0.8B-GGUF
- Demo web: https://huggingface.co/spaces/joebos/second-chess-demo
- Extensión de Chrome y Edge: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Página del proyecto: https://kleinebossie.github.io/second
- Conjunto de datos de benchmark y RL: https://huggingface.co/datasets/joebos/second-chess-bench-1.1
- Código fuente e informes de evaluación: https://github.com/kleinebossie/second
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Informe de evaluación: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.1-0.8B.md
- Comprobación de afirmaciones v1.1.2: https://github.com/kleinebossie/second/blob/main/eval/reports/claim-check-v1.1.2.json
- Bloqueo de la extensión: https://github.com/kleinebossie/second/blob/main/extension/src/lock.ts
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
