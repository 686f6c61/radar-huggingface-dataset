# joebos/Second-1.1-2B

## Resumen

Second-1.1-2B es un modelo de lenguaje de 1.881 millones de parametros (aproximadamente 1.88B), desarrollado por el usuario joebos, especializado en explicar jugadas de ajedrez en lenguaje natural tras una partida. Se trata de un fine-tune de Qwen/Qwen3.5-2B, por lo que hereda la arquitectura transformer y la ventana de contexto del modelo base. El modelo recibe de entrada los hechos computados por Stockfish (evaluacion, lineas optimas, veredicto) y genera entre 2 y 4 frases en ingles plano que traducen esos datos a explicaciones comprensibles para el jugador.

Su relevancia actual radica en el diseno del entrenamiento: combina destilacion de un profesor de 27B con ajuste fino supervisado y GRPO con recompensas verificables deterministas (11 comprobaciones programaticas, sin juez LLM en el bucle de RL). Esto lo hace adecuado para despliegue local en navegador mediante extension de Chrome/Edge y shards GGUF con `wllama`, un nicho donde la mayoria de los modelos de razonamiento no caben.

Se publica bajo licencia Apache 2.0 y esta disenado para revision post-partida, no para asistencia en vivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 (aprox. 1.88B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q4_K_M verificado en el ejemplo oficial); no se listan otras |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo joebos/Second-1.1-2B-GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer denso de aproximadamente 1.88B de parametros. La model card no detalla el mecanismo de atencion ni la longitud de contexto exacta del base, por lo que esos datos figuran como no disponibles. El prompt de entrada es estructurado: recibe los hechos de tablero y evaluacion calculados por Stockfish y produce una explicacion textual breve.

El pipeline de entrenamiento (v1.1) tiene dos fases documentadas. Primero, destilacion de un profesor: se entrenó Second-1.1-27B sobre Qwen/Qwen3.5-27B y se destilaron 6.087 filas verificadas (91,4 % de tasa de aprobacion del prompt, 0,28 % de jugadas ilegales) usando AWQ de 4 bits y LoRA nativa de vLLM sobre una GPU L4 de 24 GB. Segundo, SFT del estudiante seguido de GRPO con tres flujos GDPO, optimizando contra 11 comprobaciones deterministas de recompensa (Reward v3) sin juez LLM en el bucle de RL.

## Capacidades

- Generacion de explicaciones de jugadas de ajedrez en 2 a 4 frases de ingles natural condicionadas a la evaluacion de Stockfish.
- Razonamiento textual sobre lineas optimas y veredictos precomputados (no calcula la evaluacion por si mismo).
- Capacidad conversacional (tag `conversational`) y de generacion de texto en ingles.
- No se documentan capacidades de codigo, matematicas, vision, audio ni tool calling en la informacion disponible.
- No se documenta soporte de agentes ni de razonamiento multi-paso.

## Casos de uso

- Revision post-partida en Lichess: la extension de Chrome/Edge inyecta los hechos de Stockfish y muestra la explicacion del modelo al pasar en la jugada analizada, aprovechando que el modelo corre localmente en el navegador.
- Estudios de ajedrez en local sin nube: con `llama.cpp` o `wllama` se puede procesar una partida completa offline en hardware de consumo, sin enviar el historial a terceros.
- Demo web sin instalacion: el espacio `joebos/second-chess-demo` permite probar el modelo directamente en el navegador para evaluar su calidad antes de integrarlo.
- Pipelines de analisis masivo de partidas: dado un conjunto de historiales Lichess y sus evaluaciones Stockfish, el modelo puede generar descripciones textuales de jugadas clave para indexar o resumir partidas.
- Docencia y explicaciones a principiantes: el modelo traduce jerga de motor (por ejemplo, perdida de X centipawns, mejor linea) a frases comprensibles para publico no avanzado.
- Generacion de contenido editorial sobre partidas: guias de comentarios de partidas historicas o de club, partiendo de las lineas y veredictos de Stockfish como fuente de verdad.

## Benchmarks y rendimiento

Resultados publicados sobre el testset congelado `testset-1.1` (320 items, Reward v3 con 11 comprobaciones deterministas de ajedrez y juez de rubrica debutado `gemini-3.8-flash`):

| Metrica | Second-1.1-0.8B (Default) | Second-1.1-2B (Larger) | Second-1.1-4B (Desktop) |
|---|---|---|---|
| Hard-Fail Rate (Reward v3) | 2,81 % (9/320) | 2,81 % (9/320) | 3,75 % (12/320) |
| Mean Reward | 0,9519 | 0,9530 | 0,9418 |
| Verdict Accuracy | 99,48 % | 100,0 % | 99,44 % |
| Length in Target Band | 100,0 % | 100,0 % | 100,0 % |
| Debiased Rubric (gemini-3.8-flash) | 3,54 / 5,0 | 3,60 / 5,0 | 3,75 / 5,0 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con pesos en bf16 de 1.88B rondaria los 4 GB, y con la cuantizacion Q4_K_M, alrededor de 1,5 GB de memoria.
- GPU recomendadas: el modelo base se entreno con tecnicas de 4 bits sobre una L4 de 24 GB; para inferencia no se documentan requisitos minimos.
- Cabe en GPU de consumo (por ejemplo, RTX 4090, RTX 3090 y tarjetas de 8-12 GB usando Q4_K_M); para el despliegue en navegador se emplean shards de GGUF con `wllama`.
- Opciones de despliegue documentadas: `llama.cpp` (`llama-cli -hf joebos/Second-1.1-2B-GGUF --hf-file Second-1.1-2B-Q4_K_M.gguf -c 1024 --temp 0.0`); tambien compatible con `wllama` para navegador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea chess | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Second-1.1-0.8B | ~0,8B | no disponible | Hard-fail 2,81 %; rubric 3,54/5,0 | Apache 2.0 (segun familia) | mismo autor en HF |
| Second-1.1-2B | ~1,88B | no disponible | Hard-fail 2,81 %; rubric 3,60/5,0 | Apache 2.0 | esta ficha |
| Second-1.1-4B | ~4B (no especificado) | no disponible | Hard-fail 3,75 %; rubric 3,75/5,0 | Apache 2.0 (segun familia) | mismo autor en HF |
| Second-1.1-27B | 27B (profesor) | no disponible | no disponible | Apache 2.0 (segun familia) | mismo autor en HF |

No se dispone de datos de modelos comparables externos a la familia Second en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que, aunque el modelo es mas grande que la variante por defecto, las explicaciones pueden contener errores; la evaluacion, el veredicto y la mejor jugada deben tomarse siempre de Stockfish, no del modelo.
- Solo soporta ingles; no hay evidencia de rendimiento en castellano u otros idiomas.
- No se documenta longitud de contexto, lo que dificulta planificar despliegues con partidas completas como contexto.
- Riesgo de alucinacion en la descripcion de lineas: las 11 comprobaciones de Reward v3 solo penalizan errores demostrables por script, por lo que detalles incorrectos no comprobables pueden pasar el control.
- Restriccion de uso: destinado exclusivamente a revision post-partida y estudio; la extension bloquea (fail closed) lobbies, puzzles y paginas no verificadas en la pestana de Lichess junto al panel, pero el bloqueo no comprueba otras pestanas o ventanas.
- Uso bajo licencia Apache 2.0: se permite uso comercial sin restricciones adicionales de la licencia, si bien el aviso de fair play restringe el uso en partidas en vivo.
- El modelo depende por completo de entrada estructurada de Stockfish; sin esos hechos de tablero el comportamiento no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joebos/Second-1.1-2B
- Cuantizaciones GGUF y shards wllama: https://huggingface.co/joebos/Second-1.1-2B-GGUF
- Profesor Second-1.1-27B: https://huggingface.co/joebos/Second-1.1-27B
- Dataset de benchmark y RL: https://huggingface.co/datasets/joebos/second-chess-bench-1.1
- Demos web: https://huggingface.co/spaces/joebos/second-chess-demo
- Extension de Chrome/Edge: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Pagina del proyecto: https://kleinebossie.github.io/second
- Codigo fuente: https://github.com/kleinebossie/second
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Logica de bloqueo en vivo: https://github.com/kleinebossie/second/blob/main/extension/src/lock.ts
- Informe de evaluacion: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.1-2B.md
