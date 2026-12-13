# joebos/Second-1.1-2B-GGUF

## Resumen

Second-1.1-2B-GGUF es la distribucion cuantizada en formato GGUF del modelo Second-1.1-2B, un modelo de lenguaje de aproximadamente 1.880 millones de parametros especializado en el analisis de partidas de ajedrez. Lo desarrolla el autor independiente joebos (repositorio kleinebossie/second) y esta pensado como el modelo por defecto de un asistente de entrenamiento de ajedrez que se ejecuta integramente en el navegador. La version aqui documentada incluye los pesos Q4_K_M tanto en un fichero monolitico de unos 1,2 GB como en tres fragmentos de menos de 500 MB disenados para su cacheado en Chrome y Edge mediante WebAssembly.

El modelo resuelve un problema concreto: ofrecer revision post-partida y estudio con contexto de motor de ajedrez (Stockfish) sin enviar datos a la nube ni requerir hardware dedicado. Se distribuye bajo licencia Apache 2.0 y esta entrenado exclusivamente en ingles. Con un contexto operativo reducido (el ejemplo oficial usa `-c 1024` y temperatura 0.0), esta optimizado para generar veredictos estructurados y explicaciones breves, no para conversacion general.

Su relevancia actual radica en el despliegue local en navegador: los fragmentos por debajo de 500 MB permiten la carga incremental en OPFS y el uso de wllama, lo que lo convierte en un ejemplo practico de LLM cuantizado de menos de 2 GB ejecutandose en el cliente. La model card reporta resultados sobre un testset congelado de 320 items con una tasa de fallo duro del 2,81 % y una precision de veredicto del 100 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, detalle no publicado) |
| Parametros totales | 1.881.825.088 (1,88 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo oficial de ejecucion usa `-c 1024`) |
| Tipos de cuantizacion | Q4_K_M (unico publicado en este repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (monolitico y 3 fragmentos para navegador); safetensors en el modelo base joebos/Second-1.1-2B |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza de modelo de lenguaje de 1,88 mil millones de parametros y su uso mediante plantilla de prompt estructurada y plantilla no-thinking (segun docs/prompt_format.md del repositorio). No se publican en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El repositorio incluye un dataset asociado, joebos/second-chess-bench-1.1, que la model card describe como conjunto de benchmark y RL, lo que sugiere un ajuste orientado a recompensas sobre tareas de analisis de ajedrez (la evaluacion usa "Reward v3").

La innovacion tecnica destacable no esta en la arquitectura sino en la ingenieria de despliegue: la publicacion de tres fragmentos GGUF de menos de 500 MB permite la carga por partes en el navegador con wllama sobre WebAssembly y el cacheado en OPFS de Chrome y Edge. Ademas, el modelo se presenta como "no-thinking" y con temperatura recomendada de 0.0, lo que indica un entrenamiento orientado a salidas deterministas y estructuradas (veredictos, longitud controlada dentro de una banda objetivo) mas que a razonamiento libre.

## Capacidades

- Generacion de texto especializada en analisis de ajedrez: evaluacion de posiciones y revision post-partida con apoyo de motor (Stockfish).
- Emision de veredictos estructurados: la evaluacion reporta una precision de veredicto del 100 % sobre el testset congelado.
- Control de longitud de respuesta: 100 % de las salidas dentro de la banda objetivo en la evaluacion reportada.
- Generacion determinista: recomendacion oficial de temperatura 0.0 y plantilla no-thinking.
- Ejecucion local en navegador mediante WebAssembly (wllama) y en escritorio mediante llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional basico (tag `conversational`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Revision post-partida en el navegador: el modelo analiza la partida junto con la salida de Stockfish y genera explicaciones y veredictos directamente en Chrome o Edge, sin enviar la partida a servidores externos, gracias a los fragmentos GGUF de menos de 500 MB y a wllama.
- Extension de navegador para entrenamiento: integrado en la extension publicada en Chrome Web Store, ofrece coaching local durante el estudio; el bloqueo en partidas y puzles en vivo (extension/src/lock.ts) garantiza el uso exclusivamente posterior a la partida.
- Estudio de posiciones y errores: con temperatura 0.0 y plantilla estructurada, produce evaluaciones consistentes y repetibles de jugadas concretas, util para comparar alternativas sin variabilidad estocastica.
- Despliegue en escritorio sin GPU dedicada: el fichero monolitico Q4_K_M (~1,2 GB) se ejecuta en llama.cpp con contexto de 1024 tokens, adecuado para equipos modestos o entornos sin aceleracion.
- Filtrado y clasificacion de errores en lotes: la alta precision de veredicto y la banda de longitud controlada permiten usar el modelo como clasificador de calidad de jugadas en pipelines de analisis masivo de partidas de Lichess.
- Demostracion educativa de LLM local: sirve como ejemplo reproducible de inferencia de un modelo de 1,88 B cuantizado en WebAssembly para talleres y articulos tecnicos sobre IA en el cliente.
- Prototipado de asistentes de dominio acotado: su naturaleza no-thinking y determinista lo hace util como base para experimentos de ajuste fino en tareas de evaluacion estructurada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el testset congelado testset-1.1 (320 items, Reward v3):

| Metrica | Resultado |
|---|---|
| Tasa de fallo duro (hard-fail) | 2,81 % (9 / 320) |
| Recompensa media (mean reward) | 0,9530 |
| Precision de veredicto | 100,0 % |
| Longitud dentro de la banda objetivo | 100,0 % |
| Rubrica sin sesgo (gemini-3.8-flash) | 3,60 / 5,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,6 GB con Q4_K_M (pesos de ~1,2 GB mas cache KV para contexto de 1024 tokens); puede residir parcialmente en RAM del sistema segun el backend.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer con 2 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050 en adelante) es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, y en CPU en equipos de gama baja.
- Navegador: Chrome y Edge mediante wllama (WebAssembly) con cacheado en OPFS; los fragmentos de menos de 500 MB facilitan la descarga incremental.
- Opciones de despliegue: llama.cpp (llama-cli con `--hf-file` explicito), wllama en navegador; no se documenta soporte especifico de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables publicados para este modelo frente a alternativas. A modo orientativo por tamano y formato de despliegue:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Second-1.1-2B-GGUF | 1,88 B | no disponible (ejemplo con 1024) | Apache 2.0 | Ajedrez, local en navegador |
| Qwen2.5-1.5B-Instruct (GGUF) | 1,54 B | 32 768 | Apache 2.0 | Proposito general, multilingue |
| Llama-3.2-1B-Instruct (GGUF) | 1,24 B | 131 072 | Llama 3.2 Community | Proposito general, multilingue |
| Gemma-2-2B-it (GGUF) | 2,61 B | 8192 | Gemma Terms | Proposito general, multilingue |

La comparacion de rendimiento cuantitativo con estos modelos no esta disponible; las cifras de parametros y contexto de las alternativas corresponden a sus especificaciones publicas habituales y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta disenado para analisis de ajedrez; su utilidad fuera de ese dominio no esta documentada y probablemente sea limitada.
- Solo ingles: no se declara soporte de otros idiomas, incluido el castellano.
- Contexto reducido en la practica: el ejemplo oficial usa 1024 tokens; no se publica la longitud maxima real de contexto.
- Determinismo forzado: la recomendacion de temperatura 0.0 y plantilla no-thinking limita la diversidad de respuestas; no es adecuado para generacion creativa.
- Riesgo de alucinacion: aunque la evaluacion reporta alta precision de veredicto en su propio testset, no hay datos independientes; en posiciones fuera de distribucion el modelo puede producir evaluaciones incorrectas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Uso en vivo restringido por diseno: la extension falla de forma cerrada durante partidas y puzles en vivo; el modelo esta pensado solo para revision posterior.
- Licencia Apache 2.0: permite uso comercial, pero el autor declara explicitamente que el modelo es "estrictamente para revision y estudio post-partida"; conviene revisar las implicaciones eticas de usarlo como ayuda en juego competitivo.
- Ecosistema limitado: sin soporte documentado para vLLM, TGI u Ollama, y sin datos de latencia o throughput en produccion.
- Metrica de evaluacion dependiente de un juez externo (gemini-3.8-flash) para la rubrica, lo que introduce dependencia del evaluador.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/joebos/Second-1.1-2B-GGUF
- Modelo base en safetensors: https://huggingface.co/joebos/Second-1.1-2B
- Dataset de benchmark y RL: https://huggingface.co/datasets/joebos/second-chess-bench-1.1
- Demo web: https://huggingface.co/spaces/joebos/second-chess-demo
- Extension Chrome Web Store: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Pagina del proyecto: https://kleinebossie.github.io/second
- Codigo fuente y reportes de evaluacion: https://github.com/kleinebossie/second
- Informe de evaluacion: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.1-2B.md
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Bloqueo en partidas en vivo: https://github.com/kleinebossie/second/blob/main/extension/src/lock.ts
- wllama (runtime WebAssembly): https://github.com/ngxson/wllama
