# joebos/Second-1.1-0.8B-GGUF

## Resumen

Second-1.1-0.8B-GGUF es la distribucion cuantizada en formato GGUF del modelo Second-1.1-0.8B, un modelo de lenguaje de 752 millones de parametros desarrollado por el autor independiente joebos y especializado en el analisis de partidas de ajedrez. El modelo base se ha entrenado especificamente para generar comentarios de revision post-partida, veredictos sobre jugadas y explicaciones en lenguaje natural, apoyandose en datos de Lichess y en evaluaciones de Stockfish. Esta version GGUF esta pensada para ejecutarse en el navegador mediante wllama (WebAssembly) o en portatiles con poca memoria a traves de llama.cpp.

La relevancia de esta ficha radica en su enfoque de nicho: no es un modelo de proposito general, sino un asistente de analisis de ajedrez que prioriza la latencia baja y el consumo de memoria minimo (un unico archivo Q4_K_M de aproximadamente 508 MB). El modelo se distribuye bajo licencia Apache 2.0 y esta disenado explicitamente para revision post-partida, con bloqueo durante partidas en vivo y puzzles para evitar asistencia en juego activo.

El modelo base cuenta con 752.393.024 parametros reales segun los safetensors publicados, un contexto de 1024 tokens segun el ejemplo de ejecucion de la model card, y un dataset de benchmark y RL especifico (second-chess-bench-1.1) que sirve como referencia de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; modelo base Second-1.1-0.8B) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 1024 tokens (segun el ejemplo de ejecucion con `-c 1024`) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico `Second-1.1-0.8B-Q4_K_M.gguf`, ~508 MB); safetensors en el modelo base |
| Tamano del repo | 1.2 GB |
| Pipeline | text-generation |
| Libreria | gguf |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Second-1.1-0.8B mas alla de que es un transformer de 752 millones de parametros. La model card de esta version GGUF no describe la composicion del dataset de preentrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO. Si se menciona un dataset especifico de benchmark y RL (joebos/second-chess-bench-1.1) y un conjunto de evaluacion congelado (testset-1.1) de 320 elementos con una recompensa v3, lo que sugiere un proceso de ajuste orientado a objetivos medibles de calidad de comentario y veredicto.

La innovacion tecnica destacable no esta en la arquitectura sino en el empaquetado y el caso de uso: un unico archivo GGUF Q4_K_M de aproximadamente 508 MB disenado para ejecucion en navegador mediante wllama WebAssembly y para portatiles de baja memoria con llama.cpp. La model card indica un formato de prompt estructurado y una plantilla "non-thinking" documentada en el repositorio de GitHub, lo que implica que el modelo no utiliza etiquetas think en su plantilla de generacion.

## Capacidades

- Generacion de texto especializada en analisis de ajedrez: comentarios de jugadas, veredictos y explicaciones en lenguaje natural.
- Revision post-partida: evaluacion de posiciones y jugadas con veredictos (accuracy reportada del 99,48% en el testset congelado).
- Generacion de comentarios con longitud controlada: la model card reporta un 100% de respuestas dentro de la banda de longitud objetivo.
- Ejecucion local en navegador mediante wllama (WebAssembly) y en CLI con llama.cpp.
- Integracion como extension de navegador (Chrome/Edge) para analisis de ajedrez.
- Soporte de plantilla de prompt estructurado y modo no-thinking.
- Capacidades multilingues: solo ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Revision de partidas de ajedrez en el navegador: el modelo se ejecuta via wllama WebAssembly con un archivo de ~508 MB, permitiendo analizar partidas sin instalacion ni conexion a un servidor, adecuado para usuarios ocasionales que quieren comentarios inmediatos.
- Extension de navegador para analisis post-partida en Lichess: la extension oficial bloquea el uso durante partidas en vivo y puzzles, de modo que el modelo solo asiste en revision, cumpliendo las normas de juego limpio.
- Analisis en portatiles de baja memoria: al caber en un unico archivo Q4_K_M de ~508 MB, puede ejecutarse en equipos sin GPU dedicada mediante llama.cpp, con contexto de 1024 tokens suficiente para una posicion y su historial reciente.
- Generacion de comentarios educativos: el modelo produce veredictos y explicaciones en ingles que pueden integrarse en plataformas de ensenanza de ajedrez para feedback automatizado de jugadas.
- Evaluacion de calidad de comentarios en pipelines de investigacion: el dataset second-chess-bench-1.1 y el testset congelado permiten reproducir la evaluacion y comparar variantes del modelo.
- Despliegue en entornos con requisitos de privacidad: al ser local y de codigo abierto (Apache 2.0), puede integrarse en herramientas internas de clubes o academias sin enviar partidas a servicios externos.
- Prototipado rapido de asistentes de ajedrez: la licencia permisiva y el formato GGUF facilitan experimentar con el modelo en demos web o scripts de CLI.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el testset congelado testset-1.1 (320 elementos, recompensa v3):

| Metrica | Valor |
|---|---|
| Hard-Fail Rate | 2,81% (9/320) |
| Mean Reward | 0,9519 |
| Verdict Accuracy | 99,48% |
| Length in Target Band | 100,0% |
| Debiased Rubric (gemini-3.8-flash) | 3,54 / 5,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa ~508 MB; la inferencia con llama.cpp requiere aproximadamente 1 GB de RAM/VRAM en total, incluyendo overhead del runtime.
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU y ejecucion en navegador. Cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) puede ejecutarlo con holgura, pero no es un requisito.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM, y en CPU sin GPU dedicada.
- Opciones de despliegue: llama.cpp (CLI con `llama-cli`), wllama (WebAssembly en navegador), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el contexto limitado a 1024 tokens y el tamano reducido sugieren latencias bajas en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de modelos comparables documentados en la informacion proporcionada. La comparativa con alternativas de la misma categoria (modelos pequenos especializados en ajedrez o asistentes de analisis de partidas) no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Second-1.1-0.8B-GGUF | 752 M | 1024 | Apache 2.0 | GGUF en HF, demo web, extension |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para revision post-partida y estudio; la extension falla de forma cerrada durante partidas en vivo y puzzles, y su uso en juego activo puede vulnerar las normas de fair play de plataformas como Lichess.
- Solo soporta ingles; no se documentan capacidades multilingues.
- Contexto limitado a 1024 tokens, insuficiente para partidas completas o analisis de multiples posiciones en una sola llamada.
- Riesgo de alucinacion en veredictos y comentarios: aunque la accuracy reportada es alta en el testset congelado, no hay garantia fuera de esa distribucion.
- No se documentan sesgos conocidos, pero al estar entrenado con datos de ajedrez y evaluaciones de Stockfish, puede heredar sesgos de estilo o de nivel de juego de esas fuentes.
- Licencia Apache 2.0 permite uso comercial, pero el autor restringe el uso a revision post-partida por motivos de juego limpio; conviene respetar esa intencion en productos derivados.
- No se documenta soporte de tool calling, agentes ni vision, lo que limita su integracion en pipelines complejos.
- La fecha de creacion del repositorio (2026-12-03) y la referencia a un modelo de evaluacion "gemini-3.8-flash" en la model card son datos tal como aparecen en la informacion proporcionada; no se dispone de verificacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joebos/Second-1.1-0.8B-GGUF
- Modelo base (safetensors): https://huggingface.co/joebos/Second-1.1-0.8B
- Dataset de benchmark y RL: https://huggingface.co/datasets/joebos/second-chess-bench-1.1
- Demo web (Space): https://huggingface.co/spaces/joebos/second-chess-demo
- Extension Chrome Web Store: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Landing page: https://kleinebossie.github.io/second
- Codigo fuente y reportes de evaluacion: https://github.com/kleinebossie/second
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Reporte de evaluacion: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.1-0.8B.md
- Bloqueo de fair play: https://github.com/kleinebossie/second/blob/main/extension/src/lock.ts
- wllama (WebAssembly): https://github.com/ngxson/wllama
