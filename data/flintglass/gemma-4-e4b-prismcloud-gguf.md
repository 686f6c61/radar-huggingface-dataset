# flintglass/Gemma-4-E4B-PrismCloud-GGUF

## Resumen

Gemma-4-E4B-PrismCloud-GGUF es la cuantización en formato GGUF Q4_K_M del modelo flintglass/Gemma-4-E4B-PrismCloud, un ajuste fino de google/gemma-4-e4b-it orientado a tareas de DevOps, cloud-native y datos. Lo publica el usuario flintglass y está pensado para ejecutarse localmente con llama.cpp u Ollama, sin depender de infraestructura en la nube.

El modelo cubre ocho dominios concretos: GitHub Actions, Kubernetes YAML, Dockerfiles multi-stage, Terraform HCL2, Proto3/gRPC, PostgreSQL 16/17 con RLS, Google CEL y PromQL. Según la model card, se entrenó sobre corpus propios de cada dominio con verificación por ejecución (compiladores y oráculos reales), lo que eleva el macro All-Pass@1 del 52,31% del modelo base al 86,81%, con ganancias especialmente grandes en Proto3 (+84 puntos) y PromQL (+67 puntos).

El repositorio pesa 5,3 GB y los metadatos del Hub indican 7.463.013.674 parámetros de pesos completos. La licencia es Apache-2.0 y el único idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-e4b-it; detalles internos no disponibles) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors/BF16 |

## Arquitectura y entrenamiento

La ficha del repositorio no documenta la arquitectura interna más allá de indicar que deriva de google/gemma-4-e4b-it, un transformer de la familia Gemma 4. El proceso de ajuste fino se realizó sobre ocho corpus propios (PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus y PrismPromQL-Hard-Corpus) con un enfoque de verificación por ejecución: las salidas se validan contra compiladores y oráculos reales (protoc, libpg_query, promql-parser, entre otros).

La cuantización Q4_K_M se aplicó sobre el modelo fusionado en BF16, según indica la model card. No se especifican el número de tokens de entrenamiento, la composición exacta de los datasets, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto técnico en inglés orientado a configuración e infraestructura.
- Generación y corrección de workflows de GitHub Actions.
- Generación de manifiestos Kubernetes multi-documento en YAML.
- Generación de Dockerfiles multi-stage.
- Generación de Terraform HCL2 para AWS, GCP y Azure.
- Generación de definiciones Proto3 y servicios gRPC.
- Generación de consultas y políticas PostgreSQL 16/17, incluidas políticas RLS.
- Generación de expresiones Google CEL.
- Generación de consultas PromQL.
- Formato conversacional (etiqueta `conversational` en el Hub).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Generación de pipelines de CI/CD: el modelo produce workflows de GitHub Actions validados contra un oráculo de ejecución, con un 86% de All-Pass@1 en el dominio PrismGHA, lo que lo hace útil para autocompletar o revisar ficheros `.github/workflows` en repositorios.
- Autoría de manifiestos Kubernetes: con un 99,5% de All-Pass@1 en PrismK8s, puede generar YAML multi-documento (Deployments, Services, ConfigMaps) que pasan validación sintáctica y semántica sin intervención humana en la mayoría de casos.
- Infraestructura como código con Terraform: útil para esbozar recursos HCL2 en AWS, GCP o Azure; el 61,5% de acierto indica que conviene revisar el resultado antes de aplicar cambios en producción.
- Definición de APIs gRPC: con un 88% en Proto3, el modelo es adecuado para generar ficheros `.proto` y stubs iniciales, reduciendo el trabajo boilerplate en proyectos de microservicios.
- Políticas de seguridad en bases de datos: puede redactar políticas RLS y consultas PostgreSQL 16/17 (96% en PrismPostgres), integrable en revisiones de migraciones o en asistentes de DBA.
- Reglas de autorización con CEL: con un 86% en PrismCEL, encaja en la generación de políticas para sistemas que usan Google Common Expression Language (por ejemplo, control de acceso en APIs).
- Monitorización y alertas: con un 85% en PromQL, puede generar consultas y reglas de alerta para Prometheus, útil en herramientas de SRE que asisten en la creación de dashboards.
- Despliegue local en estaciones de trabajo: al ser un único GGUF Q4_K_M de unos 5 GB, puede ejecutarse con Ollama o llama.cpp en portátiles y servidores modestos para asistencia offline en tareas DevOps.

## Benchmarks y rendimiento

Resultados publicados en la model card (n = 1.600 pruebas de ejecución reales, 200 por dominio):

| Dominio (oráculo de verificación) | Base google/gemma-4-e4b-it | Gemma-4-E4B-PrismCloud | Ganancia |
|---|---:|---:|---:|
| PrismGHA (GitHub Actions) | 49,00% | 86,00% | +37,00 pts |
| PrismK8s (Kubernetes multi-doc YAML) | 79,00% | 99,50% | +20,50 pts |
| PrismDocker (Dockerfiles multi-stage) | 93,00% | 92,50% | -0,50 pts |
| PrismTerraform (HCL2 AWS/GCP/Azure) | 39,00% | 61,50% | +22,50 pts |
| PrismProto (protoc Proto3 + gRPC) | 4,00% | 88,00% | +84,00 pts |
| PrismPostgres (libpg_query PG17 + RLS) | 100,00% | 96,00% | -4,00 pts |
| PrismCEL (Google CEL, 12 casos) | 36,50% | 86,00% | +49,50 pts |
| PrismPromQL (promql-parser + TSDB) | 18,00% | 85,00% | +67,00 pts |
| Macro media 8 dominios | 52,31% | 86,81% | +34,50 pts |

La model card menciona además comparaciones zero-shot con modelos frontera (n = 500) en algunos dominios: GPT-OSS-120B obtiene 87,60% en PrismTerraform, DeepSeek-V3.2 un 86,60% en PrismProto, Gemma-4-31B-IT un 99,80% en PrismPostgres y 68,00% en PrismPromQL, y Qwen3.8-27B un 90,00% en PrismCEL.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4,5-5 GB en Q4_K_M (tamaño del repo 5,3 GB), más overhead de contexto según la ventana efectiva.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o más; RTX 3060, RTX 4060, RTX 4090 funcionan sin problema. En A100/H100 el modelo queda sobredimensionado para la GPU, pero es válido para servir muchas instancias en paralelo.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismCloud-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF (koboldcpp, text-generation-webui). vLLM y TGI no consumen GGUF de forma nativa, aunque existen conversiones.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en dominios DevOps | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismCloud-GGUF (Q4_K_M) | 7,46 B (pesos completos) | no disponible | Macro 86,81% en 8 dominios (n=1.600) | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-e4b-it (base) | familia E4B de Gemma 4 | no disponible | Macro 52,31% en los mismos 8 dominios | Gemma license (según base) | Hugging Face |
| Gemma-4-31B-IT | 31 B (aprox.) | no disponible | 99,80% en PrismPostgres, 68,00% en PrismPromQL | Gemma license | Hugging Face |
| GPT-OSS-120B | 120 B | no disponible | 87,60% en PrismTerraform | según proveedor | Hugging Face / API |
| DeepSeek-V3.2 | no disponible | no disponible | 86,60% en PrismProto | según proveedor | Hugging Face / API |

La comparación directa con el base muestra la ganancia del ajuste fino; frente a modelos frontera de mayor tamaño, PrismCloud compite en varios dominios (K8s, Proto3, CEL) pese a ser mucho más pequeño, aunque queda por detrás en Terraform y Postgres.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al derivar de Gemma 4 hereda los sesgos del modelo base.
- Riesgo de alucinación: presente en cualquier LLM; en dominios con All-Pass@1 inferior al 90% (Terraform 61,5%, PromQL 85%, CEL 86%, GHA 86%) conviene validar las salidas con compiladores o linters antes de aplicarlas en producción.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no está documentada, por lo que no se puede garantizar el manejo de ficheros de configuración muy extensos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base (google/gemma-4-e4b-it) puede arrastrar los términos de la licencia Gemma; conviene revisar la compatibilidad antes de redistribuir.
- Caveats para producción: el modelo está especializado en ocho dominios concretos; fuera de ellos su rendimiento no está medido. El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad. La model card no documenta hiperparámetros de entrenamiento ni composición exacta de los datasets.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCloud-GGUF
- Modelo base (BF16): https://huggingface.co/flintglass/Gemma-4-E4B-PrismCloud
- Modelo original: https://huggingface.co/google/gemma-4-e4b-it
- Datasets de entrenamiento: flintglass/PrismGHA-Hard-Corpus, flintglass/PrismK8s-Hard-Corpus, flintglass/PrismDocker-Hard-Corpus, flintglass/PrismTerraform-Hard-Corpus, flintglass/PrismProto-Hard-Corpus, flintglass/PrismPostgres-Hard-Corpus, flintglass/PrismCEL-Hard-Corpus, flintglass/PrismPromQL-Hard-Corpus (todos en https://huggingface.co/flintglass)
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
