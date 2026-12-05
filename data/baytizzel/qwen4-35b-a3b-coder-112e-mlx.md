# baytizzel/Qwen4-35B-A3B-Coder-112E-MLX

## Resumen

Qwen4-35B-A3B-Coder-112E-MLX es un checkpoint derivado del modelo MoE Qwen/Qwen4-35B-A3B, publicado por el usuario baytizzel. Se trata de una versión podada a nivel de expertos y cuantizada en formato MLX, pensada para ejecutarse en Apple Silicon con un techo de memoria de 16 GB. El modelo conserva la arquitectura del original (35B parámetros totales, 3B activos, Gated DeltaNet, Qwen Sparse Attention y Gated Residual streams) pero reduce los expertos enrutados de 256 a 112 en las 40 capas MoE del backbone, eliminando además la torre de visión.

La propuesta de valor es clara: mantener la calidad de generación de código casi intacta (88,41% frente a 90,85% en HumanEval pass@1) reduciendo a la mitad el peso residente, de 21,27 GB a 10,91 GB cuando la tabla n-gram se descarga a SSD. Esto permite ejecutar un modelo de 38,2 mil millones de parámetros en un Mac de 24 GB con un límite de memoria de 16 GB.

El checkpoint deriva de la cuantización mixta oQ4e de mlx-community y conserva la cabeza de predicción multi-token (MTP) del modelo base, lo que permite decodificación especulativa con una tasa de aceptación del 81,8%. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, Qwen Sparse Attention y Gated Residual streams; cabeza MTP (multi-token prediction) |
| Parametros totales | 38.245.500.835 (38,2B) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 65.536 tokens configurados en oMLX (32.768 recomendado con margen); validado con needle-in-haystack a 32K |
| Tipos de cuantizacion | oQ4e mixta (≥4 bits), tabla n-gram PLE cuantizada a ≥4 bits con offload a SSD |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 24,1 GB de repositorio |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B parámetros totales y 3B activos por token, combinando capas de atención dispersa (Qwen Sparse Attention) con Gated DeltaNet y flujos residuales con compuerta (Gated Residual streams). Sobre esta base, el checkpoint de baytizzel aplica poda de expertos en las 40 capas MoE del backbone, reduciendo de 256 a 112 expertos enrutados por capa (56,25% eliminados) según la importancia REAP medida sobre un conjunto de calibración. La selección de expertos conservados por capa se documenta en `pruning_manifest.json`.

Además de la poda, se elimina la torre de visión (333 tensores) y se marca el modelo como `language_model_only: true`. La cabeza MTP se preserva intacta con su propio MoE de 256 expertos, y la tabla de embeddings n-gram (PLE) de 12,8 GB se mantiene cuantizada y diseñada para residir en SSD mediante la opción `qwen4_ple_ssd_offload` de oMLX, leyendo solo las filas necesarias por token. La cuantización subyacente es oQ4e mixta, sin cambios respecto al checkpoint de origen. No se dispone de información sobre el dataset de entrenamiento original ni sobre fases de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y código: el checkpoint está orientado explícitamente a tareas de programación, con un 88,41% de pass@1 en HumanEval.
- Razonamiento multi-paso: conserva la cabeza MTP y el modo de pensamiento del modelo base (el benchmark de decodificación se midió con "thinking" activado).
- Tool calling / function calling: validado con llamadas a funciones multi-paso, con paridad respecto al modelo base de 256 expertos.
- Recuperación en contexto largo: needle-in-haystack a 32K tokens superado con paridad frente al baseline.
- Decodificación especulativa: la cabeza MTP permite generar borradores con una tasa de aceptación del 81,8%.
- Capacidades multilingües: no disponible (el modelo es text-only y no se documentan idiomas).
- Visión: no soportada (torre de visión eliminada).
- Audio: no soportado.

## Casos de uso

- Asistencia de programación en local sobre Mac: el modelo cabe en un Mac de 24 GB con techo de 16 GB y ofrece 86,2 tok/s en decodificación en caliente, suficiente para autocompletado y chat de código interactivo sin conexión a la nube.
- Generación de código en pipelines de CI/CD: con tool calling validado y contexto de 32K, puede integrarse en flujos que requieran leer varios ficheros y proponer parches, ejecutándose en hardware de escritorio.
- Análisis de repositorios medianos: la ventana de 65.536 tokens (32.768 con margen de memoria) permite cargar varios módulos y razonar sobre dependencias entre ellos.
- Agentes de código multi-paso: la combinación de tool calling, modo de pensamiento y MTP lo hace adecuado para bucles de agente que alternan razonamiento y llamadas a herramientas en local.
- Prototipado y experimentación con modelos MoE podados: útil para investigadores que quieran medir el impacto de la poda REAP sobre calidad y latencia en hardware Apple.
- Despliegue con restricciones de memoria: escenarios donde no hay GPU dedicada y se necesita un modelo de 38B con calidad de código razonable bajo un límite estricto de RAM.
- Evaluación de decodificación especulativa: la cabeza MTP con aceptación del 81,8% sirve para estudiar el trade-off entre velocidad y calidad en inferencia local.

## Benchmarks y rendimiento

Resultados medidos por el autor en Apple Silicon con techo de memoria de 16 GB:

| Metrica | 112E (este modelo) | 256E baseline | Delta |
|---|---:|---:|---:|
| HumanEval pass@1 (164 problemas, T=0) | 145/164 (88,41%) | 149/164 (90,85%) | −2,44 pp |
| Pesos residentes (PLE en SSD) | 10,91 GB | 21,27 GB | −10,36 GB |
| `phys_footprint`, prompt corto (512 tok) | 12,88 GB | 23,62 GB | −10,74 GB |
| `phys_footprint`, contexto 32K (31.909 tok) | 15,03 GB | 25,77 GB | −10,74 GB |
| Needle-in-haystack a 32K | PASS | PASS | paridad |
| Tool calling multi-paso | PASS | PASS | paridad |
| Velocidad de decodificación en caliente (512 tok, thinking) | 86,2 tok/s | 92,6 tok/s | −6,9% |
| Throughput en HumanEval | 110,1 tok/s | 111,7 tok/s | −1,4% |
| Aceptación de borradores MTP | 81,8% | 82,9% | −1,1 pp |

En los problemas podados, 10 empeoraron y 6 mejoraron respecto al baseline, lo que el autor interpreta como ruido y no como degradación sistemática. No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 10,91 GB de pesos residentes con la tabla n-gram en SSD; 12,88 GB de footprint con prompt corto y 15,03 GB con contexto de 32K.
- Hardware objetivo: Mac con Apple Silicon y 24 GB de memoria unificada, con techo de memoria configurado a 16 GB en oMLX.
- GPU dedicadas: no disponible (el checkpoint es MLX, orientado a Apple Silicon; no se documenta soporte CUDA).
- Cabe en GPU de consumo: no disponible para el formato MLX; para hardware NVIDIA habría que recurrir al modelo base o a otras cuantizaciones.
- Despliegue: oMLX (versión reciente, con soporte de `qwen4_ple_ssd_offload` y `mtp_enabled`); requiere Trust Remote Code activado.
- Latencia y throughput: 86,2 tok/s en decodificación en caliente y 110,1 tok/s en throughput de HumanEval, medidos en Apple Silicon con techo de 16 GB.
- Almacenamiento: 24,1 GB de safetensors en disco, más la tabla n-gram de 12,8 GB que debe residir en SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Coder-112E-MLX (este) | 38,2B totales / 3B activos | 65.536 (32.768 recomendado) | 88,41% | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 90,85% (segun el autor) | Apache 2.0 | Hugging Face |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, formato MLX |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de benchmarks de modelos alternativos en la información proporcionada. Frente al modelo base, este checkpoint sacrifica 2,44 puntos de pass@1 en HumanEval a cambio de reducir a la mitad el peso residente. Frente al checkpoint oQ4e de mlx-community, la diferencia es la poda de expertos y la eliminación de la torre de visión.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio, lo que implica un riesgo de seguridad si no se audita.
- Solo texto: la torre de visión se ha eliminado, por lo que no admite entradas de imagen.
- Idiomas no documentados: no hay información sobre cobertura multilingüe; el comportamiento fuera del inglés puede degradarse.
- Pérdida de calidad medible: 2,44 puntos de pass@1 en HumanEval y una caída del 6,9% en velocidad de decodificación respecto al baseline.
- Dependencia de oMLX: las optimizaciones de offload de la tabla n-gram y de MTP son específicas de oMLX; otros runners MLX no las aprovecharán.
- Dependencia de SSD: la tabla n-gram de 12,8 GB debe residir en almacenamiento rápido; un SSD lento puede penalizar la latencia.
- Riesgo de alucinación: no se documenta mitigación específica; como todo modelo generativo, puede producir código incorrecto o APIs inexistentes.
- Sesgos: no disponible; no se han publicado evaluaciones de sesgo en la información proporcionada.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de la cuantización de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baytizzel/Qwen4-35B-A3B-Coder-112E-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de cuantización de origen: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
