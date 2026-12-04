# Andikaasaputraa/viwan-30b-q4-k-m

## Resumen

VIWAN 1 - 30B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el usuario Andikaasaputraa, publicado bajo licencia Apache 2.0. Cuenta con 32.913.266.240 parámetros totales (aproximadamente 30 mil millones) y unos 3 mil millones de parámetros activos por token, lo que busca un equilibrio entre capacidad y eficiencia computacional en inferencia. Su arquitectura es híbrida: intercala bloques Mamba-2, capas de mezcla de expertos y bloques de atención, con 128 expertos en total y 6 activos por token más un experto compartido.

El modelo está orientado a respuestas claras y estructuradas, programación, resolución de problemas técnicos, análisis, escritura y conversación, con soporte declarado para indonesio e inglés. Incorpora un modo de razonamiento (thinking mode) y capacidad de invocar herramientas (tool calling). El repositorio distribuido contiene exclusivamente una cuantización GGUF Q4_K_M de 25 GB, pensada para su ejecución mediante Ollama.

La relevancia de este lanzamiento radica en su combinación de ventana de contexto declarada de 1 millón de tokens, arquitectura híbrida Mamba-2/MoE/atención y un tamaño de cuantización que permite desplegarlo en GPUs de gama alta de consumo o profesional. No obstante, la información pública disponible es limitada: no hay datos sobre el proceso de entrenamiento, composición del dataset ni resultados de benchmarks propios medidos de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida MoE con bloques Mamba-2, MoE y atención intercalados (identificador: viwan) |
| Parametros totales | 32.913.266.240 (aprox. 30B) |
| Parametros activos | Aproximadamente 3B por token (6 expertos activos de 128 + 1 experto compartido) |
| Longitud de contexto | 1.000.000 tokens (declarado por el autor) |
| Tipos de cuantizacion | Q4_K_M (por defecto, 25 GB), Q8_0 (35 GB), BF16 (66 GB), NVFP4 (referenciada en benchmarks) |
| Idiomas soportados | Indonesio e inglés (declarados); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo publicado); BF16 y NVFP4 mencionados en la model card |
| Vocabulario | 131.072 tokens |
| Numero de capas (texto) | 53 |
| Tamano oculto | 2.688 |
| Tamano intermedio MoE (por experto) | 1.856 |
| Tamano intermedio (experto compartido) | 3.712 |
| Cabezas de atencion | 32 query / 2 KV (GQA), head_dim 128 |
| Configuracion Mamba | 64 cabezas, head_dim 64, estado 128, expand 2 |
| MTP (cabeza draft) | 1 capa |
| Vision | No (solo texto) |
| Capacidades | Texto, tool calling, thinking mode |

## Arquitectura y entrenamiento

VIWAN 1 - 30B emplea una arquitectura híbrida que intercala bloques de atención con bloques Mamba-2 y capas de mezcla de expertos a lo largo de sus 53 capas. La componente MoE consta de 128 expertos, de los cuales 6 se activan por token, más un experto compartido siempre activo, lo que da lugar a los aproximadamente 3 mil millones de parámetros activos por token. Las capas de atención usan GQA con 32 cabezas de consulta y 2 de clave/valor (head_dim 128), mientras que los bloques Mamba-2 configuran 64 cabezas con head_dim 64, estado 128 y factor de expansión 2. Incluye además una cabeza MTP (multi-token prediction) de una capa, presumiblemente destinada a decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. Tampoco se detalla el proceso de destilación o ajuste que pudiera explicar la relación entre los 30B totales y los 3B activos. La model card no documenta innovaciones adicionales más allá de la propia arquitectura híbrida y la cabeza MTP.

## Capacidades

- Generación de texto y conversación multi-turno en indonesio e inglés.
- Razonamiento paso a paso mediante un modo de pensamiento (thinking mode) activable.
- Programación y resolución de problemas técnicos: la model card incluye ejemplos de generación de código en Python.
- Tool calling / function calling para integración con herramientas externas.
- Análisis y escritura estructurada, con un estilo declarado de respuestas concisas y directas.
- Autoevaluación crítica: el modelo declara cuándo una premisa es errónea o la información es incompleta, y admite desconocimiento.
- Sin capacidades de visión ni audio (modelo solo texto).
- Soporte multilingüe limitado a indonesio e inglés según la documentación.

## Casos de uso

- Asistencia en programación: generación y revisión de funciones, explicación de fragmentos de código y resolución de errores en Python y otros lenguajes, aprovechando el modo thinking para problemas algorítmicos.
- Automatización de atención al cliente en indonesio e inglés: conversaciones multi-turno con contexto largo gracias a la ventana declarada de 1M tokens, útil para historiales extensos de cliente.
- Agentes con tool calling: integración en pipelines donde el modelo invoca APIs, consulta bases de datos o ejecuta funciones, apoyándose en la capacidad declarada de function calling.
- Análisis de documentos extensos: resumen y extracción de información de contratos, informes o código fuente que superen ampliamente los contextos habituales de 32K-128K tokens.
- Asistente técnico interno: resolución de dudas de ingeniería y análisis de incidencias con respuestas estructuradas y concisas, adecuado para equipos que priorizan brevedad.
- Generación de documentación y escritura técnica: redacción de guías, README y explicaciones a partir de especificaciones, con estilo directo.
- Despliegue local en estaciones de trabajo: al caber en una GPU de 32 GB en cuantización Q4_K_M, permite prototipado y uso privado sin depender de servicios en la nube.

## Benchmarks y rendimiento

Los resultados publicados corresponden a los pesos completos (no a la cuantización GGUF del repo) y, según el autor, no son mediciones propias de ViWan. Se presentan en BF16 y NVFP4.

| Benchmark | BF16 | NVFP4 |
|---|---|---|
| PinchBench | 85,37 | 83,43 |
| MMLU Pro | 81,94 | 81,62 |
| GPQA Diamond (sin herramientas) | 75,44 | 75,57 |
| IFBench (loose) | 71,88 | 72,88 |
| AA-LCR (contexto largo) | 52,00 | 49,19 |
| SWE-bench Verified | 51,56 | 52,80 |
| SWE-bench Multilingual | 39,33 | 36,47 |
| BrowseComp | 36,97 | 36,81 |
| SciCode | 32,60 | 31,38 |
| Terminal-Bench 2.1 | 24,58 | 23,46 |
| AA-Omniscience | 17,50 | 16,63 |
| HLE (solo texto, sin herramientas) | 11,72 | 10,47 |
| τ³-bench (Banking) | 9,28 | 9,48 |
| GDPval-AA-V2 | 832 (puntuación bruta, no porcentaje) | 865 |

Las mediciones propias del autor (identidad, multilingüe, GSM8K, MATH, AIME, velocidad) figuran como "coming soon" y no están disponibles.

## Requisitos de hardware

- VRAM mínima estimada para contexto corto (~4K tokens): aproximadamente 27 GB, lo que en la práctica requiere una GPU de 32 GB.
- RAM para ejecución solo en CPU con contexto corto: aproximadamente 29 GB.
- GPU recomendadas: tarjetas con 32 GB o más de VRAM (por ejemplo, RTX 5090, A100 40/80 GB, H100) para la cuantización Q4_K_M; para Q8_0 (35 GB) o BF16 (66 GB) se necesitan GPUs profesionales de 40-80 GB o multi-GPU.
- Cabe en GPU de consumo de gama alta con 32 GB de VRAM en cuantización Q4_K_M; en GPUs de 24 GB no cabría sin offloading a RAM.
- Opciones de despliegue: Ollama (requiere v0.32.9 o superior, tag `NJIR/viwan:1.0-30b`), llama.cpp para GGUF y, presumiblemente, vLLM/TGI para pesos BF16 (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato publicado |
|---|---|---|---|---|
| VIWAN 1 - 30B | ~30B / ~3B | 1M (declarado) | Apache 2.0 | GGUF (Q4_K_M) |
| Qwen3-30B-A3B | ~30B / ~3B | 128K-256K | Apache 2.0 | BF16, GGUF, AWQ |
| Mixtral 8x7B | ~47B / ~13B | 32K | Apache 2.0 | BF16, GGUF |
| DeepSeek-V2-Lite | ~16B / ~2,4B | 128K | MIT | BF16, GGUF |

La comparación se limita a características estructurales, ya que no se dispone de resultados de benchmarks independientes de VIWAN que permitan una comparación de rendimiento fiable con estas alternativas. Los datos de los modelos comparados provienen de conocimiento general y pueden variar según la versión.

## Limitaciones y advertencias

- Información de entrenamiento no documentada: se desconoce el dataset, el número de tokens y las técnicas de alineación, lo que dificulta evaluar sesgos y robustez.
- Riesgo de alucinación: como todo modelo generativo, puede producir información incorrecta con aparente seguridad; el autor declara intención de honestidad, pero no hay evaluación independiente.
- Contexto de 1M tokens declarado sin validación pública: el benchmark AA-LCR (52,00 en BF16) sugiere un rendimiento moderado en tareas de contexto largo, muy por debajo de los resultados en tareas cortas.
- Idiomas limitados: solo indonesio e inglés según la documentación; el rendimiento en castellano no está evaluado.
- Benchmarks no verificados: los resultados publicados no son mediciones propias del autor y no se han medido sobre la cuantización GGUF distribuida, por lo que el rendimiento real de los pesos del repo puede diferir.
- Licencia Apache 2.0: permite uso comercial, pero el modelo carece de garantías y el autor no ofrece soporte ni mantenimiento documentado.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso en producción ni validación por la comunidad.
- Sin capacidades multimodales: no procesa imágenes ni audio.
- Ejecución en Ollama requiere versión v0.32.9 o superior; versiones anteriores pueden no cargar la arquitectura híbrida.

## Enlaces

- Hugging Face: https://huggingface.co/Andikaasaputraa/viwan-30b-q4-k-m
- Ollama: `NJIR/viwan:1.0-30b` (tag del modelo en el registro de Ollama)
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
