# joebos/Second-1.1-2B

## Resumen

Second-1.1-2B es un modelo de lenguaje especializado en la explicación de jugadas de ajedrez en partidas ya finalizadas, desarrollado por el usuario independiente joebos. Se trata de un fine-tune del modelo base Qwen/Qwen3.5-2B (arquitectura transformer densa, 1.881.825.088 parámetros reales según los pesos en safetensors) orientado a convertir evaluaciones y líneas calculadas por Stockfish en explicaciones de 2 a 4 frases en inglés sencillo.

El modelo forma parte del proyecto Second, una extensión de navegador para Lichess que analiza partidas post-mortem de forma local: Stockfish aporta los hechos verificados (evaluación, mejor línea) y Second-1.1-2B los transforma en lenguaje natural. La familia incluye variantes de 0,8B (rápida), 2B (por defecto, este modelo) y 4B (escritorio), además de un modelo profesor de 27B usado para destilación.

Su relevancia radica en que es un ejemplo de especialización estrecha mediante RL con recompensas verificables (GRPO/GDPO sobre 11 comprobaciones deterministas de ajedrez), sin juez LLM en el bucle de entrenamiento, empaquetado para ejecución local en navegador mediante cuantización GGUF y shards para wllama. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (1,88B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 1024`) |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en el repo `joebos/Second-1.1-2B-GGUF`; shards para navegador (wllama) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo cuantizado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer denso de aproximadamente 1,88B parámetros. El pipeline de entrenamiento de la versión v1.1 tiene dos fases documentadas. Primero, destilación desde un profesor: se entrenó Second-1.1-27B sobre Qwen/Qwen3.5-27B con 4-bit AWQ y LoRA nativo en vLLM sobre una GPU L4 de 24 GB, generando 6.087 filas verificadas con un 91,4% de tasa de aprobación de prompt y un 0,28% de jugadas ilegales. Segundo, el estudiante (este modelo) se fine-tuneó con SFT seguido de GRPO en tres flujos (GDPO) bajo 11 comprobaciones deterministas de ajedrez denominadas Reward v3, sin juez LLM dentro del bucle de RL.

La innovación técnica principal es el uso de recompensas verificables específicas del dominio (legalidad de jugadas, precisión del veredicto, longitud en banda objetivo) en lugar de preferencias humanas o juicios de modelo, lo que reduce el riesgo de recompensa tramposa y permite medir el fallo duro de forma objetiva. El prompt de entrada es estructurado y usa una plantilla no-thinking, documentada en el repositorio del proyecto.

## Capacidades

- Generación de texto breve en inglés (2 a 4 frases) a partir de hechos estructurados de ajedrez: evaluación de Stockfish y mejores líneas.
- Emisión de un veredicto sobre la jugada analizada, con una precisión del 100% en el testset congelado según la model card.
- Razonamiento factual acotado al dominio del ajedrez post-partida; no es un modelo de propósito general.
- Plantilla no-thinking: no se documenta modo de razonamiento extendido ni etiquetas think en la información disponible.
- Ejecución local en navegador mediante GGUF y wllama, y en llama.cpp con `llama-cli`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.
- Multilingüe: no; solo inglés.

## Casos de uso

- Explicación de jugadas en Lichess: la extensión de Chrome/Edge envía la evaluación de Stockfish y la mejor línea al modelo, que devuelve una explicación breve en inglés; el modelo está entrenado exactamente para este formato de entrada.
- Análisis post-partida local sin conexión: al distribuirse en GGUF Q4_K_M y shards para wllama, puede ejecutarse íntegramente en el navegador del usuario, sin enviar datos de la partida a servidores externos.
- Estudio de errores propios: el veredicto de precisión del 100% en el testset permite clasificar jugadas como buenas o malas con alta fiabilidad dentro del dominio entrenado.
- Docencia y entrenamiento de ajedrez: convertir líneas de motor en frases comprensibles para jugadores principiantes o intermedios.
- Integración en pipelines de análisis masivo: procesar lotes de partidas PGN con Stockfish y generar explicaciones por jugada usando llama.cpp o vLLM.
- Prototipado de asistentes de dominio estrecho: servir como referencia de cómo aplicar GRPO con recompensas verificables a una tarea con reglas objetivas.
- Demostración en web: el Space joebos/second-chess-demo permite probar el modelo sin instalación.

## Benchmarks y rendimiento

Resultados sobre el testset congelado `testset-1.1` (320 ítems, Reward v3, juez de rúbrica `gemini-3.8-flash`):

| Metrica | Second-1.1-0.8B | Second-1.1-2B | Second-1.1-4B |
|---|---|---|---|
| Tasa de fallo duro (Reward v3) | 2,81% (9/320) | 2,81% (9/320) | 3,75% (12/320) |
| Recompensa media | 0,9519 | 0,9530 | 0,9418 |
| Precisión de veredicto | 99,48% | 100,0% | 99,44% |
| Longitud en banda objetivo | 100,0% | 100,0% | 100,0% |
| Rúbrica de sesgo (gemini-3.8-flash) | 3,54 / 5,0 | 3,60 / 5,0 | 3,75 / 5,0 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible; el modelo solo reporta métricas de su dominio específico.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para un modelo de 1,88B parámetros, la inferencia en FP16 ronda los 3,8 GB de pesos (el repo ocupa 3,8 GB) y en Q4_K_M aproximadamente 1,1-1,3 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para FP16 o 2 GB para Q4_K_M; el entrenamiento del profesor de 27B se realizó en una L4 de 24 GB con AWQ y LoRA.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 e incluso en ejecución por CPU o en navegador mediante wllama.
- Opciones de despliegue: llama.cpp (`llama-cli -hf joebos/Second-1.1-2B-GGUF --hf-file Second-1.1-2B-Q4_K_M.gguf -c 1024 --temp 0.0`), wllama en navegador, transformers, vLLM (usado en el entrenamiento). Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles; el contexto de ejecución de ejemplo es de 1024 tokens y temperatura 0.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Second-1.1-2B | 1,88B | no disponible | 100% precisión de veredicto en testset propio; 3,60/5,0 rúbrica | Apache 2.0 | HF (safetensors y GGUF) |
| Second-1.1-0.8B | no disponible | no disponible | 99,48% precisión; 3,54/5,0 rúbrica | Apache 2.0 | HF |
| Second-1.1-4B | no disponible | no disponible | 99,44% precisión; 3,75/5,0 rúbrica | Apache 2.0 | HF |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | no disponible | no disponible en la informacion | HF |

No se dispone de comparación con modelos de propósito general en benchmarks estándar; la comparación solo es posible dentro de la propia familia Second.

## Limitaciones y advertencias

- Dominio muy estrecho: el modelo está entrenado exclusivamente para explicar jugadas de ajedrez post-partida a partir de hechos de Stockfish; fuera de ese formato su calidad no está garantizada.
- Solo inglés: no soporta castellano ni otros idiomas.
- Riesgo de alucinación en hechos: aunque el diseño separa hechos (Stockfish) de redacción, el modelo podría introducir afirmaciones no respaldadas si el prompt no está bien estructurado.
- Tasa de fallo duro del 2,81% (9/320) en el testset propio, lo que implica que una fracción de las salidas puede incumplir alguna de las 11 comprobaciones deterministas.
- La rúbrica de calidad externa puntúa 3,60 sobre 5,0, lo que indica margen de mejora en la redacción.
- Uso limitado a revisión post-partida: la extensión falla cerrada en partidas en vivo y puzles (lock.ts), por lo que no debe usarse para asistencia durante el juego.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende del prompt estructurado documentado en el repositorio; su rendimiento en producción fuera de ese formato no está validado.
- No se documentan sesgos específicos más allá de los propios del modelo base Qwen3.5-2B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joebos/Second-1.1-2B
- GGUF y shards para navegador: https://huggingface.co/joebos/Second-1.1-2B-GGUF
- Modelo profesor 27B: https://huggingface.co/joebos/Second-1.1-27B
- Demo web: https://huggingface.co/spaces/joebos/second-chess-demo
- Extension Chrome/Edge: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Página del proyecto: https://kleinebossie.github.io/second
- Código fuente e informes de evaluación: https://github.com/kleinebossie/second
- Informe de evaluación del 2B: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.1-2B.md
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Bloqueo en partidas en vivo: https://github.com/kleinebossie/second/blob/main/extension/src/lock.ts
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
