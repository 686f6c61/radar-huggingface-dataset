# flintglass/PrismSec-9B-GGUF

## Resumen

PrismSec-9B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) de PrismSec-9B, un modelo especializado en DevSecOps y politicas de seguridad desarrollado por flintglass. Se construye sobre Qwen/Qwen3.5-9B (8.953.803.264 parametros, arquitectura densa) y ha sido ajustado especificamente para generar y verificar artefactos de politica en cinco dominios: OPA/Rego, Google CEL, PostgreSQL con Row-Level Security, configuracion endurecida de Nginx y politicas de Kubernetes (PodSecurity, NetworkPolicy, RBAC).

El modelo resuelve un problema concreto: los LLM generalistas producen politicas de seguridad sintacticamente plausibles pero semanticamente incorrectas, lo que en entornos de produccion es especialmente peligroso. PrismSec-9B se evalua contra motores de verificacion reales (OPA v1.0.1, cel-python, libpg_query, crossplane y los validadores de Kubernetes), no contra coincidencia textual, lo que permite medir si la politica generada compila y se comporta como se espera.

El repositorio publica unicamente la variante Q4_K_M (5.29 GB), pensada para ejecucion local con llama.cpp u Ollama. La licencia Apache-2.0 y el etiquetado "execution-verified" lo hacen relevante para equipos que quieren incorporar asistencia de politicas en pipelines de CI/CD sin depender de APIs externas ni exponer configuraciones de infraestructura a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de ~8,95 mil millones de parametros, y se ajusta sobre cinco corpus sinteticos propios de flintglass, todos bajo licencia Apache-2.0: PrismOPA-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismNginx-Hard-Corpus y PrismK8s-Hard-Corpus. La model card declara que el entrenamiento y la evaluacion se realizaron exclusivamente sobre datos sinteticos, sin mezcla con corpus reales de produccion.

La innovacion metodologica destacable es el bucle de verificacion por ejecucion: cada tarea se valida contra un motor real (OPA v1.0.1 para Rego, cel-python para CEL, libpg_query para PostgreSQL 16/17 con RLS estricta, crossplane para el AST de Nginx y los validadores de PodSecurity/NetworkPolicy de Kubernetes). El checkpoint final se selecciona estrictamente sobre el conjunto de validacion (epoca 2). No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de politicas Rego v1 para OPA, con validacion contra el motor OPA v1.0.1.
- Generacion de politicas CEL (Common Expression Language) para IAM y control de acceso en cloud.
- Redaccion y endurecimiento de politicas PostgreSQL con Row-Level Security estricta, verificadas con libpg_query.
- Generacion de configuraciones Nginx endurecidas (WAF, TLS, rate limiting) validadas mediante crossplane.
- Generacion de manifiestos de Kubernetes: PodSecurity, NetworkPolicy y RBAC.
- Razonamiento multi-paso orientado a tareas de verificacion, con reduccion del numero de tokens generados en varias tareas (por ejemplo, OPA pasa de 398 a 221 tokens de media).
- Capacidad conversacional (tag "conversational" en el Hub) y compatibilidad con endpoints.
- Soporte multilingue limitado al ingles; no se declaran otros idiomas.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Revision de politicas OPA en CI/CD: el modelo puede generar o corregir reglas Rego v1 a partir de una descripcion en lenguaje natural y validarlas contra OPA v1.0.1 antes de fusionar el pull request, reduciendo el riesgo de politicas que compilan pero no aplican la restriccion deseada.
- Generacion de politicas CEL para IAM en cloud: util para traducir requisitos de minimo privilegio a expresiones CEL que se evaluan contra el motor real, con una tasa declarada del 90,50% en el benchmark PrismCEL.
- Endurecimiento de PostgreSQL con RLS: el modelo redacta politicas de Row-Level Security y las valida con libpg_query (97,00% en PrismPostgres), adecuado para equipos que revisan aislamiento multi-tenant antes de desplegar.
- Configuracion de Nginx en modo hardening: generacion de bloques de WAF, TLS y rate limiting verificados con crossplane, con una tasa del 100,00% en el benchmark PrismNginx.
- Auditoria de manifiestos de Kubernetes: el modelo propone PodSecurity, NetworkPolicy y RBAC endurecidos (99,00% en PrismK8s) para revisiones de seguridad previas al despliegue en cluster.
- Asistente local de DevSecOps en estaciones de trabajo: al ser un GGUF Q4_K_M de 5,29 GB, puede ejecutarse con Ollama o llama.cpp en portatiles con GPU de consumo, manteniendo las politicas de infraestructura dentro de la red corporativa.
- Generacion de tests de politica: el modelo puede producir casos de prueba que alimenten los motores de verificacion, aprovechando su entrenamiento sobre tareas de tipo "12-case" por dominio.

## Benchmarks y rendimiento

Evaluacion sobre 1.000 tareas held-out de `hard_test` (200 por dominio), comparando el modelo base Qwen/Qwen3.5-9B con PrismSec-9B entrenado, en los cinco motores de verificacion reales:

| Dominio | Base (Qwen/Qwen3.5-9B) | PrismSec-9B | Delta | Tokens medios |
|---|---:|---:|---:|---:|
| PrismOPA (OPA v1.0.1, 12 casos Rego v1) | 2,00% | 80,00% | +78,00 pts | 398 -> 221 |
| PrismCEL (Google CEL, 12 casos IAM/cloud) | 58,00% | 90,50% | +32,50 pts | 161 -> 127 |
| PrismPostgres (libpg_query PG16/17 + RLS estricta) | 66,00% | 97,00% | +31,00 pts | 698 -> 712 |
| PrismNginx (crossplane AST, WAF/TLS/rate-limit) | 98,50% | 100,00% | +1,50 pts | 790 -> 1028 |
| PrismK8s (PodSecurity + NetworkPolicy + RBAC) | 83,00% | 99,00% | +16,00 pts | 728 -> 684 |
| Media macro 5 dominios | 61,50% | 93,30% | +31,80 pts | 555,3 -> 554,2 (-0,2%) |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 5,29 GB; con overhead de contexto y KV cache, se recomienda un minimo de 6-8 GB de VRAM para contexto corto y 10-12 GB para contextos amplios.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A10, L4, A100 o H100. Las GPU con 8 GB o menos pueden ejecutar el modelo con offload parcial a CPU, a costa de latencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante).
- Opciones de despliegue: llama.cpp, Ollama (comando documentado: `ollama run hf.co/flintglass/PrismSec-9B-GGUF:Q4_K_M`), y servidores compatibles con endpoints GGUF. No se documenta soporte para vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas de politica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSec-9B-GGUF | 8,95B (denso) | no disponible | 93,30% macro en 5 dominios (verificacion por ejecucion) | Apache-2.0 | GGUF Q4_K_M en HF |
| Qwen/Qwen3.5-9B (base) | 8,95B (denso) | no disponible | 61,50% macro en los mismos 5 dominios | Apache-2.0 | Pesos completos en HF |
| Modelos generalistas de ~9B (p. ej. Llama 3.1 8B, Mistral 7B) | ~7-8B | 8k-128k segun variante | no disponible (no evaluados en estos dominios) | Licencias variadas | Multiples formatos |

La comparativa mas directa es contra el propio modelo base: PrismSec-9B mejora la media macro en 31,80 puntos porcentuales sin aumentar el numero de parametros ni el consumo medio de tokens (-0,2%). No se dispone de datos de otros modelos especializados en DevSecOps evaluados con la misma metodologia.

## Limitaciones y advertencias

- Entrenamiento y evaluacion 100% sinteticos: la model card advierte explicitamente de que los corpus son sinteticos y Apache-2.0, y recomienda validar toda politica generada contra el modelo de amenazas propio y un cluster de staging antes de desplegarla.
- Riesgo de alucinacion en configuraciones de seguridad: aunque el modelo se evalua contra motores reales, las tasas de acierto no son del 100% (por ejemplo, 80,00% en OPA y 90,50% en CEL), por lo que la salida debe pasar siempre por el validador correspondiente.
- Cobertura de dominio estrecha: el ajuste se limita a cinco dominios concretos (OPA, CEL, PostgreSQL RLS, Nginx, Kubernetes). Fuera de ellos, el comportamiento sera el del modelo base Qwen/Qwen3.5-9B.
- Idioma: solo ingles declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada en la informacion disponible; conviene verificarla en la configuracion de llama.cpp antes de usar prompts largos.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad de las politicas generadas para entornos regulados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: se trata de un modelo recien publicado (creado el 2026-12-19), sin validacion independiente de la comunidad.
- Solo se publica la cuantizacion Q4_K_M; no hay variantes Q5, Q6, Q8 ni FP16 en este repositorio, lo que limita el ajuste fino de precision frente a velocidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSec-9B-GGUF
- Modelo base completo (no cuantizado): https://huggingface.co/flintglass/PrismSec-9B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Datasets de entrenamiento: https://huggingface.co/datasets/flintglass/PrismOPA-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismCEL-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismNginx-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus
- Motores de verificacion citados: OPA (https://www.openpolicyagent.org/), cel-python (https://github.com/cloud-custodian/cel-python), libpg_query (https://github.com/pganalyze/libpg_query), crossplane (https://github.com/crossplane/crossplane)
