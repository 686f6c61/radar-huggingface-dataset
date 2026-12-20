# flintglass/Gemma-4-E4B-PrismSec-GGUF

## Resumen

Gemma-4-E4B-PrismSec-GGUF es un ajuste fino (fine-tuning) del modelo google/gemma-4-e4b-it, publicado por el usuario flintglass, orientado a tareas de DevSecOps y politicas de seguridad. El modelo se distribuye como un GGUF cuantizado en Q4_K_M (4,94 GB) y esta pensado para ejecutarse en local mediante llama.cpp u Ollama, sin necesidad de infraestructura de GPU dedicada.

La propuesta de valor es especializar un modelo base de ~7,46 mil millones de parametros totales (4,5B efectivos segun el autor) en cinco dominios concretos de verificacion de seguridad: politicas Rego/OPA, politicas CEL, PostgreSQL con Row-Level Security, configuraciones Nginx y manifiestos de Kubernetes (PodSecurity, NetworkPolicy, RBAC). El autor reporta una mejora de 35,9 puntos porcentuales de media frente al modelo base en un banco de pruebas propio de 1.000 tareas.

Es relevante porque combina un modelo pequeno, con licencia Apache-2.0 y formato GGUF portable, con una mejora sustancial en tareas de generacion de politicas verificables por motor real, lo que facilita su integracion en pipelines de CI/CD y flujos de revision de seguridad sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-e4b-it); detalles de atencion no disponibles |
| Parametros totales | 7.463.013.674 (~7,46B) segun metadatos del Hub |
| Parametros activos | 4,5B efectivos (denominacion "E4B Effective Dense" del autor); no es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-e4b-it y se ajusta sobre cinco corpus sinteticos propios del autor, todos con licencia Apache-2.0: PrismOPA-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismNginx-Hard-Corpus y PrismK8s-Hard-Corpus. La model card indica que el entrenamiento y la evaluacion se realizaron sobre datos 100% sinteticos, y que el mejor checkpoint se selecciono estrictamente sobre el conjunto de validacion (epoca 2). No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica principal no esta en la arquitectura (que hereda del modelo base), sino en la verificacion de la salida contra motores reales: opa v1.0.1, cel-python, libpg_query (PostgreSQL 16/17), crossplane y los validadores de PodSecurity y NetworkPolicy de Kubernetes. Esta verificacion por ejecucion ("execution-verified") es lo que permite medir si las politicas generadas compilan y se comportan correctamente, no solo si son sintacticamente plausibles. El modelo se distribuye como un GGUF fusionado y cuantizado en Q4_K_M.

## Capacidades

- Generacion de politicas Rego para Open Policy Agent (OPA) con verificacion contra opa v1.0.1.
- Generacion de politicas CEL (Common Expression Language) para IAM y politicas de nube.
- Generacion de politicas de PostgreSQL con Row-Level Security estricta.
- Generacion de configuraciones Nginx endurecidas (WAF, TLS, rate limiting) validadas con crossplane.
- Generacion de manifiestos de Kubernetes con PodSecurity, NetworkPolicy y RBAC endurecidos.
- Razonamiento multi-paso orientado a tareas de verificacion y compilacion de politicas.
- Capacidad conversacional (etiqueta "conversational" en el Hub) y compatibilidad con endpoints.
- Soporte de llama.cpp y Ollama para ejecucion local.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Revision de politicas OPA en CI/CD: el modelo genera reglas Rego a partir de requisitos en lenguaje natural y el pipeline las valida con opa v1.0.1 antes de fusionar; el autor reporta 79,00% de acierto frente al 0,50% del modelo base en este dominio.
- Generacion de politicas CEL para IAM: util para producir condiciones CEL de control de acceso en entornos cloud, con una tasa reportada de 87,50% en el banco de pruebas del autor.
- Auditoria de Row-Level Security en PostgreSQL: el modelo produce y revisa politicas RLS, un dominio donde el modelo base ya rendia alto (100,00%) y el ajustado mantiene 97,50% con menos tokens de salida (912 -> 797).
- Endurecimiento de configuraciones Nginx: generacion de bloques de WAF, TLS y rate limiting validados con crossplane; el autor reporta 99,00% frente a 66,50% del base.
- Generacion de manifiestos Kubernetes seguros: creacion de PodSecurity, NetworkPolicy y RBAC endurecidos con 99,00% de acierto reportado frente a 79,00% del base.
- Asistente local de DevSecOps en estaciones de trabajo: al ser un GGUF Q4_K_M de 4,94 GB, puede ejecutarse en portatiles con Ollama para consultas de politicas sin enviar datos a la nube.
- Formacion y prototipado de politicas: generacion de borradores de politicas para revisar manualmente antes de llevarlas a produccion, aprovechando la reduccion de tokens de salida (-7,2% de media).

## Benchmarks y rendimiento

El autor publica resultados sobre un conjunto held-out de 1.000 tareas "hard_test" (200 por dominio), comparando el modelo base google/gemma-4-e4b-it con el modelo ajustado, ambos evaluados contra motores reales:

| Dominio | Base | PrismSec (ajustado) | Delta | Tokens medios |
|---|---:|---:|---:|---:|
| PrismOPA (OPA v1.0.1, Rego v1) | 0,50% | 79,00% | +78,50 pts | 566 -> 259 |
| PrismCEL (CEL, politicas IAM/cloud) | 36,50% | 87,50% | +51,00 pts | 201 -> 159 |
| PrismPostgres (libpg_query PG16/17 + RLS) | 100,00% | 97,50% | -2,50 pts | 912 -> 797 |
| PrismNginx (crossplane AST, WAF/TLS/rate-limit) | 66,50% | 99,00% | +32,50 pts | 923 -> 1181 |
| PrismK8s (PodSecurity + NetworkPolicy + RBAC) | 79,00% | 99,00% | +20,00 pts | 726 -> 691 |
| Media macro 5 dominios | 56,50% | 92,40% | +35,90 pts | 665,5 -> 617,5 (-7,2%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion Q4_K_M (archivo de 4,94 GB), mas overhead de contexto KV.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores (por ejemplo, RTX 3060 8 GB, RTX 4060, RTX 4070); en GPUs de 6 GB puede requerir reducir el contexto.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismSec-GGUF:Q4_K_M`), y servidores compatibles con GGUF; el Hub marca "endpoints_compatible".
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el banco del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismSec-GGUF | ~7,46B totales (4,5B efectivos) | No disponible | 92,40% media macro (5 dominios) | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-e4b-it (base) | ~7,46B totales (4,5B efectivos) | No disponible | 56,50% media macro (5 dominios) | Apache-2.0 | Hugging Face |
| Modelos generalistas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos especializados en DevSecOps con los que comparar en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento y evaluacion 100% sinteticos: el autor advierte explicitamente que las politicas generadas deben validarse contra el modelo de amenazas real y un cluster de staging antes de desplegarlas.
- Sesgos conocidos: no disponibles; al derivar de un modelo base en ingles y entrenarse sobre corpus sinteticos, puede heredar sesgos del modelo original y de la distribucion sintetica.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo; en dominios de seguridad el riesgo es critico porque una politica incorrecta puede abrir brechas o romper servicios.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-e4b-it.
- Caveat para produccion: el rendimiento reportado (92,40% de media) implica que aproximadamente 1 de cada 13 tareas falla, por lo que no debe usarse como unica fuente de verdad en pipelines de seguridad sin verificacion automatizada adicional.
- El dominio PrismPostgres empeora ligeramente respecto al base (-2,50 pts), lo que sugiere que el ajuste no es uniformemente mejor en todos los dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSec-GGUF
- Modelo fusionado de referencia: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSec
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Datasets: flintglass/PrismOPA-Hard-Corpus, flintglass/PrismCEL-Hard-Corpus, flintglass/PrismPostgres-Hard-Corpus, flintglass/PrismNginx-Hard-Corpus, flintglass/PrismK8s-Hard-Corpus (todos en Hugging Face bajo el usuario flintglass)
