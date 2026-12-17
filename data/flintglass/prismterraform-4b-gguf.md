# flintglass/PrismTerraform-4B-GGUF

## Resumen

PrismTerraform-4B-GGUF es la cuantización GGUF `Q4_K_M` del modelo `flintglass/PrismTerraform-4B`, un ajuste fino de `Qwen/Qwen3.5-4B` especializado en generación de código Terraform (HCL2) con foco en seguridad en la nube y buenas prácticas de DevOps. Lo publica el usuario flintglass y se distribuye bajo licencia Apache 2.0, con un único archivo de pesos de 2,55 GB (~2,7 GB de repositorio).

El modelo está pensado para tareas de infraestructura como código: escribir módulos Terraform válidos sintácticamente, verificar referencias entre recursos y aplicar controles de seguridad (por ejemplo, cifrado con KMS o políticas de bucket S3). Según la model card, alcanza un 84,20 % de All-Pass@1 en el conjunto de evaluación sintético `hard_test` (n = 500), lo que supone +42,00 puntos sobre el modelo base Qwen3.5-4B (42,20 %).

Su relevancia práctica reside en que ofrece calidad de modelos mucho mayores (comparable a GPT-OSS-120B o Qwen3.6-35B-A3B en esa misma evaluación) en un checkpoint de ~4B parámetros cuantizado a 4 bits, ejecutable en hardware de consumo con `llama.cpp` u Ollama. Los metadatos del Hub indican 4.205.751.296 parámetros totales en el checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado en este repo) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2,55 GB); el modelo original se publica en BF16 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint base `Qwen/Qwen3.5-4B`, una arquitectura transformer densa de ~4,2B parámetros. La model card no detalla la arquitectura interna del base ni innovaciones técnicas concretas (atención lineal, decodificación especulativa, etc.), por lo que esos datos quedan como no disponibles.

El entrenamiento se realizó sobre el dataset `flintglass/PrismTerraform-Hard-Corpus`, un corpus sintético centrado en Terraform/HCL2, DevOps y seguridad en la nube. La evaluación se hizo sobre el split `hard_test` (n = 500) con dominios cloud sintéticos estrictamente disjuntos del entrenamiento, según la nota de divulgación de la model card. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El checkpoint publicado aquí es una fusión (merged) del ajuste fino, cuantizada posteriormente a `Q4_K_M`; las métricas reportadas se midieron sobre el checkpoint BF16 fusionado antes de cuantizar.

## Capacidades

- Generación de código Terraform/HCL2: módulos, recursos, variables, outputs y providers.
- Validación implícita de sintaxis HCL2 (métrica "Valid HCL2" del 92,20 % en `hard_test`).
- Gestión de referencias y contratos entre recursos (métrica "Refs & Contract" del 86,40 %).
- Aplicación de controles de seguridad cloud (métrica "Cloud Security" del 91,60 %): cifrado KMS, políticas de S3, etc.
- Higiene de código HCL2 (métrica "HCL2 Hygiene" del 90,60 %): formato, nombres, estructura.
- Generación de texto conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Generación de módulos Terraform reutilizables: el modelo produce HCL2 válido con providers, variables y outputs; su 92,20 % en Valid HCL2 lo hace adecuado para borradores que luego se revisan en un PR.
- Revisión de seguridad de infraestructura como código: con un 91,60 % en Cloud Security, puede proponer o corregir configuraciones de cifrado KMS, políticas de bucket S3 y roles IAM en pipelines de revisión.
- Asistente de infraestructura en el IDE: integrado vía Ollama o `llama.cpp`, completa recursos y corrige referencias entre módulos (86,40 % en Refs & Contract) mientras el desarrollador escribe.
- Generación de plantillas para entornos cloud sintéticos o de laboratorio: útil en equipos que necesitan scaffolding rápido de infraestructura de pruebas con buenas prácticas por defecto.
- Automatización de tareas DevOps en CI: el modelo puede generar fragmentos de configuración para pipelines que aprovisionan recursos, reduciendo el tiempo de escritura manual de HCL.
- Formación y documentación técnica: explicar patrones de Terraform y seguridad cloud en inglés, dado su entrenamiento específico en el dominio.
- Prototipado en local sin GPU dedicada: al ser un GGUF Q4_K_M de 2,55 GB, permite experimentar con generación de Terraform en portátiles con CPU o GPUs de gama media.

## Benchmarks y rendimiento

Métricas del `hard_test` (n = 500) reportadas en la model card, medidas sobre el checkpoint BF16 fusionado antes de la cuantización:

| Modelo | All-Pass@1 | Valid HCL2 | Refs & Contract | Cloud Security | HCL2 Hygiene | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| **PrismTerraform-4B (BF16)** | **84,20 %** | **92,20 %** | **86,40 %** | **91,60 %** | **90,60 %** | **1088,0** |
| Qwen/Qwen3.5-4B (base) | 42,20 % | 66,00 % | 49,80 % | 62,00 % | 58,20 % | 1214,9 |
| GPT-OSS-120B | 87,60 % | 90,80 % | 88,20 % | 90,80 % | 90,20 % | 1220,3 |
| Qwen3.6-35B-A3B | 84,20 % | 87,40 % | 85,00 % | 87,20 % | 86,80 % | 1238,1 |
| DeepSeek-V3.2 | 79,40 % | 80,80 % | 80,20 % | 80,80 % | 80,00 % | 1230,1 |
| Qwen3.8-27B | 72,60 % | 75,20 % | 73,20 % | 75,20 % | 74,60 % | 1174,0 |
| Gemma-4-31B-IT | 66,20 % | 67,80 % | 67,00 % | 67,80 % | 67,00 % | 1278,0 |

Nota: las métricas corresponden al checkpoint BF16 fusionado; no se publican métricas específicas del archivo GGUF `Q4_K_M`. La evaluación es sintética y de dominio restringido (Terraform/HCL2), por lo que no debe extrapolarse a benchmarks generales como MMLU o HumanEval, de los que no hay datos.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,6-3,5 GB con `Q4_K_M` (archivo de 2,55 GB más overhead de contexto KV y runtime).
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM; funciona bien en RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque en estas dos últimas el modelo queda muy infrautilizado.
- Cabe en GPU de consumo: sí, en tarjetas de 4 GB o más; también en CPU con suficiente RAM.
- Opciones de despliegue: `llama.cpp` (`llama-cli -hf flintglass/PrismTerraform-4B-GGUF:Q4_K_M`), Ollama y cualquier runtime compatible con GGUF; el repo está marcado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismTerraform-4B-GGUF | ~4,2B | No disponible | 84,20 % (BF16) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-4B (base) | ~4,2B | No disponible | 42,20 % | Apache 2.0 | HF |
| Qwen3.6-35B-A3B | 35B (MoE) | No disponible | 84,20 % | No disponible | HF |
| DeepSeek-V3.2 | No disponible | No disponible | 79,40 % | No disponible | HF |
| GPT-OSS-120B | 120B | No disponible | 87,60 % | No disponible | HF |

La comparativa se limita a la evaluación de dominio Terraform publicada por el autor; no hay datos de contexto ni de otros benchmarks que permitan una comparación más amplia.

## Limitaciones y advertencias

- Entrenamiento y evaluación sobre un corpus sintético (`PrismTerraform-Hard-Corpus`): el rendimiento en infraestructura real o en dominios cloud no representados puede degradarse.
- Idioma: solo inglés; no hay soporte documentado para castellano u otros idiomas.
- Longitud de contexto no especificada: no se puede asumir una ventana amplia para módulos Terraform muy grandes.
- Riesgo de alucinación en nombres de recursos, providers o parámetros de API; conviene validar con `terraform validate` y revisión humana antes de aplicar cambios.
- Las métricas publicadas son del checkpoint BF16; la cuantización `Q4_K_M` puede introducir pérdida de calidad no cuantificada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe cumplir también su propia licencia y términos.
- Sin datos de sesgos, seguridad frente a prompts maliciosos ni robustez fuera del dominio Terraform.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario mínimos.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismTerraform-4B-GGUF
- Modelo original (BF16): https://huggingface.co/flintglass/PrismTerraform-4B
- Dataset de entrenamiento/evaluación: https://huggingface.co/datasets/flintglass/PrismTerraform-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
