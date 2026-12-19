# flintglass/Gemma-4-26B-A4B-PrismCompose-GGUF

## Resumen

Gemma-4-26B-A4B-PrismCompose-GGUF es la cuantización Q4_K_M en formato GGUF del modelo flintglass/Gemma-4-26B-A4B-PrismCompose, un ajuste fino de google/gemma-4-26b-a4b-it orientado a la generación de ficheros Docker Compose endurecidos (hardened) con verificación de ejecución. Lo publica el usuario flintglass bajo licencia Apache-2.0 y está pensado para inferencia local inmediata en Ollama, llama.cpp y LM Studio.

El modelo parte de una arquitectura MoE de 26B parámetros totales con aproximadamente 4B parámetros activos (denominación A4B), lo que permite ejecutar un modelo de gran tamaño en hardware de consumo mediante cuantización de 4 bits. El repositorio ocupa 16,8 GB y los metadatos del Hub reportan 25.233.142.046 parámetros de pesos completos.

Su relevancia radica en el dominio especializado: según la model card, el ajuste eleva el All-Pass@1 en el conjunto PrismCompose hard_test (n=500) del 52,20 % del modelo base al 98,40 %, un incremento de 46,20 puntos, con resultados idénticos en las dimensiones de esquema oficial, seguridad y resiliencia operativa. Está etiquetado exclusivamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Gemma 4; detalles internos de capas no disponibles |
| Parametros totales | 25.233.142.046 (metadatos del Hub); denominación comercial 26B |
| Parametros activos | ~4B (sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única publicada en este repositorio) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en BF16 fusionado antes de cuantizar |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint google/gemma-4-26b-a4b-it, que emplea una arquitectura de mezcla de expertos con 26B parámetros totales y unos 4B activos por token. La model card no detalla el número de expertos, la configuración de capas ni la ventana de contexto del modelo base, por lo que esos datos figuran como no disponibles.

El entrenamiento de ajuste se realizó sobre el dataset flintglass/PrismCompose-Hard-Corpus, orientado a la composición de stacks Docker Compose con requisitos de seguridad y resiliencia operativa. La model card indica que la evaluación se hizo con el modelo BF16 fusionado antes de aplicar la cuantización Q4_K_M, y que los resultados se verificaron mediante ejecución (etiqueta execution-verified). No se documentan detalles sobre RLHF, DPO ni el número de tokens de entrenamiento.

## Capacidades

- Generación de ficheros Docker Compose v2 endurecidos, con servicios como NGINX, FastAPI, PostgreSQL 16 y Redis.
- Cumplimiento de esquema oficial de Compose (dimensión Official Schema evaluada al 98,40 %).
- Aplicación de buenas prácticas de seguridad en contenedores (dimensión Security al 98,40 %).
- Resiliencia operativa: políticas de reinicio, healthchecks y configuración de red (dimensión Ops Resilience al 98,40 %).
- Generación de configuración de infraestructura DevOps/SRE en inglés.
- Capacidad conversacional (etiqueta conversational en el Hub).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de ejecución local mediante llama.cpp, Ollama y LM Studio.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Generación de stacks Docker Compose para proyectos nuevos: el modelo produce ficheros compose completos con esquema válido y servicios correctamente interconectados, aprovechando su 98,40 % de acierto en Official Schema sobre el corpus de evaluación.
- Endurecimiento de configuraciones existentes: dado su rendimiento en la dimensión Security (98,40 %), es adecuado para revisar y reescribir compose files añadiendo usuarios no root, límites de recursos y redes aisladas.
- Automatización de plantillas de infraestructura en pipelines de CI/CD: al ser un GGUF ejecutable en local, puede integrarse en flujos de validación que generen y comprueben compose files sin depender de APIs externas.
- Asistencia a equipos SRE en configuraciones de servicios de datos: la evaluación cubre PostgreSQL y Redis junto con proxies como NGINX, escenarios habituales en plataformas internas.
- Prototipado rápido en estaciones de trabajo de desarrolladores: con 16,8 GB de repositorio y cuantización Q4_K_M, cabe en GPUs de consumo y permite iterar sin coste de API.
- Generación de documentación operativa derivada de la infraestructura: el modelo puede describir en inglés la topología y las políticas de seguridad de un stack a partir de su compose file.
- Evaluación comparativa de configuraciones: su naturaleza conversacional permite pedir variantes (por ejemplo, con o sin Redis) y comparar resultados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre PrismCompose hard_test (n=500, BF16 fusionado antes de Q4_K_M):

| Modelo | All-Pass@1 | Official Schema | Security | Ops Resilience | Tokens medios |
|---|---:|---:|---:|---:|---:|
| DeepSeek-V3.2 (Frontier) | 100,00 % | 100,00 % | 100,00 % | 100,00 % | 874,9 |
| Gemma-4-31B-IT (Frontier) | 99,60 % | 99,60 % | 99,60 % | 99,60 % | 914,9 |
| Gemma-4-26B-A4B-PrismCompose (26B MoE, 4B activos) | 98,40 % | 98,40 % | 98,40 % | 98,40 % | 1023,5 |
| Qwen3.8-27B (Frontier) | 98,20 % | 98,20 % | 100,00 % | 99,80 % | 971,4 |
| Qwen3.6-35B-A3B (Frontier) | 97,80 % | 99,00 % | 99,00 % | 99,80 % | 952,6 |
| GPT-OSS-120B (Frontier) | 77,40 % | 85,60 % | 92,40 % | 82,00 % | 1676,6 |
| google/gemma-4-26b-a4b-it (Base) | 52,20 % | 52,20 % | 52,60 % | 52,60 % | 1653,0 |

El salto respecto al modelo base es de +46,20 puntos en All-Pass@1, y el modelo supera a GPT-OSS-120B en todas las dimensiones evaluadas con un coste medio de tokens menor (1023,5 frente a 1676,6). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF Q4_K_M ocupa 16,8 GB, por lo que se necesita aproximadamente esa cantidad de memoria más el margen de contexto activo; con 24 GB de VRAM hay holgura para contextos moderados.
- GPU recomendadas: RTX 3090, RTX 4090 (24 GB) o superiores para ejecución cómoda completamente en GPU; A100/H100 para despliegues con mayor concurrencia o contexto.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o más con la cuantización Q4_K_M; en tarjetas de 16 GB requeriría cuantizaciones más agresivas no publicadas en este repositorio o descarga parcial a CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismCompose-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`) y LM Studio.
- Latencia y throughput estimados: no disponibles; al ser un MoE con ~4B parámetros activos se espera un rendimiento sensiblemente mayor que un modelo denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Pass@1 (PrismCompose hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismCompose-GGUF | 26B totales, ~4B activos | no disponible | 98,40 % | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-26b-a4b-it | 26B totales, ~4B activos | no disponible | 52,20 % | no disponible en la ficha | Modelo base en Hugging Face |
| Gemma-4-31B-IT | 31B (denso, según denominación) | no disponible | 99,60 % | no disponible en la ficha | Frontier |
| Qwen3.8-27B | 27B | no disponible | 98,20 % | no disponible en la ficha | Frontier |
| Qwen3.6-35B-A3B | 35B totales, ~3B activos | no disponible | 97,80 % | no disponible en la ficha | Frontier |
| GPT-OSS-120B | 120B | no disponible | 77,40 % | no disponible en la ficha | Frontier |

La comparativa se limita al benchmark de dominio publicado por el autor; no hay datos de contexto ni licencias de los modelos de referencia en la información disponible.

## Limitaciones y advertencias

- Idioma: el modelo está etiquetado exclusivamente para inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior.
- Dominio restringido: el ajuste está especializado en Docker Compose y DevOps; su comportamiento en tareas generales de código o razonamiento no se ha evaluado en la información disponible.
- Riesgo de alucinación: aunque la etiqueta execution-verified indica verificación por ejecución en el corpus de evaluación, no garantiza que las configuraciones generadas sean correctas en entornos reales; conviene validar con `docker compose config` y pruebas de despliegue.
- Sesgos: no se documentan análisis de sesgo; el corpus de entrenamiento es específico y puede sesgar las respuestas hacia los patrones de ese dataset.
- Licencia: Apache-2.0 permite uso comercial, pero se debe verificar que la licencia del modelo base (google/gemma-4-26b-a4b-it) sea compatible, ya que la ficha no la detalla.
- Cuantización: solo se publica Q4_K_M; la pérdida de precisión frente a BF16 en tareas fuera del dominio evaluado no está medida.
- Contexto: la longitud de contexto no está disponible, lo que dificulta planificar conversaciones o ficheros compose muy extensos.
- Repositorio recién creado (2026-12-19) con 0 descargas y 0 likes: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCompose-GGUF
- Modelo base del ajuste: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCompose
- Dataset de entrenamiento: flintglass/PrismCompose-Hard-Corpus (referenciado en la model card; URL no proporcionada)
