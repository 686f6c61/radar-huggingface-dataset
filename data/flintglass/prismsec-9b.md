# flintglass/PrismSec-9B

## Resumen

PrismSec-9B es un ajuste fino mediante PEFT LoRA del modelo denso Qwen/Qwen3.5-9B (9B parámetros), desarrollado por flintglass y publicado bajo licencia Apache-2.0. Su propósito es actuar como especialista local en cinco dominios DevSecOps y de políticas de seguridad: OPA Rego v1, Google CEL, PostgreSQL 16/17 con Row-Level Security estricta, NGINX endurecido con WAF/TLS y Kubernetes con PodSecurity, NetworkPolicy y RBAC.

El modelo se entrenó sobre cinco corpus sintéticos propios del autor (PrismOPA, PrismCEL, PrismPostgres, PrismNginx y PrismK8s), todos bajo licencia Apache-2.0, y se evaluó contra compiladores y motores de verificación reales (opa v1.0.1, cel-python, libpg_query, crossplane y validadores de Kubernetes). El checkpoint final se seleccionó en validación (época 2).

Su relevancia radica en que ofrece, en un único modelo de 9B parámetros y ejecutable en local (5,29 GB en GGUF Q4_K_M), una mejora sustancial frente al modelo base en generación de políticas verificables ejecutivamente, con un salto de 61,50% a 93,30% de media macro en el benchmark de cinco dominios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.5-9B) con adaptador PEFT LoRA |
| Parametros totales | 9B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (5,29 GB); safetensors en el repo (0,5 GB, adaptador LoRA) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF (repo separado PrismSec-9B-GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de 9B parámetros, sobre el que se aplica un ajuste fino con PEFT LoRA. El tamaño del repositorio (0,5 GB) corresponde únicamente a los pesos del adaptador, no al modelo completo; el autor publica además una versión GGUF cuantizada en Q4_K_M (5,29 GB) para despliegue local.

El entrenamiento se realizó sobre cinco corpus sintéticos propios, uno por dominio: PrismOPA-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismNginx-Hard-Corpus y PrismK8s-Hard-Corpus. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La característica técnica destacable es la verificación ejecutiva: las políticas generadas se evalúan contra motores reales (opa v1.0.1, cel-python, libpg_query, crossplane y validadores de Kubernetes), lo que permite medir la corrección funcional de las políticas y no solo su similitud textual. El checkpoint se seleccionó estrictamente sobre el conjunto de validación (época 2).

## Capacidades

- Generación de políticas OPA Rego v1 verificables ejecutivamente.
- Generación de políticas Google CEL para IAM y cloud.
- Generación de configuraciones PostgreSQL 16/17 con Row-Level Security estricta.
- Generación de configuraciones NGINX endurecidas con WAF, TLS y rate-limiting.
- Generación de manifiestos de Kubernetes con PodSecurity, NetworkPolicy y RBAC.
- Razonamiento sobre políticas de seguridad y DevSecOps en los cinco dominios cubiertos.
- Capacidades heredadas del modelo base Qwen3.5-9B (generación de texto, código y razonamiento), aunque no se documentan específicamente en la model card.
- Soporte de tool calling, agentes y capacidades multilingües: no documentado en la información disponible.
- Capacidades especiales (modo thinking, visión, audio): no documentadas en la información disponible.

## Casos de uso

- Generación de políticas OPA Rego en CI/CD: el modelo produce políticas Rego v1 que pueden validarse con opa v1.0.1 antes de fusionar un pull request, reduciendo el tiempo de revisión manual de reglas de autorización.
- Auditoría de configuraciones PostgreSQL: dado un esquema y requisitos de aislamiento multi-tenant, el modelo genera políticas de Row-Level Security estrictas y las valida con libpg_query, útil en revisiones de seguridad de bases de datos.
- Endurecimiento de NGINX en producción: el modelo genera configuraciones con cabeceras de seguridad, TLS y rate-limiting que pueden compararse mediante crossplane AST contra la configuración desplegada.
- Revisión de manifiestos de Kubernetes: el modelo analiza y genera PodSecurity, NetworkPolicy y RBAC, validables contra las políticas nativas del clúster antes de aplicar cambios.
- Gestión de identidades y permisos en cloud: el modelo genera políticas CEL para IAM que pueden comprobarse con cel-python, reduciendo errores de permisos excesivos.
- Asistente local de DevSecOps en entornos aislados: al ejecutarse en local con GGUF Q4_K_M (5,29 GB) mediante Ollama, llama.cpp o LM Studio, permite consultar y generar políticas sin enviar información sensible a servicios externos.
- Formación y evaluación de equipos de seguridad: el modelo sirve como oráculo de políticas para comparar soluciones propuestas por desarrolladores frente a las generadas por el modelo en los cinco dominios.

## Benchmarks y rendimiento

Evaluación sobre 1.000 tareas held-out del conjunto hard_test (200 por dominio), comparando el modelo base Qwen/Qwen3.5-9B con PrismSec-9B entrenado, verificado con motores reales:

| Dominio | Base | PrismSec-9B | Delta | Tokens medios |
|---|---:|---:|---:|---:|
| PrismOPA (OPA v1.0.1, 12 casos Rego v1) | 2,00% | 80,00% | +78,00 pts | 398 -> 221 |
| PrismCEL (Google CEL, 12 casos IAM/cloud) | 58,00% | 90,50% | +32,50 pts | 161 -> 127 |
| PrismPostgres (libpg_query PG16/17 + RLS estricta) | 66,00% | 97,00% | +31,00 pts | 698 -> 712 |
| PrismNginx (crossplane AST WAF/TLS/rate-limit) | 98,50% | 100,00% | +1,50 pts | 790 -> 1028 |
| PrismK8s (PodSecurity + NetworkPolicy + RBAC) | 83,00% | 99,00% | +16,00 pts | 728 -> 684 |
| Media macro 5 dominios | 61,50% | 93,30% | +31,80 pts | 555,3 -> 554,2 (-0,2%) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB en GGUF Q4_K_M; en safetensors a precisión completa (FP16) se estiman unos 18 GB para el modelo base de 9B parámetros.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para la versión Q4_K_M; A100, H100 o RTX 4090 para mayor throughput y precisión.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) usando la cuantización Q4_K_M.
- Opciones de despliegue: Ollama, llama.cpp y LM Studio mediante el repo PrismSec-9B-GGUF; vLLM o TGI para despliegue en servidor con los pesos completos y el adaptador LoRA.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en políticas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSec-9B | 9B (denso) | No disponible | 93,30% media macro (5 dominios, verificación ejecutiva) | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B (denso) | No disponible | 61,50% media macro en el mismo benchmark | Apache-2.0 | Hugging Face |
| Alternativas específicas de DevSecOps | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa más directa disponible es frente al propio modelo base, que obtiene 31,80 puntos menos de media macro en el benchmark de verificación ejecutiva. No se han identificado en la información proporcionada otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Entrenamiento y evaluación sobre datos 100% sintéticos: el autor recomienda validar siempre las políticas generadas contra el modelo de amenazas de producción y un clúster de staging antes del despliegue.
- Idioma: el modelo solo declara soporte de inglés (en); el rendimiento en castellano no está documentado.
- Riesgo de alucinación: aunque las políticas se verifican ejecutivamente en el benchmark, el modelo puede generar políticas sintácticamente válidas pero semánticamente incorrectas para el caso de uso concreto.
- Sesgos: no se documentan sesgos específicos; al heredar el modelo base Qwen3.5-9B, puede arrastrar los sesgos de su entrenamiento original.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B debe cumplir su propia licencia, que no se detalla en la información disponible.
- Cobertura limitada a cinco dominios: el rendimiento fuera de OPA, CEL, PostgreSQL RLS, NGINX y Kubernetes no está evaluado.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones o documentos largos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: el modelo es muy reciente (creado el 19 de diciembre de 2026) y carece de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSec-9B
- Versión GGUF: https://huggingface.co/flintglass/PrismSec-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset PrismOPA-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismOPA-Hard-Corpus
- Dataset PrismCEL-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismCEL-Hard-Corpus
- Dataset PrismPostgres-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus
- Dataset PrismNginx-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismNginx-Hard-Corpus
- Dataset PrismK8s-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus
