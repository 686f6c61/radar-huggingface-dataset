# flintglass/Gemma-4-E4B-PrismHelm-GGUF

## Resumen

Gemma-4-E4B-PrismHelm-GGUF es un ajuste fino (fine-tune) del modelo google/gemma-4-e4b-it, especializado en la generacion y validacion de charts de Helm v3 para Kubernetes. Lo desarrolla el usuario flintglass y se distribuye en formato GGUF cuantizado Q4_K_M (4,94 GB), listo para ejecutarse con llama.cpp u Ollama. El modelo tiene 7.463.013.674 parametros totales segun los metadatos del Hub y una arquitectura de tipo "Effective Dense" de 4,5B, heredada del modelo base.

El problema que resuelve es muy concreto: los modelos generalistas, incluso los de frontera, fallan de forma sistematica al generar charts de Helm que superen `helm lint --strict` y rendericen correctamente en multiples entornos. Segun la model card, el modelo base sin ajuste obtiene un 0,60 % de tasa de exito en la prueba de tres entornos, mientras que este ajuste alcanza el 83,00 %, superando a modelos de frontera como Qwen3.6-35B-A3B (57,80 %) o DeepSeek-V3.2 (49,20 %) en esa tarea especifica.

Es relevante ahora porque demuestra que un ajuste fino de 4,5B parametros sobre un corpus sintetico verificado con el binario oficial de Helm puede superar a modelos mucho mayores en una tarea de DevOps acotada, con una reduccion del 41,7 % en tokens generados respecto al modelo base. La licencia es Apache-2.0 y el modelo esta etiquetado como compatible con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso efectivo (heredada de google/gemma-4-e4b-it) |
| Parametros totales | 7.463.013.674 (metadatos del Hub); 4,5B efectivos segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras variantes no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |
| Modelo base | google/gemma-4-e4b-it |
| Dataset de ajuste | flintglass/PrismHelm-Hard-Corpus |
| Tamano del repositorio | 5,3 GB |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-e4b-it, un transformer denso de 4,5B parametros efectivos, y se ajusta sobre el corpus flintglass/PrismHelm-Hard-Corpus, un conjunto de charts de Helm v3 sinteticos y autocontenidos, verificado con `helm lint --strict` y con renderizado en tres entornos (`helm template` en configuracion por defecto, staging visible y overrides de produccion ocultos). La model card indica que el checkpoint se selecciono estrictamente por rendimiento en validacion (n=300, epoca 2), y que el entrenamiento y la evaluacion se realizaron sobre datos sinteticos.

La innovacion tecnica principal no es arquitectonica, sino de datos y verificacion: el ajuste se guia por ejecucion real del binario oficial de Helm v3.16.4, de modo que el modelo aprende a producir charts que pasan lint y renderizan en los tres entornos. La model card etiqueta el resultado como "execution-verified". No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de charts de Helm v3 para aplicaciones Kubernetes, con enfasis en charts autocontenidos.
- Validacion implicita: el modelo esta ajustado para que las plantillas superen `helm lint --strict` y `helm template` en tres entornos.
- Higiene de seguridad de Kubernetes (96,2 % en la metrica "K8s Security" del benchmark).
- Generacion de texto conversacional (etiqueta `conversational`).
- Compatibilidad con llama.cpp y Ollama, y con endpoints compatibles.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Modo de razonamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de charts de Helm en pipelines de CI/CD: el modelo puede producir plantillas de Deployment, Service, ConfigMap e Ingress que pasan `helm lint --strict`, integrandose en un paso de validacion previo al despliegue. Su tasa de exito del 83 % en tres entornos reduce el numero de iteraciones manuales.
- Revision automatizada de charts existentes: dado un chart, el modelo puede proponer correcciones de plantillas, values.yaml y anotaciones de seguridad, aprovechando su entrenamiento con `helm lint` y renderizado en tres entornos.
- Asistente de plataforma para equipos de DevOps: integrado en un chat interno, responde consultas sobre estructura de charts, valores por defecto y overrides de produccion, con un consumo medio de 987 tokens por respuesta.
- Migracion de manifiestos YAML a charts parametrizados: el modelo puede convertir despliegues sueltos en charts con values separados por entorno, un caso frecuente en adopcion de GitOps.
- Endurecimiento de seguridad en Kubernetes: genera contextos de seguridad (securityContext, networkPolicy, resource limits) alineados con las practicas que el benchmark mide en la metrica K8s Security.
- Despliegue local en estaciones de trabajo: al ser un GGUF Q4_K_M de 4,94 GB, puede ejecutarse con Ollama en un portatil con GPU consumer para asistir a desarrolladores sin acceso a un cluster de inferencia.
- Evaluacion comparativa de charts generados por distintos modelos: el modelo sirve como referencia de linea base especializada frente a modelos de frontera en tareas de Helm.

## Benchmarks y rendimiento

Benchmark oficial CNCF Helm v3.16.4 sobre `hard_test` (n=500, 1.500 renders en vivo), con `helm lint --strict` y renderizado en tres entornos:

| Modelo | Pass@1 en 3 entornos | `helm lint --strict` | Render 3 entornos | Seguridad K8s | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismHelm (Ep 2) | 83,00 % | 96,8 % | 97,0 % | 96,2 % | 987,1 |
| google/gemma-4-e4b-it (zero-shot) | 0,60 % | 3,4 % | 2,4 % | 1,6 % | 1692,7 |
| Qwen3.6-35B-A3B (zero-shot) | 57,80 % | 88,2 % | 87,0 % | 85,2 % | 1752,5 |
| DeepSeek-V3.2 (zero-shot) | 49,20 % | 65,6 % | 62,4 % | 62,0 % | 2138,4 |
| GPT-OSS-120B (zero-shot) | 39,00 % | 44,8 % | 44,6 % | 44,0 % | 2544,8 |
| Gemma-4-31B-IT (zero-shot) | 16,60 % | 28,2 % | 26,8 % | 26,6 % | 1622,6 |
| Qwen3.8-27B (zero-shot) | 15,40 % | 35,6 % | 34,4 % | 33,8 % | 2397,4 |

- Ganancia neta frente al modelo base identico: de 0,60 % a 83,00 % (+82,40 puntos).
- Eficiencia de tokens frente al base: de 1692,7 a 987,1 (-41,7 %).
- Checkpoint seleccionado por validacion (n=300, epoca 2).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 a 6 GB con cuantizacion Q4_K_M (archivo de 4,94 GB mas overhead de contexto).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM; cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores; en 6 GB puede requerir reducir el contexto.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismHelm-GGUF:Q4_K_M`), y servidores compatibles con endpoints. vLLM y TGI no estan confirmados para este GGUF en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Pass@1 Helm 3 entornos | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-E4B-PrismHelm-GGUF | 4,5B efectivos (7,46B en metadatos) | 83,00 % | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-e4b-it | 4,5B efectivos | 0,60 % | Apache-2.0 | Modelo base en Hugging Face |
| Qwen3.6-35B-A3B | 35B (MoE, A3B) | 57,80 % | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | 49,20 % | no disponible | no disponible |
| GPT-OSS-120B | 120B | 39,00 % | no disponible | no disponible |

La comparativa se limita a la tarea de Helm; en capacidades generales de razonamiento, codigo o conversacion, los modelos de frontera de la tabla son superiores por tamano, pero no hay datos de benchmarks generales para este ajuste en la informacion disponible.

## Limitaciones y advertencias

- Entrenado y evaluado sobre datos sinteticos: los repositorios de Helm reales pueden incluir subcharts, CRDs y admission controllers especificos de cluster que el modelo no ha visto.
- Solo ingles: no hay soporte multilingue declarado.
- Especializacion estrecha: fuera de tareas de Helm y Kubernetes, el comportamiento equivale al del modelo base google/gemma-4-e4b-it, con sus sesgos y limitaciones.
- Riesgo de alucinacion en nombres de campos, versiones de API de Kubernetes o valores por defecto inventados; conviene validar siempre con `helm lint` y `helm template` antes de aplicar.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base google/gemma-4-e4b-it puede tener terminos adicionales que deben revisarse.
- Longitud de contexto no documentada: no se garantiza el manejo de charts muy grandes o conversaciones largas.
- Repositorio con 25 descargas y 0 likes: sin validacion comunitaria extensa; el benchmark es autocontenido y no ha sido replicado de forma independiente.
- La metrica de 83 % implica que aproximadamente 1 de cada 6 charts generados no pasa la validacion completa en los tres entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismHelm-GGUF
- Modelo ajustado sin cuantizar: https://huggingface.co/flintglass/Gemma-4-E4B-PrismHelm
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismHelm-Hard-Corpus
- Modelo base: google/gemma-4-e4b-it (referencia en el Hub)
- Documentacion de Helm: https://helm.sh/docs/
