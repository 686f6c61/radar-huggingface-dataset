# BurnyCoder/qwen-go-selfplay-dev-post-a

## Resumen

`BurnyCoder/qwen-go-selfplay-dev-post-a` es un checkpoint experimental de ajuste fino por aprendizaje por refuerzo de Qwen/Qwen3.5-0.8B para jugar al Go (9x9, komi 7) mediante autoaprendizaje con busqueda en arbol (MCTS). Lo publica el usuario BurnyCoder como parte de un estudio de "post-entrenamiento" en el que el modelo base se entrena primero con busqueda y despues se repite de forma independiente desde el modelo base. Cada partida de autoaprendizaje usa busqueda en arbol para ambos colores, la politica aprende de la distribucion mejorada y la funcion de valor se ajusta a recompensas terminales con signo.

El modelo tiene aproximadamente 0,8 mil millones de parametros (heredados del base), y su proposito es servir como artefacto de investigacion reproducible: checkpoint verificado para recargar y reproducir la busqueda desde tablero vacio. Es relevante como ejemplo de RL sobre un LLM pequeno para un dominio de juego con reglas, con documentacion detallada de preregistro de intervenciones y scripts de reproduccion.

No es un modelo de proposito general: el propio autor advierte que ni las recompensas del juego ni una recarga correcta establecen la fuerza real del modelo. Se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-0.8B, con cabezas de politica y valor para Go) |
| Parametros totales | ~0,8 B (heredados del base; no se detallan parametros adicionales de cabezas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | tensores personalizados de "text-player" en carpetas de run; variantes LoRA y heads-only requieren el original congelado; actualizaciones completas incluyen todos los parametros de texto |
| Modelo base | Qwen/Qwen3.5-0.8B (revision fijada 2fc06364...) |
| Dataset de entrenamiento | BurnyCoder/qwen-go-selfplay |
| Problema | Go 9x9, komi 7, MCTS para ambos colores |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se ajusta con un esquema de aprendizaje por refuerzo por autoaprendizaje. Segun la model card, cada partida de self-play utiliza busqueda en arbol (MCTS) para ambos colores; la politica se entrena sobre la distribucion de jugadas mejorada por la busqueda y la funcion de valor se ajusta a recompensas terminales con signo. El estudio contempla repetir el proceso de forma independiente desde el modelo base (de ahi las variantes "post-A").

Existen variantes de exportacion: carpetas de run con tensores personalizados de "text-player", variantes LoRA y "heads-only" que requieren el original congelado, y actualizaciones completas que incluyen todos los parametros de texto. El modelo de vision original no se utiliza. No se documentan en la informacion disponible el numero de tokens, composicion del dataset, ni si se empleo RLHF/DPO adicional fuera del bucle de RL sobre Go.

## Capacidades

- Jugar al Go 9x9 con komi 7 mediante politica y funcion de valor.
- Busqueda en arbol (MCTS) integrada para ambos colores durante el self-play.
- Generacion de jugadas a partir de un tablero en texto (formato de rejilla 9x9 con estado de turno, komi y pases).
- Reproduccion de busqueda desde tablero vacio y verificacion de checkpoint (reload.json con logits, valores y visitas).
- Aprendizaje por refuerzo de politica y valor a partir de recompensas terminales.
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni multilingue general.

## Casos de uso

- Investigacion en RL sobre LLM: servir como artefacto reproducible para estudiar como un LLM pequeno aprende un juego de reglas mediante self-play con MCTS, comparando resultados frente a otras variantes (post-A, timing) del mismo estudio.
- Reproduccion de experimentos: recargar el checkpoint con el player fijado y el script de reproduccion para verificar la busqueda desde tablero vacio y con jugadas concretas (por ejemplo `--moves D4 E4`).
- Benchmarking de MCTS con LLM como politica: usar el modelo como evaluador de politica/valor dentro de un arbol de busqueda para medir visitas, logits y valores exportados.
- Estudio de curva de aprendizaje: analizar la evolucion de la politica y el valor a lo largo de las actualizaciones (el run `dev-timing9-post-A-01` registra 82 actualizaciones) usando las historias de partidas publicadas.
- Docencia sobre reinforcement learning aplicado a juegos: ejemplo concreto y documentado de bucle self-play + MCTS + ajuste de valor con recompensas terminales firmadas.
- Validacion de pipeline de exportacion/reload: comprobar la integridad de tensores personalizados, variantes LoRA y heads-only frente al modelo base congelado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla con la fila `dev-timing9-post-A-01` (rol: timing, 82 actualizaciones) cuyas columnas "Searched score" y "Direct score" indican "Timing only", sin cifras de rendimiento. Tampoco se detallan resultados de MMLU, HumanEval, GSM8K ni evaluaciones de fuerza de juego cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Para un modelo de ~0,8 B en precision completa se situa en el entorno de 2-3 GB; no obstante, el formato personalizado de tensores "text-player" requiere el cargador fijado del repositorio.
- GPU recomendadas: no especificadas. El ejemplo de ejecucion emplea un entorno CUDA (`uv run --no-sync go-study play ...`), sin indicar modelo concreto de GPU.
- Cabe en GPU consumer: probable por el tamano del base (~0,8 B), aunque no se confirma ni se enumeran modelos compatibles en la documentacion.
- Opciones de despliegue: el player propietario `go-study` del repositorio `selfplay-reinforcement-learning-llm-go` (con `uv` y entorno CUDA). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/qwen-go-selfplay-dev-post-a | ~0,8 B | no disponible | sin metricas publicadas | Apache 2.0 | Hugging Face (checkpoint experimental) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | heredado del base (no detallado aqui) | no disponible en esta ficha | Apache 2.0 (segun el autor) | Hugging Face |
| Otras variantes del mismo estudio (post/timing) | ~0,8 B | no disponible | no disponible | Apache 2.0 | Hugging Face / GitHub del proyecto |

No dispongo de modelos comparables de Go con LLM pequenos dentro de la informacion proporcionada; la alternativa natural es el propio modelo base y las demas variantes del estudio.

## Limitaciones y advertencias

- El autor advierte explicitamente que ni las recompensas del juego ni una recarga correcta establecen la fuerza real del modelo.
- No hay puntuaciones ni benchmarks publicados; no debe usarse como referencia de nivel de juego.
- El formato de pesos es personalizado (tensores "text-player"), por lo que no se puede cargar directamente con librerias estandar como transformers sin el player fijado y el script de reproductibilidad.
- El modelo de vision original del base no se usa.
- Las variantes LoRA y heads-only exigen el modelo original congelado indicado.
- No se documentan idiomas soportados; el uso es especifico para Go en formato textual.
- Licencia Apache 2.0 permite uso comercial, pero el codigo/player y las dependencias del proyecto deben revisarse por separado.
- Checkpoint marcado como "dev" y con 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el 2026-12-26, por lo que es un artefacto muy reciente y no validado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/qwen-go-selfplay-dev-post-a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Dataset: https://huggingface.co/datasets/BurnyCoder/qwen-go-selfplay
- Historias de partidas del run: https://huggingface.co/datasets/BurnyCoder/qwen-go-selfplay/tree/main/runs/dev-timing9-post-A-01
- Repositorio GitHub: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go
- Preregistro de diseno: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/d2e98b90696cc130c8d68e229a40f408f8d8514f/reports/preregistration.md
- Guia de reproduccion: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/d2e98b90696cc130c8d68e229a40f408f8d8514f/docs/reproduce.md
- Cargador del player: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/d2e98b90696cc130c8d68e229a40f408f8d8514f/src/go_study/model.py
- Resultados interactivos: https://burnycoder.github.io/selfplay-reinforcement-learning-llm-go/
- Reload check del checkpoint: https://huggingface.co/BurnyCoder/qwen-go-selfplay-dev-post-a/resolve/main/dev-timing9-post-A-01/reload.json
