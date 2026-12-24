# abdulhafis/dagbani-gpt-registry

## Resumen

DagbaniGPT model registry es un repositorio de Hugging Face mantenido por el usuario abdulhafis que actúa como tabla comparativa de los distintos entrenamientos publicados del proyecto DagbaniGPT, una familia de modelos de lenguaje en dagbani. No contiene pesos de un modelo concreto, sino los metadatos y la comparativa de rendimiento de cada versión publicada en su propio repositorio versionado (por ejemplo, `abdulhafis/dagbani-gpt` y `abdulhafis/dagbani-gpt-ladder-r2-v1`).

El problema que resuelve es la gestión del ciclo de entrenamiento: cada ejecución se publica en un repo independiente y este registro centraliza las métricas (perplejidad y bits/token en validación y fuera de dominio), el número de parámetros y el enlace al repo correspondiente, además de un fichero `models.json` legible por máquina. La versión marcada como "mejor hasta ahora" se actualiza solo mediante una publicación explícita (`--set-best`) que supere a todas las versiones registradas, de modo que el siguiente entrenamiento puede partir del ganador.

Su relevancia es acotada: se trata de un artefacto de infraestructura de investigación para un modelo de 41.755.136 parámetros orientado a un idioma de bajos recursos, sin información pública sobre licencia, idiomas soportados ni arquitectura detallada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el registro no describe la arquitectura; los modelos registrados tienen 41.755.136 parámetros) |
| Parametros totales | 41.755.136 (en las versiones registradas `v1-kaggle` y `ladder-r2-v1`) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible en los metadatos del registro; la etiqueta del repositorio es `dagbani` |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio de registro contiene `models.json`; los pesos residen en los repos versionados) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura de los modelos registrados. Los metadatos indican que cada ejecución de entrenamiento se publica en un repositorio propio de Hugging Face con versionado, y que este registro recoge la comparativa entre versiones. Las dos versiones listadas comparten exactamente el mismo recuento de parámetros (41.755.136), lo que sugiere una configuración de modelo común con distintas ejecuciones o fases de entrenamiento.

Las métricas registradas incluyen perplejidad y bits/token en el conjunto de validación (held-out) y fuera de dominio (OOD), con la indicación de que valores más bajos de bits/token y perplejidad son mejores y que la columna OOD es la relevante para la generalización real. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

| Tag | Held-out PPL | Held-out bits/tok | OOD PPL | OOD bits/tok | Params |
|---|---:|---:|---:|---:|---:|
| v1-kaggle | 40,76 | 5,3492 | n/a | n/a | 41.755.136 |
| ladder-r2-v1 | 82,45 | 6,3655 | 120,89 | 6,9176 | 41.755.136 |

## Capacidades

- El repositorio es un registro de modelos, no un modelo desplegable; no ofrece por sí mismo capacidades de generación.
- Los modelos registrados son modelos de lenguaje de 41,7 millones de parámetros entrenados para dagbani, según las etiquetas `dagbani` y `language-model`.
- Seguimiento de versiones de entrenamiento con métricas de perplejidad y bits/token (held-out y OOD).
- Selección automática del "mejor hasta ahora" mediante publicación explícita con `--set-best`, condicionada a superar a todas las versiones registradas.
- Exportación de metadatos en formato legible por máquina (`models.json`) para automatizar la selección de modelo base.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Selección de modelo base para nuevos entrenamientos: consultar `models.json` del registro, comparar las métricas held-out y OOD de cada versión y apuntar el siguiente pipeline de entrenamiento al ganador, evitando búsquedas manuales entre repos.
- Trazabilidad experimental: cada ejecución queda asociada a un repo versionado y a sus métricas, lo que permite reproducir qué configuración produjo cada resultado.
- Monitorización de generalización fuera de dominio: usar la columna OOD (perplejidad 120,89 y 6,9176 bits/token en `ladder-r2-v1`) como criterio de decisión frente a la perplejidad held-out, que puede sobreestimar la calidad real.
- Integración en CI/CD de investigación: un script puede leer `models.json` y bloquear la promoción de un checkpoint si no mejora el "mejor hasta ahora" registrado.
- Comparación de fases de entrenamiento: contrastar `v1-kaggle` (40,76 PPL held-out) con `ladder-r2-v1` (82,45 PPL held-out, 120,89 PPL OOD) para diagnosticar degradación o sobreajuste entre configuraciones.
- Documentación de resultados para publicación: la tabla del registro sirve como anexo reproducible de métricas por versión en informes o artículos sobre modelos para idiomas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas registradas son las de perplejidad y bits/token de la tabla de versiones:

| Tag | Held-out PPL | Held-out bits/tok | OOD PPL | OOD bits/tok |
|---|---:|---:|---:|---:|
| v1-kaggle | 40,76 | 5,3492 | n/a | n/a |
| ladder-r2-v1 | 82,45 | 6,3655 | 120,89 | 6,9176 |

No hay datos de MMLU, HumanEval, GSM8K ni de comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de tamaño, los modelos registrados tienen 41.755.136 parámetros; en fp16 serían unos 83,5 MB solo de pesos, y en int8 unos 41,8 MB, pero no se confirma el formato ni la cuantización disponibles.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el recuento de parámetros, cabría en cualquier GPU de consumo moderna, pero no hay confirmación oficial.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama, TGI ni formatos GGUF).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables de la misma categoría con datos de parámetros, contexto, rendimiento y licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DagbaniGPT (v1-kaggle) | 41.755.136 | No disponible | PPL held-out 40,76 | No disponible | Repo Hugging Face versionado |
| DagbaniGPT (ladder-r2-v1) | 41.755.136 | No disponible | PPL held-out 82,45; OOD 120,89 | No disponible | Repo Hugging Face versionado |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Este repositorio es un registro, no un modelo: no contiene pesos desplegables ni una API de inferencia.
- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin consultar los repos versionados.
- Idiomas soportados no especificados en los metadatos; la única referencia es la etiqueta `dagbani`.
- No se documentan arquitectura, contexto, datos de entrenamiento ni proceso de alineación, lo que impide evaluar el modelo con rigor.
- La versión `v1-kaggle` no tiene métricas OOD registradas ("n/a"), de modo que no es posible comparar su generalización fuera de dominio.
- La perplejidad held-out de `v1-kaggle` (40,76) es menor que la de `ladder-r2-v1` (82,45), pero `v1-kaggle` carece de dato OOD; la comparación entre versiones no es homogénea.
- El repositorio se actualizó por última vez el 16 de diciembre de 2026 y tiene 0 descargas y 0 likes, sin evidencia pública de uso en producción.
- Riesgo de alucinación, sesgos y comportamiento multilingüe: no evaluados en la información disponible.
- El registro usa un puntero "best so far" que depende de una publicación explícita (`--set-best`); si se omite, el puntero puede no reflejar la mejor versión real.

## Enlaces

- Repositorio del registro: https://huggingface.co/abdulhafis/dagbani-gpt-registry
- Versión `abdulhafis/dagbani-gpt` (best so far): https://huggingface.co/abdulhafis/dagbani-gpt
- Versión `abdulhafis/dagbani-gpt-ladder-r2-v1`: https://huggingface.co/abdulhafis/dagbani-gpt-ladder-r2-v1
- Datos legibles por máquina: `models.json` en el repositorio del registro.
