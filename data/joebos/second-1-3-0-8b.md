# joebos/Second-1.3-0.8B

## Resumen

Second-1.3-0.8B es un modelo de lenguaje de 752 millones de parámetros desarrollado por joebos, pensado como componente de un asistente local de análisis de ajedrez. No es un modelo generalista: su única función es convertir en lenguaje natural las notas estructuradas que generan un motor de ajedrez (Stockfish) y código determinista. Es decir, el motor y el código extraen los hechos (jugada, error, mejor alternativa, evaluación) y el modelo los redacta como explicación de entrenador.

La versión 1.3 marca un cambio de enfoque respecto a 1.2: el modelo deja de intentar deducir por sí mismo el motivo de una jugada y se limita a verbalizar notas externas. Sobre esa salida, código verifica cada casilla, pieza, amenaza y evaluación contra las notas, con hasta cuatro reintentos antes de caer en un texto generado íntegramente por código. El modelo se distribuye con licencia Apache 2.0, en safetensors (1,5 GB de repositorio) y en GGUF a través de un repositorio hermano, con una cuantización Q4_K_M de unos 510 MB.

Su relevancia es de nicho pero concreta: demuestra un patrón de diseño útil para asistentes especializados, en el que el modelo no se usa como fuente de verdad sino como capa de redacción supervisada por un verificador programático. Está orientado a ejecución local (llama.cpp, extensión de navegador) y solo declara inglés como idioma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (tipo `qwen3_5_text`, familia Qwen 3.5), fine-tuning de joebos/Second-1.2-0.8B |
| Parámetros totales | 752.393.024 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el ejemplo de ejecución usa `-c 1536`) |
| Tipos de cuantización | GGUF, incluye Q4_K_M (~510 MB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo joebos/Second-1.3-0.8B-GGUF) |

## Arquitectura y entrenamiento

El modelo parte de `joebos/Second-1.2-0.8B` y conserva la arquitectura `qwen3_5_text` con 752.393.024 parámetros en un único checkpoint denso. No hay datos publicados sobre número de capas, dimensiones ocultas ni ventana de contexto nativa más allá del ejemplo de inferencia con `-c 1536`.

El entrenamiento se desarrolló en dos fases: primero, aprendizaje supervisado a partir de textos generados por Gemma 4 26B (Apache 2.0); después, entrenamiento por preferencias con DPO, utilizando textos producidos por el propio modelo y clasificados como buenos o malos por código y por Gemma. El prompt de sistema y el formato de entrada se documentan en `docs/prompt_format.md` del repositorio de código, y la entrada se estructura en tres tareas: `say_it` (1 a 4 frases sobre una jugada realizada), `say_position` (1 a 3 frases sobre una posición y su mejor jugada) y `go_on` (2 a 5 frases sobre continuaciones). El máximo de tokens de salida está por tanto acotado por diseño. Los scripts y detalles de entrenamiento están en `docs/TRAINING_1_3.md`.

## Capacidades

- Redacción en inglés de explicaciones de ajedrez a partir de notas estructuradas: tareas `say_it`, `say_position` y `go_on`.
- Conversión de campos concretos (`MAIN POINT`, `BETTER MOVE`, `EVALUATION`) en texto de una a cinco frases.
- Generación de texto condicionada a prompt de sistema, con etiquetas think desactivadas en el ejemplo de uso.
- Integración con verificación programática: la salida está pensada para ser validada automáticamente (casillas, piezas, amenazas y evaluación) antes de mostrarse.
- Etiqueta de función `conversational` en el Hub, con soporte de endpoints compatibles.
- No dispone de tool calling, visión, audio ni modo de razonamiento extendido documentados.
- No está entrenado para extraer hechos ajedrecísticos por sí mismo: sin notas externas su utilidad es muy limitada.

## Casos de uso

- Explicación de partidas terminadas en Lichess o Chess.com: el motor evalúa, el código extrae notas y el modelo redacta comentarios de una a cuatro frases por jugada; encaja por su tamaño reducido y por la verificación posterior que reduce afirmaciones falsas.
- Extensión de navegador local: la extensión publicada en Chrome Web Store y Edge ejecuta el modelo en GGUF Q4_K_M (~510 MB), por lo que el asistente funciona sin conexión y sin coste de API.
- Análisis post-partida en web demo: el Space público permite probar la verbalización sin instalar nada, útil para validar el formato de salida antes de integrarlo.
- Generación de comentarios de posiciones para contenido educativo: la tarea `say_position` produce una a tres frases sobre la mejor jugada, adecuada para resúmenes breves en boletines o fichas de estudio.
- Comentario de variantes y secuencias: la tarea `go_on` genera dos a cinco frases sobre las jugadas siguientes, útil para anotar líneas de análisis exportadas por el motor.
- Base para otros asistentes especializados con el mismo patrón: el diseño (código extrae hechos, modelo redacta, código verifica) es replicable en dominios donde exista un verificador determinista, reduciendo la dependencia de la fiabilidad del modelo.
- Evaluación comparativa de versiones de un modelo pequeño: el informe de evaluación incluido permite comparar 1.2 frente a 1.3 con revisión ciega, como plantilla metodológica para otros proyectos.

## Benchmarks y rendimiento

Los únicos datos publicados son pruebas ciegas sobre 193 textos cortos realizadas con un revisor de IA (Gemini 4 Neon) y un motor, sin conocer la versión autora de cada texto. Las métricas corresponden al sistema completo (notas, modelo y verificación), no solo al modelo.

| Métrica (193 textos) | Versión 1.2 | Versión 1.3 |
|---|---:|---:|
| Textos con una afirmación falsa | 38% | 7% |
| Textos que dan el motivo real | 41% | 85% |
| Suena a entrenador humano (1 a 5) | 3,2 | 3,9 |
| Texto preferido (número de posiciones) | 44 | 145 |

| Tasa de validación a la primera | Valor |
|---|---:|
| Jugadas (119 de 129) | 92,2% |
| Posiciones (127 de 129) | 98,4% |
| Dentro de cuatro intentos, jugadas (122 de 129) | 94,6% |
| Dentro de cuatro intentos, posiciones (128 de 129) | 99,2% |

El texto generado solo por código, sin modelo, reduce las afirmaciones falsas al 3% pero obtiene 2,1 sobre 5 en naturalidad. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Con 752.393.024 parámetros, la inferencia en fp16 requiere alrededor de 1,5 GB de VRAM solo para pesos; la cuantización Q4_K_M (~510 MB) baja el requisito a menos de 1 GB de VRAM, con margen para caché KV.
- Cabe en cualquier GPU de consumo: RTX 3060, 4060, 4090, GPUs integradas compatibles con llama.cpp y equipos Apple Silicon con Metal.
- Despliegue principal vía llama.cpp (`llama-cli -hf joebos/Second-1.3-0.8B-GGUF --hf-file Second-1.3-0.8B-Q4_K_M.gguf -c 1536 --temp 0.0`), además de soporte nativo en transformers y en endpoints compatibles del Hub.
- El contexto de ejecución recomendado en el ejemplo es de 1536 tokens, coherente con salidas de entre una y cinco frases.
- Latencia y throughput no disponibles en la información proporcionada; por tamaño y cuantización, la ejecución en CPU es viable con una única petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Second-1.3-0.8B | 752 M | No disponible | Redacción de notas ajedrecísticas verificadas | Apache 2.0 | safetensors + GGUF, Space, extensión |
| Second-1.2-0.8B | No disponible | No disponible | Deduce y redacta el motivo de la jugada | Apache 2.0 | Hugging Face (modelo base) |
| Gemma 4 26B A4B IT | No disponible | No disponible | Modelo generalista, usado para generar datos de entrenamiento | Apache 2.0 | Hugging Face |

No hay modelos de propósito comparable (redacción ajedrecística supervisada por verificador) documentados en la información disponible. La comparación con 1.2 es directa: misma base, menor tasa de afirmaciones falsas (7% frente a 38%) y mayor preferencia en revisión ciega (145 frente a 44 posiciones).

## Limitaciones y advertencias

- Solo inglés: no hay capacidades multilingües declaradas, por lo que no se recomienda usarlo en contenido en castellano sin evaluar previamente.
- No puede obtener hechos ajedrecísticos por sí mismo: sin las notas externas de Stockfish y código, su utilidad es nula según la propia model card.
- Riesgo de alucinación presente incluso con verificación: el 7% de los textos del sistema completo contiene afirmaciones falsas; la evaluación, veredicto y mejor jugada deben tomarse siempre de Stockfish, no del texto.
- El contexto máximo real está sin documentar; el ejemplo recomienda `-c 1536` y la salida está limitada a cinco frases.
- Sin revisión humana: la card advierte explícitamente de que ningún jugador fuerte con puntuación ELO puntuó los textos; la métrica de naturalidad procede de un revisor de IA.
- Restricciones de uso: la extensión bloquea el asistente en partidas en vivo, puzles y páginas no verificables, además de mientras se juega en otra pestaña de Lichess o Chess.com del mismo navegador; no puede detectar otros navegadores, móviles o aplicaciones. El proyecto declara estar orientado al estudio de partidas terminadas.
- Licencia Apache 2.0 permite uso comercial, con atribución y avisos habituales; no se especifican cláusulas adicionales de acceso abierto más allá del texto de la licencia.
- Metadatos del efecto en Hub: 0 descargas y 0 likes en el momento de la consulta; el proyecto es muy reciente (creado el 2026-12-31) y no tiene aún tracción de la comunidad.
- Las métricas publicadas evalúan el sistema completo, no el modelo aislado, por lo que no pueden extrapolarse a usos generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joebos/Second-1.3-0.8B
- Archivos GGUF: https://huggingface.co/joebos/Second-1.3-0.8B-GGUF
- Modelo base: https://huggingface.co/joebos/Second-1.2-0.8B
- Demo web: https://huggingface.co/spaces/joebos/second-chess-demo
- Sitio del proyecto: https://kleinebossie.github.io/second
- Repositorio de código y evaluaciones: https://github.com/kleinebossie/second
- Informe de evaluación 1.3: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.3.md
- Documentación de entrenamiento: https://github.com/kleinebossie/second/blob/main/docs/TRAINING_1_3.md
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Bloqueo de fair play: https://github.com/kleinebossie/second/blob/main/extension/src/lock.ts
- Extensión para Chrome y Edge: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Modelo usado para generar datos: https://huggingface.co/google/gemma-4-26B-A4B-it
