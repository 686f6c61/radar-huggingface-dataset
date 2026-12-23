# blackboxai-org/BLACKBOX-CWEBench-inkling-26B

## Resumen

Inkling-26B es un modelo de lenguaje de 26.000 millones de parámetros desarrollado por blackboxai-org, orientado a ingeniería de software, comprensión de código y tareas de ciberseguridad. Su foco principal es el análisis de vulnerabilidades y el razonamiento sobre patrones de código inseguro, evaluado mediante el benchmark CWE-Bench, donde el autor reporta una puntuación del 53 % frente al 38 % previo al post-entrenamiento. El modelo se publica en Hugging Face bajo el identificador `blackboxai-org/BLACKBOX-CWEBench-inkling-26B`, con etiquetas que indican cuantización de 8 bits mediante ModelOpt y un formato de pesos safetensors.

El modelo se presenta como una herramienta de apoyo para desarrolladores y investigadores de seguridad, no como sustituto de la revisión humana. Su relevancia actual radica en la creciente demanda de modelos especializados en análisis de código y detección de debilidades (CWE) que puedan integrarse en flujos de desarrollo seguro y pipelines de revisión automatizada. La información pública disponible es limitada: no se especifican la licencia, los idiomas soportados ni los detalles de arquitectura y entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (la etiqueta `inkling2_loop` sugiere una arquitectura propietaria o variante no documentada) |
| Parámetros totales | 26.000 millones (según la model card; alcance sin verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (etiqueta `8-bit`, `modelopt`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 20,2 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna del modelo. La etiqueta `inkling2_loop` sugiere una arquitectura propietaria o una variante de transformer con mecanismos de bucle o recurrencia, pero no hay documentación que lo confirme. El modelo tiene 26.000 millones de parámetros y se distribuye en safetensors con cuantización de 8 bits mediante ModelOpt.

Respecto al entrenamiento, la model card únicamente indica que hubo una fase de post-entrenamiento que elevó la puntuación en CWE-Bench del 38 % al 53 %. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF, DPO o ajuste supervisado. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Comprensión de código: análisis de código fuente, lógica de programas y estructura del software.
- Análisis de vulnerabilidades: identificación de debilidades asociadas a Common Weakness Enumeration (CWE).
- Razonamiento de seguridad: evaluación de patrones de codificación inseguros y sus implicaciones.
- Generación de código: creación y modificación de código con atención a la corrección del software.
- Ingeniería de software: soporte para depuración, revisión de código, flujos de desarrollo seguro y análisis automatizado de calidad.
- Investigación y educación: asistencia en investigación defensiva de seguridad, análisis de vulnerabilidades y formación en codificación segura.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Revisión de código automatizada en pipelines de CI/CD: el modelo puede analizar cambios de código y señalar patrones potencialmente inseguros antes de la integración, aprovechando su enfoque en CWE y su puntuación del 53 % en CWE-Bench.
- Análisis estático asistido de vulnerabilidades: integrado en herramientas de análisis de seguridad para priorizar y clasificar debilidades en repositorios de software.
- Asistencia a desarrolladores en codificación segura: sugerencias y correcciones de código orientadas a evitar patrones inseguros conocidos.
- Investigación defensiva de seguridad: apoyo a investigadores en la exploración de clases de vulnerabilidad y en la generación de hipótesis sobre debilidades en software de terceros.
- Formación en ciberseguridad: generación de ejemplos educativos y explicaciones sobre patrones de código inseguro y sus implicaciones.
- Depuración y comprensión de código heredado: análisis de lógica de programas y estructura de software para facilitar tareas de mantenimiento.
- Evaluación de calidad de software: detección de posibles defectos y debilidades en revisiones de código dentro de flujos de desarrollo.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card y de la tabla de clasificación de CWE-Bench reportada por el autor (Pass@1 sobre 100 tareas públicas, a fecha de 16 de diciembre de 2026, con el harness `opencode`). Se trata de resultados reportados, no verificados ni reproducidos de forma independiente.

| Evaluación | Puntuación |
|---|---:|
| CWE-Bench antes del post-entrenamiento | 38,0 % |
| Inkling-26B (post-entrenamiento) | 53,0 % |

Posición en la clasificación reportada: rango 19 de 27 entradas, por delante de Hy4 Preview (52,0 %), GLM-5.4 (49,8 %) y GPT-5.6 Cyber (49,0 %), y por detrás de Grok 4.7 y Amazon Ergo 1.0 (55,5 %). El primer puesto de la tabla reportada corresponde a Gemini Titanium con 83,5 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 20,2 GB en safetensors con cuantización de 8 bits; el alcance del recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: no disponible en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La model card incluye una clasificación de CWE-Bench con modelos comparables en la misma tarea (análisis de vulnerabilidades). Se seleccionan tres alternativas cercanas en la tabla reportada:

| Modelo | Harness | Pass@1 CWE-Bench | Parámetros | Contexto | Licencia |
|---|---|---:|---|---|---|
| Inkling-26B | opencode | 53,0 % | 26.000 millones | no disponible | no disponible |
| Grok 4.7 | opencode | 55,5 % | no disponible | no disponible | no disponible |
| GLM-5.4 | opencode | 49,8 % | no disponible | no disponible | no disponible |
| GPT-5.6 Cyber | Codex | 49,0 % | no disponible | no disponible | no disponible |

Inkling-26B se sitúa en un rango intermedio de la clasificación reportada, con una puntuación superior a GLM-5.4 y GPT-5.6 Cyber y ligeramente inferior a Grok 4.7. No se dispone de datos de parámetros, contexto ni licencia de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo puede no identificar determinadas vulnerabilidades.
- Puede generar evaluaciones de seguridad incorrectas o incompletas, incluyendo falsos positivos y falsos negativos.
- El rendimiento puede variar según el lenguaje de programación y la categoría de vulnerabilidad.
- El rendimiento en benchmarks puede no traducirse directamente en eficacia real en seguridad.
- Se requiere validación independiente antes de desplegarlo en entornos críticos de seguridad.
- No se especifican la versión exacta de CWE-Bench, el split de evaluación, la metodología de puntuación, la configuración de inferencia, el prompting ni el número de muestras evaluadas.
- No hay resultados de replicación independiente.
- La licencia no está disponible, por lo que no puede confirmarse si se permite el uso comercial.
- Los idiomas soportados no están disponibles.
- Los resultados de benchmarks son reportados por el autor y no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/blackboxai-org/BLACKBOX-CWEBench-inkling-26B
