# flintglass/Gemma-4-26B-A4B-PrismHelm

## Resumen

Gemma-4-26B-A4B-PrismHelm es un adaptador PEFT LoRA publicado por el usuario flintglass sobre el modelo base `google/gemma-4-26b-a4b-it`. Su especialidad es la generacion de charts de Helm v3 para Kubernetes: convierte al modelo base, que apenas acierta un 6,6 % de charts validos en tres entornos, en un especialista que alcanza el 83,6 % segun el benchmark declarado por el autor. El adaptador se distribuye bajo licencia Apache-2.0 y esta entrenado sobre el corpus sintetico `flintglass/PrismHelm-Hard-Corpus`.

El modelo base es un Mixture of Experts de 26.000 millones de parametros totales con 4.000 millones activos por token, lo que permite inferencia con un coste computacional cercano al de un modelo de 4B pese a la capacidad del modelo completo. El adaptador anade conocimiento especifico de Helm (plantillas Go, values.yaml, lint estricto, renderizado multi-entorno y buenas practicas de seguridad de Kubernetes) sin modificar la arquitectura subyacente.

Es relevante ahora porque demuestra que un LoRA de bajo rango puede cerrar una brecha de casi 80 puntos porcentuales en una tarea DevOps altamente estructurada y verificable mediante ejecucion real (`helm lint --strict` y `helm template`), algo que los modelos frontera en modo zero-shot no consiguen. El autor indica que el adaptador esta disponible tambien en formato GGUF para Ollama, llama.cpp y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (modelo base Gemma-4-26B-A4B); adaptador PEFT LoRA |
| Parametros totales | 26B (modelo base) |
| Parametros activos | 4B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el adaptador; el autor referencia una version GGUF separada |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); GGUF en el repositorio hermano |
| Modelo base | google/gemma-4-26b-a4b-it |
| Dataset de entrenamiento | flintglass/PrismHelm-Hard-Corpus |
| Tamano del repositorio | 0.1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado sobre `google/gemma-4-26b-a4b-it`, un Mixture of Experts con 26.000 millones de parametros totales y 4.000 millones activos. El adaptador no cambia la arquitectura: se aplica sobre los pesos del modelo base y se carga con las librerias estandar de PEFT. Al ser un LoRA, el repositorio pesa solo 0,1 GB y requiere descargar el modelo base completo para la inferencia.

El entrenamiento se realizo sobre `flintglass/PrismHelm-Hard-Corpus`, un corpus sintetico de charts de Helm v3 autocontenidos, verificado mediante `helm lint --strict` y `helm template` en tres entornos (por defecto, staging visible y produccion oculta). El autor declara que el mejor checkpoint se selecciono estrictamente sobre el conjunto de validacion (`n=300`, epoca 1). El proceso de entrenamiento se denomina "execution-verified": las muestras se filtran por ejecucion real de Helm, no por juicio humano ni por un modelo evaluador. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de charts de Helm v3 completos y multi-archivo (Chart.yaml, values.yaml, templates, helpers).
- Cumplimiento de `helm lint --strict` en el 97,6 % de los casos evaluados.
- Renderizado correcto de plantillas en tres entornos distintos (por defecto, staging con overrides visibles y produccion con overrides ocultos) en el 97,0 % de los casos.
- Buenas practicas de seguridad de Kubernetes (securityContext, recursos, probes, politicas de red) en el 96,6 % de los casos.
- Reduccion del consumo medio de tokens: 990,2 frente a 1.748,3 del modelo base, un 43,4 % menos.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles (`language: en`).
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de charts de Helm para aplicaciones internas: el modelo produce el conjunto de ficheros (Chart.yaml, values.yaml, templates) listo para pasar `helm lint --strict`, lo que reduce el tiempo de creacion de un chart desde horas de trabajo manual hasta una sola generacion.
- Migracion de manifiestos YAML sueltos a charts parametrizados: a partir de un Deployment, Service e Ingress existentes, el modelo puede envolverlos en un chart con values.yaml y plantillas Go correctamente escapadas.
- Revision automatica en pull requests de charts: integrar el modelo en un pipeline de CI que valide charts modificados, compare el renderizado en tres entornos y detecte regresiones de seguridad o de valores por defecto.
- Estandarizacion de buenas practicas de seguridad de Kubernetes: el modelo aplica securityContext, limites de recursos, probes y politicas de red de forma consistente en el 96,6 % de los charts evaluados.
- Generacion de charts para entornos multiples (desarrollo, staging, produccion): el modelo maneja overrides de values por entorno y valida el renderizado en los tres, lo que evita errores tipicos de valores hardcodeados.
- Asistente de plataforma para equipos DevOps: desplegado como servicio interno, el modelo responde consultas sobre estructura de charts, nombres de campos de la API de Kubernetes y convenciones de Helm v3, con un consumo medio de 990 tokens por respuesta.
- Onboarding de desarrolladores en Helm: el modelo genera ejemplos de charts comentados y funcionales que sirven como plantilla de referencia para equipos que se inician en Kubernetes.

## Benchmarks y rendimiento

El autor publica resultados sobre el benchmark `hard_test` (`n=500`, 1.500 renderizados reales) evaluado con el binario oficial `helm v3.16.4`. La metrica principal es el porcentaje de charts que pasan las tres validaciones simultaneamente (lint estricto, renderizado en tres entornos y seguridad de Kubernetes).

| Modelo | Pass@1 en 3 entornos | `helm lint --strict` | Renderizado 3 entornos | Seguridad K8s | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismHelm (Ep 1) | 83,60 % | 97,6 % | 97,0 % | 96,6 % | 990,2 |
| google/gemma-4-26b-a4b-it (zero-shot) | 6,60 % | 9,0 % | 9,0 % | 9,0 % | 1.748,3 |
| Qwen3.6-35B-A3B (zero-shot) | 57,80 % | 88,2 % | 87,0 % | 85,2 % | 1.752,5 |
| DeepSeek-V3.2 (zero-shot) | 49,20 % | 65,6 % | 62,4 % | 62,0 % | 2.138,4 |
| GPT-OSS-120B (zero-shot) | 39,00 % | 44,8 % | 44,6 % | 44,0 % | 2.544,8 |
| Gemma-4-31B-IT (zero-shot) | 16,60 % | 28,2 % | 26,8 % | 26,6 % | 1.622,6 |
| Qwen3.8-27B (zero-shot) | 15,40 % | 35,6 % | 34,4 % | 33,8 % | 2.397,4 |

La mejora neta frente al modelo base identico es de +77,00 puntos porcentuales (6,60 % a 83,60 %), con una reduccion del 43,4 % en tokens generados.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en si ocupa muy poco (0,1 GB en disco), pero la inferencia requiere cargar el modelo base de 26B. Con cuantizacion de 4 bits se estiman aproximadamente 14-16 GB de VRAM; con 8 bits, unos 26-28 GB; en bf16 completo, alrededor de 52 GB. Al ser un MoE con 4B activos, el throughput es mayor que el de un modelo denso de 26B.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para bf16; RTX 4090 (24 GB) o RTX A6000 (48 GB) para cuantizacion de 4 u 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizacion de 4 bits del modelo base, o en RTX 3090 (24 GB) en las mismas condiciones.
- Opciones de despliegue: vLLM y TGI para el modelo base con el adaptador LoRA cargado; llama.cpp, Ollama y LM Studio mediante el repositorio GGUF `flintglass/Gemma-4-26B-A4B-PrismHelm-GGUF`; transformers con PEFT para pruebas.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 Helm 3 entornos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismHelm | 26B (4B activos) + LoRA | no disponible | 83,60 % | apache-2.0 | Hugging Face (adaptador y GGUF) |
| google/gemma-4-26b-a4b-it | 26B (4B activos) | no disponible | 6,60 % | no disponible | Hugging Face |
| Qwen3.6-35B-A3B | 35B (3B activos) | no disponible | 57,80 % | no disponible | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 49,20 % | no disponible | Hugging Face |

La comparativa se limita a la tarea de generacion de charts de Helm, unica metrica publicada. Frente a modelos frontera genericos en modo zero-shot, el especialista LoRA supera en mas de 25 puntos al mejor de ellos (Qwen3.6-35B-A3B) y en mas de 77 puntos a su propio modelo base. No se dispone de datos comparativos en otras tareas (codigo general, razonamiento, matematicas) porque el adaptador esta especializado exclusivamente en Helm.

## Limitaciones y advertencias

- Entrenamiento y evaluacion sobre corpus sintetico: los charts de produccion reales pueden incluir subcharts, CRDs y controladores de admision especificos del cluster que el modelo no ha visto durante el entrenamiento.
- Idioma: el modelo esta etiquetado solo en ingles (`language: en`); no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto: no disponible en la informacion proporcionada, por lo que no se puede asegurar el manejo de charts muy grandes o de conversaciones multi-turno extensas.
- Riesgo de alucinacion: aunque el entrenamiento es "execution-verified", el modelo puede generar campos de la API de Kubernetes inexistentes o valores de Helm mal escapados en casos fuera de distribucion.
- Licencia: el adaptador es Apache-2.0, pero el uso comercial del modelo base `google/gemma-4-26b-a4b-it` depende de los terminos de Google, que no se detallan en la informacion proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia externa de validacion independiente del benchmark declarado por el autor.
- El adaptador no es autonomo: requiere cargar el modelo base completo, con el coste de VRAM y almacenamiento que ello implica.
- No se han publicado datos sobre sesgos, evaluaciones de seguridad ni comportamiento en dominios distintos a Helm y Kubernetes.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismHelm
- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismHelm-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismHelm-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
