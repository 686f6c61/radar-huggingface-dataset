# flintglass/PrismTerraform-9B-GGUF

## Resumen

PrismTerraform-9B-GGUF es la cuantización Q4_K_M en formato GGUF del modelo PrismTerraform-9B, un ajuste fino de Qwen/Qwen3.5-9B especializado en generación de código Terraform (HCL2) con énfasis en seguridad en la nube y cumplimiento de contratos de referencias. Lo desarrolla el usuario flintglass y está pensado para su uso directo en llama.cpp y Ollama, lo que permite ejecutarlo en hardware de consumo sin infraestructura adicional.

El modelo resuelve un problema concreto: los modelos generalistas cometen errores de sintaxis HCL2, referencias cruzadas entre recursos y malas prácticas de seguridad (por ejemplo, buckets S3 sin cifrado o políticas IAM demasiado permisivas). Según la model card, el ajuste consigue un 94,40 % de All-Pass@1 en el conjunto hard_test de PrismTerraform, frente al 78,40 % del modelo base Qwen3.5-9B, una mejora de 16 puntos porcentuales.

Con 8.953.803.264 parámetros (aproximadamente 9B), licencia Apache 2.0 y un único archivo GGUF de 5,29 GB, es relevante ahora porque ofrece una alternativa local y de bajo coste para asistencia en infraestructura como código, sin depender de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no es MoE según los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única incluida en el repositorio) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo PrismTerraform-9B-Q4_K_M.gguf, 5,29 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen/Qwen3.5-9B, una arquitectura transformer de aproximadamente 9B parámetros. La model card no detalla la arquitectura interna del modelo base ni el proceso de ajuste (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos se consideran no disponibles.

El entrenamiento se realizó sobre el dataset flintglass/PrismTerraform-Hard-Corpus, orientado a generación de Terraform y HCL2 con requisitos de seguridad en la nube. La evaluación se llevó a cabo sobre el subconjunto hard_test (n = 500) con dominios sintéticos de nube estrictamente disjuntos, lo que sugiere un diseño de evaluación orientado a medir generalización fuera de distribución. La cuantización Q4_K_M se aplicó tras fusionar el checkpoint en BF16; las métricas publicadas corresponden al modelo en BF16 previo a la cuantización, no al GGUF final.

## Capacidades

- Generación de código Terraform y HCL2, con énfasis en módulos de infraestructura en la nube (AWS, KMS, S3, IAM, entre otros mencionados en la model card).
- Cumplimiento de contratos de referencias entre recursos (Refs & Contract), según la métrica específica incluida en la evaluación.
- Aplicación de buenas prácticas de seguridad en la nube (Cloud Security), medida como dimensión independiente en los benchmarks.
- Higiene de sintaxis HCL2 (HCL2 Hygiene) y validez sintáctica del código generado.
- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Compatibilidad con llama.cpp y Ollama mediante formato GGUF.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de módulos Terraform reutilizables: el modelo produce código HCL2 válido con referencias correctas entre recursos, lo que reduce el tiempo de revisión manual en equipos de plataforma.
- Revisión de seguridad de infraestructura como código: dado su entrenamiento en Cloud Security, puede señalar configuraciones inseguras (cifrado ausente, permisos excesivos) en módulos existentes.
- Asistencia en pipelines de CI/CD: integrado vía llama.cpp u Ollama en un paso de validación previa al `terraform plan`, puede generar o corregir fragmentos de configuración antes de aplicar cambios.
- Prototipado rápido de infraestructura en entornos de desarrollo: al ejecutarse localmente en una GPU de consumo, permite iterar sobre definiciones de recursos sin coste de API ni envío de código a terceros.
- Formación y documentación interna: generación de ejemplos de Terraform seguros para guías de onboarding de equipos DevOps.
- Migración de configuraciones: reescritura de bloques HCL2 hacia patrones más seguros o consistentes con las convenciones de una organización.
- Automatización de tareas repetitivas de infraestructura: creación de módulos parametrizados para recursos comunes (buckets, roles, políticas) con valores por defecto seguros.

## Benchmarks y rendimiento

Métricas publicadas en la model card, medidas sobre el checkpoint fusionado en BF16 (antes de la cuantización) en hard_test (n = 500):

| Modelo | All-Pass@1 | Valid HCL2 | Refs & Contract | Cloud Security | HCL2 Hygiene | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| PrismTerraform-9B (BF16 fusionado) | 94,40 % | 97,60 % | 94,60 % | 97,60 % | 97,40 % | 1074,6 |
| Qwen/Qwen3.5-9B (base) | 78,40 % | 86,00 % | 79,80 % | 85,60 % | 85,00 % | 1180,3 |
| GPT-OSS-120B | 87,60 % | 90,80 % | 88,20 % | 90,80 % | 90,20 % | 1220,3 |
| Qwen3.6-35B-A3B | 84,20 % | 87,40 % | 85,00 % | 87,20 % | 86,80 % | 1238,1 |
| DeepSeek-V3.2 | 79,40 % | 80,80 % | 80,20 % | 80,80 % | 80,00 % | 1230,1 |
| Qwen3.8-27B | 72,60 % | 75,20 % | 73,20 % | 75,20 % | 74,60 % | 1174,0 |
| Gemma-4-31B-IT | 66,20 % | 67,80 % | 67,00 % | 67,80 % | 67,00 % | 1278,0 |

Advertencia de la propia model card: las métricas se midieron sobre dominios sintéticos de nube estrictamente disjuntos, por lo que la generalización a infraestructura real no está garantizada. No se publican resultados del archivo GGUF cuantizado en Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB solo para los pesos en Q4_K_M, más overhead de contexto KV; en la práctica, entre 6 y 8 GB de VRAM para contextos moderados.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; cabe en RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM; con menos VRAM sería necesario descargar capas a CPU.
- Opciones de despliegue: llama.cpp (llama-cli con `-hf flintglass/PrismTerraform-9B-GGUF:Q4_K_M`), Ollama, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismTerraform-9B-GGUF | ~9B | no disponible | 94,40 % (BF16) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | 78,40 % | no disponible en esta ficha | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 79,40 % | no disponible en esta ficha | API / Hugging Face |
| Gemma-4-31B-IT | ~31B | no disponible | 66,20 % | no disponible en esta ficha | Hugging Face |

La comparación se limita a las métricas del benchmark propio de PrismTerraform; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) para este modelo en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado solo con datos sintéticos de nube, puede no reflejar convenciones reales de organizaciones concretas.
- Riesgo de alucinación: el modelo puede generar recursos o atributos de Terraform inexistentes o desactualizados respecto a versiones recientes de proveedores; se recomienda validar con `terraform validate` y `terraform plan`.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que conviene verificar antes de producción.
- Caveat de evaluación: las métricas publicadas corresponden al checkpoint BF16 y a dominios sintéticos disjuntos; no hay datos del GGUF Q4_K_M ni de infraestructura real.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismTerraform-9B-GGUF
- Modelo base ajustado (referenciado en la model card): https://huggingface.co/flintglass/PrismTerraform-9B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTerraform-Hard-Corpus
