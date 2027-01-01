# MisasAI/Vulcan-1-small-GGUF

## Resumen
Vulcan-1-small-GGUF (publicado como Vulcan-1-Coder) es un modelo de lenguaje de 2,5 B de parámetros orientado a código, razonamiento y matemáticas, desarrollado por MisasAI a partir de CherryPit 1.2 de DRUPEs. Su singularidad no reside en un entrenamiento masivo, sino en un procedimiento de selección de pesos acoplado a la cuantización: el autor generó y filtró candidatos directamente en el espacio entero GGUF mediante un proceso iterativo tipo "liga de selección", ejecutado en un portátil con 6 GB de VRAM en una sola tarde.

El resultado es un GGUF Q4_K_M de 1,56 GB que puntúa 76,7 % en AIME 2026 con etiquetas think activadas y 24K tokens de presupuesto, sin herramientas y ya cuantizado. La tarjeta del autor advierte de que el modelo es fruto de un proceso de selección evolutiva que premia la precisión en Q4_K_M, por lo que otras cuantizaciones degradan el rendimiento de forma notoria.

Su relevancia ahora es práctica: un modelo de razonamiento matemático y código ejecutable en GPU de consumo (6 GB de VRAM) y con licencia Apache 2.0, aunque con un soporte de idiomas limitado al inglés y un proceso de publicación aún en curso (el autor anuncia versión safetensors y benchmarks de código).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (herencia de CherryPit 1.2 / MiniCPM; detalles por confirmar por el autor) |
| Parametros totales | 2.516.756.480 (~2,5 B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la tarjeta; el autor menciona presupuestos de hasta 24K tokens de generación con etiquetas think en las pruebas |
| Tipos de cuantizacion | Q4_K_M como cuantización de referencia; también se menciona Q8_0 (export BF16); el autor advierte que otras cuantizaciones requieren imatrix y rinden peor |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors anunciado "coming soon") |

Ficheros destacados: `Vulcan-1-Coder-Q4_K_M-league.gguf` (Q4_K_M, 1,56 GB, KL medio 0,0615 frente a precisión completa, acuerdo top-1 del 91,6 % sobre 40 x 512 tokens retenidos). Se publica además el imatrix utilizado en la carpeta `imatrix/`.

## Arquitectura y entrenamiento
El modelo parte de CherryPit 1.2 de DRUPEs (2 B, familia MiniCPM) y se somete a un método que el autor denomina "Integer Space Artificial Selection". No hay un entrenamiento convencional a gran escala: se generan numéroso candidatos en espacio entero (directamente en GGUF), se evalúan en una liga de preguntas de código, matemáticas, razonamiento y conocimiento general, y se seleccionan los pesos con mejor comportamiento. El autor señala que la información ausente en el modelo base se añadió mediante parches y entrenamientos cortos, simplemente para que fuese seleccionable.

Un rasgo técnico relevante es que la selección se realizó sobre la propia cuantización Q4_K_M, no solo sobre los pesos en precisión completa. De ahí que el fichero Q4_K_M haya salido ganador y que el autor informe de que las demás cuantizaciones, derivadas por requantización, funcionan peor. El proceso completo se ejecutó en un portátil con 6 GB de VRAM, en aproximadamente 30 modelos candidatos en una tarde, sin cluster ni tareas de entrenamiento prolongadas. Los resultados de la liga indican que Vulcan queda primero frente al propio CherryPit 1.2 usado como línea base, aunque la tarjeta no publica la tabla completa.

## Capacidades
- Generación de texto conversacional en inglés (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Razonamiento matemático con modo de razonamiento extendido mediante etiquetas think y presupuestos de hasta 24K tokens.
- Resolución de problemas de competición tipo AIME (entrenado/seleccionado con foco en matemáticas y código).
- Programación: el autor lo describe explícitamente como "coding model", con preguntas duras de código como criterio principal de la liga de selección.
- Razonamiento multi-paso y tareas agénticas: las preguntas de selección incluían tareas agenticas y de razonamiento.
- Conocimiento general: incluido en la liga de evaluación.
- Compatible con el ecosistema llama.cpp, LM Studio y Ollama por formato GGUF y `endpoints_compatible`.
- No dispone de visión, audio ni tool calling nativo demostrado; todas las pruebas de benchmarks se realizaron sin herramientas.

## Casos de uso
- Asistente de matemáticas de nivel competición en local: con etiquetas think y hasta 24K tokens de presupuesto, un usuario puede plantear problemas AIME/olimpiada y obtener una cadena de razonamiento larga en una GPU de 6 GB, sin depender de APIs.
- Autocompletado y revisión de código en el editor: por su tamaño (1,56 GB Q4_K_M) puede cargarse en LM Studio u Ollama junto al editor y ofrecer sugerencias y explicaciones de código sin salir de la máquina; adecuado para entornos con requisitos de privacidad.
- Tutoría de programación en portátil: al coexistir con otras herramientas en 6 GB de VRAM, sirve como modelo de apoyo para explicar errores, traducir algoritmos entre lenguajes o generar pruebas unitarias básicas.
- Generación de scripts en pipelines locales de CI ligados a datos sensibles: al no salir los ficheros del equipo, se puede integrar en scripts de pre-commit o en tareas de resumen de código donde la latencia importa menos que la confidencialidad.
- Prototipado de agentes y flujos de razonamiento en hardware modesto: gracias al modo think, sirve para validar prompts y cadenas de razonamiento antes de escalar a modelos mayores, con la salvedad de que no se ha demostrado tool calling nativo.
- Evaluación de técnicas de cuantización: para investigadores interesados en el efecto de la cuantización sobre el razonamiento, este modelo y su imatrix publicada ofrecen un caso controlado (Q4_K_M frente a Q8_0) para estudiar cómo la cuantización altera la precisión.
- Aplicaciones educativas offline: al ser ejecutable sin red en equipos con GPU de 6 GB, es apto para demostraciones de razonamiento matemático automatizado en aulas o laboratorios con conectividad restringida.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuración | Notas |
|---|---|---|---|
| AIME 2025 | 21/30 = 70,0 % | think on, hasta 24K tokens, temperatura 1,0, 1 muestra, Q8_0, sin herramientas | Medido sobre el export Q8_0 previo en BF16; reejecución pendiente |
| AIME 2026 (run 1) | 23/30 = 76,7 % | think on, hasta 24K tokens, temperatura 1,0, 1 muestra, Q4_K_M, sin herramientas | Sobre el fichero Q4_K_M publicado |
| AIME 2026 (run 2) | 21/30 = 70,0 % | think on, hasta 24K tokens, temperatura 1,0, 1 muestra, Q8_0, sin herramientas | Export Q8_0 previo; reejecución pendiente |
| Liga de selección | Primer puesto | 0 / 0,5 / 1 por respuesta, Q4_K_M, temperatura 1,0 | Preguntas generadas por el autor, sin preguntas oficiales de benchmark; CherryPit 1.2 como línea base |

No se han publicado resultados de benchmarks de código (HumanEval, MBPP, LiveCodeBench) en la información disponible; el autor indica que "coding benchmarks MAYBE coming soon". Tampoco hay MMLU, GSM8K ni comparativas numéricas frente a modelos de referencia.

## Requisitos de hardware
- VRAM estimada: ~1,6 GB de pesos para Q4_K_M (1,56 GB de fichero); sumando caché KV y contexto de 24K tokens, se prevé un uso en torno a 3-4 GB, en línea con la ejecución en un portátil de 6 GB de VRAM reportada por el autor.
- GPU recomendadas: suficiente cualquier GPU de consumo con 6 GB o más (el autor lo ejecutó en una GPU de 6 GB VRAM no especificada); en estaciones de trabajo, A100, H100 o RTX 4090 no aportan beneficio adicional a este tamaño salvo por throughput y contexto.
- Cabe en GPU de consumo: sí, en el rango de 6-8 GB (RTX 3060, RTX 4060, RTX 4070 y superiores). También es viable en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo TGI o vLLM que acepten GGUF, sin confirmación explícita.
- Latencia y throughput: no disponibles en la información proporcionada; el autor no publica tokens/s ni tiempos por consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Vulcan-1-small-GGUF | ~2,5 B | no disponible (pruebas a 24K tokens de salida) | Apache 2.0 | GGUF | 76,7 % en AIME 2026 (Q4_K_M, sin herramientas) |
| CherryPit 1.2 (DRUPEs) | 2 B | no disponible | no disponible | no disponible | Modelo base del merge; queda por debajo de Vulcan en la liga del autor |
| CherryPit 1.1 (DRUPEs) | 2 B | no disponible | no disponible | no disponible | Base declarada en metadatos del Hub (`DRUPEs/CherryPit-1.1-2B`) |
| Otros modelos de 2-3 B (Qwen2.5-3B, Llama 3.2-3B, Phi-3.5-mini) | 2-4 B | mayoritariamente 32K-128K | mayoritariamente permisivas | safetensors, GGUF | no disponible en la información proporcionada para comparar rendimiento |

La comparación cuantitativa con modelos de referencia no está disponible en la documentación analizada; el único dato objetivable es la posición de Vulcan por delante de CherryPit 1.2 en la liga interna del autor.

## Limitaciones y advertencias
- El autor reconoce que el modelo no ha sido sometido a un entrenamiento ni a una batería de pruebas exhaustiva posterior a la selección: menciona explícitamente que en una ocasión emitió "un montón de símbolos".
- Riesgo de alucinación no cuantificado; los benchmarks se basan en una sola muestra por problema (1 sample), sin intervalos de confianza.
- Las pruebas AIME con Q8_0 se hicieron sobre un export BF16 previo, no sobre el fichero publicado; los resultados no son directamente comparables entre cuantizaciones.
- La selección se realizó sobre preguntas generadas por el propio autor, por Claude, ChatGPT y DeepSeek (sin preguntas oficiales de benchmark), lo que introduce sesgo potential al alinearse con la liga elegida.
- Solo inglés declarado: no hay soporte multilingüe confirmado ni se ha evaluado en castellano.
- Requantificar el modelo degrada el rendimiento de forma explícita según el autor: Q4_K_M es la única cuantización "que funciona bien"; otras tallas, incluidas las generadas con imatrix, pierden calidad.
- No hay soporte de tool calling ni de agentes con herramientas demostrado; las capacidades agénticas se limitan a las tareas de razonamiento incluidas en la liga.
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte que el método y su documentación completa están pendientes de publicación, y el modelo base tiene su propia licencia no detallada en la información proporcionada.
- El modelo aún no tiene versión safetensors publicada, lo que limita su integración en frameworks que no leen GGUF.
- La longitud de contexto no está documentada oficialmente; los 24K tokens son un presupuesto de generación de las pruebas, no una ventana de contexto verificada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MisasAI/Vulcan-1-small-GGUF
- Modelo base declarado en la tarjeta: https://huggingface.co/DRUPEs/CherryPit-1.2-2B
- Modelo base declarado en metadatos del Hub: https://huggingface.co/DRUPEs/CherryPit-1.1-2B
- Análisis de Q4_K_M (sección de la tarjeta): https://huggingface.co/MisasAI/Vulcan-1-small-GGUF#analysis
