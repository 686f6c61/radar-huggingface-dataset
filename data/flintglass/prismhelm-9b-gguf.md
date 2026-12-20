# flintglass/PrismHelm-9B-GGUF

## Resumen

PrismHelm-9B-GGUF es la distribucion cuantizada en formato GGUF del modelo PrismHelm-9B, un ajuste fino de Qwen/Qwen3.5-9B especializado en la generacion y validacion de charts de Helm v3 para Kubernetes. Lo desarrolla el usuario flintglass y se publica bajo licencia Apache-2.0. El modelo resuelve un problema muy concreto: los modelos generalistas fallan de forma sistematica al producir manifiestos Helm que pasen `helm lint --strict` y rendericen correctamente en multiples entornos, mientras que este ajuste eleva la tasa de exito del 1,00% del modelo base al 83,40% en el benchmark propio del autor.

Se trata de un modelo denso de aproximadamente 8,95 mil millones de parametros, derivado de Qwen3.5-9B, con un unico archivo cuantizado Q4_K_M de 5,29 GB. Su relevancia actual radica en que demuestra que un ajuste fino pequeno y verificado por ejecucion real (no solo por coincidencia textual) puede superar a modelos frontera de 27B a 120B en una tarea tecnica acotada como es la generacion de charts Helm conformes a CNCF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de ~8,95B de parametros, y se ajusta sobre el dataset flintglass/PrismHelm-Hard-Corpus, tambien bajo Apache-2.0. El autor indica que el entrenamiento y la evaluacion se realizaron sobre charts de Helm v3 sinteticos y autocontenidos, verificados mediante `helm lint --strict` y `helm template` en tres entornos (default, staging visible y overrides de produccion ocultos). El checkpoint seleccionado (epoca 2) se eligio estrictamente sobre el conjunto de validacion (n=300).

La innovacion tecnica destacable es el enfoque de "execution-verified": la calidad no se mide por similitud de texto frente a una referencia, sino por la ejecucion real del binario oficial helm v3.16.4 sobre la salida generada. El benchmark hard_test (n=500, 1.500 renders en vivo) reporta ademas metricas de higiene de seguridad de Kubernetes y eficiencia de tokens (948,4 tokens de media frente a 1.762,2 del base, una reduccion del 46,2%). No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de charts de Helm v3 completos y autocontenidos para aplicaciones Kubernetes.
- Validacion implicita de conformidad con `helm lint --strict` y renderizado multi-entorno.
- Aplicacion de buenas practicas de seguridad de Kubernetes (higiene de seguridad evaluada en el benchmark).
- Reduccion del numero de tokens generados frente al modelo base, lo que implica salidas mas concisas y deterministas.
- Conversacion multi-turno (tag conversational en el Hub).
- Compatibilidad con endpoints y despliegue via Ollama (`ollama run hf.co/flintglass/PrismHelm-9B-GGUF:Q4_K_M`).
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Generacion de charts Helm en pipelines de CI/CD: el modelo produce `Chart.yaml`, `values.yaml` y plantillas que pasan `helm lint --strict` en la mayoria de casos, integrándose como paso previo al renderizado en pipelines de despliegue.
- Asistente de plataforma para equipos DevOps: responde consultas sobre estructura de charts, valores por defecto y overrides de entorno, con un 83,40% de exito en el benchmark del autor.
- Revision automatica de charts existentes: dado que aplica criterios de higiene de seguridad de Kubernetes (95,2% en el benchmark), puede usarse para senalar configuraciones inseguras en plantillas.
- Migracion de manifiestos YAML a charts parametrizados: el modelo genera plantillas con `values.yaml` y overrides de entorno, reduciendo el trabajo manual de parametrizacion.
- Formacion y documentacion interna: genera ejemplos de charts comentados y conformes a CNCF para guias de onboarding de equipos de plataforma.
- Prototipado rapido de aplicaciones cloud-native: permite obtener un chart funcional en segundos, con un coste de 948,4 tokens de media por generacion, adecuado para entornos de desarrollo.
- Agente de despliegue en entornos con restricciones de recursos: al caber en 5,29 GB en Q4_K_M, puede ejecutarse en nodos modestos o en local para tareas de generacion de manifiestos sin depender de APIs externas.

## Benchmarks y rendimiento

Benchmark oficial CNCF Helm v3.16.4 (`hard_test`, n=500, 1.500 renders en vivo), segun datos del autor:

| Modelo | All-3-Env Helm Pass@1 | `helm lint --strict` | 3-Env Render | K8s Security | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismHelm-9B (Trained, Ep 2) | 83,40% | 96,6% | 96,2% | 95,2% | 948,4 |
| Qwen/Qwen3.5-9B (Zero-Shot Base) | 1,00% | 3,8% | 3,6% | 3,0% | 1762,2 |
| Qwen3.6-35B-A3B (Frontier Zero-Shot) | 57,80% | 88,2% | 87,0% | 85,2% | 1752,5 |
| DeepSeek-V3.2 (Frontier Zero-Shot) | 49,20% | 65,6% | 62,4% | 62,0% | 2138,4 |
| GPT-OSS-120B (Frontier Zero-Shot) | 39,00% | 44,8% | 44,6% | 44,0% | 2544,8 |
| Gemma-4-31B-IT (Frontier Zero-Shot) | 16,60% | 28,2% | 26,8% | 26,6% | 1622,6 |
| Qwen3.8-27B (Frontier Zero-Shot) | 15,40% | 35,6% | 34,4% | 33,8% | 2397,4 |

Ganancia neta frente al modelo base identico: de 1,00% a 83,40% (+82,40 puntos). Eficiencia de tokens frente al base: de 1762,2 a 948,4 (-46,2%). Los resultados son del autor del modelo y no se han reproducido de forma independiente en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,3 GB para el archivo Q4_K_M, mas overhead de contexto (estimacion practica de 6-8 GB en funcion de la longitud de contexto configurada).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; cabe en RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070, RTX 4090, A100, H100.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM (Q4_K_M). En configuraciones de 6 GB puede requerir descarga parcial a CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/PrismHelm-9B-GGUF:Q4_K_M`), llama.cpp, y servidores compatibles con GGUF. No se indica soporte explicito de vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Helm Pass@1 (benchmark autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismHelm-9B-GGUF | ~8,95B (denso) | no disponible | 83,40% | Apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-9B (base) | ~8,95B (denso) | no disponible | 1,00% | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B | 35B (MoE) | no disponible | 57,80% | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 49,20% | no disponible | no disponible |

La comparativa se limita al benchmark del autor; no se dispone de datos independientes ni de otros modelos especializados en Helm para contrastar.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente sobre charts sinteticos y autocontenidos; los repositorios reales de produccion pueden incluir subcharts, CRDs y controladores de admision especificos de cluster no cubiertos por el entrenamiento.
- Los resultados de benchmark proceden del propio autor y no se han verificado de forma independiente.
- Idioma limitado al ingles; no se garantiza un rendimiento equivalente en castellano u otros idiomas.
- Longitud de contexto no disponible en la informacion proporcionada; conviene validar el comportamiento en charts muy grandes.
- Riesgo de alucinacion en APIs o campos de Helm poco frecuentes; se recomienda validar siempre con `helm lint --strict` en el pipeline.
- Sesgos conocidos: no disponibles.
- Licencia Apache-2.0, permisiva para uso comercial; no obstante, el modelo base Qwen/Qwen3.5-9B impone sus propios terminos que conviene revisar antes de su explotacion comercial.
- Solo se publica la cuantizacion Q4_K_M; no hay variantes de mayor o menor precision en el repositorio.

## Enlaces

- [Modelo en Hugging Face: flintglass/PrismHelm-9B-GGUF](https://huggingface.co/flintglass/PrismHelm-9B-GGUF)
- [Modelo base del ajuste: flintglass/PrismHelm-9B](https://huggingface.co/flintglass/PrismHelm-9B)
- [Dataset de entrenamiento: flintglass/PrismHelm-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismHelm-Hard-Corpus)
- [Modelo base original: Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
