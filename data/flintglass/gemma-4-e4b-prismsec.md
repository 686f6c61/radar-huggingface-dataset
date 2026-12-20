# flintglass/Gemma-4-E4B-PrismSec

## Resumen

Gemma-4-E4B-PrismSec es un ajuste fino mediante PEFT LoRA del modelo base google/gemma-4-e4b-it, publicado por el usuario flintglass. Se presenta como un "superespecialista" unificado en cinco dominios de DevSecOps y politicas de seguridad: OPA Rego v1, Google CEL, PostgreSQL 16/17 con RLS estricto, NGINX endurecido (WAF/TLS) y Kubernetes con PodSecurity y NetworkPolicy. El objetivo es disponer de un unico modelo local, con licencia Apache-2.0, capaz de generar y verificar politicas de seguridad en estos cinco dominios sin necesidad de orquestar varios modelos especializados.

El modelo parte de una base de aproximadamente 4.5B de parametros efectivos y se distribuye en formato safetensors (adaptador LoRA) con un tamano de repositorio de 0.6 GB. El autor indica que existe una version empaquetada en GGUF Q4_K_M (4.94 GB) en el repositorio flintglass/Gemma-4-E4B-PrismSec-GGUF para su uso directo en Ollama, llama.cpp o LM Studio. La relevancia actual radica en que propone un enfoque de "oraculo de politicas" verificado contra motores reales (opa v1.0.1, cel-python, libpg_query, crossplane y validadores de Kubernetes), con mejoras notables frente al modelo base en tareas de generacion de politicas.

La evaluacion publicada por el autor sobre 1.000 tareas held-out (200 por dominio) reporta una media macro del 92,40% frente al 56,50% del modelo base, con un incremento de 35,90 puntos porcentuales. Todos los datos de entrenamiento y evaluacion son corpus sinteticos propios del autor bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-e4b-it); ajuste fino mediante PEFT LoRA |
| Parametros totales | Aproximadamente 4.5B efectivos (segun la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en repositorio separado (4.94 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); GGUF en repositorio flintglass/Gemma-4-E4B-PrismSec-GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base google/gemma-4-e4b-it, un transformer denso de aproximadamente 4.5B de parametros efectivos. El ajuste se realiza mediante PEFT LoRA sobre ese modelo base, lo que explica el tamano reducido del repositorio (0.6 GB) frente al peso completo del modelo original. No se especifica en la informacion disponible el rango del adaptador LoRA, la configuracion de capas entrenadas ni hiperparametros de entrenamiento.

El entrenamiento utiliza cinco corpus sinteticos propios del autor, todos bajo licencia Apache-2.0: PrismOPA-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismNginx-Hard-Corpus y PrismK8s-Hard-Corpus. La model card indica que el checkpoint final se selecciono estrictamente sobre el conjunto de validacion (epoca 2). No se detalla el numero total de tokens de entrenamiento, la composicion exacta de los datasets ni si se emplearon tecnicas de RLHF o DPO. La innovacion destacable es el enfoque de "execution-verified": las politicas generadas se evaluan contra motores de verificacion reales (opa v1.0.1, cel-python, libpg_query, crossplane y validadores de Kubernetes), lo que permite medir la correccion funcional de las politicas y no solo su similitud textual.

## Capacidades

- Generacion de politicas OPA Rego v1 verificables contra el motor OPA v1.0.1.
- Generacion de politicas Google CEL para IAM y politicas de nube.
- Generacion de configuraciones PostgreSQL 16/17 con Row Level Security (RLS) estricto, validadas contra libpg_query.
- Generacion de configuraciones NGINX endurecidas (WAF, TLS, rate limiting), validadas mediante crossplane AST.
- Generacion de manifiestos Kubernetes con PodSecurity, NetworkPolicy y RBAC endurecidos.
- Razonamiento multi-paso orientado a tareas de seguridad y cumplimiento de politicas.
- Capacidad de seguir instrucciones heredada del modelo base instruct (gemma-4-e4b-it).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitado al ingles segun la model card.

## Casos de uso

- Generacion de politicas OPA Rego en pipelines de CI/CD: el modelo puede producir politicas Rego v1 para validar manifiestos y cambios de infraestructura antes de su despliegue, con la ventaja de que las politicas generadas se han evaluado contra el motor OPA real (79% de exito en el benchmark del autor frente al 0,50% del base).
- Auditoria de politicas IAM en la nube con Google CEL: permite redactar y revisar expresiones CEL para controles de acceso en entornos cloud, reduciendo el tiempo de redaccion manual y con una tasa de exito del 87,50% en el benchmark publicado.
- Revision de configuraciones PostgreSQL con RLS: el modelo puede generar y verificar politicas de Row Level Security para PostgreSQL 16/17, util en revisiones de seguridad de bases de datos multi-tenant (97,50% de exito en el benchmark).
- Endurecimiento de servidores NGINX: generacion de configuraciones con WAF, TLS y rate limiting para exposicion de servicios, con una tasa de exito del 99% en el benchmark del autor.
- Hardening de Kubernetes: generacion de manifiestos con PodSecurity, NetworkPolicy y RBAC para clusters de produccion, con una tasa de exito del 99% en el benchmark publicado.
- Asistente local de DevSecOps en el IDE o terminal: al ser un modelo de 4.5B efectivos con version GGUF Q4_K_M de 4.94 GB, puede ejecutarse en local para asistir en revisiones de politicas sin enviar codigo sensible a servicios externos.
- Formacion y generacion de ejemplos de politicas: util para crear conjuntos de pruebas o documentacion de politicas de seguridad en entornos de formacion, siempre que se validen contra el modelo de amenazas real.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 1.000 tareas held-out (200 por dominio), comparando el modelo base google/gemma-4-e4b-it con el modelo ajustado. Los resultados se obtuvieron con motores de verificacion reales.

| Dominio | Base | PrismSec | Delta | Tokens medios |
|---|---:|---:|---:|---:|
| PrismOPA (OPA v1.0.1, Rego v1) | 0,50% | 79,00% | +78,50 pts | 566 -> 259 |
| PrismCEL (Google CEL, IAM/cloud) | 36,50% | 87,50% | +51,00 pts | 201 -> 159 |
| PrismPostgres (libpg_query PG16/17 + RLS) | 100,00% | 97,50% | -2,50 pts | 912 -> 797 |
| PrismNginx (crossplane AST, WAF/TLS) | 66,50% | 99,00% | +32,50 pts | 923 -> 1181 |
| PrismK8s (PodSecurity + NetworkPolicy + RBAC) | 79,00% | 99,00% | +20,00 pts | 726 -> 691 |
| Media macro 5 dominios | 56,50% | 92,40% | +35,90 pts | 665,5 -> 617,5 (-7,2%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la version GGUF Q4_K_M ocupa 4,94 GB, por lo que se estima un consumo en torno a 5-6 GB de VRAM con overhead de contexto.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo (4,5B efectivos en Q4_K_M), deberia caber en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPU de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, segun el tamano de la cuantizacion Q4_K_M (4,94 GB); no se confirma explicitamente en la model card.
- Opciones de despliegue: Ollama, llama.cpp y LM Studio mediante el repositorio GGUF flintglass/Gemma-4-E4B-PrismSec-GGUF. Para la version safetensors/LoRA, se requiere cargar el base google/gemma-4-e4b-it y aplicar el adaptador PEFT.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de especificaciones completas de modelos comparables en la informacion proporcionada. La comparativa mas directa disponible es frente al modelo base google/gemma-4-e4b-it, cuyos resultados se recogen en la seccion de benchmarks (media macro 56,50% frente a 92,40%). Para alternativas de la misma categoria (modelos especializados en politicas de seguridad o DevSecOps), no disponible.

| Modelo | Parametros | Contexto | Rendimiento (media macro 5 dominios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| google/gemma-4-e4b-it (base) | ~4,5B efectivos | No disponible | 56,50% | No disponible en esta ficha | Hugging Face |
| Gemma-4-E4B-PrismSec | ~4,5B efectivos | No disponible | 92,40% | Apache-2.0 | Hugging Face (safetensors + GGUF) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada. Al estar entrenado exclusivamente en ingles y sobre corpus sinteticos, es previsible un sesgo hacia patrones sinteticos que puede no reflejar configuraciones reales de produccion.
- Riesgo de alucinacion: la model card advierte explicitamente de que los datos de entrenamiento y evaluacion son 100% sinteticos y recomienda validar siempre las politicas generadas contra el modelo de amenazas de produccion y un cluster de staging antes del despliegue.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles segun la model card; la longitud de contexto no esta disponible.
- Restricciones de licencia: Apache-2.0, lo que permite uso comercial. No obstante, el modelo base google/gemma-4-e4b-it puede tener condiciones propias que deben revisarse antes de su uso comercial.
- Caveats para produccion: el benchmark publicado por el autor es sobre tareas held-out de sus propios corpus sinteticos, no sobre datos reales de clientes; el rendimiento en entornos reales puede diferir. El dominio PrismPostgres muestra una ligera regresion (-2,50 pts) frente al base, por lo que conviene validar ese caso de uso con especial cuidado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/flintglass/Gemma-4-E4B-PrismSec
- Hugging Face (version GGUF): https://huggingface.co/flintglass/Gemma-4-E4B-PrismSec-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset PrismOPA-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismOPA-Hard-Corpus
- Dataset PrismCEL-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismCEL-Hard-Corpus
- Dataset PrismPostgres-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus
- Dataset PrismNginx-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismNginx-Hard-Corpus
- Dataset PrismK8s-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus
