# joebos/Second-1.1-2B

## Resumen

Second-1.1-2B es un modelo de lenguaje especializado en la generacion de explicaciones de ajedrez en ingles, desarrollado por el usuario joebos. Se trata de un fine-tuning de `Qwen/Qwen3.5-2B` (arquitectura `qwen3_5_text`) cuyo proposito es convertir hechos deterministas procedentes de Stockfish y de la posicion en el tablero en 2-4 frases de ingles llano, orientadas a la revision de partidas post-mortem. No es un motor de ajedrez ni un modelo generalista: su funcion es la capa de explicacion en lenguaje natural sobre un analisis ya calculado.

El modelo forma parte de una familia de tres tamanos (0.8B, 2B y 4B) construida en torno al mismo pipeline de entrenamiento, y esta pensado para ejecutarse como modelo por defecto en una extension de navegador, con pesos GGUF disponibles para inferencia WASM mediante `wllama`. Con 1.881.825.088 parametros reales (segun safetensors), un contexto heredado de la familia Qwen3.5 y licencia Apache 2.0, el modelo se posiciona como una pieza ligera y desplegable en cliente.

Su relevancia actual radica en el enfoque de entrenamiento: destilacion desde un profesor de 27B sobre datos verificados, seguida de SFT y RL (GRPO/GDPO) con recompensas deterministas, sin juez LLM en el bucle de RL. El resultado son tasas de fallo duro del 2,81% y una precision de veredicto del 100% sobre el testset congelado de 320 items.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`qwen3_5_text`), derivada de Qwen3.5-2B |
| Parametros totales | 1.881.825.088 (1,88B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3.5-2B, no especificada en la model card) |
| Tipos de cuantizacion | GGUF disponible en `joebos/Second-1.1-2B-GGUF`; cuantizaciones concretas no detalladas; entrenamiento del profesor con AWQ 4-bit |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal, 3,8 GB); GGUF (repo separado para WASM) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en Qwen3.5-2B, con la arquitectura identificada en los tags como `qwen3_5_text`. El pipeline de entrenamiento v1.1 consta de dos fases. Primero, una destilacion de profesor verificado (RFT): se entreno `Second-1.1-27B` sobre `Qwen/Qwen3.5-27B` y se destilaron 6.087 filas de entrenamiento verificadas, con un 91,4% de tasa de paso de prompt y un 0,28% de movimientos ilegales, usando AWQ 4-bit y LoRA nativo sobre vLLM en una GPU L4 de 24 GB. Segundo, un ajuste del estudiante Qwen3.5-2B mediante SFT seguido de GRPO con tres flujos (3-Stream GDPO), bajo 11 comprobaciones deterministas de `Reward v3`, sin juez LLM en el bucle de RL.

La innovacion tecnica destacable es el uso de recompensas puramente deterministas (11 checks) en lugar de un juez modelo durante el RL, lo que reduce el coste y la variabilidad del entrenamiento. El modelo esta disenado para "cerrar en fallo" (fail closed) en partidas en vivo y puzles, tal como implementa la extension oficial en `extension/src/lock.ts`, reforzando el uso exclusivo para revision post-partida.

## Capacidades

- Generacion de texto controlada: produce explicaciones de 2-4 frases en ingles llano a partir de hechos de Stockfish y de la posicion.
- Razonamiento factual sobre ajedrez: integra veredictos de evaluacion y hechos de posicion sin inventar jugadas.
- Control de longitud: el 100% de las salidas caen en la banda de longitud objetivo segun el testset congelado.
- Precision de veredicto: 100% de acierto en la clasificacion de veredicto sobre `testset-1.1` (320 items).
- Formato conversacional: pipeline `text-generation` con soporte conversacional.
- Despliegue en navegador: pesos GGUF compatibles con `wllama` (WASM) para inferencia en cliente.
- Sin telemetria: diseno zero-telemetry segun la model card.
- Capacidades multilingues: limitadas al ingles (tag `en`).
- Tool calling / function calling: no disponible.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Revision de partidas post-mortem en ajedrez: el modelo recibe hechos deterministas de Stockfish y de la posicion y devuelve 2-4 frases explicativas; es adecuado porque su entrenamiento RL prioriza veredicto correcto y longitud controlada.
- Extension de navegador para analisis de partidas: los pesos GGUF permiten ejecutar el modelo via `wllama` en el propio navegador, sin enviar datos a servidores, lo que encaja con el diseno zero-telemetry.
- Estudio guiado para jugadores amateur: convierte evaluaciones numericas de motor en explicaciones legibles, reduciendo la barrera de interpretacion de Stockfish.
- Generacion de comentarios para plataformas de ajedrez: integrable como capa de narracion sobre analisis ya calculados en sitios tipo Lichess (tag `lichess`), con salidas acotadas a la banda de longitud.
- Evaluacion comparativa de modelos pequenos en dominios restringidos: sirve como referencia de fine-tuning con recompensas deterministas para investigadores que estudien GRPO/GDPO en tareas de grounding factual.
- Despliegue en entornos con recursos limitados: al ser un modelo de 1,88B con version GGUF, puede ejecutarse en hardware modesto o en cliente, adecuado para demos estaticas y entornos sin GPU dedicada.
- Filtrado y validacion de explicaciones en pipelines de datos de ajedrez: su tasa de fallo duro del 2,81% y su 100% de precision de veredicto lo hacen util como generador o verificador de comentarios en lotes.

## Benchmarks y rendimiento

Resultados sobre `testset-1.1` congelado (320 items, `Reward v3` con 11 comprobaciones deterministas y juez `gemini-3.8-flash` desbiaseado):

| Metrica | Second-1.1-0.8B | Second-1.1-2B | Second-1.1-4B |
|---|---|---|---|
| Tasa de fallo duro (`Reward v3`) | 2,81% (9/320) | 2,81% (9/320) | 3,75% (12/320) |
| Recompensa media | 0,9519 | 0,9530 | 0,9418 |
| Precision de veredicto | 99,48% | 100,0% | 99,44% |
| Longitud en banda objetivo | 100,0% | 100,0% | 100,0% |
| Rubrica desbiaseada (`gemini-3.8-flash`) | 3,54 / 5,0 | 3,60 / 5,0 | 3,75 / 5,0 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 1,88B en FP16 se situa en torno a 4 GB de pesos, y en cuantizaciones de 4 bits en torno a 1-1,5 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no especificadas; el entrenamiento del profesor se realizo en una NVIDIA L4 de 24 GB con AWQ 4-bit y LoRA sobre vLLM.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano (1,88B) y la existencia de pesos GGUF; modelos concretos no confirmados.
- Opciones de despliegue: vLLM (usado en el pipeline de entrenamiento), `wllama` (WASM en navegador) y llama.cpp via GGUF; otras opciones no confirmadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Second-1.1-2B | 1,88B | no disponible | Explicador de ajedrez grounded | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Second-1.1-0.8B | no disponible | no disponible | Explicador de ajedrez (variante rapida) | no disponible | Referenciado en benchmarks de la model card |
| Second-1.1-4B | no disponible | no disponible | Explicador de ajedrez (variante rendimiento) | no disponible | Referenciado en benchmarks de la model card |
| Qwen/Qwen3.5-2B | 2B (aproximado) | no disponible | Modelo base generalista | no disponible | Hugging Face |

No se dispone de datos de benchmarks generales que permitan comparar con modelos de proposito general de tamano similar.

## Limitaciones y advertencias

- Idioma: solo soporta ingles (tag `en`); no se garantiza calidad en castellano ni en otros idiomas.
- Dominio restringido: esta disenado exclusivamente para explicaciones de ajedrez post-partida; su uso como modelo generalista no esta validado.
- Uso en vivo bloqueado por diseno: la extension oficial falla en partidas en vivo y puzles (`extension/src/lock.ts`), por lo que no debe emplearse para asistencia durante el juego.
- Riesgo de alucinacion: aunque el entrenamiento con recompensas deterministas reduce errores, persiste una tasa de fallo duro del 2,81% (9/320) que puede traducirse en explicaciones incorrectas o contradicciones con los hechos de entrada.
- Sesgos: no documentados en la informacion disponible.
- Limitaciones de contexto: la longitud de contexto no se especifica en la model card; se hereda de Qwen3.5-2B.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B.
- Caveat de produccion: el modelo depende de hechos deterministas de Stockfish y de la posicion; sin esa entrada estructurada, la calidad de las explicaciones no esta garantizada.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joebos/Second-1.1-2B
- Pesos GGUF para navegador: https://huggingface.co/joebos/Second-1.1-2B-GGUF
- Demo estatica: https://huggingface.co/spaces/joebos/second-chess-demo
- Codigo fuente y extension de Chrome: https://github.com/kleinebossie/second
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
