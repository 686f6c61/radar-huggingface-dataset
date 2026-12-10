# joebos/Second-1.1-4B

## Resumen

Second-1.1-4B es un modelo de lenguaje especializado en análisis de partidas de ajedrez, desarrollado por el usuario joebos y publicado en Hugging Face. Se trata de un fine-tuning del modelo base Qwen/Qwen3.5-4B, orientado específicamente a la revisión post-partida y el estudio, no al juego en vivo. El modelo se presenta como la variante de "escritorio" (4B parámetros) de una familia mayor, Second-1.1-27B, de la que se ha destilado.

El modelo resuelve un problema concreto: ofrecer comentario ajedrecístico estructurado y verificado localmente, ejecutable en hardware de consumo. Para ello se entrenó con SFT seguido de GRPO (con variante GDPO de tres flujos) bajo once comprobaciones deterministas de recompensa ("Reward v3"), lo que lo convierte en un caso de reinforcement learning con recompensas verificables aplicado a un dominio cerrado.

Su relevancia actual radica en dos factores: por un lado, demuestra que un modelo de 4B puede alcanzar una precisión de veredicto del 99,44% en un testset congelado de 320 ítems; por otro, se distribuye con cuantizaciones GGUF para llama.cpp, extensión de navegador y demo web, lo que facilita su uso local sin infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; tag `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama.cpp usa `-c 1024`) |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en el repo `joebos/Second-1.1-4B-GGUF`; otras no disponibles |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo principal), GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,2 mil millones de parámetros. Sobre esa base se aplicó una destilación desde Second-1.1-27B, seguida de un entrenamiento en dos fases: primero SFT (supervised fine-tuning) y después GRPO con una variante denominada GDPO de tres flujos ("3-stream GDPO GRPO"). El entrenamiento se guió por once comprobaciones deterministas de recompensa agrupadas bajo la etiqueta Reward v3, lo que sitúa el modelo en la categoría de RL con recompensas verificables (verifiable rewards) aplicado a un dominio de reglas cerradas como el ajedrez.

La innovación técnica destacable no está en la arquitectura (que hereda de Qwen3.5) sino en el pipeline de alineamiento: el uso de recompensas programáticas y deterministas en lugar de preferencias humanas, combinado con la destilación desde un modelo mayor, permite obtener un modelo pequeño con comportamiento muy controlado en la tarea objetivo. La model card menciona además una plantilla de prompt estructurada y un modo "non-thinking" documentado en `docs/prompt_format.md`. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional orientada al análisis de partidas de ajedrez.
- Evaluación de posiciones y veredictos sobre jugadas, con una precisión de veredicto reportada del 99,44% en el testset congelado.
- Producción de comentario estructurado con longitud controlada (100% de las respuestas dentro de la banda objetivo en la evaluación reportada).
- Razonamiento guiado por recompensas verificables en el dominio ajedrecístico.
- Integración con motores de ajedrez (Stockfish) y datos de Lichess, según los tags del modelo.
- Soporte de plantilla de prompt estructurada y modo sin etiquetas think.
- Ejecución local vía llama.cpp y despliegue como extensión de navegador.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Revisión post-partida de ajedrez: el modelo analiza una partida ya finalizada y genera comentarios estructurados sobre las jugadas, aprovechando su entrenamiento con recompensas verificables para mantener veredictos consistentes.
- Estudio guiado para jugadores de club: integrado en una extensión de navegador, permite revisar partidas propias en Lichess con explicaciones en lenguaje natural y referencias a evaluación de motor.
- Demo web sin instalación: el Space `joebos/second-chess-demo` permite probar el modelo desde el navegador, útil para evaluar su comportamiento antes de desplegarlo.
- Asistente local de entrenamiento: al ejecutarse con llama.cpp en cuantización Q4_K_M, puede correr en un portátil sin GPU dedicada para sesiones de estudio offline.
- Generación de material didáctico: producción de comentarios de posiciones concretas para clases o publicaciones, con control de longitud garantizado por el entrenamiento.
- Evaluación comparativa de jugadas: el modelo puede emitir veredictos sobre alternativas en una posición, apoyándose en su alta precisión de veredicto reportada.
- Integración en pipelines de análisis por lotes: análisis de bases de partidas (por ejemplo, exportaciones de Lichess) para generar resúmenes automáticos, dado su bajo coste de inferencia.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el testset congelado `testset-1.1` (320 ítems, Reward v3):

| Metrica | Resultado |
|---|---|
| Hard-Fail Rate | 3,75% (12/320) |
| Mean Reward | 0,9418 |
| Verdict Accuracy | 99,44% |
| Length in Target Band | 100,0% |
| Debiased Rubric (gemini-3.8-flash) | 3,75 / 5,0 |
| Head-to-head vs Second-1.1-2B | 155W-88L-77T (60,49% LC-WR, 80,0% swap agreement) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 8,4 GB solo para pesos; en cuantización Q4_K_M, alrededor de 2,5-3 GB para pesos, más overhead de contexto.
- GPU recomendadas: cualquier GPU con 8 GB o más para FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); para Q4_K_M basta con 4-6 GB de VRAM.
- Cabe en GPU de consumo: sí, en todas las RTX de la serie 30 y 40 con al menos 6 GB para cuantización Q4_K_M; también en GPUs integradas con suficiente memoria compartida, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (soporte oficial vía `llama-cli -hf`), transformers (librería declarada), y presumiblemente Ollama y vLLM por compatibilidad con GGUF y safetensors, aunque no se documentan explícitamente.
- Latencia y throughput: no disponibles en la información proporcionada. El ejemplo oficial usa `-c 1024 --temp 0.0`, lo que sugiere contextos cortos y decodificación determinista.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Second-1.1-4B | ~4,2B | No disponible | Ajedrez (post-partida) | Apache 2.0 | HF, GGUF, extensión, demo |
| Second-1.1-2B | ~2B (no confirmado) | No disponible | Ajedrez (post-partida) | Apache 2.0 (presumible) | HF (referenciado en head-to-head) |
| Second-1.1-27B | ~27B (no confirmado) | No disponible | Ajedrez (post-partida) | Apache 2.0 (presumible) | HF (referenciado como origen de destilación) |
| Qwen3.5-4B (base) | ~4,2B | No disponible | Propósito general | Apache 2.0 (presumible) | HF |

La comparativa se limita a la propia familia Second y al modelo base, ya que no se dispone de información sobre otros modelos especializados en ajedrez con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado sobre datos de Lichess y Stockfish, puede heredar sesgos de estilo de juego y de nivel de los datos de origen.
- Riesgo de alucinación: aunque el entrenamiento con recompensas verificables reduce errores en el dominio, persiste un 3,75% de hard-fail rate en el testset reportado; fuera de ese testset el comportamiento no está garantizado.
- Limitación de idioma: solo inglés según la model card; no se garantiza calidad en castellano ni en otros idiomas.
- Limitación de contexto: no se especifica la longitud de contexto; el ejemplo oficial usa 1024 tokens, lo que sugiere que contextos largos pueden degradar el rendimiento.
- Restricciones de uso: la licencia Apache 2.0 permite uso comercial, pero la model card declara que el modelo es "estrictamente para revisión post-partida y estudio"; la extensión de navegador falla de forma cerrada en partidas en vivo y puzles (`extension/src/lock.ts`), lo que refleja una intención de uso ético que conviene respetar en producción.
- Caveat para producción: el modelo está especializado en ajedrez; usarlo para tareas generales de generación de texto no es su propósito y probablemente dará resultados pobres.
- Dependencia de la plantilla de prompt: requiere el formato estructurado documentado en `docs/prompt_format.md`; ignorarlo puede degradar la calidad de las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joebos/Second-1.1-4B
- Cuantización GGUF: https://huggingface.co/joebos/Second-1.1-4B-GGUF
- Modelo mayor de origen (destilación): https://huggingface.co/joebos/Second-1.1-27B
- Demo web (Space): https://huggingface.co/spaces/joebos/second-chess-demo
- Extensión Chrome / Edge: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Página de aterrizaje: https://kleinebossie.github.io/second
- Código fuente y reportes de evaluación: https://github.com/kleinebossie/second
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Reporte de evaluación completo: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.1-4B.md
- Bloqueo de partidas en vivo en la extensión: https://github.com/kleinebossie/second/blob/main/extension/src/lock.ts
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
