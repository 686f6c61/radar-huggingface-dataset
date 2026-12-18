# flintglass/PrismCFN-9B-GGUF

## Resumen

PrismCFN-9B-GGUF es la cuantización `Q4_K_M` en formato GGUF del modelo `flintglass/PrismCFN-9B`, un modelo de ~8.950 millones de parámetros especializado en la generación y validación de plantillas de AWS CloudFormation. Lo desarrolla el usuario `flintglass` y está pensado para ejecutarse localmente en Ollama, llama.cpp y LM Studio, sin necesidad de infraestructura en la nube.

El modelo ataca un problema muy concreto del sector DevOps/SRE: la generación de infraestructura como código (IaC) que no solo sea sintácticamente válida, sino que pase validaciones reales (`cfn-lint`), cumpla requisitos de seguridad y tenga un cableado correcto entre recursos. Según la model card, sobre el conjunto de evaluación `PrismCFN hard_test` (n=500) alcanza un 100% de All-Pass@1, frente al 7,20% de la base `Qwen/Qwen3.5-9B` y resultados muy inferiores de modelos frontera como DeepSeek-V3.2 o GPT-OSS-120B.

La relevancia actual radica en que demuestra que un modelo de ~9B, cuantizado a 4 bits y ejecutable en hardware de consumo, puede superar a modelos mucho mayores en una tarea de dominio estrecho cuando el entrenamiento está orientado a la verificación de ejecución. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: flintglass/PrismCFN-9B; no se detalla en la información proporcionada) |
| Parámetros totales | 8.953.803.264 (~9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors presumiblemente, no confirmado |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base `flintglass/PrismCFN-9B` (no se especifica si es un transformer denso, MoE o híbrido). Se conoce que el modelo base fue entrenado o ajustado sobre el dataset `flintglass/PrismCFN-Hard-Corpus`, orientado a tareas de generación de CloudFormation con verificación de ejecución ("execution-verified"). No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable es el enfoque de "execution-verified": el modelo se evalúa con métricas de validez real (`cfn-lint`), seguridad y cableado de recursos, no solo con coincidencia textual. La cuantización Q4_K_M se aplicó tras fusionar el modelo en BF16, según indica la model card. No se mencionan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de plantillas de AWS CloudFormation (YAML/JSON) para stacks serverless, S3, SQS con DLQ, Lambda, etc.
- Validación implícita de sintaxis y buenas prácticas mediante entrenamiento con `cfn-lint`.
- Razonamiento sobre seguridad en IaC (políticas, permisos, exposición de recursos).
- Cableado correcto de recursos (referencias entre S3, SQS, Lambda, IAM, etc.).
- Conversación multi-turno (tag `conversational`).
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el tag `execution-verified` sugiere verificación de resultados, pero no se detalla.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Generación de stacks CloudFormation en pipelines de CI/CD: el modelo produce plantillas que pasan `cfn-lint` con alta tasa de éxito, reduciendo la iteración manual en revisiones de infraestructura.
- Asistente local para SRE/DevOps: ejecutado con Ollama en una estación de trabajo, permite generar y revisar IaC sin enviar datos sensibles a la nube.
- Revisión de seguridad de plantillas existentes: el modelo está entrenado para detectar problemas de seguridad (métrica Security del 100% en la evaluación), útil en auditorías previas a despliegue.
- Generación de infraestructura serverless con DLQ: la model card muestra un ejemplo explícito de stack S3 + SQS DLQ + Lambda, un patrón común en arquitecturas event-driven.
- Formación y onboarding de equipos: permite a desarrolladores menos familiarizados con CloudFormation obtener plantillas válidas y explicaciones en inglés.
- Prototipado rápido de arquitecturas AWS: al ser un GGUF de 5,7 GB, se puede ejecutar en portátiles con GPU de consumo para experimentar con diseños de infraestructura antes de llevarlos a producción.
- Integración en herramientas de edición (LM Studio): asistencia inline en el editor para escribir recursos CloudFormation con validación inmediata.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `PrismCFN hard_test` (n=500, BF16 fusionado antes de Q4_K_M):

| Modelo | All-Pass@1 | Valid `cfn-lint` | Security | Wiring | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismCFN-9B (9B) | 100,00% | 100,00% | 100,00% | 100,00% | 1181,5 |
| DeepSeek-V3.2 (Frontier) | 49,60% | 49,60% | 92,40% | 93,40% | 1471,7 |
| Qwen3.6-35B-A3B (Frontier) | 33,40% | 34,20% | 77,80% | 97,00% | 1317,9 |
| Qwen3.8-27B (Frontier) | 26,20% | 26,80% | 91,40% | 93,80% | 1348,2 |
| Gemma-4-31B-IT (Frontier) | 21,20% | 23,00% | 81,40% | 96,60% | 1143,4 |
| GPT-OSS-120B (Frontier) | 11,60% | 22,00% | 57,20% | 47,60% | 1971,0 |
| Qwen/Qwen3.5-9B (Base) | 7,20% | 11,00% | 46,80% | 76,20% | 1639,0 |

La model card destaca una mejora de All-Pass@1 de 7,20% a 100,00% (+92,80 puntos) respecto a la base Qwen3.5-9B. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 5,7 GB; con Q4_K_M se estima un consumo de VRAM en torno a 6-8 GB incluyendo overhead de contexto (estimación orientativa, no confirmada en la información).
- GPU recomendadas: no disponible explícitamente; por tamaño, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090; en datacenter, A100/H100 con holgura.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 8 GB o más de VRAM (no confirmado).
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/PrismCFN-9B-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`), LM Studio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCFN-9B-GGUF | ~9B | no disponible | 100,00% | Apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-9B | ~9B | no disponible | 7,20% | no disponible | Hugging Face |
| Qwen3.6-35B-A3B | 35B (MoE) | no disponible | 33,40% | no disponible | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 21,20% | no disponible | Hugging Face |

La comparativa se limita al benchmark de dominio `PrismCFN hard_test`; no hay datos de benchmarks generales para comparar en otras tareas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: el modelo está especializado en CloudFormation; fuera de ese dominio su comportamiento no está evaluado y puede degradarse.
- Limitaciones de contexto o idioma: solo inglés; longitud de contexto no documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; revisar obligaciones de la licencia.
- Caveats para producción: los resultados del 100% provienen de un conjunto de evaluación propio (`PrismCFN hard_test`, n=500) publicado por el autor; no hay validación independiente. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de adopción verificable. No se documenta la arquitectura base ni el proceso de entrenamiento, lo que dificulta auditar su comportamiento.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al BF16; los resultados reportados se obtuvieron fusionando BF16 antes de cuantizar, no necesariamente idénticos en la versión GGUF final.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismCFN-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCFN-9B
- Dataset: https://huggingface.co/datasets/flintglass/PrismCFN-Hard-Corpus
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
