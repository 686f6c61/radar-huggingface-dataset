# flintglass/PrismCFN-4B-GGUF

## Resumen

PrismCFN-4B-GGUF es la versión cuantizada en formato GGUF (Q4_K_M) de PrismCFN-4B, un modelo de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) especializado en la generación de plantillas de AWS CloudFormation seguras y verificables. Lo desarrolla el usuario flintglass y está diseñado para su uso en herramientas de infraestructura como código (IaC), con enfoque en DevOps, SRE y seguridad. Su propósito principal es producir plantillas de CloudFormation que pasen la validación de `cfn-lint` y cumplan requisitos de seguridad y cableado de recursos (wiring).

El modelo se entrenó sobre el corpus `flintglass/PrismCFN-Hard-Corpus` y está optimizado para inferencia local mediante Ollama, llama.cpp y LM Studio. La cuantización Q4_K_M reduce el peso del modelo a aproximadamente 2,7 GB en el repositorio, lo que permite ejecutarlo en GPUs de consumo. Su relevancia radica en que, según los resultados reportados por el autor, supera a modelos frontera mucho más grandes en la tarea específica de generación de CloudFormation válido y seguro.

La ficha se centra en la versión GGUF, aunque los datos de arquitectura y entrenamiento provienen del modelo base PrismCFN-4B, ya que la model card no detalla la arquitectura subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, detalles no especificados en la model card) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base PrismCFN-4B (tipo de transformer, número de capas, mecanismo de atención, etc.). Se sabe que el modelo se entrenó sobre el dataset `flintglass/PrismCFN-Hard-Corpus`, un corpus orientado a la generación de plantillas de AWS CloudFormation con requisitos de validación estricta. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación destacable es el enfoque en "execution-verified" (verificación de ejecución): el modelo está optimizado para producir plantillas que pasan `cfn-lint`, cumplen requisitos de seguridad y tienen un cableado correcto de recursos (wiring). La cuantización Q4_K_M se aplicó tras fusionar el modelo en BF16, según indica la model card. No se mencionan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de plantillas de AWS CloudFormation válidas y verificables con `cfn-lint`.
- Enfoque en seguridad de infraestructura (security) y cableado correcto de recursos (wiring).
- Soporte para tareas de DevOps, SRE e infraestructura como código (IaC).
- Generación de texto conversacional (tag `conversational`).
- Capacidad de ejecución local mediante Ollama, llama.cpp y LM Studio.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se mencionan capacidades de visión, audio, tool calling, agentes o razonamiento multi-paso en la información disponible.
- Capacidades multilingües limitadas al inglés (`en`).

## Casos de uso

- Generación de stacks de CloudFormation para arquitecturas serverless: el modelo puede producir plantillas completas de S3 + SQS DLQ + Lambda, como se muestra en el ejemplo de la model card, con validación `cfn-lint` integrada en el flujo.
- Revisión y corrección de plantillas existentes: dado su enfoque en seguridad y wiring, puede usarse para detectar y corregir problemas de configuración en plantillas de CloudFormation antes de desplegarlas.
- Automatización de pipelines de CI/CD para IaC: al generar plantillas que pasan `cfn-lint`, se puede integrar en pipelines que validan infraestructura antes de aplicar cambios.
- Asistencia a equipos de SRE en la creación de infraestructura endurecida (hardened): el modelo está entrenado para producir configuraciones seguras por defecto.
- Prototipado rápido de infraestructura en local: gracias a la cuantización Q4_K_M y su tamaño de 2,7 GB, se puede ejecutar en estaciones de trabajo con Ollama para generar y probar plantillas sin depender de la nube.
- Generación de infraestructura en entornos con requisitos de privacidad: al ejecutarse localmente con llama.cpp, no requiere enviar datos a servicios externos, lo que es adecuado para entornos con restricciones de cumplimiento.
- Educación y formación en IaC: el modelo puede servir como asistente para explicar y generar ejemplos de CloudFormation seguros en entornos de aprendizaje.

## Benchmarks y rendimiento

La model card reporta resultados en el conjunto `PrismCFN hard_test` (n=500), con el modelo fusionado en BF16 antes de la cuantización Q4_K_M:

| Modelo | All-Pass@1 | Valid `cfn-lint` | Security | Wiring | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismCFN-4B (4B) | 100.00% | 100.00% | 100.00% | 100.00% | 1189.4 |
| DeepSeek-V3.2 (Frontier) | 49.60% | 49.60% | 92.40% | 93.40% | 1471.7 |
| Qwen3.6-35B-A3B (Frontier) | 33.40% | 34.20% | 77.80% | 97.00% | 1317.9 |
| Qwen3.8-27B (Frontier) | 26.20% | 26.80% | 91.40% | 93.80% | 1348.2 |
| Gemma-4-31B-IT (Frontier) | 21.20% | 23.00% | 81.40% | 96.60% | 1143.4 |
| GPT-OSS-120B (Frontier) | 11.60% | 22.00% | 57.20% | 47.60% | 1971.0 |
| Qwen/Qwen3.5-4B (Base) | 0.00% | 0.00% | 0.00% | 74.60% | 1428.0 |

Los resultados son los reportados por el autor en la model card; no se han verificado de forma independiente. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB para la cuantización Q4_K_M (tamaño del repositorio), más overhead de contexto y runtime; se estima un uso total de 3-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, así como en A100, H100 y otras GPUs de datacenter.
- Cabe en GPU de consumo: sí, en GPUs con 4 GB o más de VRAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/PrismCFN-4B-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf flintglass/PrismCFN-4B-GGUF -hff PrismCFN-4B-Q4_K_M.gguf`), LM Studio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCFN-4B-GGUF | 4,2B | no disponible | 100.00% | Apache-2.0 | Hugging Face (GGUF) |
| DeepSeek-V3.2 | no disponible | no disponible | 49.60% | no disponible | no disponible |
| Qwen3.6-35B-A3B | 35B (MoE, 3B activos) | no disponible | 33.40% | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | 26.20% | no disponible | no disponible |
| Gemma-4-31B-IT | 31B | no disponible | 21.20% | no disponible | no disponible |
| GPT-OSS-120B | 120B | no disponible | 11.60% | no disponible | no disponible |
| Qwen/Qwen3.5-4B | 4B | no disponible | 0.00% | no disponible | no disponible |

La comparativa se basa en los resultados reportados por el autor en la model card para la tarea específica de generación de CloudFormation. No se dispone de datos de contexto, licencia ni disponibilidad de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al estar entrenado únicamente en inglés y en un dominio muy concreto (CloudFormation), su comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación: como todo modelo generativo, puede producir plantillas de CloudFormation sintácticamente válidas pero semánticamente incorrectas o inseguras; se recomienda validar siempre con `cfn-lint` y revisión humana antes de desplegar en producción.
- Limitaciones de contexto o idioma: solo soporta inglés (`en`); la longitud de contexto no está especificada, lo que limita la generación de plantillas muy extensas o el procesamiento de documentos largos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no hay restricciones adicionales documentadas.
- Caveats para producción: los benchmarks reportados son del autor y no han sido verificados de forma independiente; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad. La cuantización Q4_K_M puede introducir degradación respecto al modelo base en BF16, aunque el autor reporta resultados del 100% en `hard_test` tras la cuantización.
- El modelo está especializado en un dominio muy estrecho (AWS CloudFormation); no es adecuado como modelo de propósito general.

## Enlaces

- Hugging Face (versión GGUF): https://huggingface.co/flintglass/PrismCFN-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCFN-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCFN-Hard-Corpus
