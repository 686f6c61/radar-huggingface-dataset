# flintglass/PrismCloud-9B-GGUF

## Resumen
PrismCloud-9B-GGUF es la cuantización Q4_K_M en formato GGUF de PrismCloud-9B, un modelo de lenguaje de 8.953.803.264 parámetros (aproximadamente 9B) desarrollado por flintglass y derivado de Qwen/Qwen3.5-9B. Está especializado en dominios DevOps y cloud-native: GitHub Actions, Kubernetes, Dockerfiles multi-stage, Terraform HCL2, Proto3/gRPC, PostgreSQL 16/17 con RLS, Google CEL y Prometheus PromQL.

El modelo se entrenó con corpus específicos por dominio (PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, etc.) y se validó con oráculos de compilación/ejecución reales sobre 1.600 pruebas. Según la model card, mejora el macro promedio de 8 dominios de 58,81% a 90,00% (+31,19 puntos) respecto al modelo base Qwen3.5-9B.

Su relevancia radica en ofrecer un único GGUF local, ejecutable con llama.cpp u Ollama, que cubre tareas de infraestructura y políticas donde los modelos generalistas rinden peor (por ejemplo, Proto3 pasa de 9,50% a 87,50%). La licencia es Apache-2.0 y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 5,7 GB) |

## Arquitectura y entrenamiento
La información disponible indica que PrismCloud-9B-GGUF es una cuantización Q4_K_M de flintglass/PrismCloud-9B, cuyo modelo base es Qwen/Qwen3.5-9B. No se detallan en la model card la arquitectura interna (número de capas, atención, tipo de positional encoding) ni el proceso de entrenamiento (número de tokens, composición exacta del dataset, uso de RLHF/DPO o SFT).

Sí se documenta que el entrenamiento se apoyó en ocho corpus específicos por dominio (PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus y PrismPromQL-Hard-Corpus) y que la evaluación se realizó con oráculos de compilación/ejecución reales (compilador de protoc, parser de PromQL en Rust, libpg_query para PostgreSQL 17, etc.). La cuantización Q4_K_M se aplicó tras fusionar el modelo en BF16.

## Capacidades
- Generación de configuración de GitHub Actions (workflows CI/CD) verificada contra ejecución real.
- Generación de YAML multi-documento de Kubernetes.
- Generación de Dockerfiles multi-stage.
- Generación de Terraform HCL2 para AWS, GCP y Azure.
- Generación de definiciones Proto3 y servicios gRPC compatibles con protoc.
- Generación de consultas y esquemas PostgreSQL 16/17, incluidas políticas RLS.
- Generación de políticas en Google CEL.
- Generación de consultas PromQL compatibles con promql-parser.
- Ejecución verificada ("execution-verified") como metodología de entrenamiento/evaluación.
- Conversacional (tag `conversational` en el Hub).
- Compatible con endpoints (`endpoints_compatible`).
- Capacidades de tool calling, agentes o razonamiento multi-paso: no disponibles explícitamente en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según la metadata.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Generación de workflows de GitHub Actions en pipelines de CI/CD: el modelo produce YAML de workflows validado contra ejecución real (90,50% All-Pass@1 en PrismGHA), adecuado para asistentes que proponen o corrigen workflows en repositorios.
- Autoría de manifiestos de Kubernetes: genera YAML multi-documento (Deployments, Services, NetworkPolicies) con 100% de acierto en PrismK8s, útil en plataformas internas que generan manifiestos a partir de descripciones.
- Creación de Dockerfiles multi-stage optimizados: 100% All-Pass@1 en PrismDocker, aplicable a herramientas que generan imágenes endurecidas para Python, Go o Node.
- Generación de Terraform HCL2 multi-cloud: 77,00% en PrismTerraform, útil como asistente en revisiones de infraestructura como código para AWS, GCP y Azure.
- Definición de contratos gRPC/Proto3: 87,50% en PrismProto frente al 9,50% del base, adecuado para generar stubs y mensajes compatibles con protoc en equipos de microservicios.
- Redacción de consultas y políticas PostgreSQL con RLS: 96,50% en PrismPostgres, aplicable a asistentes de bases de datos que generan migraciones o políticas de seguridad a nivel de fila.
- Generación de políticas CEL para control de acceso: 86,50% en PrismCEL, útil en gateways y sistemas de autorización que evalúan expresiones CEL.
- Construcción de consultas PromQL para alertas y dashboards: 82,00% en PrismPromQL, adecuado para asistentes de observabilidad integrados con Thanos/Prometheus.
- Despliegue local en estaciones de trabajo de desarrolladores mediante Ollama o llama.cpp, sin dependencia de API externa, gracias al formato GGUF Q4_K_M.

## Benchmarks y rendimiento

Resultados publicados en la model card (n = 1.600 pruebas de compilación/ejecución reales, 200 por dominio; BF16 fusionado antes de Q4_K_M):

| Dominio (oráculo de verificación) | Base Qwen/Qwen3.5-9B | PrismCloud-9B | Ganancia | Mejor frontier zero-shot (n=500) |
|---|---:|---:|---:|---|
| PrismGHA (GitHub Actions CI/CD) | 68,00% | 90,50% | +22,50 pts | no disponible |
| PrismK8s (Kubernetes multi-doc YAML) | 83,00% | 100,00% | +17,00 pts | no disponible |
| PrismDocker (Dockerfiles multi-stage) | 97,50% | 100,00% | +2,50 pts | no disponible |
| PrismTerraform (AWS/GCP/Azure HCL2) | 60,00% | 77,00% | +17,00 pts | GPT-OSS-120B (87,60%) |
| PrismProto (protoc Proto3 + gRPC) | 9,50% | 87,50% | +78,00 pts | DeepSeek-V3.2 (86,60%) |
| PrismPostgres (libpg_query PG17 + RLS) | 66,00% | 96,50% | +30,50 pts | Gemma-4-31B-IT (99,80%) |
| PrismCEL (Google CEL, 12 casos) | 58,00% | 86,50% | +28,50 pts | Qwen3.8-27B (90,00%) |
| PrismPromQL (Rust promql-parser + TSDB) | 28,50% | 82,00% | +53,50 pts | Gemma-4-31B-IT (68,00%) |
| Macro 8 dominios (n=1.600) | 58,81% | 90,00% | +31,19 pts | no disponible |

No se han publicado en la información disponible resultados de benchmarks generalistas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo GGUF pesa 5,7 GB en Q4_K_M; con overhead de contexto y KV cache, se estima un rango aproximado de 6-8 GB de VRAM para contextos moderados (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: por tamaño del archivo Q4_K_M (5,7 GB), es plausible su ejecución en GPUs de consumo con 8 GB o más de VRAM (por ejemplo, RTX 3060/4060 de 8 GB o superiores), aunque el autor no lo documenta explícitamente.
- Opciones de despliegue: llama.cpp (`llama-cli -hf flintglass/PrismCloud-9B-GGUF -hff PrismCloud-9B-Q4_K_M.gguf`) y Ollama (`ollama run hf.co/flintglass/PrismCloud-9B-GGUF:Q4_K_M`). vLLM, TGI u otros backends no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en dominios DevOps | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCloud-9B-GGUF | ~9B | no disponible | Macro 90,00% (8 dominios, oráculos reales) | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Macro 58,81% | no disponible en esta ficha | HF |
| GPT-OSS-120B | ~120B | no disponible | Terraform 87,60% (zero-shot) | no disponible en esta ficha | no disponible en esta ficha |
| DeepSeek-V3.2 | no disponible | no disponible | Proto3 86,60% (zero-shot) | no disponible en esta ficha | no disponible en esta ficha |
| Gemma-4-31B-IT | ~31B | no disponible | Postgres 99,80%, PromQL 68,00% (zero-shot) | no disponible en esta ficha | no disponible en esta ficha |
| Qwen3.8-27B | ~27B | no disponible | CEL 90,00% (zero-shot) | no disponible en esta ficha | no disponible en esta ficha |

La comparativa con modelos frontier se limita a los datos zero-shot publicados en la model card (n=500 por dominio) y no cubre todos los dominios. No se dispone de comparativas detalladas con otros modelos de 9B especializados en DevOps.

## Limitaciones y advertencias
- Idioma: el modelo está declarado únicamente en inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Longitud de contexto: no disponible en la información proporcionada, lo que impide garantizar el manejo de repositorios o manifiestos extensos.
- Riesgo de alucinación: aunque la evaluación se basa en oráculos de ejecución real, los porcentajes de acierto no son del 100% en ningún dominio (Terraform 77,00%, PromQL 82,00%, CEL 86,50%), por lo que las salidas deben validarse antes de aplicarse en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución y las licencias del modelo base Qwen/Qwen3.5-9B, cuya licencia no se detalla en esta ficha.
- Estado del repositorio: 0 descargas y 0 likes en el Hub en el momento de la consulta; el modelo es muy reciente (creado el 2026-12-18), por lo que la validación independiente es escasa.
- Capacidades no documentadas: no hay información sobre tool calling, agentes, razonamiento multi-paso, visión o audio; no asumir su disponibilidad en producción.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al modelo BF16 fusionado; los benchmarks publicados corresponden al modelo fusionado antes de cuantizar, no necesariamente al GGUF Q4_K_M.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismCloud-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCloud-9B
- Dataset PrismGHA-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismGHA-Hard-Corpus
- Dataset PrismK8s-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus
- Dataset PrismDocker-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismDocker-Hard-Corpus
- Dataset PrismTerraform-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismTerraform-Hard-Corpus
- Dataset PrismProto-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismProto-Hard-Corpus
- Dataset PrismPostgres-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus
- Dataset PrismCEL-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismCEL-Hard-Corpus
- Dataset PrismPromQL-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismPromQL-Hard-Corpus
