# joebos/Second-1.1-4B

## Resumen

Second-1.1-4B es un ajuste fino (SFT + GDPO/GRPO) de Qwen/Qwen3.5-4B orientado a la revision de partidas de ajedrez y la explicacion del analisis de un motor externo (Stockfish). El modelo lo desarrolla el autor de Hugging Face joebos, que lo presenta como el modelo de escritorio («desktop») de su proyecto Second, destilado a partir de su hermano mayor Second-1.1-27B.

Con 4.205.751.296 parametros y 8,4 GB de pesos en el repositorio (safetensors), el modelo consume entradas estructuradas con datos de la posicion, evaluacion y variantes calculadas por Stockfish, y devuelve un comentario en lenguaje natural dirigido al jugador con el veredicto y la mejor jugada. Su aportacion principal no es el calculo ajedrecistico, sino la capa conversacional: los tags del repositorio indican una optimizacion con recompensas verificables (GRPO y DAPO) sobre 11 comprobaciones deterministas de Reward v3 para asegurar formato, veracidad en los datos derivados del motor y una longitud acotada.

Es relevante ahora para desarrolladores interesados en modelos pequenos especializados con entrenamientos de refuerzo sobre recompensa verificable, y especialmente para quienes necesitan ejecucion local: se publica una cuantizacion GGUF Q4_K_M para llama.cpp y una extension de navegador con bloqueo («fail closed») en partidas en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (`qwen3_5_text`), modelo base Qwen/Qwen3.5-4B; detalles de capas no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (en el ejemplo de llamada a llama.cpp se usa `-c 1024`) |
| Tipos de cuantizacion | GGUF Q4_K_M publicada en joebos/Second-1.1-4B-GGUF; no se detallan otras variantes |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (tag de arquitectura `qwen3_5_text`, pipeline `text-generation`) y se ha obtenido por destilacion desde Second-1.1-27B. El proceso descrito en la model card combina SFT con un entrenamiento de refuerzo en tres flujos («3-stream GDPO GRPO») guiado por 11 comprobaciones deterministas de `Reward v3`. La model card restringe la aplicacion del modelo a la revision de partidas post-mortem y al estudio, y la extension de navegador bloquea los datos de partidas en vivo y puzles en la pestana de Lichess junto al panel.

La model card no detalla la composicion del dataset de SFT, el numero de tokens vistos ni el procedimiento de filtrado, y tampoco se indica si hubo etapas adicionales de RLHF o DPO ajenas al GRPO/DAPO citado. El dataset de referencia publicado es joebos/second-chess-bench-1.1, vinculado al banco de pruebas congelado `testset-1.1` (320 items) con el que se mide el modelo.

El prompt esperado es una plantilla estructurada no-thinking documentada en `docs/prompt_format.md` del repositorio GitHub; la model card no incluye la plantilla completa.

## Capacidades

- Generacion de texto conversacional en ingles orientada a comentar posiciones de ajedrez y jugadas a partir de un prompt estructurado.
- Integracion con el analisis de Stockfish: la evaluacion, el veredicto y la mejor jugada deben considerarse datos del motor; el modelo produce la explicacion.
- Salida con formato controlado: la model card mide la proporcion de respuestas dentro de la banda de longitud objetivo como metrica propia (100 % en el testset).
- Razonamiento de un paso (comentario de jugada); no se documentan capacidades de agentes multi-paso ni de tool calling.
- No se documentan capacidades multilingues mas alla del ingles, ni vision, ni audio.
- No hay modo de razonamiento visible (la plantilla documentada es non-thinking).
- Ajuste al dominio: el entrenamiento con recompensas verificables penaliza detalles demostrablemente incorrectos en los comentarios.

## Casos de uso

- Revision post-partida en la extension de navegador: el usuario analiza sus propias partidas en Lichess o Chess.com y el modelo comenta cada jugada con la evaluacion de Stockfish como fuente de verdad. La extension bloquea («fails closed») partidas en vivo y puzles en la pestana vigilada.
- Estudio de errores propios: generar un informe comentado de las jugadas criticas de una partida, por ejemplo las posiciones donde la evaluacion cae mas de N centipeones, para repasar patrones de error en sesiones de entrenamiento.
- Explicacion didactica para principiantes: convertir la salida numerica de Stockfish en frases comprensibles sobre cual era la mejor jugada y por que, en ingles, con el limite de que los detalles finos deben contrastarse con el motor.
- Aplicacion de escritorio local sin conexion: al publicarse en GGUF Q4_K_M para llama.cpp, permite ejecutar el analisis de comentarios en un portatil sin GPU dedicada.
- Evaluacion de tecnicas de recompensa verificable: el repositorio `kleinebossie/second` incluye los informes de evaluacion y el dataset del banco de pruebas, util como referencia para experimentos con GRPO/DAPO en dominios acotados.
- Filtrado de comentarios automaticos en una plataforma de ajedrez: integrar el modelo en un pipeline que descarta comentarios que fallen los chequeos deterministas (veredicto, mejor jugada, longitud) antes de mostrarlos al usuario.
- Demostracion web sin instalacion: la Space joebos/second-chess-demo permite probar el modelo con una posicion de ejemplo sin configurar entorno.

## Benchmarks y rendimiento

Resultados publicados en el testset congelado `testset-1.1` (320 items, Reward v3), tal como aparecen en la model card:

| Metrica | Valor |
|---|---|
| Hard-fail rate | 3,75 % (12 / 320) |
| Mean reward | 0,9418 |
| Verdict accuracy | 99,44 % |
| Length in target band | 100,0 % |
| Debiased rubric (gemini-3.8-flash) | 3,75 / 5,0 |
| Head-to-head vs Second-1.1-2B | 155W–88L–77T (60,49 % LC-WR, 80,0 % de acuerdo con swap) |

No se han publicado en la informacion disponible resultados de benchmarks generales de texto (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- Pesos en safetensors: 4.205.751.296 parametros y repositorio de 8,4 GB; en bf16/fp16 la carga completa ronda los 8,4 GB de VRAM, mas cache KV segun contexto (no se especifica la longitud de contexto, asi que el coste real de la cache no se puede calcular aqui).
- GGUF Q4_K_M: disponible en joebos/Second-1.1-4B-GGUF; reduce el uso de memoria aproximadamente un 70 % frente a bf16, lo que hace viable ejecutarlo en GPUs de 8-12 GB y en modo CPU/RAM.
- El ejemplo de la model card (`llama-cli -hf ... -c 1024 --temp 0.0`) usa 1024 tokens de contexto, lo que sugiere que el caso de uso previsto trabaja con ventanas cortas por jugada.
- GPUs recomendadas: no establecidas por el autor; por tamano, encaja en tarjetas consumer como RTX 3060 (12 GB), RTX 4070, RTX 4090 con margen amplio usando Q4_K_M, y en A100/H100 sin restricciones.
- Opciones de despliegue: transformers (formato original), llama.cpp mediante GGUF, y cualquier servidor compatible con GGUF (Ollama, llama-server); el repo incluye la etiqueta `endpoints_compatible` para la Inference API de Hugging Face.
- Latencia y throughput: no disponibles. El autor recomienda `--temp 0.0` para salidas deterministas, lo que es relevante si se mide el tiempo por respuesta.
- Consumo en disco de despliegue: el Q4_K_M ocupa aproximadamente 2,6-2,8 GB de archivo segun cuantizacion estandar de 4 bits (valor estimado, no publicado por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Second-1.1-4B | 4,205 B | no disponible | 99,44 % verdict accuracy, 0,9418 mean reward en testset propio (320 items) | Apache 2.0 | HF safetensors + GGUF Q4_K_M |
| Second-1.1-27B (mismo autor) | no disponible | no disponible | no disponible; el 4B se destila de el | Apache 2.0 | HF |
| Second-1.1-2B (mismo autor) | no disponible | no disponible | 155W-88L-77T frente al 4B (60,49 % LC-WR) | Apache 2.0 | HF |
| Qwen/Qwen3.5-4B (modelo base) | 4 B clase | no disponible | no disponible | no disponible | HF |

Otras alternativas (modelos genericos de 4B que comentan ajedrez) no estan disponibles en la informacion proporcionada. Los datos de la comparativa intra-proyecto proceden de la model card y del informe `eval/reports/Second-1.1-4B.md`.

## Limitaciones y advertencias

- El modelo deja claro que el analisis de Stockfish es la fuente de verdad: la explicacion puede contener errores de detalle. No debe usarse para decidir jugadas durante una partida.
- Aunque el hard-fail rate es bajo (3,75 %), la metrica cuenta solo errores demostrables por script, no todo detalle incorrecto; el rubric desesgado por un juez externo da 3,75 / 5.
- Sesgos especificos no documentados en la model card; al estar entrenado sobre un dominio estrecho (ajedrez en ingles), no es un modelo generalista.
- Idiomas: solo ingles. Si se le plantean preguntas en castellano o fuera de dominio, no hay garantia de calidad.
- Uso etico y licencia: licencia Apache 2.0, pero el autor restringe la aplicacion a revision post-partida y estudio; no debe usarse como asistencia en partidas en vivo. El bloqueo de la extension no inspecciona otras pestanas o ventanas del navegador.
- La longitud de contexto no esta especificada en la model card, de modo que no conviene presuponer ventanas largas; el ejemplo usa 1024 tokens.
- El dataset de SFT y su composicion no estan documentados, lo que limita la reproduccion y la auditoria del entrenamiento.
- El modelo se publico en 2026 y el repositorio tiene actualizacion reciente; puede haber cambios de version sin anunciar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joebos/Second-1.1-4B
- Cuantizacion GGUF: https://huggingface.co/joebos/Second-1.1-4B-GGUF
- Modelo hermano 27B: https://huggingface.co/joebos/Second-1.1-27B
- Dataset de banco de pruebas y RL: https://huggingface.co/datasets/joebos/second-chess-bench-1.1
- Demo web (Space): https://huggingface.co/spaces/joebos/second-chess-demo
- Extension para Chrome / Edge: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Pagina de aterrizaje: https://kleinebossie.github.io/second
- Codigo fuente e informes de evaluacion: https://github.com/kleinebossie/second
- Informe de evaluacion del 4B: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.1-4B.md
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Logica de bloqueo de partidas en vivo: https://github.com/kleinebossie/second/blob/main/extension/src/lock.ts
