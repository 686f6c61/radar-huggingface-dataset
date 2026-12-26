# blackboxai-org/BLACKBOX-CWEBench-inkling-26B

## Resumen

defender-1.1-26b es un modelo de lenguaje de 26.000 millones de parámetros desarrollado por blackboxai-org y publicado en Hugging Face como `blackboxai-org/BLACKBOX-CWEBench-inkling-26B`. Está orientado a inteligencia de código, ingeniería de software y ciberseguridad defensiva, con especial énfasis en el análisis de vulnerabilidades asociadas a Common Weakness Enumerations (CWE). Su modelo base es Inkling-26B, sobre el que se ha aplicado un post-entrenamiento específico para la tarea.

El dato más destacado que reporta el autor es una puntuación del 49,5 % en CWE-Bench, frente al 38 % del modelo base antes del post-entrenamiento. En la tabla de clasificación de CWE-Bench que transcribe la model card (resultados Pass@1 a 16 de diciembre de 2026 sobre 100 tareas públicas), defender-1.1-26b ocupa la posición 21 con el harness `opencode`, por delante de GPT-5.6 Cyber (49,0 %), MiniMax-M3.1-Flash (47,8 %), Mistral Large 4 (46,3 %), Qwen3.8-Max (45,0 %) y Kimi K3.1 Pro (41,5 %), y por detrás de GLM-5.4 (49,8 %).

La relevancia del modelo radica en que es un modelo abierto de tamaño medio, empaquetado en safetensors con cuantización de 8 bits mediante modelopt (etiqueta `8-bit`), pensado para integrarse en flujos de revisión de código y análisis de seguridad. El modelo se publica con 37 descargas y 2 likes en el momento de la consulta, un repositorio de 39,7 GB y licencia e idiomas no declarados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la etiqueta del repo indica `inkling2_loop`, sin detalle en la model card) |
| Parametros totales | 26.000 millones (reportado por el autor; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (etiqueta `8-bit`, empaquetado con modelopt); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 39,7 GB) |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna del modelo base Inkling-26B ni sobre el mecanismo asociado a la etiqueta `inkling2_loop`. La única referencia estructural disponible en la ficha de Hugging Face es esa etiqueta, junto a la indicación de que el modelo tiene 26.000 millones de parámetros y que los pesos se distribuyen en safetensors con cuantización de 8 bits generada con modelopt.

Sobre el entrenamiento, la model card únicamente documenta que se partió de Inkling-26B y se aplicó un post-entrenamiento orientado a tareas de seguridad y código, lo que elevó la puntuación en CWE-Bench del 38 % al 49,5 %. No se especifican el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF, DPO u otras técnicas de alineamiento, ni el procedimiento de post-entrenamiento empleado. Tampoco hay innovaciones técnicas declaradas como decodificación especulativa, atención lineal o modo de razonamiento.

## Capacidades

- Comprensión de código: análisis de código fuente, lógica de programas y estructura del software.
- Análisis de vulnerabilidades: identificación de debilidades potenciales asociadas a CWE.
- Razonamiento de seguridad: evaluación de patrones de código inseguros y de sus implicaciones.
- Generación y modificación de código con atención a la corrección del software.
- Ingeniería de software: depuración, revisión de código, flujos de desarrollo seguro y análisis automatizado de calidad.
- Investigación y educación: apoyo a investigación en seguridad defensiva, análisis de vulnerabilidades en software y asistencia en código seguro.
- Soporte de tool calling / function calling: no disponible (la tabla de CWE-Bench menciona el uso del harness `opencode`, lo que sugiere integración con herramientas, pero la model card no detalla capacidades de llamada a funciones).
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explícita; la evaluación con harness `opencode` apunta a un uso agéntico, sin más detalle.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponible.

## Casos de uso

- Revisión de código automatizada en pull requests: el modelo puede analizar el código modificado y señalar patrones asociados a CWE. Es adecuado porque su post-entrenamiento está dirigido específicamente a ese tipo de evaluación, aunque conviene filtrar falsos positivos antes de comentar en el repositorio.
- SAST asistido por modelo: integrado en pipelines de análisis estático, puede enriquecer los hallazgos con explicaciones y contexto de explotación potencial, como complemento a las herramientas SAST tradicionales.
- Formación en código seguro: usado como asistente educativo para explicar por qué un fragmento de código es vulnerable y cómo reescribirlo de forma segura.
- Triaje de vulnerabilidades en dependencias: análisis de parches y de código de terceros (con las salvaguardas que indica la model card) para priorizar qué hallazgos requieren revisión humana.
- Depuración y comprensión de lógica de programa: explicación de flujos de control y de estructuras de software en procesos de onboarding o auditorías internas.
- Generación de parches defensivos: propuesta de modificaciones correctivas tras identificar una debilidad, sujeta a revisión por el desarrollador.
- Investigación en seguridad defensiva: banco de pruebas para experimentos sobre detección de vulnerabilidades y estudio de categorías CWE, con la advertencia de que el rendimiento varía entre lenguajes y categorías.

## Benchmarks y rendimiento

La model card reporta resultados de CWE-Bench (Pass@1, 100 tareas públicas, tabla fechada a 16 de diciembre de 2026). Se transcriben los valores reportados, incluida la comparativa con el modelo base y con el resto de la clasificación:

| Rank | Modelo | Harness | Pass@1 |
|---:|---|---|---:|
| 18 | Grok 4.7 | opencode | 55,5 % |
| 18 | Amazon Ergo 1.0 | opencode | 55,5 % |
| 19 | Hy4 Preview | opencode | 52,0 % |
| 20 | GLM-5.4 | opencode | 49,8 % |
| 21 | **defender-1.1-26b** | opencode | **49,5 %** |
| 22 | GPT-5.6 Cyber | Codex | 49,0 % |
| 23 | MiniMax-M3.1-Flash (max) | Claude Code | 47,8 % |
| 24 | Mistral Large 4 | opencode | 46,3 % |
| 25 | Qwen3.8-Max (0902) | opencode | 45,0 % |
| — | Inkling-26B (base) | opencode | 38,0 % |

| Evaluación | Resultado |
|---|---:|
| Inkling-26B antes del post-entrenamiento | 38 % |
| defender-1.1-26b | 49,5 % |

No se dispone de resultados de otros benchmarks habituales (MMLU, HumanEval, GSM8K, etc.) en la información proporcionada. La propia model card advierte de que estas puntuaciones son reportadas por el autor y no están verificadas ni reproducidas de forma independiente, y que no se han especificado la versión exacta de CWE-Bench, el split de evaluación, la metodología de puntuación, la configuración de inferencia, el número de muestras evaluadas ni la configuración de prompting y uso de herramientas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. La información de Hugging Face advierte explícitamente de que el recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos; el repositorio ocupa 39,7 GB. Con el tamaño declarado de 26.000 millones de parámetros y cuantización de 8 bits, se situaría en el orden de decenas de GB de VRAM, pero esta cifra no debe considerarse un dato confirmado.
- GPU recomendadas: no disponible. El fabricante no publica requisitos de despliegue.
- Encaje en GPU de consumo: no confirmado; con 39,7 GB de repositorio no cabría en GPU de consumo convencionales sin cuantización adicional o descarga en offload.
- Opciones de despliegue: no disponible. El formato safetensors con cuantización modelopt no viene acompañado de guías para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CWE-Bench (Pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| defender-1.1-26b | 26.000 millones (reportado) | no disponible | 49,5 % (opencode) | no disponible | Hugging Face (safetensors, 8 bits) |
| Inkling-26B (base) | 26.000 millones (reportado) | no disponible | 38,0 % (opencode) | no disponible | no disponible |
| GPT-5.6 Cyber | no disponible | no disponible | 49,0 % (Codex) | no disponible | aparición en la clasificación CWE-Bench; no se detalla |
| GLM-5.4 | no disponible | no disponible | 49,8 % (opencode) | no disponible | aparición en la clasificación CWE-Bench; no se detalla |
| Mistral Large 4 | no disponible | no disponible | 46,3 % (opencode) | no disponible | aparición en la clasificación CWE-Bench; no se detalla |

La comparación se limita a los datos de la clasificación CWE-Bench transcrita en la model card; el resto de campos no están disponibles en la información proporcionada. Conviene señalar que los modelos comparados se evalúan con harness distintos (opencode, Codex, Claude Code), por lo que la comparación de puntuaciones no es estrictamente homogénea.

## Limitaciones y advertencias

- El modelo puede no identificar determinadas vulnerabilidades, y puede generar evaluaciones de seguridad incorrectas o incompletas, incluyendo falsos positivos y falsos negativos.
- El rendimiento varía según el lenguaje de programación y la categoría de vulnerabilidad; no se documenta el desglose.
- El rendimiento en benchmark puede no trasladarse a efectividad real en seguridad.
- Se exige validación independiente antes del despliegue en entornos críticos de seguridad.
- La licencia no está disponible en la ficha de Hugging Face, por lo que no puede confirmarse el uso comercial ni las condiciones de redistribución.
- Los idiomas soportados no están declarados.
- No se documentan la arquitectura interna, la longitud de contexto, la metodología de evaluación, la configuración de inferencia ni el número de muestras; la reproducibilidad de los resultados no es verificable.
- El recuento de parámetros no está verificado y el tamaño de pesos no debe inferirse a partir de él.
- Riesgo de sesgos y de alucinación: no documentado por el autor; aplica la advertencia general de evaluaciones incorrectas.
- La model card restringe su uso previsto a ciberseguridad defensiva e ingeniería de software segura, y recomienda aplicar salvaguardas al evaluar vulnerabilidades en software y sistemas de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/blackboxai-org/BLACKBOX-CWEBench-inkling-26B
- No se han encontrado en la información proporcionada otros enlaces (paper, blog, repositorio de código, demo o documentación de la evaluación).
