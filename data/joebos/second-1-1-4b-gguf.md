# joebos/Second-1.1-4B-GGUF

## Resumen

Second-1.1-4B-GGUF es la version cuantizada en formato GGUF del modelo Second-1.1-4B, un modelo de lenguaje de 4.205.751.296 parametros (aproximadamente 4,2 B) desarrollado por el usuario joebos y especializado en el analisis de partidas de ajedrez. Su funcion principal es generar explicaciones en lenguaje natural sobre posiciones y jugadas, apoyandose en el motor Stockfish para la evaluacion, el veredicto y la mejor jugada. El modelo esta orientado a la revision de partidas (post-game review) y al estudio, no al juego en vivo.

El repositorio distribuye una cuantizacion Q4_K_M de aproximadamente 2,5 GB, pensada para inferencia local en escritorio con `llama.cpp`, junto con siete fragmentos (shards) de menos de 500 MB cada uno para su uso en navegador mediante `wllama` y cache OPFS. La model card indica explicitamente que las explicaciones provienen de un modelo pequeno y pueden contener errores de detalle, por lo que la evaluacion y la mejor jugada deben tomarse siempre de Stockfish.

Su relevancia actual radica en que demuestra un caso de uso muy concreto de IA local: un asistente de analisis de ajedrez que se ejecuta integramente en el dispositivo del usuario, con una extension de Chrome/Edge, una demo web y un conjunto de benchmarks publicados y reproducibles. La licencia Apache 2.0 facilita su reutilizacion y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, segun el formato GGUF; no se detalla en la model card) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 1024` |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en este repositorio) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un archivo monolitico Q4_K_M de aproximadamente 2,5 GB y siete shards de menos de 500 MB para navegador) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, capas, cabezas, etc.), por lo que este dato debe considerarse no disponible. El repositorio es una cuantizacion Q4_K_M del modelo base `joebos/Second-1.1-4B`, que se distribuye en formato safetensors fusionado en un repositorio separado. El pipeline declarado es `text-generation` y la libreria es `gguf`.

En cuanto al entrenamiento, la informacion disponible indica que el modelo se asocia a un dataset de benchmark y RL denominado `joebos/second-chess-bench-1.1`, lo que sugiere un proceso de ajuste con recompensa (RL) orientado a tareas de analisis de ajedrez. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. La model card menciona un "Reward v3" y una evaluacion "Debiased Rubric" realizada con `gemini-3.8-flash`, pero no detalla el procedimiento de entrenamiento. El prompt de entrada es estructurado y existe una plantilla "non-thinking", documentada en el repositorio de GitHub.

## Capacidades

- Generacion de texto en ingles orientada a explicaciones de ajedrez: analisis de posiciones, jugadas y partidas.
- Generacion de explicaciones post-partida basadas en la evaluacion de Stockfish, con veredicto y mejor jugada.
- Integracion con motores de ajedrez (Stockfish) como fuente de verdad para la evaluacion; el modelo actua como capa de explicacion.
- Soporte de prompt estructurado, documentado en `docs/prompt_format.md`.
- Plantilla "non-thinking" (sin etiquetas think) para respuestas directas.
- Ejecucion local en escritorio mediante `llama.cpp` y en navegador mediante `wllama` con shards y cache OPFS.
- Extension de navegador (Chrome/Edge) con bloqueo de uso en partidas en vivo, puzzles y paginas no verificadas de Lichess.
- Capacidades multilingues: solo ingles.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Revision de partidas post-partida en escritorio: el usuario carga una partida de Lichess en la extension o en la demo web, Stockfish evalua las posiciones y Second-1.1-4B-GGUF genera explicaciones en lenguaje natural sobre los errores y aciertos. Es adecuado porque el modelo esta entrenado especificamente para esta tarea y se ejecuta localmente con `llama.cpp`.
- Estudio de posiciones concretas: el usuario introduce una posicion en formato estructurado y el modelo explica el veredicto y la mejor jugada propuesta por Stockfish, con un contexto de hasta 1024 tokens en el ejemplo de ejecucion.
- Asistente local en navegador sin instalacion: mediante la demo web (Space de Hugging Face) o la extension de Chrome/Edge, el modelo se ejecuta con `wllama` usando los siete shards de menos de 500 MB, lo que permite usarlo en equipos con poca RAM.
- Generacion de informes de analisis para clubes o academias: el modelo produce explicaciones con una longitud controlada (la model card reporta un 100,0 % de respuestas dentro de la banda de longitud objetivo), lo que facilita integrar los textos en plantillas de informe.
- Evaluacion comparativa de modelos de ajedrez: el dataset `joebos/second-chess-bench-1.1` y los informes de evaluacion del repositorio de GitHub permiten reproducir el benchmark de 320 elementos y comparar variantes (por ejemplo, frente a Second-1.1-2B).
- Prototipado de aplicaciones de analisis de ajedrez offline: al ser un GGUF Q4_K_M de aproximadamente 2,5 GB con licencia Apache 2.0, se puede integrar en herramientas de escritorio o web sin depender de APIs externas.
- Educacion y entrenamiento de jugadores: el modelo explica en ingles los conceptos tacticos y estrategicos detectados por Stockfish, siempre que el usuario tenga en cuenta que los detalles pueden ser erroneos y deba verificar con el motor.

## Benchmarks y rendimiento

La model card publica resultados sobre el conjunto congelado `testset-1.1` (320 elementos, Reward v3):

| Metrica | Valor |
|---|---|
| Hard-Fail Rate | 3,75 % (12 / 320) |
| Mean Reward | 0,9418 |
| Verdict Accuracy | 99,44 % |
| Length in Target Band | 100,0 % |
| Debiased Rubric (`gemini-3.8-flash`) | 3,75 / 5,0 |
| Head-to-Head vs Second-1.1-2B | 155W–88L–77T (60,49 % LC-WR) |

La model card aclara que el Hard-Fail Rate solo cuenta errores que un script puede probar, no todos los detalles incorrectos. El informe completo esta en `eval/reports/Second-1.1-4B.md` del repositorio de GitHub. No se publican resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB para el archivo Q4_K_M monolitico, mas el overhead del runtime de `llama.cpp` (no se especifica una cifra exacta en la model card).
- GPU recomendadas: no disponible. La model card no menciona GPU concretas; el enfasis esta en inferencia local en escritorio y en navegador.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4 GB o mas de VRAM dado el tamano del archivo Q4_K_M, aunque la model card no lo confirma.
- Opciones de despliegue: `llama.cpp` (ejemplo con `llama-cli -hf joebos/Second-1.1-4B-GGUF --hf-file Second-1.1-4B-Q4_K_M.gguf -c 1024 --temp 0.0`), `wllama` en navegador con los siete shards y cache OPFS, y la extension de Chrome/Edge.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Second-1.1-4B-GGUF | 4,2 B | no disponible (ejemplo con 1024) | Mean Reward 0,9418 en testset-1.1; 60,49 % LC-WR frente a Second-1.1-2B | Apache 2.0 | GGUF Q4_K_M y shards en Hugging Face |
| Second-1.1-2B | no disponible | no disponible | 88 victorias frente a 155 del 4B en head-to-head | no disponible | referenciado en la model card como variante menor |
| Second-1.1-4B (safetensors) | 4,2 B | no disponible | mismos benchmarks que la version GGUF | Apache 2.0 | safetensors fusionado en Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en ajedrez y solo soporta ingles; no es un modelo de proposito general.
- La model card advierte que las explicaciones provienen de un modelo pequeno y pueden contener errores de detalle; la evaluacion, el veredicto y la mejor jugada deben tomarse de Stockfish.
- Riesgo de alucinacion en detalles tacticos o de notacion si no se contrastan con el motor.
- Uso permitido solo para revision post-partida y estudio: la extension falla cerrada en partidas en vivo, puzzles y paginas no verificadas de Lichess, aunque el bloqueo no comprueba otras pestanas o ventanas.
- La cuantizacion Q4_K_M puede degradar la precision respecto al modelo base en safetensors.
- La longitud de contexto no esta documentada; el ejemplo de ejecucion usa 1024 tokens, por lo que contextos mayores no estan garantizados.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos, pero el uso etico del modelo en ajedrez en vivo queda fuera del proposito declarado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/joebos/Second-1.1-4B-GGUF
- Modelo base en safetensors: https://huggingface.co/joebos/Second-1.1-4B
- Dataset de benchmark y RL: https://huggingface.co/datasets/joebos/second-chess-bench-1.1
- Demo web: https://huggingface.co/spaces/joebos/second-chess-demo
- Extension de Chrome/Edge: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Pagina del proyecto: https://kleinebossie.github.io/second
- Codigo fuente e informes de evaluacion: https://github.com/kleinebossie/second
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Informe de evaluacion: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.1-4B.md
- Bloqueo de la extension: https://github.com/kleinebossie/second/blob/main/extension/src/lock.ts
