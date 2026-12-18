# flintglass/PrismCFN-9B

## Resumen

PrismCFN-9B es un adaptador LoRA PEFT especializado en la generacion y validacion de plantillas de AWS CloudFormation. Lo desarrolla el usuario flintglass y parte del modelo base Qwen/Qwen3.5-9B, sobre el que se ha aplicado un ajuste fino supervisado con el corpus sintetico flintglass/PrismCFN-Hard-Corpus, distribuido bajo licencia Apache-2.0. El objetivo es cubrir una carencia concreta de los modelos generalistas: producir infraestructura como codigo (IaC) que pase el validador oficial cfn-lint de AWS Labs sin errores, con cableado correcto de intrínsecos y controles de seguridad aplicados.

La relevancia del modelo radica en sus resultados publicados sobre el conjunto hard_test (500 plantillas, cuatro dominios empresariales disjuntos): pasa del 7,20 % de All-Pass@1 del modelo base a un 100,00 %, mientras reduce el numero medio de tokens de salida de 1639,0 a 1181,5. El adaptador ocupa 0,2 GB en el repositorio, por lo que hereda las caracteristicas de arquitectura y contexto del modelo base Qwen3.5-9B, cuyos detalles completos no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT sobre Qwen/Qwen3.5-9B (transformer, detalles completos no disponibles) |
| Parametros totales | No disponible (adaptador de 0,2 GB; el modelo base Qwen3.5-9B tiene 9B segun su nombre) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; existe una version GGUF Q4_K_M en flintglass/PrismCFN-9B-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango cargado mediante la libreria peft sobre el modelo base Qwen/Qwen3.5-9B. No se publican en la informacion disponible el rango del adaptador, los modulos objetivo ni los hiperparametros de entrenamiento. El ajuste se realizo sobre el dataset flintglass/PrismCFN-Hard-Corpus, compuesto por plantillas sinteticas de AWS CloudFormation verificadas con la herramienta oficial AWS Labs cfn-lint v1.63.0, con dominios empresariales estrictamente disjuntos entre entrenamiento, validacion y test.

La innovacion tecnica destacable es el propio proceso de verificacion por ejecucion: las plantillas del corpus se validan con cfn-lint antes de entrar en el entrenamiento, lo que explica que el adaptador alcance un 100,00 % de plantillas validas en el conjunto de evaluacion. La model card indica que no se ha publicado informacion sobre RLHF, DPO ni otras tecnicas de alineacion adicionales. Tampoco se detalla la composicion exacta del dataset ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de plantillas de AWS CloudFormation validas segun cfn-lint v1.63.0, con un 100,00 % de exito en el conjunto hard_test publicado.
- Aplicacion de controles de seguridad de AWS (security hardening) en las plantillas generadas, con un 100,00 % en la evaluacion publicada.
- Cableado correcto de intrinsicos de CloudFormation (Ref, GetAtt, Sub, Join, etc.), con un 100,00 % en la evaluacion publicada.
- Especializacion en dominios empresariales de infraestructura como codigo (IaC), DevOps y SRE.
- Generacion de salidas mas concisas que el modelo base: 1181,5 tokens medios frente a 1639,0.
- Capacidades generales heredadas del modelo base Qwen3.5-9B (razonamiento, codigo, matematicas, tool calling, agentes), no detalladas en la informacion disponible para este adaptador.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.

## Casos de uso

- Generacion de plantillas de CloudFormation en pipelines de IaC: el modelo produce plantillas que pasan cfn-lint sin errores, por lo que puede integrarse como paso previo a la validacion en un pipeline de CI/CD y reducir los ciclos de correccion manual.
- Revision y endurecimiento de seguridad de plantillas existentes: dado su 100 % en la metrica de security hardening, es adecuado para auditar plantillas y proponer versiones con controles de seguridad aplicados antes de un despliegue en cuentas de produccion.
- Asistencia a equipos SRE en la creacion de stacks complejos: el cableado correcto de intrinsicos permite generar plantillas con dependencias entre recursos (VPC, subredes, roles IAM, buckets S3) sin errores de referencia.
- Migracion de infraestructura entre dominios empresariales: el entrenamiento con dominios disjuntos sugiere capacidad de generalizacion a stacks de distintos sectores, util para equipos que gestionan infraestructura heterogenea.
- Generacion de plantillas para entornos de desarrollo y pruebas: la reduccion del 27,9 % en tokens de salida abarata la generacion de infraestructura efimera en entornos no productivos.
- Formacion y documentacion interna: el modelo puede generar ejemplos de plantillas validas para guias internas de IaC, siempre que se revisen con cfn-lint y Change Sets antes de su publicacion.
- Despliegue local en estaciones de trabajo: gracias a la version GGUF Q4_K_M, puede ejecutarse con Ollama, llama.cpp o LM Studio para asistencia offline en la escritura de plantillas.

## Benchmarks y rendimiento

Resultados publicados en PrismCFN hard_test (n=500 plantillas, cuatro dominios empresariales disjuntos):

| Modelo | All-Pass@1 | Valid cfn-lint | Security | Wiring | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismCFN-9B (9B) | 100,00 % | 100,00 % | 100,00 % | 100,00 % | 1181,5 |
| DeepSeek-V3.2 (Frontier) | 49,60 % | 49,60 % | 92,40 % | 93,40 % | 1471,7 |
| Qwen3.6-35B-A3B (Frontier) | 33,40 % | 34,20 % | 77,80 % | 97,00 % | 1317,9 |
| Qwen3.8-27B (Frontier) | 26,20 % | 26,80 % | 91,40 % | 93,80 % | 1348,2 |
| Gemma-4-31B-IT (Frontier) | 21,20 % | 23,00 % | 81,40 % | 96,60 % | 1143,4 |
| GPT-OSS-120B (Frontier) | 11,60 % | 22,00 % | 57,20 % | 47,60 % | 1971,0 |
| Qwen/Qwen3.5-9B (Base) | 7,20 % | 11,00 % | 46,80 % | 76,20 % | 1639,0 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores proceden de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para el adaptador: el adaptador LoRA ocupa 0,2 GB; la inferencia requiere cargar el modelo base Qwen3.5-9B completo. Con cuantizacion de 4 bits, un modelo de 9B suele ocupar en torno a 5-6 GB de VRAM; en fp16, aproximadamente 18-20 GB (estimaciones orientativas, no publicadas en la informacion disponible).
- GPU recomendadas: para fp16, A100 40 GB, H100 o RTX 4090 24 GB; para cuantizacion 4 bits, RTX 4070 Ti 12 GB o superiores.
- Cabe en GPU de consumo: si, en GPUs con 8-12 GB o mas usando la version GGUF Q4_K_M.
- Opciones de despliegue: transformers + peft para el adaptador; Ollama, llama.cpp y LM Studio para la version GGUF; vLLM y TGI no estan confirmados para el adaptador en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCFN-9B | 9B (adaptador LoRA) | No disponible | 100,00 % | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | 7,20 % | Apache-2.0 (segun el modelo base) | Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 49,60 % | No disponible | No disponible |
| Qwen3.8-27B | 27B | No disponible | 26,20 % | No disponible | No disponible |

La comparativa se limita al benchmark especifico de CloudFormation publicado por el autor; no hay datos de benchmarks generales que permitan comparar capacidades fuera de este dominio.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: la model card advierte de que el corpus es sintetico, por lo que puede no cubrir patrones de infraestructura real no representados en el dataset.
- Validacion obligatoria antes de produccion: el autor recomienda validar siempre con cfn-lint y CloudFormation Change Sets antes de desplegar en cuentas de AWS reales.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede generar recursos, propiedades o valores de intrinsicos inexistentes; la validacion con cfn-lint es imprescindible.
- Idioma: solo ingles segun los metadatos; el rendimiento en castellano no esta evaluado.
- Contexto: la longitud de contexto no esta disponible en la informacion proporcionada, lo que impide garantizar el manejo de plantillas muy extensas.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B debe cumplir su propia licencia, no detallada en la informacion disponible.
- Resultados no verificados de forma independiente: las metricas del 100 % proceden del autor y se evaluan sobre un conjunto propio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion ni de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismCFN-9B
- Version GGUF Q4_K_M: https://huggingface.co/flintglass/PrismCFN-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCFN-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
