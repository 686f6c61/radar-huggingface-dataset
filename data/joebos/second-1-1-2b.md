# joebos/Second-1.1-2B

## Resumen

Second-1.1-2B es un modelo de lenguaje especializado en la explicación de jugadas de ajedrez en partidas ya finalizadas, desarrollado por joebos. Se trata de un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-2B, con 1.881.825.088 parámetros totales, orientado a convertir evaluaciones y líneas calculadas por Stockfish en explicaciones breves de 2 a 4 frases en inglés sencillo. Es el modelo por defecto de la extensión de navegador "Second", una herramienta local de revisión post-partida para Lichess.

El modelo no pretende jugar al ajedrez ni analizar posiciones por sí mismo: su función es verbalizar hechos ya verificados por un motor de ajedrez. Esto lo convierte en un componente de una arquitectura mayor en la que Stockfish aporta la evaluación objetiva y Second-1.1-2B aporta la explicación en lenguaje natural, reduciendo el riesgo de alucinación sobre la posición concreta.

Su relevancia radica en el pipeline de entrenamiento: destilación desde un modelo profesor de 27B y ajuste fino con SFT seguido de GRPO con recompensas verificables deterministas (11 comprobaciones de ajedrez, sin juez LLM en el bucle de RL). Está publicado bajo licencia Apache 2.0 y con cuantizaciones GGUF para ejecución local en navegador, lo que lo hace adecuado para despliegues en el dispositivo del usuario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B; familia qwen3_5_text) |
| Parámetros totales | 1.881.825.088 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (incluye Q4_K_M); el modelo base se trabajó en 4-bit AWQ durante la destilación |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; GGUF en el repositorio joebos/Second-1.1-2B-GGUF; shards para wllama en navegador |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de aproximadamente 1.880 millones de parámetros, y se ajusta mediante un pipeline de dos fases. En la primera, un modelo profesor Second-1.1-27B (entrenado sobre Qwen/Qwen3.5-27B) genera datos de destilación: 6.087 filas verificadas con una tasa de aprobación del 91,4 % en las comprobaciones de prompt y un 0,28 % de jugadas ilegales. El profesor se ejecutó con cuantización 4-bit AWQ y LoRA nativo sobre vLLM en una GPU L4 de 24 GB.

En la segunda fase, el modelo estudiante (Qwen3.5-2B) se somete a SFT y después a GRPO con GDPO de 3 flujos, optimizando 11 comprobaciones deterministas de ajedrez (Reward v3) sin juez LLM en el bucle de refuerzo. Esta elección de recompensas verificables reduce el sesgo del juez y ancla el entrenamiento a hechos comprobables. La model card menciona el uso de una plantilla no-thinking y un formato de prompt estructurado documentado en el repositorio.

## Capacidades

- Generación de explicaciones de ajedrez en inglés: convierte evaluaciones y líneas de Stockfish en 2 a 4 frases claras.
- Razonamiento sobre hechos verificados: interpreta la evaluación de una jugada y la traduce a lenguaje natural con veredicto (buena, mala, error, etc.).
- Cumplimiento estricto de longitud: el 100 % de las salidas del benchmark caen en la banda de longitud objetivo.
- Formato de prompt estructurado: requiere una plantilla concreta documentada en el repositorio.
- Ejecución local y en navegador: disponible en GGUF y en shards para wllama.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües según la información disponible.
- Etiquetas think mencionadas en la model card (plantilla no-thinking documentada).

## Casos de uso

- Revisión post-partida en Lichess: el modelo recibe la evaluación de Stockfish y la línea principal y genera una explicación breve de por qué una jugada fue un error, integrándose en la extensión de navegador como modelo por defecto.
- Extensión de navegador local: al ejecutarse con GGUF y wllama, permite explicar jugadas sin enviar datos a servidores externos, lo que encaja con requisitos de privacidad.
- Análisis de errores para jugadores principiantes e intermedios: traduce variaciones complejas del motor a frases comprensibles de 2 a 4 oraciones.
- Estudio de aperturas y finales: el modelo puede describir el plan asociado a una línea concreta calculada por Stockfish, apoyando sesiones de estudio.
- Evaluación automática de explicaciones: sirve como referencia para comparar la calidad de explicaciones generadas por otros modelos en el benchmark second-chess-bench-1.1.
- Despliegue en hardware modesto: con Q4_K_M y contexto de 1024 tokens, puede ejecutarse en equipos de consumo o en el propio navegador a través de la extensión.
- Integración en pipelines de análisis de partidas por lotes: procesar un PGN completo generando una explicación por jugada crítica usando las evaluaciones del motor.

## Benchmarks y rendimiento

Resultados sobre el conjunto congelado testset-1.1 (320 ítems, Reward v3, juez de rúbrica sin sesgo gemini-3.8-flash):

| Métrica | Second-1.1-0.8B (Fast) | Second-1.1-2B (Default) | Second-1.1-4B (Desktop) |
|---|---|---|---|
| Tasa de fallo grave (Reward v3) | 2,81 % (9/320) | 2,81 % (9/320) | 3,75 % (12/320) |
| Recompensa media | 0,9519 | 0,9530 | 0,9418 |
| Precisión de veredicto | 99,48 % | 100,0 % | 99,44 % |
| Longitud en banda objetivo | 100,0 % | 100,0 % | 100,0 % |
| Rúbrica sin sesgo (gemini-3.8-flash) | 3,54 / 5,0 | 3,60 / 5,0 | 3,75 / 5,0 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 1.880 millones de parámetros, en FP16 requiere aproximadamente 3,8 GB de pesos, y en Q4_K_M alrededor de 1,2-1,5 GB.
- GPU recomendadas: no disponible; el profesor de 27B se entrenó en una L4 de 24 GB, pero el estudiante de 2B es mucho más ligero.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más en cuantización Q4_K_M (dato no confirmado en la información disponible).
- Opciones de despliegue: llama.cpp (llama-cli con -hf), vLLM (usado en la destilación), wllama para navegador, transformers.
- Latencia y throughput: no disponible. El ejemplo de la model card usa contexto de 1024 tokens y temperatura 0.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Second-1.1-2B | 1,88 B | no disponible | Explicación de ajedrez post-partida | Apache 2.0 |
| Second-1.1-0.8B | no disponible | no disponible | Explicación de ajedrez (variante rápida) | Apache 2.0 |
| Second-1.1-4B | no disponible | no disponible | Explicación de ajedrez (variante escritorio) | Apache 2.0 |
| Qwen/Qwen3.5-2B | ~2 B | no disponible | Modelo base generalista | no disponible |

No se dispone de comparación con modelos generalistas en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente el idioma en, sin soporte multilingüe documentado.
- Dependencia de Stockfish: el modelo no analiza posiciones por sí mismo; necesita la evaluación y las líneas del motor como entrada.
- Riesgo de alucinación: aunque las recompensas son verificables, el modelo podría describir incorrectamente una línea si el prompt es ambiguo o el contexto se trunca.
- Contexto limitado en el ejemplo de uso (1024 tokens); no se especifica la ventana máxima real.
- Uso restringido a revisión post-partida: la extensión falla de forma cerrada en partidas en vivo y puzles, por lo que no debe emplearse como asistencia en juego activo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo está entrenado para una tarea muy específica y su rendimiento fuera de ella no está validado.
- Sin datos de sesgos conocidos publicados en la información disponible.
- Fecha de creación y actualización en el repositorio (diciembre de 2026) posterior a la fecha de referencia habitual; conviene verificar el estado del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joebos/Second-1.1-2B
- GGUF y shards para navegador: https://huggingface.co/joebos/Second-1.1-2B-GGUF
- Modelo profesor: https://huggingface.co/joebos/Second-1.1-27B
- Demo web: https://huggingface.co/spaces/joebos/second-chess-demo
- Dataset de benchmark y RL: https://huggingface.co/datasets/joebos/second-chess-bench-1.1
- Extensión Chrome Web Store: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Página del proyecto: https://kleinebossie.github.io/second
- Código fuente y informes de evaluación: https://github.com/kleinebossie/second
- Informe de evaluación del modelo: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.1-2B.md
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
