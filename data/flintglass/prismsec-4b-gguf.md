# flintglass/PrismSec-4B-GGUF

## Resumen

PrismSec-4B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) del modelo flintglass/PrismSec-4B, un ajuste fino de Qwen/Qwen3.5-4B (4B parametros densos) especializado en generacion y verificacion de politicas de seguridad y configuraciones DevSecOps. El modelo cubre cinco dominios concretos: OPA/Rego, Google CEL, PostgreSQL con Row-Level Security, Nginx y Kubernetes (PodSecurity, NetworkPolicy y RBAC). Lo desarrolla flintglass y se publica bajo licencia Apache-2.0.

La propuesta diferencial es que el modelo se evaluo contra compiladores y motores de verificacion reales (opa v1.0.1, cel-python, libpg_query, crossplane y los validadores de PodSecurity/NetworkPolicy de Kubernetes) en un conjunto de 1.000 tareas held-out, 200 por dominio. El ajuste eleva la media macro de acierto del 28,00% del modelo base al 90,30%, con mejoras de entre 34 y 85 puntos porcentuales segun el dominio. Se distribuye en un unico archivo GGUF Q4_K_M de unos 2,55 GB, ejecutable con llama.cpp u Ollama.

Es relevante porque los modelos generalistas fallan de forma sistematica al generar politicas sintacticamente validas y semanticamente correctas para motores de politica reales; un especialista pequeno y cuantizado que se pueda desplegar en local o en un pipeline de CI/CD cubre un nicho concreto con un coste de inferencia bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repositorio) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de 4,2B parametros, y se ajusta sobre cinco corpus sinteticos propios de flintglass: PrismOPA-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismNginx-Hard-Corpus y PrismK8s-Hard-Corpus, todos con licencia Apache-2.0 y generados de forma 100% sintetica. El checkpoint desplegado se selecciono estrictamente por rendimiento en validacion (epoca 1), lo que indica un ajuste corto orientado a no sobreajustar los corpus sinteticos.

La innovacion tecnica principal no esta en la arquitectura, sino en la metodologia de evaluacion: cada tarea se valida contra un motor real (OPA v1.0.1 para Rego, cel-python para CEL, libpg_query con PostgreSQL 16/17 para SQL y RLS, crossplane para el AST de Nginx y los validadores de Kubernetes para PodSecurity, NetworkPolicy y RBAC). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de politicas Rego para Open Policy Agent (OPA) v1.0.1, con validacion en vivo contra el motor.
- Generacion de politicas Google CEL para IAM y control de acceso en cloud.
- Generacion y revision de SQL para PostgreSQL 16/17, con enfasis en Row-Level Security (RLS).
- Generacion de configuraciones Nginx endurecidas (WAF, TLS, rate limiting) validadas por AST con crossplane.
- Generacion de manifiestos de Kubernetes endurecidos: PodSecurity, NetworkPolicy y RBAC.
- Razonamiento multi-paso orientado a tareas de verificacion de politicas ("execution-verified").
- Capacidad conversacional (tag conversational en el Hub), compatible con endpoints.
- Soporte multilingue limitado al ingles.
- No se documentan capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido.

## Casos de uso

- Revision de politicas OPA en CI/CD: el modelo genera o corrige reglas Rego y el pipeline las valida con opa v1.0.1 antes de fusionar; su tasa de acierto del 69,50% en el benchmark PrismOPA lo hace util como primer borrador con verificacion automatica posterior.
- Generacion de politicas IAM en CEL: para equipos que definen permisos en Google Cloud o entornos con CEL, el modelo produce politicas con un 84,00% de acierto en el benchmark, reduciendo el tiempo de redaccion manual.
- Endurecimiento de PostgreSQL con RLS: el modelo alcanza un 98,00% en el benchmark PrismPostgres, por lo que es adecuado para proponer y revisar politicas de aislamiento multi-tenant sobre esquemas existentes.
- Configuracion de Nginx en produccion: con un 100,00% en el benchmark PrismNginx, el modelo sirve para generar bloques de TLS, WAF y rate limiting que luego se validan con crossplane antes de desplegar.
- Endurecimiento de clusters Kubernetes: con un 100,00% en PrismK8s, puede generar manifiestos de PodSecurity, NetworkPolicy y RBAC para revision humana o validacion con kubectl en staging.
- Asistente local de DevSecOps en estaciones de trabajo: al ser un GGUF Q4_K_M de 2,55 GB, se ejecuta con Ollama en un portatil y permite consultar o generar politicas sin enviar configuraciones sensibles a la nube.
- Formacion y simulacion de auditorias: el modelo puede generar casos de politica etiquetados por dominio para entrenar a equipos de seguridad, dado que su entrenamiento es 100% sintetico y no contiene datos de clientes.

## Benchmarks y rendimiento

Evaluacion sobre 1.000 tareas held-out del conjunto hard_test (200 por dominio), comparando el modelo base Qwen/Qwen3.5-4B con PrismSec-4B ajustado, contra motores de verificacion reales:

| Dominio | Base | PrismSec-4B | Delta | Tokens medios (base -> ajustado) |
|---|---:|---:|---:|---:|
| PrismOPA (OPA v1.0.1, Rego v1) | 0,00% | 69,50% | +69,50 pts | 357 -> 223 |
| PrismCEL (CEL, politicas IAM/cloud) | 13,50% | 84,00% | +70,50 pts | 158 -> 127 |
| PrismPostgres (libpg_query PG16/17 + RLS) | 64,00% | 98,00% | +34,00 pts | 686 -> 724 |
| PrismNginx (crossplane AST, WAF/TLS/rate-limit) | 47,50% | 100,00% | +52,50 pts | 728 -> 1161 |
| PrismK8s (PodSecurity + NetworkPolicy + RBAC) | 15,00% | 100,00% | +85,00 pts | 722 -> 676 |
| Media macro 5 dominios | 28,00% | 90,30% | +62,30 pts | 530,2 -> 581,9 (+9,8%) |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,55 GB de pesos en Q4_K_M mas overhead de contexto y KV cache; en la practica, entre 3,5 y 5 GB segun la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 6 GB o mas, y en equipos Apple Silicon via Metal.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/PrismSec-4B-GGUF:Q4_K_M`), y servidores compatibles con la API de OpenAI segun la etiqueta endpoints_compatible del Hub. No se documenta compatibilidad con vLLM o TGI para este GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base Qwen/Qwen3.5-4B (4,2B densos, Apache-2.0) es el punto de partida y aparece en la tabla de benchmarks anterior; no se han publicado comparativas frente a otros especialistas en politicas de seguridad.

| Modelo | Parametros | Contexto | Rendimiento en tareas de politica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSec-4B-GGUF | 4,2B densos | No disponible | 90,30% macro en 5 dominios | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.5-4B (base) | 4,2B densos | No disponible | 28,00% macro en los mismos dominios | Apache-2.0 | HF |
| Otros especialistas DevSecOps | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenamiento 100% sintetico: los corpus PrismOPA, PrismCEL, PrismPostgres, PrismNginx y PrismK8s son generados por el autor; el propio autor recomienda validar toda politica generada contra el modelo de amenazas y el cluster de staging propios antes de desplegarla.
- Riesgo de alucinacion en configuraciones de seguridad: aunque las tasas de acierto son altas, entre el 2% y el 30,5% de las tareas fallan segun el dominio, por lo que la verificacion automatica con el motor correspondiente es obligatoria en produccion.
- Solo ingles: el modelo no esta entrenado ni evaluado en castellano ni en otros idiomas.
- Dominio muy acotado: fuera de OPA/Rego, CEL, PostgreSQL RLS, Nginx y Kubernetes, el comportamiento del ajuste no esta caracterizado y puede degradar respecto al modelo base.
- Longitud de contexto no documentada: no se puede asumir una ventana concreta para tareas que requieran politicas o manifiestos extensos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B y los corpus sinteticos deben cumplir sus propias condiciones; conviene revisar la licencia del modelo base antes de un despliegue comercial.
- Sin soporte documentado de tool calling ni de modo de razonamiento extendido: si el flujo requiere invocar herramientas, habra que implementarlo en la capa de orquestacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismSec-4B-GGUF
- Modelo base ajustado (no cuantizado): https://huggingface.co/flintglass/PrismSec-4B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset PrismOPA-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismOPA-Hard-Corpus
- Dataset PrismCEL-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismCEL-Hard-Corpus
- Dataset PrismPostgres-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus
- Dataset PrismNginx-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismNginx-Hard-Corpus
- Dataset PrismK8s-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus
