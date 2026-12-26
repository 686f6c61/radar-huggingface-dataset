# joebos/Second-1.2-2B

## Resumen

Second-1.2-2B es un modelo de lenguaje especializado en ajedrez desarrollado por joebos, obtenido mediante un ajuste fino (fine-tuning) de Qwen/Qwen3.5-2B con refuerzo por recompensas verificables (GRPO). Su función es convertir los hechos que calcula Stockfish —evaluación, mejores líneas— en explicaciones breves en inglés llano sobre posiciones de ajedrez, pensado para integrarse en una extensión de navegador que analiza partidas terminadas.

Cuenta con 1.881.825.088 parámetros totales (~1,88 mil millones) y una ventana de contexto de al menos 1024 tokens, según el ejemplo de uso oficial con llama.cpp. El modelo se distribuye en formato safetensors (~3,8 GB de repo) y una variante GGUF cuantizada en Q4_K_M de aproximadamente 1,2 GB para ejecución local en navegador.

La versión 1.2 introduce dos cambios técnicos clave respecto a 1.1: textos de entrenamiento filtrados para eliminar oraciones demostrablemente falsas (de un 35 % de textos con errores a entrenar solo con textos limpios) y una recompensa de GRPO que penaliza afirmaciones falsas y contenido sin sustancia. La licencia Apache 2.0 permite uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen/Qwen3.5-2B) |
| Parámetros totales | 1.881.825.088 (~1,88 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (según ejemplo oficial de llama.cpp; máximo no disponible) |
| Tipos de cuantización | GGUF Q4_K_M (~1,2 GB); safetensors en fp y otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (Hub principal); GGUF (repo joebos/Second-1.2-2B-GGUF) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen/Qwen3.5-2B y se ajusta mediante GRPO (Group Relative Policy Optimization) con recompensas verificables. El pipeline funcional es externo: Stockfish calcula evaluación, veredicto y mejores líneas, y el modelo transforma esos hechos en un texto corto en inglés. El prompt esperado está documentado en `docs/prompt_format.md` del repositorio GitHub (formato exacto con hechos de Stockfish, sin modo de pensamiento).

Los datos de entrenamiento provienen de `joebos/second-1.2-training` (no se especifican el número de tokens ni la composición detallada) y el benchmark de `joebos/second-chess-bench-1.1`. Dos innovaciones de entrenamiento destacan en 1.2: (1) filtrado de datos —el modelo Second-1.1-27B generó nuevos textos y solo se conservaron los que no contenían ninguna oración demostrablemente falsa, frente a un 35 % de textos con errores en 1.1; (2) esquema de recompensa que penaliza tanto la afirmación falsa como la oración vacía de contenido posicional. Además, los textos se acortaron de unos 69 a unos 50 palabras. El repositorio incluye informes de evaluación reproducibles en `github.com/kleinebossie/second/eval/reports/`.

## Capacidades

- Generación de explicaciones en inglés de posiciones de ajedrez a partir de hechos estructurados de un motor (evaluación, líneas, veredicto).
- Razonamiento factual orientado a ajedrez con verificación de afirmaciones posicionales.
- Textos breves (~50 palabras) con tono conversacional.
- Integración con llama.cpp y ejecución en navegador (extensión Chrome/Edge) mediante el archivo Q4_K_M.
- Ejecución local en offload, pensada para consumo en clientes ligeros.
- No dispone de tool calling, agentes multi-paso, ventana larga, visión, audio ni modo de pensamiento.

## Casos de uso

- Análisis post-partida en Lichess/Chess.com: la extensión de navegador pasa hechos de Stockfish al modelo y este devuelve una explicación breve de jugadas y errores; adecuado por su bajo tamaño (~1,2 GB cuantizado) y encaje con el prompt fijo.
- Tutor local de ajedrez sin conexión: integración en llama.cpp o en una app de escritorio para explicar una posición concreta a partir de la evaluación de un motor.
- Reseña automatizada de jugadas en estudios: generar comentarios de posiciones ya terminadas (fair play: solo partidas finalizadas).
- Herramienta educativa para principiantes: traducción de números de motor (p. ej., +1,5) a lenguaje natural con justificación de razones posicionales, mejorada en 1.2 (80 % frente a 74 % en la razón real, en el test ciego).
- Análisis en lote de bases de partidas: correr sobre conjuntos de posiciones con Stockfish y producir comentarios por posición; el throughput es alto gracias a la cuantización Q4_K_M.
- Comparación interactiva de líneas: el modelo puede explicar alternativas cuando se le pasan dos líneas y sus evaluaciones, usando el formato de prompt documentado.
- Evaluación de agentes de IA en dominios con recompensas verificables: el modelo y sus scripts GRPO sirven como caso de estudio replicable para investigación en refuerzo.

## Benchmarks y rendimiento

Resultados publicados en la model card (todos sobre el archivo Q4_K_M):

| Métrica | Second-1.1-2B | Second-1.2-2B |
|---|---:|---:|
| Textos con oración demostrablemente falsa (600 posiciones, sin claim check de la extensión) | 24,3 % | 2,2 % |
| Test ciego: textos con afirmación falsa (293 posiciones, tal como se muestran en la extensión) | 61 % | 28 % |
| Test ciego: textos con afirmación falsa grave | 41 % | 16 % |
| Test ciego: textos que dan la razón real | 74 % | 80 % |
| Test ciego: texto preferido (victorias) | 73 | 199 |
| Hard fails en `testset-1.1` (320 ítems, Reward v3) | 13 | 5 |

Nota de la model card: el test ciego compara extensión v1.1.4 + Second-1.1-2B frente a extensión v1.2.0 + Second-1.2-2B, por lo que parte de la mejora proviene de la mejor comprobación de afirmaciones de la extensión y no solo del modelo; los revisores son modelos de IA con motor, ajenos al etiquetado. 3 de los 5 hard fails solo omiten una idea posicional que el entrenamiento 1.2 ya no exige. No se publican resultados sobre benchmarks generales de lenguaje (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,2–1,5 GB con Q4_K_M (~4 bits), ~3,8 GB para pesos safetensors en precisión nativa (fp16/bf16 según repo).
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM; no requiere A100/H100 ni centros de datos. Cabe en GTX 1050 Ti, RTX 3050, Apple Silicon (M1 en adelante) y en CPU con llama.cpp.
- Consumer GPU: sí, cabe en la práctica totalidad de GPU de consumo modernas en Q4_K_M.
- Despliegue: llama.cpp (comando `llama-cli -hf joebos/Second-1.2-2B-GGUF --hf-file Second-1.2-2B-Q4_K_M.gguf -c 1024 --temp 0.0`), transformers (safetensors), ejecución en navegador vía la extensión Chrome/Edge. No hay soporte documentado para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible. No obstante, el tamaño del archivo (~1,2 GB) y la aparición en la Chrome Web Store indica ejecución en cliente en hardware modesto.
- Ventana efectiva de contexto: 1024 tokens en el ejemplo oficial (el modelo no requiere contexto largo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Second-1.2-2B | 1,88 B | 1024 tokens | Apache 2.0 | Explicaciones de ajedrez con hechos de Stockfish | HF Hub (safetensors y GGUF), demo en Space, extensión |
| Qwen/Qwen3.5-2B (base) | 2 B | No disponible | No disponible | Modelo generalista multilingüe | HF Hub |
| Second-1.1-2B (versión previa) | 2 B | 1024 tokens | Apache 2.0 | Explicaciones de ajedrez (versión previa) | HF Hub, GGUF |
| Second-1.1-27B (generador de datos) | 27 B | No disponible | Apache 2.0 | Generación de textos de entrenamiento para 1.2 | Interno al proyecto |

El detalle público de benchmarks por los modelos base y cuantizaciones adicionales no está publicado.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo pequeño y sigue cometiendo errores: la fiabilidad del veredicto y de la mejor jugada debe delegarse en Stockfish, no en el modelo.
- El test ciego muestra que un 28 % de los textos del 1.2 aún contienen afirmaciones falsas y un 16 % afirmaciones graves: no es adecuado para producción sin comprobación de claims (la extensión la incorpora).
- Solo idioma inglés; no hay soporte multilingüe ni espera de castellano.
- Ventana efectiva de 1024 tokens y prompt exacto exigente; desviarse del formato de prompt reduce el rendimiento.
- Fair play: el uso está pensado para estudiar partidas terminadas; la extensión bloquea partidas en vivo, puzles y páginas no verificables, pero no puede ver otros navegadores, móviles ni apps.
- Algunos hard fails de la evaluación previa solo omitían una idea posicional que el entrenamiento 1.2 ya no exige; puede haber deriva entre el formato esperado por herramientas antiguas y el modelo.
- Licencia Apache 2.0: uso comercial permitido, pero no se publican condiciones adicionales sobre datos de entrenamiento (dataset propio del autor) ni sobre el uso de nombres de Stockfish y lichess/chess.com en el producto.
- No es un modelo de propósito general: no debe usarse para tareas fuera de la generación de explicaciones de ajedrez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joebos/Second-1.2-2B
- GGUF y navegador: https://huggingface.co/joebos/Second-1.2-2B-GGUF
- Demo en Space: https://huggingface.co/spaces/joebos/second-chess-demo
- Extensión Chrome: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Sitio del proyecto: https://kleinebossie.github.io/second
- Dataset de entrenamiento: https://huggingface.co/datasets/joebos/second-1.2-training
- Repositorio de código y evaluación: https://github.com/kleinebossie/second
- Informe de evaluación 1.2: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.2.md
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Módulo de bloqueo (fair play): https://github.com/kleinebossie/second/blob/main/extension/src/lock.ts
