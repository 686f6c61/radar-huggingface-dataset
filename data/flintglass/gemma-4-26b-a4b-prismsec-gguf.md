# flintglass/Gemma-4-26B-A4B-PrismSec-GGUF

## Resumen

Gemma-4-26B-A4B-PrismSec-GGUF es una build en formato GGUF (cuantización Q4_K_M) del modelo ajustado PrismSec, derivado de `google/gemma-4-26b-a4b-it`. Lo publica el usuario flintglass bajo licencia Apache-2.0 y está especializado en cinco dominios de DevSecOps y políticas de seguridad: OPA/Rego, Google CEL, PostgreSQL con Row Level Security, Nginx (WAF/TLS/rate-limit) y Kubernetes (PodSecurity, NetworkPolicy y RBAC). El objetivo es convertir el modelo base en un "compilador en vivo" y oráculo de políticas que genere artefactos de seguridad verificables por motor real, no solo texto plausible.

El modelo parte de una arquitectura MoE de 26B parámetros totales con 4B activos, según indica la model card, y se distribuye como un único GGUF Q4_K_M de 15,64 GB (el repositorio ocupa 16,8 GB). Los metadatos del Hub reportan 25.233.142.046 parámetros de pesos completos. Está pensado para ejecutarse con llama.cpp u Ollama en hardware de consumo o servidores modestos, lo que lo hace relevante para equipos que necesitan validación de políticas en local sin depender de APIs externas.

La model card reporta mejoras muy grandes frente al modelo base en una evaluación con motores reales (opa v1.0.1, cel-python, libpg_query, crossplane y validadores de Kubernetes), con una media macro que pasa de 39,80% a 93,70% en 1.000 tareas held-out. Todos los datos de entrenamiento y evaluación son sintéticos y publicados por el mismo autor bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según model card: 26B totales / 4B activos); detalles internos no disponibles |
| Parametros totales | 25.233.142.046 (metadatos del Hub); 26B nominales según model card |
| Parametros activos | 4B (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única build publicada en este repo) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

La información disponible confirma que el modelo es un ajuste del checkpoint `google/gemma-4-26b-a4b-it`, con arquitectura MoE de 26B parámetros totales y 4B activos según la model card. No se detallan en la información proporcionada la composición interna de expertos, el mecanismo de atención ni la longitud de contexto nativa del modelo base.

El ajuste se realizó sobre cinco corpus sintéticos propios del autor, todos bajo Apache-2.0: `flintglass/PrismOPA-Hard-Corpus`, `flintglass/PrismCEL-Hard-Corpus`, `flintglass/PrismPostgres-Hard-Corpus`, `flintglass/PrismNginx-Hard-Corpus` y `flintglass/PrismK8s-Hard-Corpus`. La evaluación se hizo contra motores reales (opa v1.0.1, cel-python, libpg_query, crossplane y validadores de Kubernetes), con 1.000 tareas held-out repartidas en 200 por dominio. El checkpoint final se seleccionó estrictamente por rendimiento en validación (época 1). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta de los datasets ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de políticas OPA/Rego v1 verificables por el motor opa v1.0.1.
- Generación de políticas Google CEL para IAM y entornos cloud, verificables con cel-python.
- Generación de consultas PostgreSQL 16/17 con Row Level Security estricta, validadas con libpg_query.
- Generación de configuraciones Nginx endurecidas (WAF, TLS, rate limiting) validadas mediante crossplane AST.
- Generación de manifiestos Kubernetes endurecidos: PodSecurity, NetworkPolicy y RBAC.
- Reducción del número medio de tokens generados frente al modelo base (913,4 a 590,2 en la media macro, -35,4%).
- Capacidades conversacionales heredadas del modelo base (tag `conversational` en el Hub).
- Compatibilidad con endpoints de inferencia estándar (tag `endpoints_compatible`).
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Revisión automática de políticas OPA/Rego en pipelines de CI: el modelo genera políticas Rego v1 que se validan contra opa v1.0.1 antes de fusionar un PR, lo que permite bloquear cambios que no compilan o que no pasan los casos de prueba del corpus.
- Generación de políticas IAM/CEL para cloud: el modelo produce expresiones CEL verificables con cel-python, útiles para equipos que definen permisos declarativos en plataformas gestionadas.
- Auditoría de consultas PostgreSQL con RLS: el modelo genera SQL con políticas de seguridad a nivel de fila, validado con libpg_query, para revisiones de esquemas multi-tenant antes de aplicar migraciones.
- Endurecimiento de configuraciones Nginx: el modelo produce bloques de configuración con WAF, TLS y rate limiting validados por crossplane AST, útil para revisiones de configuración en entornos perimetrales.
- Generación de manifiestos Kubernetes endurecidos: el modelo crea PodSecurity, NetworkPolicy y RBAC coherentes entre sí, que se validan en un clúster de staging antes de desplegar.
- Oráculo de políticas en local con Ollama: al distribuirse como GGUF Q4_K_M de 15,64 GB, se puede ejecutar con `ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismSec-GGUF:Q4_K_M` en estaciones de trabajo, sin enviar políticas sensibles a APIs externas.
- Asistente de DevSecOps en revisiones de código: integrado en un flujo de revisión, el modelo propone políticas y configuraciones endurecidas y el revisor humano las valida contra el motor correspondiente antes de aplicarlas.

## Benchmarks y rendimiento

Evaluación del autor sobre 1.000 tareas held-out de `hard_test` (200 por dominio), comparando el modelo base `google/gemma-4-26b-a4b-it` con el ajuste PrismSec, con verificación mediante motores reales:

| Dominio | Base | PrismSec | Delta | Tokens medios (base -> ajustado) |
|---|---:|---:|---:|---:|
| PrismOPA (OPA v1.0.1, Rego v1) | 12,50% | 80,00% | +67,50 pts | 481 -> 257 |
| PrismCEL (CEL, IAM/cloud) | 48,00% | 91,00% | +43,00 pts | 297 -> 158 |
| PrismPostgres (libpg_query PG16/17 + RLS estricta) | 100,00% | 100,00% | +0,00 pts | 1237 -> 763 |
| PrismNginx (crossplane AST, WAF/TLS/rate-limit) | 5,50% | 98,00% | +92,50 pts | 1395 -> 1071 |
| PrismK8s (PodSecurity + NetworkPolicy + RBAC) | 33,00% | 99,50% | +66,50 pts | 1158 -> 702 |
| Media macro 5 dominios | 39,80% | 93,70% | +53,90 pts | 913,4 -> 590,2 (-35,4%) |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16 GB para cargar el GGUF Q4_K_M completo (15,64 GB de pesos), más overhead de contexto y KV cache; el tamaño del repositorio es de 16,8 GB.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos, encaja en GPUs con 24 GB o más (por ejemplo, RTX 3090/4090, A10, L4) y en A100/H100 con holgura.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más de VRAM con la cuantización Q4_K_M; en GPUs de 16 GB puede requerir descarga parcial a CPU.
- Opciones de despliegue: llama.cpp y Ollama (tags del repo); también compatible con endpoints estándar (tag `endpoints_compatible`). No se mencionan otras opciones en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismSec-GGUF | 25,2B totales / 4B activos (MoE) | no disponible | 93,70% media macro en 5 dominios DevSecOps | apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-26b-a4b-it (base) | 26B totales / 4B activos (MoE) | no disponible | 39,80% media macro en la misma evaluación | no disponible en la información | Hugging Face (modelo base) |
| flintglass/Gemma-4-26B-A4B-PrismSec | 26B totales / 4B activos (MoE) | no disponible | 93,70% media macro en la misma evaluación | apache-2.0 | Hugging Face (formato original, no GGUF) |

No se han identificado en la información disponible otros modelos comparables de la misma categoría (especialistas en políticas de seguridad sobre MoE de ~26B).

## Limitaciones y advertencias

- Entrenamiento y evaluación 100% sintéticos: los corpus PrismOPA, PrismCEL, PrismPostgres, PrismNginx y PrismK8s son generados por el autor; el rendimiento en políticas reales de producción puede diferir.
- La model card recomienda validar siempre las políticas generadas contra el modelo de amenazas propio y un clúster de staging antes de desplegarlas.
- Riesgo de alucinación en configuraciones de seguridad: aunque la evaluación usa motores reales, el modelo puede producir políticas sintácticamente válidas pero semánticamente incorrectas o inseguras.
- Idioma: solo inglés (`language: en`); no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto: no disponible en la información proporcionada; no se puede asumir una ventana amplia para documentos de política extensos.
- Licencia Apache-2.0: permite uso comercial, pero el usuario debe cumplir las obligaciones de atribución y aviso de cambios.
- Solo se publica la cuantización Q4_K_M; no hay builds Q5, Q8 ni de precisión completa en este repositorio, lo que limita el ajuste fino de la relación calidad/tamaño.
- El modelo base `google/gemma-4-26b-a4b-it` puede tener sus propios términos de uso; conviene revisarlos antes de uso comercial, ya que la información disponible no los detalla.
- Repositorio con 240 descargas y 0 likes en el momento de la consulta: ecosistema de validación limitado por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSec-GGUF
- Modelo ajustado original (no GGUF): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSec
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Corpus PrismOPA: https://huggingface.co/datasets/flintglass/PrismOPA-Hard-Corpus
- Corpus PrismCEL: https://huggingface.co/datasets/flintglass/PrismCEL-Hard-Corpus
- Corpus PrismPostgres: https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus
- Corpus PrismNginx: https://huggingface.co/datasets/flintglass/PrismNginx-Hard-Corpus
- Corpus PrismK8s: https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus
