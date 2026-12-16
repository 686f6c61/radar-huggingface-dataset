# flintglass/PrismK8s-4B-GGUF

## Resumen

PrismK8s-4B-GGUF es la distribucion en formato GGUF del modelo PrismK8s-4B, desarrollado por flintglass. Se trata de un modelo de generacion de texto de 4.205.751.296 parametros (aproximadamente 4,2 mil millones), especializado en tareas de Kubernetes, DevOps y generacion de manifiestos YAML. Su proposito es asistir en la creacion y validacion de configuraciones de Kubernetes, un dominio donde los modelos generalistas suelen producir manifiestos con errores de seguridad o sintaxis.

El modelo base fue ajustado sobre el corpus flintglass/PrismK8s-Hard-Corpus y esta disponible bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones. La version GGUF esta pensada para ejecucion local con llama.cpp y Ollama, con una unica cuantizacion publicada (Q4_K_M) que ocupa 2,55 GB, lo que facilita su despliegue en equipos de desarrollo convencionales. Segun la model card, alcanza un 99,60% de All-Pass@1 en el corpus de evaluacion, una mejora de 86,40 puntos respecto al modelo base.

Su relevancia actual radica en la combinacion de tamano reducido, licencia permisiva y especializacion vertical en un dominio tecnico concreto, lo que lo hace adecuado para integrarse en flujos de trabajo de plataformas y pipelines de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de generacion de texto, inferido del pipeline text-generation) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. Los metadatos del Hub indican que es un modelo de generacion de texto con 4.205.751.296 parametros, lo que sugiere una arquitectura transformer densa de aproximadamente 4B. No se especifica si emplea atencion completa, atencion lineal u otras variantes, ni el numero de capas o dimensiones ocultas.

El entrenamiento se realizo sobre el dataset flintglass/PrismK8s-Hard-Corpus, un corpus orientado a tareas dificiles de Kubernetes. La model card reporta un rendimiento de 99,60% de All-Pass@1 en dicho corpus, con un 99,60% especifico en Pod Security, lo que representa una mejora de 86,40 puntos frente al modelo base. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La version GGUF es una cuantizacion del modelo base flintglass/PrismK8s-4B realizada para llama.cpp.

## Capacidades

- Generacion de texto en ingles orientada a dominios tecnicos de infraestructura.
- Generacion y validacion de manifiestos YAML para Kubernetes.
- Razonamiento sobre configuraciones de seguridad de pods (Pod Security).
- Conversacion multi-turno (etiqueta conversational en los metadatos).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de manifiestos Kubernetes: el modelo puede producir YAML para deployments, services, configmaps y otros recursos a partir de descripciones en lenguaje natural, aprovechando su ajuste especifico sobre el corpus PrismK8s-Hard-Corpus.
- Revision de seguridad de pods: dado un manifiesto existente, el modelo puede identificar configuraciones que incumplen las Pod Security Standards, area en la que la model card reporta un 99,60% de acierto.
- Asistente local para desarrolladores: al ejecutarse via Ollama o llama.cpp con una cuantizacion de 2,55 GB, puede integrarse en el entorno de desarrollo sin depender de servicios en la nube.
- Automatizacion de pipelines de infraestructura: el modelo puede generar plantillas YAML parametrizadas para repositorios GitOps, reduciendo el trabajo manual en la definicion de recursos.
- Documentacion tecnica de configuraciones: puede explicar o comentar manifiestos Kubernetes existentes, ayudando en la revision de codigo de infraestructura.
- Formacion y soporte interno: como asistente conversacional en ingles para consultas sobre buenas practicas de Kubernetes y DevOps, dado su soporte de conversacion multi-turno.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| All-Pass@1 (PrismK8s-Hard-Corpus) | 99,60% | +86,40 puntos vs modelo base |
| Pod Security (PrismK8s-Hard-Corpus) | 99,60% | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con la cuantizacion Q4_K_M (archivo de 2,55 GB mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 3060); tambien puede ejecutarse en CPU mediante llama.cpp.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run hf.co/flintglass/PrismK8s-4B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF. No se menciona soporte explicito de vLLM o TGI para esta version cuantizada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. No obstante, por tamano y categoria (modelos de ~4B especializados en codigo/infraestructura), podria compararse con modelos como Qwen2.5-Coder-3B o CodeLlama-7B, pero no se han publicado datos comparativos en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PrismK8s-4B-GGUF | 4,2B | no disponible | Apache-2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta ingles; no hay evidencia de capacidades multilingues.
- La especializacion en Kubernetes puede implicar un rendimiento inferior en tareas generales fuera de ese dominio.
- No se documenta la longitud de contexto, lo que dificulta planificar su uso en conversaciones o manifiestos extensos.
- Riesgo de alucinacion en configuraciones YAML: aunque el rendimiento reportado es alto en el corpus de evaluacion, no hay garantia de correccion en casos fuera de distribucion.
- La unica cuantizacion disponible es Q4_K_M; no hay versiones de mayor o menor precision publicadas.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo base y el dataset de entrenamiento deben verificarse para confirmar compatibilidad en produccion.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su integracion en flujos automatizados complejos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/PrismK8s-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismK8s-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus
