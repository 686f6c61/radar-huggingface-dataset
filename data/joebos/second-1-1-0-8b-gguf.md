# joebos/Second-1.1-0.8B-GGUF

## Resumen

Second-1.1-0.8B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) del modelo Second-1.1-0.8B, un modelo de lenguaje de 0,8 B de parametros (~752 millones de pesos) especializado en el analisis de partidas de ajedrez. Lo desarrolla joebos y esta disenado como modelo por defecto para la extension de navegador Second, que funciona integramente en local mediante wllama (WebAssembly) o llama.cpp. Su proposito es generar explicaciones en lenguaje natural sobre posiciones y jugadas de ajedrez, apoyandose en Stockfish para la evaluacion, el veredicto y la mejor jugada.

El modelo resuelve un problema concreto: ofrecer comentario de ajedrez en el navegador sin enviar datos a servidores externos, con un unico archivo de ~508 MB que cabe en memoria y se ejecuta en CPU o GPU modesta. Esta afinado sobre un dataset propio de benchmark y RL (joebos/second-chess-bench-1.1) y responde a un prompt estructurado con temperatura 0,0.

Es relevante por su enfoque de despliegue local y por su evaluacion publica sobre un testset congelado de 320 items, con metricas de tasa de fallo duro (2,81 %) y precision de veredicto (99,48 %). No es un modelo de proposito general: es una herramienta vertical de dominio acotado (ajedrez) con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base joebos/Second-1.1-0.8B; no se detalla en la informacion) |
| Parametros totales | 752.393.024 (~0,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 1024`) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico `Second-1.1-0.8B-Q4_K_M.gguf`, ~508 MB) |

Otros datos: tamano del repositorio 1,2 GB; libreria `gguf`; pipeline `text-generation`; etiqueta `conversational`; descargas 1118; creado el 2026-12-03 y actualizado el 2026-12-23.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (joebos/Second-1.1-0.8B): no se especifica si es un transformer decoder-only clasico ni se indican datos de atencion, capas o dimensiones. Tampoco se documenta el numero de tokens de entrenamiento ni la composicion del dataset de pretraining.

Si se indica que el modelo deriva de un base model en safetensors (joebos/Second-1.1-0.8B) y que se ha afinado con un dataset propio de benchmark y RL (joebos/second-chess-bench-1.1), con una recompensa versionada ("Reward v3") y una rubrica de evaluacion. La model card menciona un formato de prompt estructurado y una plantilla "non-thinking" (es decir, sin etiquetas think), documentada en `docs/prompt_format.md`. La ejecucion recomendada emplea temperatura 0,0 para salidas deterministas.

## Capacidades

- Generacion de texto en ingles orientada al analisis de posiciones y jugadas de ajedrez.
- Explicaciones en lenguaje natural de evaluaciones y veredictos generados por Stockfish.
- Generacion de texto conversacional (etiqueta `conversational`), con formato de prompt estructurado.
- Ejecucion local en navegador mediante wllama (WebAssembly) y en linea de comandos con llama.cpp.
- Modo sin etiquetas think (plantilla non-thinking documentada).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no; solo ingles.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Revision de partidas en el navegador: la extension Second carga el GGUF con wllama y genera comentarios de cada jugada en local, sin subir la partida a un servidor; el modelo aporta la explicacion y Stockfish el veredicto y la mejor jugada.
- Analisis post-partida en Lichess: el panel de la extension usa el modelo para explicar errores e imprecisiones tras terminar la partida, con bloqueo ("fails closed") en partidas en vivo y puzzles.
- Estudio de posiciones concretas: el usuario introduce una posicion y el modelo describe el plan y las ideas, apoyandose en la evaluacion de Stockfish para no depender solo del modelo.
- Demo web sin instalacion: el Space joebos/second-chess-demo ejecuta el Q4_K_M en el navegador para probar el comentario de ajedrez sin instalar nada.
- Integracion en pipelines de analisis de partidas: con llama-cli o llama.cpp se pueden procesar lotes de posiciones a temperatura 0,0 para generar comentarios reproducibles sobre un testset o una base de partidas.
- Uso educativo y de entrenamiento de jugadores: explicaciones breves de tacticas y errores en posiciones de estudio, con la advertencia de contrastar con Stockfish.
- Despliegue en entornos sin GPU: al ser un Q4_K_M de ~508 MB, puede ejecutarse en CPU en portatiles o equipos modestos para herramientas de escritorio.

## Benchmarks y rendimiento

Resultados publicados sobre el testset congelado `testset-1.1` (320 items, Reward v3):

| Metrica | Valor |
|---|---|
| Tasa de fallo duro (hard-fail) | 2,81 % (9 / 320) |
| Recompensa media (mean reward) | 0,9519 |
| Precision de veredicto | 99,48 % |
| Longitud dentro de la banda objetivo | 100,0 % |
| Rubrica corregida por sesgo (gemini-3.8-flash) | 3,54 / 5,0 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. En una revision ciega de 100 posiciones nuevas (v1.1.2), un revisor de IA encontro al menos un detalle incorrecto en 46 de las explicaciones del modelo de 0,8 B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo Q4_K_M ocupa ~508 MB, por lo que el peso en memoria es de ese orden mas la sobrecarga de contexto.
- GPU recomendadas: no se indican; el caso de uso principal es CPU via WebAssembly (wllama) o llama.cpp.
- Cabe en GPU de consumo: si, por el tamano del archivo (~508 MB en Q4_K_M), aunque no se publican requisitos minimos concretos.
- Opciones de despliegue: llama.cpp (`llama-cli -hf joebos/Second-1.1-0.8B-GGUF --hf-file Second-1.1-0.8B-Q4_K_M.gguf -c 1024 --temp 0.0`), wllama (WebAssembly en navegador) y, por compatibilidad GGUF, otros runners de llama.cpp; no se documentan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. El modelo es de dominio especifico (ajedrez) y no se ofrecen alternativas comparables con datos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo pequeno (0,8 B): las explicaciones pueden contener detalles incorrectos; en la revision ciega v1.1.2 se hallo al menos un error en 46 de 100 explicaciones. La propia model card indica que hay que confiar en Stockfish para la evaluacion, el veredicto y la mejor jugada.
- Solo ingles: no hay soporte multilingue documentado.
- Contexto: no se especifica la longitud maxima; el ejemplo de ejecucion usa 1024 tokens, lo que sugiere un contexto acotado en la practica.
- Uso previsto restringido a revision post-partida y estudio: la extension bloquea partidas en vivo, puzzles y paginas no verificadas en la pestana de Lichess; el bloqueo no comprueba otras pestanas o ventanas.
- Riesgo de alucinacion en detalles tacticos y variantes; no debe usarse como fuente unica de evaluacion.
- Licencia Apache 2.0: permite uso comercial, pero el uso etico en ajedrez (fair play) queda restringido por el diseno del producto.
- No hay datos sobre sesgos, tool calling, agentes ni cuantizaciones distintas de Q4_K_M.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/joebos/Second-1.1-0.8B-GGUF
- Modelo base en safetensors: https://huggingface.co/joebos/Second-1.1-0.8B
- Dataset de benchmark y RL: https://huggingface.co/datasets/joebos/second-chess-bench-1.1
- Demo web: https://huggingface.co/spaces/joebos/second-chess-demo
- Extension de Chrome: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Pagina del proyecto: https://kleinebossie.github.io/second
- Codigo fuente y reportes de evaluacion: https://github.com/kleinebossie/second
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Informe de evaluacion: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.1-0.8B.md
- Revision de afirmaciones v1.1.2: https://github.com/kleinebossie/second/blob/main/eval/reports/claim-check-v1.1.2.json
- Bloqueo de fair play en la extension: https://github.com/kleinebossie/second/blob/main/extension/src/lock.ts
- wllama (WebAssembly): https://github.com/ngxson/wllama
