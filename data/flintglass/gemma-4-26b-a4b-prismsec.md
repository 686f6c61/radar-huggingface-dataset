# flintglass/Gemma-4-26B-A4B-PrismSec

## Resumen
Gemma-4-26B-A4B-PrismSec es un ajuste fino mediante PEFT LoRA del modelo google/gemma-4-26b-a4b-it, publicado por el usuario flintglass bajo licencia Apache-2.0. Se trata de un modelo de arquitectura MoE (26B parametros totales, 4B activos) especializado en cinco dominios de DevSecOps y politicas de seguridad: OPA Rego v1, Google CEL, PostgreSQL 16/17 con Row-Level Security estricta, NGINX endurecido (WAF/TLS/rate-limit) y Kubernetes (PodSecurity, NetworkPolicy y RBAC).

El modelo resuelve el problema de generar y verificar politicas de seguridad complejas de forma local, sin depender de APIs externas, con una tasa de exito verificada contra motores reales (opa v1.0.1, cel-python, libpg_query, crossplane y validadores de Kubernetes). Segun la model card, el ajuste eleva la precision media en los cinco dominios del 39,80% del modelo base al 93,70%, con una reduccion del 35,4% en tokens generados.

Su relevancia radica en que combina un modelo base de 26B MoE con una ventana de contexto amplia y una licencia permisiva, ofreciendo una alternativa ejecutable en local (tambien en formato GGUF Q4_K_M de 15,64 GB) para equipos de plataforma que necesitan asistencia automatizada en politicas de seguridad. El entrenamiento y la evaluacion se realizaron sobre corpus 100% sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), derivada de google/gemma-4-26b-a4b-it |
| Parametros totales | 26B |
| Parametros activos | 4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF de 15,64 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB, adaptador LoRA PEFT); GGUF disponible en repo separado |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-4-26b-a4b-it, un transformer con arquitectura Mixture of Experts de 26B parametros totales y 4B activos por token. Sobre esa base se aplico un ajuste fino mediante PEFT LoRA, lo que explica que el repositorio principal ocupe solo 0,3 GB (adaptadores) y que exista un repositorio GGUF separado con los pesos fusionados y cuantizados.

El entrenamiento se realizo con cinco corpus sinteticos propios de flintglass (PrismOPA-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismNginx-Hard-Corpus y PrismK8s-Hard-Corpus), todos Apache-2.0. La evaluacion se hizo con 1.000 tareas held-out (200 por dominio) contra motores de verificacion reales: opa v1.0.1, cel-python, libpg_query, crossplane y validadores de PodSecurity/NetworkPolicy. El mejor checkpoint se selecciono estrictamente sobre validacion en la epoca 1. La model card no detalla el numero de tokens de entrenamiento ni si se empleo RLHF, DPO u otras tecnicas de alineacion adicionales.

## Capacidades
- Generacion de politicas OPA Rego v1 verificables contra opa v1.0.1.
- Generacion de politicas Google CEL para IAM y entornos cloud.
- Generacion de politicas PostgreSQL 16/17 con Row-Level Security estricta.
- Generacion de configuraciones NGINX endurecidas (WAF, TLS, rate-limit).
- Generacion de manifiestos Kubernetes con PodSecurity, NetworkPolicy y RBAC.
- Razonamiento multi-paso orientado a tareas de verificacion de politicas (el modelo base es de tipo instruct).
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- No se documenta soporte explicito de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso
- Generacion de politicas OPA Rego para control de admision en clusters: el modelo produce reglas Rego v1 que pueden validarse directamente con opa v1.0.1 antes de desplegar, reduciendo el ciclo de iteracion frente a escribir las reglas a mano.
- Politicas IAM y de acceso en cloud con Google CEL: util para equipos que definen condiciones de acceso en GCP o entornos compatibles con CEL, con una tasa de exito del 91% en el benchmark del autor.
- Revision de seguridad de configuraciones NGINX: generacion de bloques de TLS, cabeceras WAF y limites de tasa endurecidos, validables con crossplane.
- Endurecimiento de Kubernetes: generacion de PodSecurity, NetworkPolicy y RBAC coherentes entre si, con una tasa de exito del 99,5% en el benchmark del autor.
- Auditoria y reescritura de politicas PostgreSQL RLS: el modelo puede generar y verificar politicas de fila estricta sobre PostgreSQL 16/17 usando libpg_query como validador.
- Asistente local de DevSecOps en pipelines CI/CD: al ejecutarse en local (GGUF Q4_K_M de 15,64 GB) permite integrar revision de politicas sin enviar configuraciones sensibles a APIs externas.
- Formacion y documentacion interna: generacion de ejemplos comentados de politicas para guias de seguridad del equipo.

## Benchmarks y rendimiento
Resultados publicados por el autor sobre 1.000 tareas held-out (200 por dominio), comparando el modelo base con el ajustado:

| Dominio | Base | Ajustado | Delta | Tokens medios (base -> ajustado) |
|---|---:|---:|---:|---:|
| PrismOPA (Rego v1, opa v1.0.1) | 12,50% | 80,00% | +67,50 pts | 481 -> 257 |
| PrismCEL (Google CEL) | 48,00% | 91,00% | +43,00 pts | 297 -> 158 |
| PrismPostgres (libpg_query PG16/17 + RLS) | 100,00% | 100,00% | +0,00 pts | 1237 -> 763 |
| PrismNginx (crossplane AST) | 5,50% | 98,00% | +92,50 pts | 1395 -> 1071 |
| PrismK8s (PodSecurity + NetworkPolicy + RBAC) | 33,00% | 99,50% | +66,50 pts | 1158 -> 702 |
| Media macro 5 dominios | 39,80% | 93,70% | +53,90 pts | 913,4 -> 590,2 (-35,4%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el autor indica un GGUF Q4_K_M de 15,64 GB, por lo que la inferencia cuantizada requiere aproximadamente 16-18 GB de VRAM segun overhead de contexto y runtime.
- GPU recomendadas: no disponibles de forma explicita; por tamano, encajan GPUs con 24 GB o mas (RTX 3090/4090, A10, L4 con cuantizacion agresiva, A100/H100 para precision completa).
- Cabe en consumer GPU: si, en GPUs de 24 GB con la cuantizacion Q4_K_M.
- Opciones de despliegue: Ollama, llama.cpp y LM Studio mediante el repo GGUF; vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismSec | 26B MoE (4B activos) | no disponible | DevSecOps y politicas (5 dominios) | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| google/gemma-4-26b-a4b-it | 26B MoE (4B activos) | no disponible | Modelo base generalista | no disponible en la informacion | Hugging Face |
| Otros modelos especializados en politicas de seguridad | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base obtiene una media del 39,80% en los cinco dominios frente al 93,70% del ajustado, lo que cuantifica la ganancia de la especializacion. No se dispone de datos de otros modelos comparables en la misma categoria.

## Limitaciones y advertencias
- Entrenamiento y evaluacion 100% sinteticos: el autor recomienda validar siempre las politicas generadas contra el modelo de amenazas real y un cluster de staging antes de desplegarlas.
- Idioma: solo ingles segun los metadatos; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion en configuraciones de seguridad: aunque el benchmark usa motores reales, no se garantiza correccion en entornos fuera de la distribucion de entrenamiento.
- Licencia Apache-2.0: permisiva para uso comercial, pero el modelo base google/gemma-4-26b-a4b-it tiene su propia licencia, no detallada en la informacion disponible, que debe revisarse.
- La model card no detalla el contexto maximo, los datos de alineacion ni el numero de tokens de entrenamiento.
- El repositorio principal contiene solo adaptadores LoRA (0,3 GB); para inferencia directa debe usarse el repo GGUF o fusionar los adaptadores con la base.
- No se documenta soporte de tool calling ni de capacidades multimodales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSec
- Version GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSec-GGUF
- Modelo base: google/gemma-4-26b-a4b-it (referenciado en la model card)
- Corpus de entrenamiento: flintglass/PrismOPA-Hard-Corpus, flintglass/PrismCEL-Hard-Corpus, flintglass/PrismPostgres-Hard-Corpus, flintglass/PrismNginx-Hard-Corpus, flintglass/PrismK8s-Hard-Corpus (en Hugging Face)
