# constructelligence/Keystone-AEC-35B-GGUF

## Resumen

Keystone-AEC-35B es un modelo de lenguaje especializado en el sector de arquitectura, ingeniería y construcción (AEC) desarrollado por Constructelligence, distribuido en formato GGUF y pensado para ejecutarse con llama.cpp. Se trata de una cuantización `UD-IQ4_XS` del modelo base Qwen3.6-35B-A3B de Qwen, sin entrenamiento adicional en esta versión preview (v0.1), según declara el propio autor.

El modelo cubre tareas de estimación de costes, planificación, contratos, cálculo civil y BIM/IFC, con soporte para llamada a herramientas (tool calling) que permite ejecutar Python y devolver respuestas estructuradas. Su relevancia radica en que ofrece un modelo de 34.660.610.688 parámetros totales con licencia Apache 2.0, ejecutable en un entorno local con aproximadamente 20 GB de memoria GPU o unificada, lo que lo hace accesible para despachos de ingeniería y equipos de construcción que necesiten procesar documentación técnica sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen3.6-35B-A3B) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de llama-server) |
| Tipos de cuantizacion | GGUF `UD-IQ4_XS` |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.6-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE), cuantizado a `UD-IQ4_XS` mediante la librería GGUF. La model card indica explícitamente que esta versión preview no incluye entrenamiento adicional: es una cuantización directa del modelo base.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El autor recomienda ejecutar el modelo con llama.cpp reciente y un contexto de 32.768 tokens, y señala que para cálculos conviene proporcionarle una herramienta de ejecución de código en lugar de confiar en aritmética mental.

## Capacidades

- Generación de texto en inglés orientada a tareas de construcción: estimación, planificación, contratos, coste y cálculo civil.
- Soporte de tool calling, en particular la herramienta `run_python` para ejecutar código y obtener resultados numéricos.
- Respuestas estructuradas: el modelo puede emitir una respuesta final estructurada tras varias iteraciones.
- Razonamiento multi-turno: el autor reporta hasta 12 turnos por tarea en su benchmark.
- Capacidades BIM e IFC según las etiquetas del repositorio.
- Gestión de construcción y quantity surveying.
- Solo texto: la model card indica explícitamente "Text only".
- Idiomas: únicamente inglés según el campo `language`.

## Casos de uso

- Estimación de costes de obra: el modelo puede recibir una descripción de partidas y usar `run_python` para calcular totales, márgenes y desgloses, evitando errores de aritmética mental que el propio autor advierte.
- Cálculos civiles: el autor reporta 12/12 en tareas de cálculo civil en su benchmark, por lo que es adecuado para comprobaciones de cargas, volúmenes y dimensionamiento preliminar con validación posterior.
- Revisión de contratos: con 11/12 en el área de contratos en el benchmark del autor, puede asistir en la extracción de cláusulas y la detección de condiciones relevantes en documentación contractual en inglés.
- Planificación de obra: aunque el rendimiento en scheduling es el más bajo del benchmark (5/12), puede utilizarse como apoyo para generar borradores de cronogramas que después se revisan manualmente.
- Procesamiento de documentación BIM/IFC: las etiquetas del modelo indican soporte para BIM e IFC, lo que permite integrarlo en flujos de consulta sobre modelos de información de construcción.
- Finanzas de proyecto: con 24/36 en el área de finanzas del benchmark, puede emplearse para análisis de flujos de caja y seguimiento presupuestario, siempre con verificación humana.
- Asistente técnico local en despachos: al ejecutarse con llama.cpp y exponer una API compatible con OpenAI en `http://127.0.0.1:8080/v1`, puede integrarse en herramientas internas sin enviar datos sensibles a la nube.

## Benchmarks y rendimiento

El autor reporta 63 de 84 tareas correctas (75%) en un conjunto de tareas de nivel experto generado con ConstructBench, ejecutando el archivo GGUF de este repositorio, con acceso a `run_python`, respuesta estructurada, hasta 12 turnos por tarea y temperatura 0. El propio autor advierte que una puntuación sin esas herramientas sería una medición distinta.

| Area | Correctas |
|---|---|
| Civil calculations | 12 / 12 |
| Contracts | 11 / 12 |
| Preconstruction | 11 / 12 |
| Finance | 24 / 36 |
| Scheduling | 5 / 12 |

Se trata de una única ejecución sobre tareas sintéticas en el benchmark propio de Constructelligence. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20 GB o más de memoria GPU o unificada, según la model card.
- GPU recomendadas: no disponible de forma explícita; por el requisito de memoria, encajan GPUs con 24 GB o más (RTX 4090, A6000, A100, H100) o sistemas con memoria unificada de 32 GB o superior.
- Cabe en consumer GPU: sí, en GPUs con al menos 24 GB de VRAM (por ejemplo, RTX 4090) o en equipos Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (llama-server), con API compatible OpenAI en `http://127.0.0.1:8080/v1`; el repositorio está etiquetado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Keystone-AEC-35B (este) | 34.660.610.688 | 32.768 tokens (configurado) | 63/84 (75%) en ConstructBench propio | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.6-35B-A3B | no disponible | no disponible | no disponible | no disponible | modelo base en Hugging Face |
| Alternativas AEC especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que cualquier cifra producida debe comprobarse antes de usarla en un proyecto real; el modelo no constituye asesoramiento de ingeniería, legal ni contractual.
- El rendimiento en planificación (scheduling) es bajo: 5/12 en el benchmark del autor.
- Solo texto: no procesa imágenes, audio ni otros formatos.
- Solo inglés: el campo `language` declara únicamente `en`.
- El benchmark es sintético y propio del autor, con una sola ejecución y con acceso a herramientas; los resultados no son directamente comparables con benchmarks estándar.
- Es una versión preview (v0.1) sin entrenamiento adicional sobre el modelo base, por lo que la especialización en AEC proviene de la cuantización y del prompting, no de un ajuste fino declarado.
- Riesgo de alucinación en cálculos si no se le proporciona una herramienta de ejecución de código.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen3.6-35B-A3B.
- No se han publicado datos sobre sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset ConstructBench: https://huggingface.co/datasets/constructelligence/ConstructBench
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Sitio del autor: https://constructelligence.co
