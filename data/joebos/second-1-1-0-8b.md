# joebos/Second-1.1-0.8B

## Resumen

Second-1.1-0.8B es un ajuste fino (finetune) del modelo Qwen/Qwen3.5-0.8B, desarrollado por joebos, especializado en explicar en lenguaje natural las evaluaciones y líneas principales generadas por Stockfish en partidas de ajedrez. El modelo no calcula jugadas ni evalúa posiciones por sí mismo: recibe hechos verificados del motor Stockfish y los convierte en explicaciones de 2 a 4 frases en inglés, actuando como capa de comunicación para una herramienta de análisis post-partida.

Con 752.393.024 parámetros de pesos completos, está diseñado para ejecutarse en el navegador o en hardware muy modesto, con una cuantización Q4_K_M de aproximadamente 508 MB. Su relevancia radica en su enfoque de entrenamiento con recompensas verificables (GRPO/DAPO) sobre un dominio cerrado y medible, lo que permite un modelo diminuto con tasas de fallo duro muy bajas en su tarea específica. La arquitectura base es la de Qwen3.5 (transformer de texto), sin capacidades multimodales declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (base Qwen/Qwen3.5-0.8B, tag `qwen3_5_text`) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 1024`) |
| Tipos de cuantizacion | GGUF Q4_K_M (aproximadamente 508 MB); pesos safetensors en el repo principal |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (repo separado `joebos/Second-1.1-0.8B-GGUF`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se ajusta mediante técnicas de aprendizaje por refuerzo con recompensas verificables, según los tags de la model card: GRPO y DAPO. El dominio de entrenamiento es el análisis de ajedrez asistido por Stockfish, donde las recompensas se calculan de forma automática sobre la salida del modelo (precisión del veredicto, longitud dentro de una banda objetivo y ausencia de fallos duros). No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, aunque se referencia el dataset `joebos/second-chess-bench-1.1`.

La innovación técnica destacable es el uso de recompensas verificables en un dominio cerrado: el modelo no necesita razonar sobre el tablero, sino transformar hechos ya calculados por Stockfish en texto claro. La model card menciona que existe una plantilla de prompt estructurada y no-thinking documentada en el repositorio de GitHub (`docs/prompt_format.md`), y el ejemplo de ejecución recomienda temperatura 0.0, lo que sugiere un comportamiento determinista orientado a la fidelidad de los hechos.

## Capacidades

- Generación de texto en inglés orientada a explicaciones breves (2 a 4 frases) de evaluaciones y líneas de ajedrez.
- Conversión de hechos verificados (evaluación de Stockfish, mejores líneas) en lenguaje natural comprensible.
- Salida con veredicto estructurado, según las métricas de "Verdict Accuracy" y "Length in Target Band".
- Ejecución local en navegador (extensión de Chrome/Edge) y en `llama.cpp`/`wllama` mediante GGUF.
- Modo no-thinking documentado en la plantilla de prompt.
- No se declaran capacidades de tool calling, agentes multi-paso, visión, audio, matemáticas avanzadas ni multilingüismo más allá del inglés.

## Casos de uso

- Revisión post-partida en ajedrez: el modelo recibe la evaluación de Stockfish y la línea principal y genera una explicación de 2 a 4 frases para el jugador, siendo adecuado por su tamaño reducido y su entrenamiento específico en esta tarea.
- Extensión de navegador para análisis local: integrado en una extensión de Chrome/Edge que falla cerrada en partidas en vivo y puzzles, el modelo explica posiciones sin enviar datos a la nube gracias a su cuantización de aproximadamente 508 MB.
- Demostración web sin instalación: el Space `joebos/second-chess-demo` permite probar el modelo directamente en el navegador, aprovechando su huella mínima.
- Estudio de errores de apertura y medio juego: el modelo traduce las líneas de Stockfish en explicaciones didácticas para estudiantes que necesitan entender por qué una jugada es mejor que otra.
- Análisis de partidas propias en lote: al ser determinista con temperatura 0.0 y ligero, puede procesar muchas posiciones de una partida para generar un informe de comentarios.
- Evaluación de técnicas de RL con recompensas verificables: el modelo y su dataset `second-chess-bench-1.1` sirven como caso de estudio reproducible de GRPO/DAPO en un dominio medible.
- Despliegue en entornos con recursos limitados: su tamaño permite inferencia en CPU o en portátiles modestos mediante `llama.cpp`, útil para aplicaciones educativas offline.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto congelado `testset-1.1` (320 elementos, Reward v3):

| Metrica | Valor |
|---|---|
| Hard-Fail Rate | 2.81% (9 / 320) |
| Mean Reward | 0.9519 |
| Verdict Accuracy | 99.48% |
| Length in Target Band | 100.0% |
| Debiased Rubric (gemini-3.8-flash) | 3.54 / 5.0 (119W–122L–79T; 49.53% LC-WR frente a Second-1.1-2B) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 508 MB en cuantización Q4_K_M; el repo principal en safetensors ocupa 3.5 GB, por lo que en precisión completa se necesitarían alrededor de 1.5 a 2 GB de VRAM.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer reciente (RTX 3060, RTX 4090, etc.) es sobrada, y también es viable en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM en Q4_K_M.
- Opciones de despliegue: `llama.cpp` (`llama-cli -hf joebos/Second-1.1-0.8B-GGUF --hf-file Second-1.1-0.8B-Q4_K_M.gguf -c 1024 --temp 0.0`), `wllama` en navegador, y `transformers` con safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Second-1.1-0.8B | 752 M | no disponible | Explicación de ajedrez con Stockfish | Apache 2.0 | Hugging Face, GGUF, extensión |
| Second-1.1-2B | no disponible | no disponible | Misma tarea, versión mayor | no disponible | Referenciado en la model card |
| Qwen/Qwen3.5-0.8B | 0.8 B (aprox.) | no disponible | Modelo base generalista | no disponible | Hugging Face |

La comparativa con modelos generalistas de tamaño similar no está disponible en la información proporcionada; el único punto de comparación directo es Second-1.1-2B, mencionado en la métrica LC-WR (49.53% frente a él).

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo está entrenado para explicar evaluaciones de ajedrez generadas por Stockfish; fuera de ese contexto su utilidad es dudosa.
- No calcula jugadas ni evalúa posiciones por sí mismo; depende de que Stockfish le proporcione los hechos.
- Solo inglés: no se declara soporte de otros idiomas.
- Riesgo de alucinación en hechos no aportados en el prompt estructurado; la temperatura 0.0 recomendada mitiga la variabilidad pero no garantiza fidelidad fuera de distribución.
- Restricción de uso ético: la model card indica que es estrictamente para revisión post-partida y estudio, y la extensión falla cerrada en partidas en vivo y puzzles; usarlo para asistencia en vivo puede vulnerar las normas de fair play de plataformas como Lichess.
- Licencia Apache 2.0: permite uso comercial, pero el uso en contextos de juego en vivo queda desaconsejado por el propio autor.
- Longitud de contexto no documentada; el ejemplo de uso emplea 1024 tokens, lo que sugiere ventanas cortas.
- Sin datos de sesgos conocidos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joebos/Second-1.1-0.8B
- GGUF cuantizado: https://huggingface.co/joebos/Second-1.1-0.8B-GGUF
- Demo web: https://huggingface.co/spaces/joebos/second-chess-demo
- Extensión Chrome/Edge: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Landing page: https://kleinebossie.github.io/second
- Dataset de benchmark y RL: https://huggingface.co/datasets/joebos/second-chess-bench-1.1
- Código fuente y reportes de evaluación: https://github.com/kleinebossie/second
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Informe de evaluación: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.1-0.8B.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
