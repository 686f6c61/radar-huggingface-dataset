# fjolsvin/Qwen3.6-35B-A3B-Esper3.1-tiiny

## Resumen

Qwen3.6-35B-A3B-Esper3.1-tiiny es un fine-tune del modelo Qwen3.6-35B-A3B, un transformer de arquitectura Mixture of Experts (MoE) con 35.951.822.704 parámetros totales, publicado por Valiant Labs y reempaquetado por el usuario fjolsvin para su importación en el dispositivo Tiiny Pocket. El modelo original, Esper 3.1, está especializado en razonamiento de código, arquitectura de software y DevOps, y se distribuye bajo licencia Apache 2.0.

La relevancia de esta variante concreta es doble: por un lado, conserva las capacidades del fine-tune de Valiant Labs (entrenado con datasets de alta dificultad generados con DeepSeek-V3.1-Terminus, DeepSeek-V3.2 y DeepSeek-R1-0528); por otro, el reempaquetado modifica únicamente el `config.json` para que la plataforma de importación de Hugging Face del dispositivo Tiiny lo acepte como fine-tune del modelo de tienda Qwen/Qwen3.6-35B-A3B, sin alterar los pesos.

El pipeline declarado es `image-text-to-text`, aunque la model card no documenta capacidades de visión específicas. El modelo está orientado a inglés (`en`) y su caso de uso principal es la asistencia técnica en entornos de infraestructura y desarrollo de software.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen3.6 (`qwen3_5_moe`) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 71,9 GB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen3.6-35B-A3B, con 35.951.822.704 parámetros totales y activación dispersa (el sufijo A3B sugiere aproximadamente 3.000 millones de parámetros activos por token, aunque el dato exacto no se detalla en la información disponible). El pipeline declarado es `image-text-to-text`, lo que sugiere soporte multimodal en la arquitectura base, si bien la model card no describe el codificador visual ni el entrenamiento multimodal.

El fine-tune Esper 3.1 fue entrenado por Valiant Labs sobre cuatro datasets publicados por sequelbox: Titanium3-DeepSeek-V3.1-Terminus (datos de alta dificultad de DevOps y arquitectura), Tachibana3-Part1-DeepSeek-V3.1-Terminus y Tachibana3-Part2-DeepSeek-V3.2 (razonamiento de código desafiante) y Mitakihara-DeepSeek-R1-0528 (experiencia en IA, MLOps, arquitectura de IA e investigación). No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El reempaquetado `tiiny` no modifica los pesos: solo sustituye el `config.json` por el del modelo base para que la importación en TiinyOS lo reconozca.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable mediante `enable_thinking` en la plantilla de chat (etiquetas think en la salida).
- Generación y razonamiento de código en Python, JavaScript, shell/bash, PowerShell y otros lenguajes.
- Especialización en DevOps e infraestructura: Jenkins, Terraform, Ansible, Docker, Kubernetes, Helm, Grafana, Prometheus.
- Conocimiento de cloud: Azure, AWS y GCP.
- Razonamiento de arquitectura de software y resolución de problemas de ingeniería.
- MLOps, arquitectura de IA e investigación aplicada (según los datasets de entrenamiento).
- Conversación multi-turno y modo instruct/chat.
- Pipeline declarado `image-text-to-text` (capacidad multimodal no documentada en la model card).
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Generación de infraestructura como código: el modelo puede producir configuraciones de Terraform, manifiestos de Kubernetes y playbooks de Ansible; su entrenamiento con datos de alta dificultad de DevOps lo hace adecuado para tareas de aprovisionamiento y orquestación.
- Automatización de pipelines CI/CD: generación y revisión de scripts de Jenkins, GitHub Actions o similares, aprovechando su especialización en herramientas de integración continua.
- Asistencia en operaciones cloud: redacción de políticas IAM, definiciones de infraestructura en AWS, GCP o Azure y scripts de automatización con PowerShell o bash.
- Revisión y depuración de código en producción: el modelo puede analizar fragmentos de código, proponer correcciones y explicar errores en Python o JavaScript, con razonamiento paso a paso en modo thinking.
- Monitorización y observabilidad: generación de dashboards de Grafana, consultas PromQL y reglas de alerta para Prometheus.
- Formación técnica y documentación: explicación de conceptos de arquitectura de software y DevOps, con capacidad de razonamiento extendido para temas complejos.
- Despliegue en dispositivo Tiiny Pocket: el reempaquetado está verificado para importación en TiinyOS 0.1.39, con 5/5 pruebas de humo superadas, lo que permite inferencia local en un dispositivo de escritorio o móvil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card incluye únicamente datos de verificación en dispositivo Tiiny Pocket (TiinyOS 0.1.39, 2026-11-17):

| Metrica | Valor |
|---|---|
| Pruebas de humo superadas | 5/5 |
| Cuota de NPU | 47% |
| Tamano listado por el dispositivo | 72,1 GB |
| TTFT (3719 tokens de prompt) | 4,83 s |
| Prefill | 770,1 tok/s |
| Decode | 26,8 tok/s |

## Requisitos de hardware

- El repo ocupa 71,9 GB en safetensors, por lo que la inferencia en precisión completa requiere al menos ~72 GB de VRAM (o descarga en CPU con memoria suficiente).
- No cabe en GPUs de consumo como RTX 4090 (24 GB) sin cuantización; no se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ) en la información disponible.
- GPU recomendadas para precisión completa: A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- Despliegue verificado en dispositivo Tiiny Pocket con aceleración NPU (47% de cuota), TTFT de 4,83 s y decode de 26,8 tok/s para 3719 tokens de prompt.
- Opciones de despliegue: transformers (librería declarada). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput en servidor: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-35B-A3B-Esper3.1-tiiny | 35.951.822.704 | no disponible | apache-2.0 | Hugging Face (fjolsvin) |
| Qwen/Qwen3.6-35B-A3B (base) | 35B (A3B) | no disponible | no disponible | Hugging Face (Qwen) |
| ValiantLabs/Qwen3.6-35B-A3B-Esper3.1 | 35B (A3B) | no disponible | apache-2.0 | Hugging Face (ValiantLabs) |
| ValiantLabs/Qwen3.6-27B-Esper3.1 | 27B | no disponible | no disponible | Hugging Face (ValiantLabs) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un fine-tune sobre datos generados por modelos DeepSeek, puede heredar sesgos de esos datasets.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir configuraciones de infraestructura o código incorrectos, lo que en entornos de producción requiere revisión humana.
- Idioma: solo se declara inglés (`en`); el rendimiento en castellano no está garantizado.
- Contexto: la longitud de contexto no se especifica en la información disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el reempaquetado `tiiny` es una copia no oficial del modelo de ValiantLabs, por lo que conviene verificar la procedencia de los pesos antes de usarlo en producción.
- El pipeline `image-text-to-text` no está respaldado por documentación sobre capacidades de visión; no se debe asumir soporte multimodal sin validación.
- El modelo está pensado para importación en TiinyOS; su uso fuera de ese ecosistema requiere cargar el `config.json` del modelo base manualmente.
- No se documentan cuantizaciones oficiales, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fjolsvin/Qwen3.6-35B-A3B-Esper3.1-tiiny
- Modelo original de Valiant Labs: https://huggingface.co/ValiantLabs/Qwen3.6-35B-A3B-Esper3.1
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Página de Valiant Labs en Hugging Face: https://huggingface.co/ValiantLabs
- Web de Valiant Labs: http://valiantlabs.ca/
- Dataset Titanium3-DeepSeek-V3.1-Terminus: https://huggingface.co/datasets/sequelbox/Titanium3-DeepSeek-V3.1-Terminus
- Dataset Tachibana3-Part1-DeepSeek-V3.1-Terminus: https://huggingface.co/datasets/sequelbox/Tachibana3-Part1-DeepSeek-V3.1-Terminus
- Dataset Tachibana3-Part2-DeepSeek-V3.2: https://huggingface.co/datasets/sequelbox/Tachibana3-Part2-DeepSeek-V3.2
- Dataset Mitakihara-DeepSeek-R1-0528: https://huggingface.co/datasets/sequelbox/Mitakihara-DeepSeek-R1-0528
- Espacio de apoyo al proyecto: https://huggingface.co/spaces/sequelbox/SupportOpenSource
- Informe de verificación Tiiny: https://huggingface.co/fjolsvin/Qwen3.6-35B-A3B-Esper3.1-tiiny/blob/main/tiiny-verification.md
- Datos crudos de verificación: https://huggingface.co/fjolsvin/Qwen3.6-35B-A3B-Esper3.1-tiiny/blob/main/tiiny-verification.json
