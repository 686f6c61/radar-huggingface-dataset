# mshah31/qwen-chess-coach-8b

## Resumen

Qwen Chess Coach 8B es un modelo de generación de texto especializado en explicaciones de coaching de ajedrez, desarrollado por el usuario mshah31 y publicado en Hugging Face. Se trata de un fine-tune con QLoRA sobre el modelo base Qwen3-8B de la familia Qwen, destilado a partir de un profesor de mayor capacidad (DeepSeek-V4 Pro) con el objetivo explícito de que las afirmaciones generadas estén ancladas en hechos verificables por un motor de ajedrez.

El modelo resuelve un problema concreto en el dominio del ajedrez asistido por IA: que las explicaciones convenientemente fluidas del modelo no inventen jugadas, enroques o posiciones inexistentes en la partida analizada. Para ello se le proporciona un bloque de hechos generado por Stockfish y se evalúa con comprobadores deterministas de grounding y de reclamaciones (claim checkers).

Es relevante ahora porque demuestra un patrón metodológico reproducible: destilación desde un modelo profesor de alto rendimiento, con evaluación multi-semilla y controles frente al modelo base con prompting y frente a una plantilla determinista. La versión publicada es únicamente en GGUF Q4_K_M (tres semillas), pensada para inferencia local con llama.cpp u Ollama, y se distribuye bajo licencia Apache 2.0. Se presenta como artefacto de investigación, no como motor de ajedrez ni como coach sustituto de análisis humano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer, fine-tune con QLoRA sobre Qwen/Qwen3-8B |
| Parámetros totales | No disponible en la model card (modelo base Qwen3-8B; el alcance del recuento de parámetros figura como no verificado) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | Contexto recomendado de al menos 4096 tokens para bloques de hechos de partidas largas |
| Tipos de cuantización | Q4_K_M (únicamente) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tres ficheros: s0, s1, s2) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B y se ajusta mediante QLoRA. El profesor es DeepSeek-V4 Pro, con una puntuación de 4,74/5 en corrección factual según evaluación sobre un conjunto reservado de 91 partidas. Los datos proceden de un corpus de 2.000 partidas de Lichess, del que se generaron 7.669 filas etiquetadas por el profesor, con un 94 % de aprobación en control de calidad. La versión publicada corresponde a la configuración "sweep-v5 M-all", con entrenamiento mixto en proporción 1 fila de partida por cada 2 filas de posición: 3.645 filas de entrenamiento (1.215 de partida y 2.430 de posición) más 449 filas de validación.

Se publican tres semillas (s0, s1, s2), cada una cuantizada a Q4_K_M, de modo que los resultados puedan leerse como media de configuración y no como una semilla afortunada. La innovación destacable no está en la arquitectura generativa (transformer estándar sin modificaciones conocidas) sino en el procedimiento: el modelo se entrena para apoyar sus afirmaciones en un bloque de hechos verificables (hechos generados por Stockfish en profundidad 18) y su rendimiento se mide con comprobadores deterministas de grounding, inversión de rol, enroque inventado y colocación inventada.

Se recomienda usar la plantilla ChatML con la que se hizo el fine-tune, con los tokens de parada `<|im_start|>` y `<|im_end|>`.

## Capacidades

- Generación de texto conversacional con plantilla ChatML orientada a explicaciones de ajedrez.
- Explicaciones de partidas completas y de posiciones concretas, apoyadas en bloques de hechos generados por motor.
- Anclaje (grounding) de las jugadas citadas en los hechos proporcionados: grounding medio de 0,991 sobre el conjunto reservado.
- Evitación de errores factuales de ajedrez verificables por replay: 99,3 % de partidas "claims clean" y 96,0 % completamente ancladas.
- Salida en inglés.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Análisis post-partida asistido: el modelo recibe el bloque de hechos de Stockfish de una partida (por ejemplo, depth 18) y produce una explicación narrativa de errores y momentos clave, con la garantía de que las jugadas citadas existen en el bloque de hechos. Adecuado porque su grounding medido es de 0,991.
- Revisión de posiciones individuales: dado un bloque de hechos de una posición concreta, el modelo explica el plan o la táctica, reduciendo el riesgo de alucinar piezas o enroques.
- Investigación sobre generación anclada (grounded generation): el repositorio incluye configuración, semillas y métricas para estudiar qué relación hay entre fidelidad factual y utilidad percibida.
- Construcción de pipelines de evaluación de ajedrez asistido: los comprobadores deterministas descritos (inversión de rol, enroque inventado, colocación inventada) pueden reutilizarse para auditar otros modelos que generen coaching.
- Prototipado de coaches locales: al estar en GGUF Q4_K_M, puede integrarse en un entorno local con llama.cpp u Ollama para experimentos sin servicio externo.
- Generación de material divulgativo de ajedrez (artículos, resúmenes de torneos) en los que haya que garantizar que las jugadas mencionadas corresponden a la partida real.
- Base para futuras cuantizaciones o despliegues en entornos con límites de hardware: Q4_K_M permite servirlo en una GPU de consumo.

## Benchmarks y rendimiento

Métricas publicadas sobre 91 partidas reservadas, con hechos de Stockfish en profundidad 18, configuración M-all, media de tres semillas (273 generaciones), noviembre de 2026.

| Métrica | Student (M-all) | Base con prompting (qwen3:8b) | Plantilla determinista |
|---|---|---|---|
| Grounding medio | 0,991 (semillas: 0,985, 0,996, 0,991) | 0,960 | 1,000 |
| Completamente anclado (fully grounded) | 96,0 % (93,4 %, 98,9 %, 95,6 %) | 83,5 % | 100 % |
| Claims clean | 99,3 % (98,9 %, 100 %, 98,9 %) | No disponible | No disponible |
| Corrección factual juzgada (Claude Opus, 1-5) | 4,26 | 3,55 | 4,97 |
| Accionabilidad juzgada (1-5) | 3,99 | No disponible | 2,59 |

Notas:
- "Worst move cited": 82,4 % (75/91, idéntico en todas las semillas y en los controles), por lo que no discrimina entre sistemas.
- Los graderos deterministas se componen de grounding por partida, tasa de partidas sin jugadas inventadas y tasa de partidas sin violaciones de inversión de rol, enroque inventado y colocación inventada, verificadas mediante replay.
- La comparación principal de corrección factual usa un único juez (Claude Opus); durante el desarrollo se usó un segundo juez (Gemini) en algunas configuraciones del sweep.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card; los ficheros publicados son GGUF Q4_K_M sobre un modelo de la familia 8B, por lo que el rango habitual de este tipo de cuantización está en el orden de 5-6 GB de pesos.
- GPU recomendadas: no se lista en la model card. El autor indica uso local con llama.cpp u Ollama.
- Cabe en GPU de consumo: no se confirma en la 文档; para Q4_K_M de un 8B es esperable en tarjetas con 8 GB o más de VRAM, aunque el autor no lo dicen por escrito.
- Opciones de despliegue: llama.cpp y Ollama (únicamente GGUF Q4_K_M; no hay safetensors fusionados ni adaptadores en esta versión).
- Latencia y throughput: no disponibles.
- El tamaño total del repositorio es de 15,1 GB, correspondiente a las tres semillas publicadas.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de coaching de ajedrez en la información disponible. La propia model card sí compara el estudiante con dos controles: el modelo base con prompting y una plantilla determinista, tal como se recoge en la sección de benchmarks.

| Modelo | Parámetros | Contexto | Grounding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen Chess Coach 8B (sweep-v5 M-all) | No disponible (Qwen3-8B) | ≥4096 recomendado | 0,991 | Apache 2.0 | GGUF Q4_K_M en HF |
| Qwen3-8B (con prompting) | 8B (base) | No disponible | 0,960 | Apache 2.0 | HF |
| Plantilla determinista (control) | No aplica | No aplica | 1,000 (corrección juzgada 4,97; accionabilidad 2,59) | No aplica | No aplica |

## Limitaciones y advertencias

- La calidad del coaching está acotada por la del profesor (DeepSeek-V4 Pro) y por lo que los comprobadores deterministas pueden verificar.
- El consejo estratégico (planes, debilidades a largo plazo) es más difícil de anclar que las afirmaciones tácticas, y se señala como modo de fallo esperado.
- Las métricas basadas en juez pueden no reflejar el juicio humano: la validación con anotadores humanos está en curso (60 análisis evaluados con rúbrica) y aún no se han publicado métricas de acuerdo.
- Se publica únicamente GGUF cuantizado Q4_K_M; no hay safetensors fusionados ni adaptadores LoRA.
- Solo inglés; no se documenta soporte multilingüe.
- Contexto recomendado de al menos 4096 tokens para bloques de hechos de partidas largas; bloques más extensos pueden degradar el anclaje.
- No es un motor de ajedrez: las explicaciones deben comprobarse con un motor antes de usarse en preparación de competición.
- Licencia Apache 2.0, sin restricciones documentadas para uso comercial, si bien el autor la describe como artefacto de investigación para estudiar grounding y arneses de evaluación.
- La comparativa de corrección factual se basa en un único juez; durante el desarrollo se ejecutó un segundo juez solo en algunas configuraciones.
- El recuento de parámetros figura como no verificado en Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/mshah31/qwen-chess-coach-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Lichess (origen de las partidas): https://lichess.org
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
