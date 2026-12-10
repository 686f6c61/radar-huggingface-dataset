# joebos/Second-1.1-0.8B

## Resumen

Second-1.1-0.8B es un modelo de lenguaje especializado en la generacion de comentarios en lenguaje natural sobre posiciones de ajedrez, desarrollado por el usuario joebos. Se trata de un fine-tuning del modelo base Qwen/Qwen3.5-0.8B, orientado especificamente a transformar evaluaciones y lineas calculadas por el motor Stockfish en explicaciones breves (de 2 a 4 frases) en ingles sencillo. El modelo no calcula ajedrez por si mismo: actua como capa de verbalizacion sobre hechos verificados por el motor.

El modelo tiene 752.393.024 parametros reales (segun los pesos en safetensors) y esta pensado para ejecutarse en el navegador o en hardware de gama baja, con una cuantizacion Q4_K_M de aproximadamente 508 MB. Su entrenamiento emplea tecnicas de reinforcement learning con recompensas verificables (GRPO y DAPO), lo que resulta coherente con un dominio donde la correccion de la salida puede comprobarse de forma objetiva.

Es relevante por su enfoque de nicho: demuestra como un modelo sub-1B, entrenado con RL sobre recompensas verificables y acoplado a un motor de ajedrez externo, puede ofrecer comentarios de calidad en un entorno de inferencia local y ligero, con una licencia Apache 2.0 permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 1024`) |
| Tipos de cuantizacion | GGUF Q4_K_M (publicado en repo separado); pesos originales en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo `Second-1.1-0.8B-GGUF`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de la familia Qwen3.5, y se afina como `finetune` sobre dicha base. La model card etiqueta el entrenamiento con GRPO y DAPO (variantes de optimizacion de politica con recompensas verificables), lo que sugiere un proceso de reinforcement learning donde la recompensa se calcula a partir de hechos comprobables (evaluacion de Stockfish, lineas mejores, correccion del veredicto y longitud objetivo). El sistema de recompensa se denomina "Reward v3" en los benchmarks publicados.

La innovacion tecnica principal no reside en la arquitectura, sino en el diseno del pipeline: Stockfish calcula la evaluacion y las mejores lineas, y el modelo se limita a verbalizarlas en 2 a 4 frases. El prompt de entrada es estructurado y se documenta un template "non-thinking" (sin modo de razonamiento extendido). No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto en ingles orientada a comentario de ajedrez (post-partida y estudio).
- Verbalizacion de evaluaciones y lineas de motor en lenguaje natural breve.
- Clasificacion de veredicto de posicion (accuracy reportada del 99,48% en el testset interno).
- Control de longitud de salida (100% de las respuestas dentro de la banda objetivo en el testset).
- Inferencia local en navegador mediante `wllama` y en `llama.cpp`.
- Integracion como extension de Chrome/Edge para revision de partidas.
- Soporte de plantilla de prompt estructurada y modo no-thinking.
- Capacidades de tool calling, agentes, vision o audio: no disponibles.

## Casos de uso

- Revision de partidas en navegador: la extension de Chrome/Edge usa el modelo para generar comentarios tras cada partida, apoyandose en Stockfish para los hechos y en el modelo para la redaccion, con un peso de descarga de unos 508 MB en Q4_K_M.
- Estudio de posiciones concretas: el usuario introduce una posicion y el modelo explica en 2 a 4 frases por que una jugada es mejor, a partir de la evaluacion del motor.
- Analisis post-partida automatizado en plataformas de ajedrez: el modelo puede integrarse en un flujo que reciba la evaluacion de Lichess/Stockfish y produzca un resumen legible para el jugador.
- Herramienta educativa para principiantes: al limitarse a ingles sencillo y frases cortas, resulta adecuado para explicar conceptos tacticos basicos derivados del motor.
- Despliegue en hardware de gama baja: al caber en cuantizacion Q4_K_M de ~508 MB, puede ejecutarse en portatiles sin GPU dedicada o en el propio navegador.
- Prototipado de asistentes de dominio con RL verificable: sirve como ejemplo reproducible de como acoplar un motor determinista a un LLM pequeno para tareas donde la correccion es comprobable.
- Filtrado de contenido en vivo: el diseno "fail closed" de la extension impide su uso en partidas en vivo y puzzles, lo que lo hace apto para entornos donde se exige juego limpio.

## Benchmarks y rendimiento

Resultados publicados en el testset congelado `testset-1.1` (320 items, Reward v3):

| Metrica | Valor |
|---|---|
| Hard-Fail Rate | 2,81% (9/320) |
| Mean Reward | 0,9519 |
| Verdict Accuracy | 99,48% |
| Length in Target Band | 100,0% |
| Debiased Rubric (`gemini-3.8-flash`) | 3,54 / 5,0 (119W–122L–79T; 49,53% LC-WR frente a Second-1.1-2B) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 508 MB en cuantizacion Q4_K_M; el repo principal en safetensors ocupa 3,5 GB.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) sobra para esta carga.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en iGPU.
- Opciones de despliegue: `llama.cpp` (`llama-cli -hf joebos/Second-1.1-0.8B-GGUF`), `wllama` para navegador, transformers con safetensors.
- Latencia y throughput: no disponibles de forma cuantitativa; el ejemplo de ejecucion sugiere contexto de 1024 tokens y temperatura 0.0 para salidas deterministas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Second-1.1-0.8B | 752 M | no disponible | Comentario de ajedrez sobre hechos de Stockfish | Apache 2.0 | HF + GGUF + extension |
| Second-1.1-2B | no disponible | no disponible | Misma familia, mayor tamano (referenciado en la model card) | no disponible | no disponible |
| Qwen3.5-0.8B (base) | ~0,8 B | no disponible | LLM generalista | no disponible | HF |

La unica comparacion directa documentada es frente a Second-1.1-2B, con un 49,53% de victorias en la rubrica debiased, lo que indica un rendimiento cercano pese a tener menos parametros.

## Limitaciones y advertencias

- Modelo de un solo idioma (ingles); no soporta castellano de forma fiable.
- Depende de Stockfish para la correccion de los hechos: sin el motor, el modelo no calcula ajedrez de forma fiable.
- Riesgo de alucinacion si se usa fuera del pipeline previsto (verbalizacion de hechos verificados).
- Uso restringido por diseno a revision post-partida y estudio; la extension falla de forma cerrada en partidas en vivo y puzzles.
- Longitud de contexto no documentada; el ejemplo de ejecucion usa 1024 tokens, lo que limita entradas largas.
- No dispone de tool calling, agentes, vision ni audio.
- Sin datos publicados sobre sesgos, composicion del dataset de entrenamiento ni numero de tokens.
- A pesar de la licencia Apache 2.0, el uso previsto es el comentario de ajedrez; conviene revisar el codigo de la extension para respetar las restricciones de juego limpio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joebos/Second-1.1-0.8B
- GGUF: https://huggingface.co/joebos/Second-1.1-0.8B-GGUF
- Demo web: https://huggingface.co/spaces/joebos/second-chess-demo
- Extension Chrome/Edge: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Pagina del proyecto: https://kleinebossie.github.io/second
- Codigo fuente y reportes de evaluacion: https://github.com/kleinebossie/second
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Reporte de evaluacion: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.1-0.8B.md
- Codigo de bloqueo de la extension: https://github.com/kleinebossie/second/blob/main/extension/src/lock.ts
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
