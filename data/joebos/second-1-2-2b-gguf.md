# joebos/Second-1.2-2B-GGUF

## Resumen

Second-1.2-2B-GGUF es la version cuantizada en formato GGUF del modelo Second-1.2-2B, desarrollado por el autor joebos (repositorio kleinebossie/second). Se trata de un modelo de lenguaje de 1.881.825.088 parametros (aproximadamente 2B) especializado en el analisis de partidas de ajedrez: genera explicaciones en texto sobre posiciones, movimientos y estrategia, combinando datos objetivos provenientes del motor Stockfish con lenguaje natural. El modelo base es joebos/Second-1.2-2B, y esta version concreta esta cuantizada en Q4_K_M para ejecutarse localmente con llama.cpp o mediante WebAssembly con wllama en el navegador.

Su relevancia actual radica en el enfoque: en lugar de ser un asistente generalista, es un modelo pequeno y especializado disenado para funcionar integramente en local (extension de Chrome/Edge y demo web) y para reducir las afirmaciones falsas sobre ajedrez. La version 1.2 introduce mejoras sobre la 1.1 orientadas a la veracidad: segun la model card, la proporcion de textos con una frase demostrablemente falsa pasa del 24,3% al 2,2% en 600 posiciones, y en un test ciego de 293 posiciones la proporcion de textos con afirmaciones falsas baja del 61% al 28%.

El modelo esta bajo licencia Apache 2.0, soporta unicamente ingles (tag `en`) y tiene un contexto de 1024 tokens segun el ejemplo de ejecucion de la model card. No es un modelo de proposito general: su prompt espera un formato exacto con hechos extraidos de Stockfish y sin modo pensamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la informacion disponible; modelo multimodal texto-posicion de tipo decoder) |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (segun el ejemplo `llama-cli -c 1024` de la model card) |
| Tipos de cuantizacion | Q4_K_M (imatrix) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien existe el modelo base en pesos completos en joebos/Second-1.2-2B) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, activaciones). Se sabe que es un modelo de 1.881.825.088 parametros y que la version GGUF emplea cuantizacion Q4_K_M calculada con imatrix. El prompt esperado es exacto (ver `docs/prompt_format.md` en el repositorio) e incluye hechos generados por Stockfish, sin modo pensamiento (etiquetas think no relevantes aqui, ya que el modelo no las usa).

En cuanto al entrenamiento, la model card documenta el proceso de la version 1.2 frente a la 1.1: el 35% de los textos de entrenamiento de 1.1 contenian una frase demostrablemente falsa; para 1.2, el modelo Second-1.1-27B genero nuevos textos y solo se conservaron los que no contenian frases falsas. Durante el aprendizaje por refuerzo (GRPO) se aplico una recompensa que penaliza las frases demostrablemente falsas y las frases que no aportan informacion sustancial sobre la posicion. Ademas, los textos se acortaron a unas 50 palabras en lugar de 69. Los conjuntos de datos estan publicados como joebos/second-1.2-training y joebos/second-chess-bench-1.1.

## Capacidades

- Generacion de texto en ingles sobre posiciones de ajedrez, explicando ideas posicionales y movimientos.
- Integracion con datos de Stockfish: el modelo consume los hechos del motor en el prompt y genera la explicacion.
- Capacidad de evaluacion de posiciones (siempre con advertencia de que la evaluacion, el veredicto y la mejor jugada deben tomarse de Stockfish, no del modelo).
- Ejecucion local en navegador mediante wllama (WebAssembly) y en escritorio con llama.cpp.
- Compatible con endpoints (tag endpoints_compatible) y disenado para formato conversacional.
- No tiene capacidades de vision, audio, tool calling ni modo de razonamiento extendido segun la informacion disponible.
- Multilingue: solo ingles.

## Casos de uso

- Estudio de partidas en Lichess o Chess.com mediante la extension de Chrome/Edge: el modelo explica en texto la posicion y las ideas detras de las jugadas, apoyandose en Stockfish para la evaluacion.
- Demostracion educativa de analisis de ajedrez en una pagina web sin instalacion (Hugging Face Space del autor), ejecutando Q4_K_M en el navegador via WebAssembly.
- Analisis local offline en escritorio con llama.cpp: generar explicaciones sobre posiciones sin enviar datos a la nube, util para entornos con privacidad estricta.
- Evaluacion comparativa de modelos cuantizados: el formato GGUF Q4_K_M con imatrix sirve como caso de estudio de cuantizacion y de degradacion de calidad en modelos pequenos especializados.
- Investigacion sobre veracidad y alucinacion en LLMs pequenos: el entrenamiento con GRPO y la penalizacion de frases falsas ofrecen un caso reproducible (datos y repositorio publicos) para estudiar reduccion de alucinaciones en dominios cerrados.
- Revision de partidas terminadas: el modelo resalta ideas posicionales concretas sobre 600 posiciones de test y 320 items de testset-1.1, util como herramienta de estudio estructurado.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion proporcionada son las comparativas de la model card (todas para el fichero Q4_K_M):

| Metrica | Second-1.1-2B | Second-1.2-2B |
|---|---:|---:|
| Textos con frase demostrablemente falsa (600 posiciones, sin claim check de la extension) | 24,3% | 2,2% |
| Test ciego: textos con afirmacion falsa (293 posiciones, como se muestra en la extension) | 61% | 28% |
| Test ciego: textos con afirmacion falsa grave | 41% | 16% |
| Test ciego: textos que dan la razon real | 74% | 80% |
| Test ciego: texto preferido (votos) | 73 | 199 |
| Hard fails en `testset-1.1` (320 items, Reward v3) | 13 | 5 |

Nota de la model card: el test ciego compara lo que ve el usuario (extension v1.1.4 con Second-1.1-2B frente a extension v1.2.0 con Second-1.2-2B), por lo que la diferencia incluye tambien el mejor claim check de la v1.2.0. Los revisores son modelos de IA con un motor y no sabian que texto era cual. De los 5 hard fails, 3 solo omiten una idea posicional que el entrenamiento de 1.2 ya no pide.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa aproximadamente 1,2 GB; en GPU, la carga en memoria es del orden de 1,2-1,5 GB segun el backend.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cabe en GPUs consumer (RTX 3060, RTX 4060, RTX 4090, etc.), aunque no esta optimizado para aceleracion GPU especifica.
- Cabe en GPU consumer: si, por el tamano del fichero (~1,2 GB Q4_K_M).
- Opciones de despliegue: llama.cpp (`llama-cli -hf joebos/Second-1.2-2B-GGUF --hf-file Second-1.2-2B-Q4_K_M.gguf -c 1024 --temp 0.0`) y wllama (WebAssembly en navegador).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Nota de despliegue: el modelo espera el prompt exacto de `docs/prompt_format.md`, con hechos de Stockfish y sin modo pensamiento; la temperatura recomendada en el ejemplo es 0.0.

## Comparativa con modelos similares

No se dispone de datos de rendimiento estandarizados de este modelo frente a alternativas, por lo que la comparativa se limita a caracteristicas conocidas:

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| Second-1.2-2B-GGUF (Q4_K_M) | 1,88B | 1024 | Apache 2.0 | Explicacion de posiciones de ajedrez en local (ingles) |
| Second-1.1-2B | ~2B | no disponible | Apache 2.0 (modelo base) | Misma tarea; mas frases falsas segun la tabla de la model card |
| Second-1.1-27B | no disponible (el nombre indica 27B) | no disponible | no disponible | Generador de textos de entrenamiento para la 1.2 |
| Modelos LLM generalistas de ~2B (p. ej. variantes cuantizadas de tipo llama/Gemma) | ~2B | variable | variable | Proposito general, sin especializacion en ajedrez; comparativa directa no disponible |

No disponible: comparativas de rendimiento con modelos generalistas o con otros modelos de ajedrez especializados (p. ej. modelos tipo Stockfish-LLM) en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo pequeno y comete errores: la evaluacion, el veredicto y la mejor jugada deben obtenerse de Stockfish, no del modelo.
- Riesgo de alucinacion: aunque la version 1.2 reduce las frases demostrablemente falsas (2,2% en 600 posiciones, 28% de afirmaciones falsas en el test ciego de 293 posiciones), sigue produciendo afirmaciones incorrectas, incluidas afirmaciones falsas graves (16% en el test ciego).
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitacion de idioma: solo ingles (`en`).
- Limitacion de contexto: 1024 tokens segun el ejemplo de la model card.
- Formato de prompt estricto: requiere el prompt exacto de `docs/prompt_format.md` con hechos de Stockfish y sin modo pensamiento; una entrada distinta puede degradar el rendimiento.
- Restricciones de uso y fair play: Second esta pensado para estudiar partidas terminadas. La extension bloquea partidas en vivo, puzzles y paginas no verificables, y se bloquea mientras se juega en otra pestana del mismo navegador en Lichess o Chess.com. No puede ver otros navegadores, moviles o aplicaciones.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de la licencia.
- Caveat sobre la cuantizacion: las metricas publicadas corresponden al fichero Q4_K_M; no se detallan resultados para otras cuantizaciones.
- Modelo recien publicado (0 descargas, 0 likes en el momento de la consulta): no existe validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/joebos/Second-1.2-2B-GGUF
- Modelo base (pesos completos): https://huggingface.co/joebos/Second-1.2-2B
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/joebos/second-1.2-training
- Benchmark de ajedrez: https://huggingface.co/datasets/joebos/second-chess-bench-1.1
- Demostracion web (Space): https://huggingface.co/spaces/joebos/second-chess-demo
- Extension de Chrome Web Store: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Sitio del proyecto: https://kleinebossie.github.io/second
- Repositorio de codigo y evaluacion: https://github.com/kleinebossie/second
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Informe de evaluacion 1.2: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.2.md
- Logica de bloqueo fair play: https://github.com/kleinebossie/second/blob/main/extension/src/lock.ts
- wllama (WebAssembly): https://github.com/ngxson/wllama
