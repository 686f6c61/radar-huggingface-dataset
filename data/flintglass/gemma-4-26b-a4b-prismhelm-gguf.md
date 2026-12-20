# flintglass/Gemma-4-26B-A4B-PrismHelm-GGUF

## Resumen

Gemma-4-26B-A4B-PrismHelm-GGUF es una compilacion GGUF en cuantizacion Q4_K_M del ajuste PrismHelm, desarrollado por el usuario flintglass sobre el modelo base google/gemma-4-26b-a4b-it. Se trata de un modelo especializado en la generacion de charts de Helm v3 para Kubernetes, con enfasis en validacion mediante `helm lint --strict` y renderizado en multiples entornos. El modelo emplea una arquitectura MoE de 26.000 millones de parametros totales con 4.000 millones activos, segun la nomenclatura A4B del identificador.

La relevancia de esta ficha radica en que el ajuste transforma un modelo de proposito general con un rendimiento casi nulo en la tarea (6,60 % de tasa de exito en el benchmark del autor) en un especialista con un 83,60 % de tasa de exito en la generacion de charts que pasan las tres validaciones. El formato GGUF permite su despliegue en llama.cpp y Ollama, mientras que los metadatos del repositorio indican compatibilidad con endpoints.

El repositorio ocupa 16,8 GB y fue creado el 20 de diciembre de 2026. La licencia declarada es Apache-2.0 y el unico idioma soportado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) segun la nomenclatura A4B; detalles de capas no disponibles |
| Parametros totales | 25.233.142.046 (~25,2 B) |
| Parametros activos | ~4 B (segun nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | google/gemma-4-26b-a4b-it |
| Dataset de ajuste | flintglass/PrismHelm-Hard-Corpus |
| Tamano del repositorio | 16,8 GB |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26b-a4b-it, un transformer con arquitectura de mezcla de expertos (MoE) de unos 25,2 mil millones de parametros totales y aproximadamente 4 mil millones activos por token. No se dispone de informacion detallada sobre el numero de capas, dimensiones del modelo, mecanismo de atencion ni funcion de activacion del modelo base en la informacion proporcionada.

El ajuste se realizo sobre el corpus sintetico flintglass/PrismHelm-Hard-Corpus, compuesto por charts de aplicaciones Kubernetes de Helm v3 autocontenidos, verificados con `helm lint --strict` y con `helm template` en tres entornos (por defecto, staging visible y produccion oculta). El autor indica que el mejor checkpoint se selecciono estrictamente sobre validacion (n=300, epoca 1). No se especifica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO. La etiqueta `execution-verified` sugiere que la verificacion de ejecucion se uso como criterio de calidad del corpus.

## Capacidades

- Generacion de charts de Helm v3 para aplicaciones Kubernetes, con manifiestos de plantillas, values.yaml y estructura de chart completa.
- Validacion implicita de sintaxis y semantica de Helm, orientada a superar `helm lint --strict`.
- Renderizado correcto en multiples entornos mediante `helm template` con distintos conjuntos de overrides.
- Higiene de seguridad de Kubernetes (etiqueta K8s Security en el benchmark del autor).
- Generacion de texto conversacional en ingles (etiqueta `conversational`).
- Compatibilidad con llama.cpp y Ollama para inferencia local.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion automatizada de charts de Helm en pipelines de CI/CD: el modelo produce charts completos que se validan con `helm lint --strict` antes de fusionar, reduciendo el trabajo manual de escribir plantillas YAML y values.yaml.
- Scaffolding de aplicaciones Kubernetes: a partir de una descripcion de la aplicacion, generar la estructura inicial del chart (Chart.yaml, values.yaml, templates/deployment.yaml, service.yaml, ingress.yaml) que el equipo revisa y ajusta.
- Revision de charts existentes: dado un chart, pedir al modelo la generacion de una version corregida que pase las validaciones de lint y renderizado en varios entornos.
- Estandarizacion de configuraciones entre entornos: generar values de staging y produccion con overrides coherentes, aprovechando que el modelo fue entrenado con renderizado en tres entornos.
- Formacion y documentacion interna: generar ejemplos de charts comentados para guiar a desarrolladores menos familiarizados con Helm v3 y las practicas de seguridad de Kubernetes.
- Migracion de manifiestos YAML sueltos a charts parametrizados: convertir deployments y services existentes en plantillas con values reutilizables.
- Generacion de configuraciones con requisitos de seguridad: aprovechar la evaluacion de higiene de seguridad de Kubernetes para producir charts con contextos de seguridad, limites de recursos y politicas basicas.

## Benchmarks y rendimiento

El autor publica resultados en el benchmark oficial CNCF Helm v3.16.4 (`hard_test`, n=500, 1.500 renderizados en vivo), evaluado con `helm lint --strict` y `helm template` en tres entornos:

| Modelo | All-3-Env Helm Pass@1 | helm lint --strict | 3-Env Render | K8s Security | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismHelm (Ep 1) | 83,60 % | 97,6 % | 97,0 % | 96,6 % | 990,2 |
| google/gemma-4-26b-a4b-it (zero-shot) | 6,60 % | 9,0 % | 9,0 % | 9,0 % | 1.748,3 |
| Qwen3.6-35B-A3B (zero-shot) | 57,80 % | 88,2 % | 87,0 % | 85,2 % | 1.752,5 |
| DeepSeek-V3.2 (zero-shot) | 49,20 % | 65,6 % | 62,4 % | 62,0 % | 2.138,4 |
| GPT-OSS-120B (zero-shot) | 39,00 % | 44,8 % | 44,6 % | 44,0 % | 2.544,8 |
| Gemma-4-31B-IT (zero-shot) | 16,60 % | 28,2 % | 26,8 % | 26,6 % | 1.622,6 |
| Qwen3.8-27B (zero-shot) | 15,40 % | 35,6 % | 34,4 % | 33,8 % | 2.397,4 |

Segun el autor, la ganancia neta frente al modelo base identico es de +77,00 puntos (6,60 % a 83,60 %) y la eficiencia de tokens mejora un 43,4 % (de 1.748,3 a 990,2 tokens de media). No se han publicado resultados en benchmarks generales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF Q4_K_M ocupa 16,8 GB, por lo que se requiere al menos 16-18 GB de VRAM para cargar los pesos completos en GPU; con offloading parcial a CPU puede ejecutarse con menos VRAM.
- GPU recomendadas: A100 (40/80 GB), H100, RTX 4090 (24 GB) y RTX 3090 (24 GB) permiten cargar el modelo completo en Q4_K_M; GPUs con 16 GB (por ejemplo RTX 4080) pueden requerir offloading parcial.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 con 24 GB, y con limitaciones en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismHelm-GGUF:Q4_K_M`), y servidores compatibles con endpoints segun las etiquetas del repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Helm Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismHelm-GGUF | ~25,2 B totales, ~4 B activos (MoE) | no disponible | 83,60 % (benchmark del autor) | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-26b-a4b-it | ~25,2 B totales, ~4 B activos (MoE) | no disponible | 6,60 % (zero-shot, benchmark del autor) | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B | ~35 B totales, ~3 B activos (MoE) | no disponible | 57,80 % (zero-shot, benchmark del autor) | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 49,20 % (zero-shot, benchmark del autor) | no disponible | no disponible |

La comparativa se limita a los datos publicados por el autor en su benchmark de Helm. No se dispone de informacion sobre el contexto, la licencia o la disponibilidad de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste se realizo exclusivamente sobre charts sinteticos autocontenidos; repositorios de Helm reales en produccion pueden incluir subcharts, CRDs y controladores de admision especificos del cluster que el modelo no ha visto.
- El unico idioma soportado es el ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- No hay informacion sobre la longitud de contexto del modelo base ni del ajuste, lo que limita la planificacion de tareas con charts muy extensos.
- Los benchmarks publicados son autoinformados por el autor y se evaluan sobre un corpus sintetico propio; no hay validacion independiente.
- Riesgo de alucinacion en APIs de Kubernetes o campos de Helm no presentes en el corpus de entrenamiento.
- Sesgos conocidos: no disponibles.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base google/gemma-4-26b-a4b-it tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismHelm-GGUF
- Modelo ajustado original: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismHelm
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismHelm-Hard-Corpus
- Modelo base: google/gemma-4-26b-a4b-it (referenciado en la model card; URL no proporcionada)
