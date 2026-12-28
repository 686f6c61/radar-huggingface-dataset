# botdevhq/Muse-Glimmer-1.5-30B-MLX-24GB

## Resumen

Muse-Glimmer-1.5-30B-MLX-24GB es una conversión a formato MLX del modelo Muse-Glimmer-1.5-30B de meta-models, publicada por botdevhq y optimizada para ejecutarse en Macs con Apple Silicon y 24 o 32 GB de memoria unificada. La cuantización es de 6 bits, con un nivel de compresión menor que la variante para equipos de 16 GB, de modo que se conserva "casi todo el detalle" del modelo original según el autor.

El repositorio contiene únicamente los pesos de texto (15,91 GiB), sin pesos de visión. Un helper opcional añade 1,24 GiB (17,15 GiB totales en la carpeta) y funciona como borrador de decodificación especulativa: sugiere varios tokens que el modelo verifica, lo que acelera la generación según la tasa de aceptación. El autor reporta una fidelidad del 99,2 % respecto al modelo sin cuantizar y soporte de contexto de 128K para Macs de 24 GB y 262K para Macs de 32 GB.

Es relevante ahora porque traslada un modelo de 30B de parámetros a equipos de sobremesa con memoria unificada sin GPU dedicada, con métricas publicadas de memoria pico, velocidad y recuperación en contexto largo (5/5 needle recall a 116,6K tokens). La licencia Apache 2.0 permite uso comercial con obligaciones de atribución, y el autor exige conservar USAGE_POLICY.md junto a los pesos.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer; detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 30B (según el nombre del modelo; no verificado) |
| Parámetros activos | no aplica / no disponible |
| Longitud de contexto | 128K (Mac de 24 GB) y 262K (Mac de 32 GB), según medidas del autor |
| Tipos de cuantización | 6-bit (tag del repositorio y model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (conservar USAGE_POLICY.md con los pesos) |
| Formato de pesos | safetensors en formato MLX |
| Tamaño de pesos de texto | 15,91 GiB |
| Helper opcional | 1,24 GiB adicionales (17,15 GiB en total) |
| Visión | no incluida en este repositorio |
| Librería | mlx |
| Repositorio | 18,4 GB |

## Arquitectura y entrenamiento

No se han publicado en la información disponible detalles sobre la arquitectura interna (tipo de atención, número de capas, cabezas o si emplea mezcla de expertos) ni sobre el proceso de entrenamiento del modelo base Muse-Glimmer-1.5-30B: número de tokens, composición del dataset, uso de RLHF o DPO, etc. Todo lo indicado proviene de la model card de la conversión realizada por botdevhq, no del modelo original.

La innovación práctica de esta conversión es el almacenamiento de pesos de texto en 6 bits para MLX, con un helper opcional de decodificación especulativa: propone tokens candidatos que el modelo principal verifica. El autor midió la fidelidad comparando la probabilidad de cada token siguiente frente al modelo sin cuantizar, sobre 70 textos de 10 temáticas, 79.563 posiciones y todas las 202.048 opciones de token, obteniendo un resultado del 99,2 % respecto a lossless. No se especifica el método exacto de cuantización (por ejemplo, grupos de cuantización o calibración).

## Capacidades

- Generación de texto y conversación (pipeline text-generation, tag conversational).
- Razonamiento y generación de código, medido por el autor con prompts de Python (12,8 tok/s base en M4 Pro, 22,1 tok/s con el helper en 64 tokens).
- Seguimiento de instrucciones en formato JSON: el autor prueba un prompt de configuración JSON corto con 56,0 tok/s con el helper.
- Contexto largo con recuperación de información: 5/5 needle recall en una prueba de 3 turnos y 5 agujas a 116,6K tokens.
- Reutilización de caché entre turnos: 99,96 % de cache hit en el segundo turno de la prueba de contexto largo, con 1,38 s hasta el primer token.
- Indicaciones de next-token mediante el helper opcional de borrador y verificación.
- Capacidad de visión: no disponible en este repositorio (los pesos de visión no están incluidos).
- Soporte de tool calling, función calling o comportamiento agéntico: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede usarse desde el CLI botdev (`botdev run`) con prompts cortos de código y respuestas de 256 tokens tras un prompt de 4K, donde el autor midió 13,0 tok/s con el helper y 12,3 tok/s sin él.
- Revisión de código y búsqueda de bugs en proyectos privados: el modelo mantiene todo el procesamiento en local, y el autor recomienda probarlo con un bug propio para evaluar su calidad de código.
- Análisis de documentos largos por debajo de 128K tokens en Mac de 24 GB: la recuperación verificada de 5/5 agujas a 116,6K tokens indica que puede localizar pasajes concretos en contratos, informes o expedientes extensos.
- Chat multi-turno con contexto persistente: la reutilización del 99,96 % de caché entre turnos y un TTFT de 1,38 s en el seguimiento permiten conversaciones largas sin re-procesar el prefijo.
- Generación de configuraciones JSON: con 56,0 tok/s en un prompt de configuración corto con el helper activo, es útil para producir ficheros de configuración, manifiestos o esquemas repetitivos.
- Resumen y extracción de información en Macs de 32 GB con ventanas de hasta 262K tokens: el autor reporta 19,35 GiB de memoria wired adicional a 203,1K tokens con zero swap.
- Uso en entornos con requisitos de confidencialidad: al ejecutarse en memoria unificada del propio equipo sin llamadas a API externas, encaja en flujos con datos sensibles sujetos a políticas internas.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Los únicos datos son internos y de rendimiento:

| Medida | Valor |
|---|---|
| Fidelidad frente a lossless | 99,2 % (70 textos, 10 materias, 79.563 posiciones, 202.048 opciones de token) |
| Velocidad base, prompt corto de código Python | 12,8 tok/s (M4 Pro de 64 GB, sin helper) |
| Velocidad con helper, código Python, 64 tokens | 22,1 tok/s (frente a 12,8 sin helper) |
| Velocidad con helper, configuración JSON, 64 tokens | 56,0 tok/s (frente a 12,6 sin helper) |
| Respuesta de 256 tokens tras prompt de 4K | 13,0 tok/s con helper vs. 12,3 tok/s sin helper |
| Lectura de prompt de 4.096 tokens | Mediana 163,8 tok/s (runs: 163,8; 156,8; 161,9) |
| Prueba de 5 agujas a 116,6K tokens (3 turnos, con helper) | 5/5; lectura agregada 111,9 tok/s; escritura 26,4 tok/s (1.er turno) y 31,1 tok/s (seguimiento); caché 99,96 %; TTFT 1,38 s |
| Memoria wired adicional en 116,6K tokens | 18,71 GiB (17,85 GiB de memoria GPU) con zero swap |
| Memoria wired adicional en 203,1K tokens (32 GB) | 19,35 GiB con zero swap |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Macs con Apple Silicon (M1 a M4) y memoria unificada de 24 o 32 GB; las medidas se hicieron en un M4 Pro de 64 GB.
- 24 GB: contexto de 128.000 tokens recomendado por el autor. A 116,6K tokens con el helper, la asignación de GPU (17,85 GiB) queda cerca del límite por defecto de ~18 GiB de un Mac de 24 GB, por lo que puede ser necesario subir ese límite, acortar el contexto o ejecutar sin el helper.
- 32 GB: contexto de 262K recomendado (203,1K tokens con 19,35 GiB adicionales y zero swap).
- Tamaño de pesos de texto: 15,91 GiB; con el helper opcional, 17,15 GiB en disco.
- Opciones de despliegue: `botdev run` del proyecto bot.dev (guía de instalación en https://bot.dev/local) con MLX. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI, y el formato MLX no es portable directamente a esos motores.
- GPUs dedicadas (A100, H100, RTX 4090) no son aplicables: este repositorio es específico de Apple Silicon.
- Latencia y throughput: ver la tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-24GB (esta ficha) | 30B | 6-bit MLX | 128K (24 GB) / 262K (32 GB) | Apache 2.0 | Solo texto; helper especulativo opcional |
| Muse-Glimmer-1.5-30B-MLX-16GB (mencionada por el autor) | 30B | más comprimida que la de 24 GB | no disponible | Apache 2.0 | Variante de menor tamaño para equipos de 16 GB, menos detalle según el autor |
| meta-models/Muse-Glimmer-1.5-30B (modelo base) | 30B | sin cuantizar | no disponible | Apache 2.0 | Referencia de fidelidad (lossless); incluye pesos de visión según la model card de esta conversión |
| Otras alternativas de 30B en MLX | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias

- No se han confirmado las medidas en un Mac físico de 24 o 32 GB: todas las pruebas se hicieron en un M4 Pro de 64 GB.
- En un Mac de 24 GB, la memoria GPU de la prueba a 116,6K tokens (17,85 GiB) queda cerca del límite por defecto (~18 GiB); es posible tener que ajustar el límite, reducir contexto o prescindir del helper.
- Este repositorio no incluye pesos de visión; cualquier tarea de imagen quedará fuera de alcance con estos ficheros.
- La cuantización de 6 bits introduce pérdida: el 99,2 % de fidelidad frente a lossless implica una desviación medible en las distribuciones de probabilidad, que puede afectar a tareas sensibles a la precisión.
- El beneficio del helper depende de la tasa de aceptación de sugerencias: en una respuesta de 256 tokens tras un prompt de 4K la mejora fue marginal (13,0 frente a 12,3 tok/s).
- La speedy con el helper es menor en respuestas largas y en código que en salidas cortas (22,1 tok/s frente a 56,0 tok/s en JSON).
- La licencia Apache 2.0 obliga a mantener la licencia y el fichero USAGE_POLICY.md junto a los pesos; debe revisarse ese documento antes de su uso comercial.
- No hay información sobre idiomas soportados, sesgos, riesgo de alucinación en este modelo concreto, ni sobre soporte de tool calling; deberían evaluarse con pruebas propias antes de llevarlo a producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y no está verificado por el autor original del modelo (meta-models): la conversión y sus métricas son responsabilidad de botdevhq.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/botdevhq/Muse-Glimmer-1.5-30B-MLX-24GB
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guía de instalación de botdev para Mac: https://bot.dev/local
