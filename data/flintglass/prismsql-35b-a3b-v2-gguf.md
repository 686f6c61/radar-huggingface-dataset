# flintglass/PrismSQL-35B-A3B-v2-GGUF

## Resumen

PrismSQL-35B-A3B-v2 es un modelo especializado en text-to-SQL analítico desarrollado por flintglass, construido sobre una base Qwen3 con arquitectura Mixture of Experts (MoE) de 35.505 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El repositorio publicado es la versión cuantizada en GGUF del modelo base `flintglass/PrismSQL-35B-A3B-v2`, orientada a despliegue local con llama.cpp y Ollama. Su propósito concreto es traducir lenguaje natural a consultas SQL (con énfasis en SQLite y consultas analíticas con joins), un nicho donde los modelos generalistas suelen fallar por falta de adherencia al esquema.

La relevancia del modelo radica en su relación entre calidad y coste de inferencia: al activar solo ~3B parámetros por token, ofrece velocidades propias de un modelo pequeño con la capacidad de representación de uno de 35B. La model card reporta un 81,90% en el benchmark original PrismSQL y un 88,28% en el conjunto fuera de distribución PrismSQL-Hard, con un 97,50% en consultas multi-join y un 100% en SQL crudo. Estas cifras, si se confirman de forma independiente, lo situarían como un especialista muy competitivo en su categoría.

El modelo se publica bajo licencia Apache 2.0 y solo declara soporte para inglés. El repositorio GGUF ocupa 47,1 GB e incluye cuantizaciones Q4_K_M (~21 GB) y Q5_K_M (~24 GB), lo que permite ejecutarlo en GPUs de consumo con 24 GB de VRAM o en Apple Silicon con memoria unificada suficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), base Qwen3 |
| Parametros totales | 35.505.251.456 (~35,5B) |
| Parametros activos | ~3B por token (denominacion A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa `--ctx-size 16384`) |
| Tipos de cuantizacion | Q4_K_M (~21 GB), Q5_K_M (~24 GB) en este repo GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base se distribuye en safetensors |
| Tamano del repo | 47,1 GB |
| Modelo base | flintglass/PrismSQL-35B-A3B-v2 |
| Herramientas compatibles | llama.cpp, llama-server, Ollama, endpoints compatibles |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts sobre una base Qwen3, con 35,5B parámetros totales de los que aproximadamente 3B se activan por token. Esta configuración permite que la inferencia tenga el coste computacional de un modelo denso de ~3B mientras la capacidad de representación corresponde a un modelo mucho mayor, algo especialmente útil en tareas de estructuración rígida como la generación de SQL, donde el modelo debe respetar nombres de tablas, columnas y tipos del esquema proporcionado.

La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card únicamente indica que se trata de un especialista en text-to-SQL analítico y que las cuantizaciones GGUF fueron verificadas en vivo con `llama-cli`. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal más allá de lo implícito en la arquitectura Qwen3.

## Capacidades

- Generación de consultas SQL a partir de lenguaje natural, con foco en SQL analítico y SQLite.
- Manejo de consultas con múltiples joins (reportado 97,50% en el subconjunto multi-join de PrismSQL-Hard).
- Generación de SQL crudo sin formato adicional (reportado 100% en el subconjunto raw SQL).
- Especialización en esquemas relacionales: el modelo está diseñado para recibir el esquema como contexto y producir la consulta correspondiente.
- Compatibilidad con llama.cpp, llama-server y Ollama mediante el formato GGUF.
- Soporte de plantilla de chat mediante la opción `--jinja` en llama-server.
- Capacidades multilingües limitadas: solo se declara inglés.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Asistente de BI para analistas: el modelo traduce preguntas en lenguaje natural a consultas SQLite sobre un esquema dado, permitiendo a analistas sin conocimiento profundo de SQL obtener resultados de un data warehouse local. Su ventana de contexto (al menos 16K según el ejemplo de despliegue) permite incluir esquemas de tamaño medio.
- Generación de consultas analíticas con joins complejos: gracias al 97,50% reportado en multi-joins, es adecuado para informes que combinan varias tablas (ventas, clientes, productos) en un único pipeline de generación.
- Integración en herramientas de desarrollo de datos: desplegado con `llama-server` y `--jinja`, puede actuar como endpoint compatible con la API de chat para que editores SQL o notebooks (por ejemplo, extensiones de VS Code o Jupyter) ofrezcan autocompletado de consultas.
- Automatización de informes periódicos: un job programado puede enviar preguntas en lenguaje natural al modelo, ejecutar el SQL generado contra una base SQLite y volcar los resultados en un dashboard, con la ventaja de que el modelo corre en local sin coste por token.
- Enseñanza y formación en SQL: el modelo puede generar consultas de referencia a partir de enunciados, sirviendo como corrector o generador de ejemplos en plataformas de aprendizaje, con la ventaja de su licencia Apache 2.0 para uso comercial.
- Prototipado rápido de capas semánticas: equipos que construyen una capa de abstracción sobre bases de datos pueden usar el modelo para validar si un esquema es "consultable" en lenguaje natural antes de invertir en un pipeline de datos completo.
- Despliegue en hardware de consumo: con la cuantización Q4_K_M (~21 GB) cabe en una RTX 4090 o en Apple Silicon con 24 GB o más de memoria unificada, lo que permite prototipar sin infraestructura cloud.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados, medidos con `llama-cli` sobre las cuantizaciones GGUF:

| Benchmark | Resultado reportado |
|---|---|
| PrismSQL (original) | 81,90% (26,4 tok) |
| PrismSQL-Hard (OOD) | 88,28% |
| PrismSQL-Hard, multi-joins | 97,50% |
| PrismSQL-Hard, raw SQL | 100,0% |
| Media de 2 suites | 85,09% |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ni comparaciones numéricas con modelos de la competencia. Las cifras anteriores provienen exclusivamente del autor y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada: ~21 GB para Q4_K_M y ~24 GB para Q5_K_M, más overhead de contexto (KV cache) que crece con `--ctx-size`.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M; A100 40/80 GB, H100 o RTX 6000 Ada para Q5_K_M con contexto amplio.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con Q4_K_M y contexto moderado; en GPUs de 16 GB no cabe sin offloading a CPU.
- Apple Silicon: la model card indica que Q4_K_M es adecuado para Apple Silicon con 24 GB o más de memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama, y endpoints compatibles con la API de chat. No se documenta soporte de vLLM ni TGI para este repo GGUF.
- Latencia y throughput: no disponibles de forma numérica; la model card destaca "velocidad de MoE de 3B activos" como ventaja cualitativa.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks de modelos comparables (por ejemplo, otros especialistas text-to-SQL o modelos Qwen3 densos de tamaño similar) que permitan una comparación numérica rigurosa. A continuación se comparan únicamente los datos estructurales conocidos:

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| PrismSQL-35B-A3B-v2 | 35,5B | ~3B | no disponible | Apache 2.0 | safetensors / GGUF |
| Alternativas text-to-SQL especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No disponible para una comparativa de rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para text-to-SQL; su rendimiento en tareas generales de generación de texto, razonamiento o código no está documentado y probablemente sea inferior al de un modelo generalista del mismo tamaño.
- Solo inglés: la model card declara únicamente `en`; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinación de esquema: como todo modelo text-to-SQL, puede inventar tablas o columnas que no existen en el esquema proporcionado; se recomienda validar el SQL generado contra el esquema antes de ejecutarlo.
- Resultados no verificados de forma independiente: las cifras de PrismSQL y PrismSQL-Hard provienen del autor y no se han replicado de forma externa.
- Contexto no documentado: la longitud máxima de contexto del modelo base no se especifica; el ejemplo de despliegue usa 16K, pero no se confirma como límite.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de comunidad que lo respalde.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3 del que deriva, ya que pueden aplicar términos adicionales.
- Cuantización: Q4_K_M introduce pérdida de precisión frente al modelo en safetensors; para tareas críticas conviene evaluar Q5_K_M o el modelo base sin cuantizar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismSQL-35B-A3B-v2-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismSQL-35B-A3B-v2
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- No se han encontrado en la información proporcionada papers, blogs, demos ni repositorios adicionales del autor.
