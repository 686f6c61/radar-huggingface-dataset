# flintglass/PrismK8s-9B-GGUF

## Resumen

PrismK8s-9B-GGUF es la distribucion en formato GGUF de PrismK8s-9B, un modelo de lenguaje de 8.953.803.264 parametros (~8,95 B) especializado en generacion de manifiestos y configuracion de Kubernetes (YAML, politicas de seguridad, DevOps). Lo desarrolla el usuario de Hugging Face flintglass y se publica bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales. El modelo base fue ajustado sobre el corpus propietario flintglass/PrismK8s-Hard-Corpus.

La relevancia de esta ficha radica en dos factores: por un lado, es un modelo de nicho orientado a tareas de infraestructura donde los modelos generalistas suelen fallar en sintaxis YAML y en reglas de Pod Security; por otro, se distribuye ya cuantizado en Q4_K_M (5,29 GB), lo que facilita su despliegue en entornos locales con llama.cpp u Ollama. El autor reporta un 99,80 % de All-Pass@1 en su corpus de evaluacion, con un 100,00 % en la categoria de Pod Security, frente a un incremento de +14,60 puntos respecto al modelo base.

El contexto, la arquitectura interna y los datos de entrenamiento no se detallan en la informacion disponible; esta ficha se limita a lo declarado en la model card y en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo transformer segun el pipeline text-generation; detalles internos no declarados) |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no aplica (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (5,29 GB); no se listan otras variantes |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base PrismK8s-9B: la model card no especifica si se trata de un transformer denso, un modelo hibrido ni si emplea atencion lineal u otras innovaciones. Lo unico declarado es que el pipeline es text-generation y que el modelo deriva de un ajuste sobre flintglass/PrismK8s-Hard-Corpus, un dataset propio del autor orientado a tareas dificiles de Kubernetes.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. La unica metrica de rendimiento publicada es la evaluacion sobre el propio corpus: 99,80 % de All-Pass@1 y 100,00 % en Pod Security, con una mejora de +14,60 puntos sobre el modelo base. Esta distribucion GGUF es una cuantizacion Q4_K_M del modelo original, generada para inferencia en llama.cpp y Ollama.

## Capacidades

- Generacion de texto especializada en Kubernetes: manifiestos YAML, objetos de API, configuracion de workloads y recursos.
- Generacion y correccion de politicas de seguridad de pods (Pod Security), segun la evaluacion reportada por el autor.
- Tareas de DevOps y configuracion de infraestructura en el ambito de Kubernetes.
- Conversacion multi-turno (el tag conversational aparece en los metadatos del Hub).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de manifiestos YAML para Kubernetes: el modelo puede producir definiciones de Deployments, Services, ConfigMaps y Secrets a partir de una descripcion en lenguaje natural, lo que acelera la creacion de plantillas en equipos de plataforma.
- Revision de politicas de Pod Security: dado el 100,00 % reportado en esta categoria, es adecuado para validar y corregir configuraciones de seguridad de pods antes de aplicarlas en cluster.
- Asistente de DevOps en local: al distribuirse en GGUF Q4_K_M (5,29 GB), puede ejecutarse en estaciones de trabajo sin GPU dedicada mediante llama.cpp u Ollama, ofreciendo asistencia offline sobre configuracion de cluster.
- Integracion en pipelines de CI/CD: el modelo puede generar o corregir fragmentos YAML en revisiones de codigo, aunque la ausencia de datos sobre tool calling limita la automatizacion completa.
- Formacion y documentacion interna: util para explicar objetos de Kubernetes y generar ejemplos comentados de manifiestos para guias tecnicas.
- Prototipado de configuracion de infraestructura: permite iterar rapidamente sobre borradores de configuracion antes de validarlos con herramientas como kubectl o kubeconform.
- Chat conversacional de soporte tecnico en ingles: el tag conversational y el pipeline text-generation permiten mantener dialogos multi-turno sobre dudas de Kubernetes, siempre que el contexto lo permita (longitud no declarada).

## Benchmarks y rendimiento

Los unicos datos publicados por el autor se refieren a su corpus propio:

| Benchmark | Resultado | Comparacion |
|---|---|---|
| All-Pass@1 (PrismK8s-Hard-Corpus) | 99,80 % | +14,60 puntos vs modelo base |
| Pod Security (PrismK8s-Hard-Corpus) | 100,00 % | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con la unica cuantizacion disponible (Q4_K_M, 5,29 GB en disco), se requiere aproximadamente 6-8 GB de VRAM o memoria unificada para cargar el modelo con margen para el contexto.
- GPU recomendadas: no se especifican en la model card; por tamano, cabria en GPUs consumer con 8 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070) y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU consumer: si, en modelos con al menos 8 GB de VRAM (estimacion basada en el tamano del archivo GGUF).
- Opciones de despliegue: llama.cpp, Ollama (comando documentado: `ollama run hf.co/flintglass/PrismK8s-9B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (especializados en Kubernetes y DevOps con tamano ~9 B y licencia Apache-2.0). La comparativa con alternativas queda como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PrismK8s-9B-GGUF | ~8,95 B | no disponible | Apache-2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al estar entrenado en un corpus propio de Kubernetes, el modelo puede mostrar un sesgo hacia patrones de ese dataset y degradarse fuera del dominio.
- Riesgo de alucinacion: como todo modelo generativo, puede producir manifiestos YAML sintacticamente validos pero semanticamente incorrectos; se recomienda validar con kubectl, kubeconform o herramientas equivalentes antes de aplicar en produccion.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; la longitud de contexto no esta disponible, lo que impide planificar tareas que requieran ventanas largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la ficha, y la evaluacion se limita al corpus propio del autor (99,80 % All-Pass@1), sin validacion independiente. La ausencia de datos sobre tool calling, contexto y arquitectura interna limita su integracion en sistemas agenticos complejos.
- Solo se ofrece una cuantizacion (Q4_K_M); no hay variantes de mayor o menor precision publicadas.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismK8s-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismK8s-9B
- Dataset de entrenamiento/evaluacion: https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
