# flintglass/Gemma-4-E4B-PrismTerraform-GGUF

## Resumen

`flintglass/Gemma-4-E4B-PrismTerraform-GGUF` es una cuantizacion GGUF independiente en formato `Q4_K_M` del modelo afinado `flintglass/Gemma-4-E4B-PrismTerraform`, que a su vez deriva de `google/gemma-4-e4b-it`. Lo publica el usuario `flintglass` y esta orientado a la generacion de codigo Terraform (HCL) endurecido, con enfasis en seguridad cloud y buenas practicas de DevOps. El modelo esta pensado para ejecutarse localmente con `llama.cpp` u Ollama, sin necesidad de descargar el checkpoint BF16 original.

El modelo base tiene 7.463.013.674 parametros segun los metadatos del Hub, aunque la nomenclatura `E4B` del nombre sugiere una arquitectura con parametros efectivos reducidos (posiblemente MoE o similar); no se dispone de informacion detallada sobre la arquitectura interna en la model card. El ajuste se realizo sobre el dataset `flintglass/PrismTerraform-Hard-Corpus`, y segun el autor alcanza un 88,20 % de All-Pass@1 en un conjunto de test sintetico de 500 ejemplos, lo que supone +25,80 puntos sobre el modelo base.

Su relevancia radica en que ofrece un modelo pequeno, con licencia Apache 2.0 y desplegable en hardware modesto, especializado en una tarea tecnica muy concreta (generacion de modulos Terraform seguros) donde, segun las metricas del autor, iguala o supera a modelos mucho mas grandes como GPT-OSS-120B o Qwen3.6-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: `google/gemma-4-e4b-it`; el sufijo `E4B` sugiere parametros efectivos reducidos, sin detalle en la model card) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `Q4_K_M` (unico archivo incluido) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Gemma-4-E4B-PrismTerraform-Q4_K_M.gguf`, 4,94 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `google/gemma-4-e4b-it` ni del ajuste. Se sabe que el modelo afinado `flintglass/Gemma-4-E4B-PrismTerraform` se entreno sobre el dataset `flintglass/PrismTerraform-Hard-Corpus`, un corpus sintetico orientado a generacion de Terraform/HCL con enfasis en seguridad cloud. El autor indica que las metricas se midieron sobre el checkpoint BF16 fusionado antes de la cuantizacion, y que el conjunto `hard_test` (n = 500) emplea dominios cloud sinteticos estrictamente disjuntos del entrenamiento.

No se dispone de informacion sobre numero de tokens de entrenamiento, composicion exacta del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La cuantizacion `Q4_K_M` es la unica variante publicada en este repositorio.

## Capacidades

- Generacion de codigo Terraform / HCL, con enfasis en configuraciones endurecidas y buenas practicas de seguridad cloud.
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento tecnico orientado a DevOps e infraestructura como codigo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitado a ingles segun los metadatos (`language: en`).
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de modulos Terraform seguros: el modelo puede producir modulos HCL con configuraciones endurecidas (por ejemplo, buckets S3 con cifrado KMS, politicas IAM restrictivas) a partir de una descripcion en lenguaje natural, gracias a su ajuste especifico sobre el corpus PrismTerraform.
- Revision y correccion de HCL existente: puede usarse para detectar configuraciones inseguras o mal formadas en codigo Terraform antes de aplicarlo, ya que las metricas del autor incluyen una dimension especifica de "Cloud Security" y "HCL2 Hygiene".
- Asistente en pipelines de CI/CD: integrado via `llama.cpp` u Ollama, puede generar o validar fragmentos de Terraform en un pipeline de revision de infraestructura como codigo, con coste de inferencia bajo al ejecutarse en local.
- Formacion y prototipado de infraestructura: util para equipos que quieren generar plantillas Terraform de referencia para distintos proveedores cloud sin depender de APIs externas.
- Despliegue en entornos con requisitos de privacidad: al ser un GGUF ejecutable en local con licencia Apache 2.0, permite generar infraestructura como codigo sin enviar prompts a servicios en la nube.
- Evaluacion comparativa de modelos especializados: sirve como referencia para investigar el efecto del ajuste fino sintetico en tareas de generacion de codigo HCL, dado que el autor publica metricas detalladas frente a modelos mayores.

## Benchmarks y rendimiento

Metricas publicadas por el autor sobre `flintglass/PrismTerraform-Hard-Corpus` `hard_test` (n = 500), medidas sobre el checkpoint BF16 fusionado antes de la cuantizacion:

| Modelo | All-Pass@1 | Valid HCL2 | Refs & Contract | Cloud Security | HCL2 Hygiene | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-E4B-PrismTerraform` (BF16 fusionado) | 88,20 % | 90,00 % | 88,40 % | 89,80 % | 90,00 % | 1189,1 |
| `google/gemma-4-e4b-it` (base) | 62,40 % | 81,00 % | 79,60 % | 64,60 % | 78,20 % | 1289,7 |
| `GPT-OSS-120B` | 87,60 % | 90,80 % | 88,20 % | 90,80 % | 90,20 % | 1220,3 |
| `Qwen3.6-35B-A3B` | 84,20 % | 87,40 % | 85,00 % | 87,20 % | 86,80 % | 1238,1 |
| `DeepSeek-V3.2` | 79,40 % | 80,80 % | 80,20 % | 80,80 % | 80,00 % | 1230,1 |
| `Qwen3.8-27B` | 72,60 % | 75,20 % | 73,20 % | 75,20 % | 74,60 % | 1174,0 |
| `Gemma-4-31B-IT` | 66,20 % | 67,80 % | 67,00 % | 67,80 % | 67,00 % | 1278,0 |

Nota del autor: las metricas corresponden al checkpoint BF16 fusionado, no al GGUF `Q4_K_M`; no se publican resultados especificos de la version cuantizada. El conjunto de evaluacion es sintetico y generado por el propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo `Q4_K_M` ocupa 4,94 GB, por lo que se necesita aproximadamente 5-6 GB de VRAM o memoria unificada para cargar los pesos, mas overhead de contexto KV.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090) o Apple Silicon con memoria unificada suficiente.
- Cabe en GPU de consumo: si, en GPUs consumer con 8 GB o mas de VRAM; tambien puede ejecutarse en CPU via `llama.cpp`.
- Opciones de despliegue: `llama.cpp` (`llama-cli -hf flintglass/Gemma-4-E4B-PrismTerraform-GGUF:Q4_K_M`) y Ollama; compatible con endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-E4B-PrismTerraform-GGUF` | 7,46 B (metadatos) | No disponible | 88,20 % (BF16 fusionado) | Apache 2.0 | GGUF `Q4_K_M` en Hugging Face |
| `google/gemma-4-e4b-it` (base) | No disponible | No disponible | 62,40 % | No disponible en la informacion | Hugging Face |
| `GPT-OSS-120B` | 120 B (aprox., segun nombre) | No disponible | 87,60 % | No disponible en la informacion | Hugging Face |
| `Qwen3.6-35B-A3B` | 35 B totales / A3B activos (segun nombre) | No disponible | 84,20 % | No disponible en la informacion | Hugging Face |

La comparativa se limita a la tarea especifica de generacion de Terraform evaluada por el autor; no se dispone de datos de contexto, licencia ni benchmarks generales (MMLU, HumanEval, GSM8K) para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; al ser un modelo afinado sobre un corpus sintetico, el rendimiento en dominios cloud no cubiertos por el corpus puede degradarse.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles (`en`); la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-e4b-it` (la model card no detalla la licencia del base).
- Caveats para produccion: las metricas publicadas corresponden al checkpoint BF16 fusionado, no al GGUF `Q4_K_M` distribuido; el conjunto de evaluacion es sintetico y generado por el propio autor, con dominios cloud disjuntos, por lo que la generalizacion a infraestructura real no esta validada. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.
- El modelo esta especializado en Terraform/HCL; su utilidad fuera de esa tarea no esta documentada.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/Gemma-4-E4B-PrismTerraform-GGUF
- Modelo afinado BF16 referenciado: https://huggingface.co/flintglass/Gemma-4-E4B-PrismTerraform
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: `flintglass/PrismTerraform-Hard-Corpus` (referenciado en la model card; no se proporciona URL directa)
