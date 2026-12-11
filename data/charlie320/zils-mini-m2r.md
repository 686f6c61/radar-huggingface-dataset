# Charlie320/zils-mini-m2r

## Resumen

zils-mini-m2r es un modelo de decisión de 4.539 millones de parámetros publicado por el usuario Charlie320 en Hugging Face, construido como un fine-tune de Qwen/Qwen3.5-4B dentro del ecosistema Zils, un conjunto de modelos orientados a tareas de decisión sobre la subnet 127 de Bittensor. El modelo se presenta como un "body" (cuerpo de pesos) para el pool de soups `d3-mini`, es decir, una pieza destinada a combinarse con otros modelos del mismo linaje mediante técnicas de model soup. Su relevancia radica en que documenta un proceso de mezcla y extrapolación de pesos poco habitual: parte de la media uniforme de dos modelos previos, aplica cuatro fine-tunes adicionales y extrapola el resultado 1,25x alejándolo del punto de partida.

La arquitectura subyacente es la de Qwen3.5-4B, un transformer denso de aproximadamente 4.500 millones de parámetros con una torre de visión heredada del modelo padre. El contexto máximo, los idiomas soportados y los detalles de la tokenización no se especifican en la información disponible, aunque al derivar de Qwen3.5-4B es razonable esperar las capacidades multimodales y multilingües de la familia, sin que ello pueda confirmarse con los datos aportados.

El modelo se entrenó con 46.756 ítems de decisión en formato de examen, generados a partir de filas de datasets públicos, y emplea una licencia Apache-2.0 que permite uso comercial. No obstante, el repositorio contiene únicamente pesos y el autor advierte de que deben revisarse los términos de los datasets de origen antes de reutilizarlos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-4B) con torre de visión heredada |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B en la disposición "chassis" del ecosistema Zils, con los pesos de lenguaje entrenados y la torre de visión tomada del padre sin modificar. El proceso de construcción es un pipeline de mezcla de pesos en varias etapas: se inicia con la media uniforme de dos miembros del soup z3-mini del 11 de noviembre de 2026 —qhoenix/zils-mini-decision-l13_avg678 (rev 091c6ebe) y joamCriff123/zils-mini-sx3 (rev 2a84fc71)—, ambos Apache-2.0. Sobre ese punto de partida se entrenan dos fine-tunes completos de las capas superiores de lenguaje (16 en adelante) con AdamW a learning rate 3e-6 durante 1,2 horas cada uno (semillas 711 y 712), y dos miembros LoRA de rango 32 con learning rate 5e-5 durante una época (semillas 21 y 22). Los cuatro miembros resultantes se promedian uniformemente y el resultado se extrapola 1,25x alejándolo del punto de partida según la fórmula `1.25 × media − 0.25 × inicio`. La capa de respuesta y la torre de visión permanecen sin cambios.

El dataset de entrenamiento consta de 46.756 ítems de decisión en formato de examen, redactados a partir de filas de datasets públicos siguiendo la receta de autoría pública de Zils (`scripts/author_exam.py`). De ellos, 7.120 fueron escritos por Claude Opus (presentes en todos los miembros) y 39.636 por un modelo abierto local, Qwen3.8-27B (solo en los miembros pesados). Las tareas de familias conocidas usan splits de entrenamiento, mientras que las tareas de estilo "nuevo dominio" emplean filas de pools públicos de nuevos dominios (archivos de tareas BIG-bench y splits de otros datasets públicos, mayoritariamente validación y test reservados, excluyendo las tareas BIG-bench usadas por los exámenes semilla públicos). No se utilizaron ítems de exámenes de validadores, ni ítems de exámenes semilla públicos, ni filas de relay.

## Capacidades

- Generación de texto y razonamiento en formato de decisión: el modelo está especializado en resolver ítems con formato de examen, es decir, seleccionar respuestas entre opciones sobre tareas de decisión.
- Capacidades multimodales heredadas: incorpora la torre de visión del modelo padre Qwen3.5-4B, aunque no se documenta el alcance exacto de dicha capacidad en esta ficha.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (thinking): no disponible; la model card no menciona etiquetas think.
- Capacidades de código y matemáticas: no disponibles de forma explícita.

## Casos de uso

- Evaluación de modelos de decisión en la subnet 127 de Bittensor: el modelo está diseñado como cuerpo de pesos para el pool de soups d3-mini, por lo que su uso principal es servir como componente en la composición de modelos de decisión evaluados por validadores de la subnet.
- Investigación sobre model soups y extrapolación de pesos: el pipeline documentado (media de dos modelos, cuatro fine-tunes, promedio y extrapolación 1,25x) es un caso de estudio reproducible para investigadores que estudien técnicas de merging y su efecto en tareas de decisión.
- Generación de exámenes sintéticos de decisión: dado que se entrenó con 46.756 ítems en formato de examen, puede emplearse para estudiar la distribución de respuestas en tareas de opción múltiple derivadas de BIG-bench y otros datasets públicos.
- Fine-tuning posterior sobre dominios específicos: al ser un modelo de 4.500 millones de parámetros con licencia Apache-2.0 y pesos en safetensors, es viable ajustarlo con LoRA en dominios verticales de decisión sin restricciones de licencia comercial.
- Experimentación académica con modelos multimodales pequeños: la combinación de lenguaje y torre de visión en un tamaño de 4,5B permite desplegar prototipos de razonamiento visual en hardware de gama media, aunque la capacidad exacta no esté documentada.
- Base para ablaciones sobre capas superiores: el hecho de que solo se entrenaran las capas 16 en adelante permite estudiar el impacto de fine-tunear la mitad superior de la red frente a la inferior en tareas de decisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,1 GB solo para pesos, más overhead de activaciones y caché KV; el tamaño del repo es de 9,1 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 4,5-5 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 2,5-3 GB para pesos.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en BF16 con lotes grandes; RTX 4090 (24 GB) y RTX 3090 (24 GB) para BF16 con lotes moderados; RTX 4060 Ti 16 GB o RTX 4070 Ti Super 16 GB en cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en BF16 en tarjetas de 16 GB o más con contexto moderado, y en cuantizaciones de 4-8 bits en tarjetas de 8-12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), Transformers con `device_map="auto"`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-m2r | 4.539 M | No disponible | Apache-2.0 | Hugging Face (0 descargas) | Fine-tune de decisión sobre Qwen3.5-4B con soup y extrapolación |
| Qwen/Qwen3.5-4B | ~4.500 M | No disponible | No disponible en la información | Hugging Face | Modelo base del que deriva; arquitectura y visión heredadas |
| qhoenix/zils-mini-decision-l13_avg678 | No disponible | No disponible | Apache-2.0 | Hugging Face | Miembro del soup z3-mini usado como punto de partida |
| joamCriff123/zils-mini-sx3 | No disponible | No disponible | Apache-2.0 | Hugging Face | Miembro del soup z3-mini usado como punto de partida |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre datasets públicos y con generación sintética de Claude Opus y Qwen3.8-27B, puede heredar sesgos de esos generadores y de los datasets de origen.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo especializado en formato de examen, puede producir respuestas plausibles pero incorrectas en tareas fuera de ese formato.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados; no debe asumirse un rendimiento multilingüe sin verificación empírica.
- Restricciones de licencia: los pesos se publican bajo Apache-2.0, pero el autor advierte explícitamente de que el repositorio contiene solo pesos y de que deben revisarse los términos de los datasets de origen antes de reutilizarlos; esta advertencia puede afectar al uso comercial si los datasets de origen imponen restricciones adicionales.
- Caveat para producción: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin benchmarks publicados ni pipeline declarado; no hay evidencia empírica de su calidad fuera del proceso de soup documentado.
- Uso previsto restringido: está pensado como cuerpo de pesos para el pool d3-mini de la subnet 127 de Bittensor; su uso fuera de ese ecosistema no está validado.
- Exclusión de datos: no se usaron ítems de exámenes de validadores, exámenes semilla públicos ni filas de relay, lo que limita la comparabilidad con otros modelos evaluados en esos conjuntos.

## Enlaces

- Hugging Face: https://huggingface.co/Charlie320/zils-mini-m2r
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Miembro del soup: https://huggingface.co/qhoenix/zils-mini-decision-l13_avg678
- Miembro del soup: https://huggingface.co/joamCriff123/zils-mini-sx3
