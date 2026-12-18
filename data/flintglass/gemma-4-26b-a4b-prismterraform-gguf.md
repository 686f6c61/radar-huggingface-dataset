# flintglass/Gemma-4-26B-A4B-PrismTerraform-GGUF

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismTerraform-GGUF` es una cuantizacion GGUF en formato `Q4_K_M` del modelo ajustado `flintglass/Gemma-4-26B-A4B-PrismTerraform`, a su vez derivado del checkpoint instruct `google/gemma-4-26b-a4b-it`. El modelo esta especializado en generacion de codigo Terraform (HCL2) con enfasis en seguridad en la nube y buenas practicas de DevOps, y se distribuye como un unico archivo de 15,64 GB listo para ejecutarse con `llama.cpp` u Ollama.

El checkpoint base es una arquitectura Mixture-of-Experts con 25.233.142.046 parametros totales y, por el sufijo `A4B` del nombre, aproximadamente 4 mil millones de parametros activos por token. El ajuste se realizo sobre el corpus sintetico `flintglass/PrismTerraform-Hard-Corpus` y, segun la model card, mejora en 10,00 puntos porcentuales el All-Pass@1 del modelo base sobre un conjunto de test retenido de 500 ejemplos (89,40 % frente a 79,40 %).

Su relevancia practica radica en que empaqueta un modelo especializado de generacion de infraestructura como codigo en un formato cuantizado de bajo coste de despliegue, con licencia Apache 2.0 y soporte directo en herramientas de inferencia local. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de una publicacion reciente y sin validacion externa significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (derivada de `google/gemma-4-26b-a4b-it`) |
| Parametros totales | 25.233.142.046 (segun metadatos del Hub) |
| Parametros activos | aproximadamente 4B (inferido del sufijo `A4B` del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `Q4_K_M` (unica variante publicada en este repo) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Gemma-4-26B-A4B-PrismTerraform-Q4_K_M.gguf`, 15,64 GB) |
| Modelo base | `google/gemma-4-26b-a4b-it` |
| Dataset de ajuste | `flintglass/PrismTerraform-Hard-Corpus` |
| Tamano del repositorio | 16,8 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint `google/gemma-4-26b-a4b-it`, un transformer con capas Mixture-of-Experts de aproximadamente 25,2 mil millones de parametros totales y del orden de 4 mil millones activos por token. La model card no detalla el numero de capas, la dimension del modelo, el numero de expertos ni la ventana de contexto, por lo que esos datos quedan como no disponibles.

El ajuste fino se realizo sobre `flintglass/PrismTerraform-Hard-Corpus`, un corpus sintetico orientado a Terraform/HCL2 con enfasis en seguridad en la nube. La model card indica que las metricas se midieron sobre el checkpoint fusionado en BF16 antes de la cuantizacion, empleando dominios sinteticos de nube estrictamente disjuntos entre entrenamiento y test. No se documentan detalles del procedimiento de ajuste (SFT, RLHF, DPO), la composicion exacta del dataset, el numero de tokens de entrenamiento ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La cuantizacion `Q4_K_M` es una cuantizacion de bloques de 4 bits con mezcla de precision, estandar en `llama.cpp`.

## Capacidades

- Generacion de texto tecnico en ingles, con especializacion en codigo Terraform/HCL2.
- Generacion de modulos de infraestructura como codigo para proveedores cloud (AWS, y presumiblemente otros, aunque la model card solo menciona AWS en el ejemplo de uso).
- Enfoque en seguridad en la nube: endurecimiento de configuraciones, gestion de secretos con KMS, politicas de acceso.
- Cumplimiento de contrato y referencias entre recursos (metrica "Refs & Contract" de la evaluacion del autor).
- Higiene de HCL2: formato, estructura y validez sintactica del codigo generado.
- Conversacional: el tag `conversational` del Hub sugiere soporte de chat multi-turno, aunque la model card no lo detalla.
- Capacidad multilingue limitada al ingles segun los metadatos (`language: en`).
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de modulos Terraform endurecidos: el modelo puede producir modulos reutilizables para recursos cloud (por ejemplo, S3 + KMS) con configuracion de seguridad por defecto, gracias al ajuste especifico sobre el corpus PrismTerraform.
- Revision y correccion de HCL2 existente: puede usarse como asistente para detectar configuraciones inseguras o referencias rotas entre recursos, aprovechando la metrica de "Refs & Contract" en la que el checkpoint base obtiene 90,80 %.
- Automatizacion en pipelines de CI/CD: integrado via `llama.cpp` u Ollama en un paso de validacion o generacion de infraestructura, con un unico archivo GGUF de 15,64 GB y sin dependencias de API externa.
- Asistencia a equipos de plataforma: generacion de plantillas de infraestructura para entornos de desarrollo y staging, reduciendo el tiempo de escritura manual de HCL2.
- Prototipado local en estaciones de trabajo: al ser un GGUF `Q4_K_M`, puede ejecutarse en hardware de consumo con suficiente VRAM o RAM, lo que permite pruebas sin coste de API.
- Generacion de politicas y configuraciones de seguridad cloud: el enfasis del ajuste en "Cloud Security" (91,20 % en la evaluacion del autor) lo hace adecuado para tareas de endurecimiento de permisos y cifrado.
- Documentacion tecnica derivada de infraestructura: a partir de un modulo HCL2, generar explicaciones o comentarios en ingles para equipos de desarrollo.

## Benchmarks y rendimiento

La model card publica resultados sobre el conjunto `hard_test` de `flintglass/PrismTerraform-Hard-Corpus` (`n = 500`), medidos sobre el checkpoint fusionado en BF16 antes de la cuantizacion. No se publican resultados del propio GGUF cuantizado.

| Modelo | All-Pass@1 | Valid HCL2 | Refs & Contract | Cloud Security | HCL2 Hygiene | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismTerraform` (BF16) | 89,40 % | 92,20 % | 90,80 % | 91,20 % | 91,80 % | 1206,8 |
| `google/gemma-4-26b-a4b-it` (base) | 79,40 % | 82,20 % | 79,60 % | 82,20 % | 81,80 % | 1297,2 |
| `GPT-OSS-120B` | 87,60 % | 90,80 % | 88,20 % | 90,80 % | 90,20 % | 1220,3 |
| `Qwen3.6-35B-A3B` | 84,20 % | 87,40 % | 85,00 % | 87,20 % | 86,80 % | 1238,1 |
| `DeepSeek-V3.2` | 79,40 % | 80,80 % | 80,20 % | 80,80 % | 80,00 % | 1230,1 |
| `Qwen3.8-27B` | 72,60 % | 75,20 % | 73,20 % | 75,20 % | 74,60 % | 1174,0 |
| `Gemma-4-31B-IT` | 66,20 % | 67,80 % | 67,00 % | 67,80 % | 67,00 % | 1278,0 |

Nota del autor: las metricas se midieron sobre dominios sinteticos de nube estrictamente disjuntos, por lo que la generalizacion a infraestructura real no esta validada en la informacion disponible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF `Q4_K_M` ocupa 15,64 GB, por lo que se necesita al menos esa cantidad de memoria disponible (VRAM si se descarga completamente en GPU, o RAM del sistema si se usa offload parcial). Con overhead de contexto KV, se recomienda un minimo de 18-20 GB de memoria combinada.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para carga completa en una sola GPU. En GPUs de 16 GB no cabe el modelo completo y requeriria offload a CPU.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con margen para contexto; en GPUs de 16 GB solo con offload parcial a RAM del sistema.
- Opciones de despliegue: `llama.cpp` (`llama-cli -hf flintglass/Gemma-4-26B-A4B-PrismTerraform-GGUF:Q4_K_M`), Ollama, y cualquier runtime compatible con GGUF (por ejemplo, `llama-server`). No se menciona soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con aproximadamente 4B parametros activos, el coste por token deberia ser inferior al de un modelo denso de 26B, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismTerraform-GGUF` | 25,2B totales / ~4B activos | no disponible | 89,40 % (BF16) | Apache 2.0 | GGUF en Hugging Face |
| `google/gemma-4-26b-a4b-it` | 25,2B totales / ~4B activos | no disponible | 79,40 % | no disponible en la informacion | checkpoint base |
| `GPT-OSS-120B` | 120B | no disponible | 87,60 % | no disponible en la informacion | no disponible |
| `Qwen3.6-35B-A3B` | 35B totales / ~3B activos | no disponible | 84,20 % | no disponible en la informacion | no disponible |
| `DeepSeek-V3.2` | no disponible | no disponible | 79,40 % | no disponible en la informacion | no disponible |

La comparativa se limita a las metricas publicadas por el autor en su propia evaluacion; no hay datos independientes que permitan contrastar el rendimiento fuera del corpus sintetico `PrismTerraform`.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible. Al estar ajustado sobre un corpus sintetico de dominios cloud, puede estar sesgado hacia los patrones y proveedores representados en ese corpus.
- Riesgo de alucinacion: el modelo puede generar recursos, atributos o referencias HCL2 plausibles pero inexistentes; la validez sintactica (92,20 % en la evaluacion del autor) no garantiza correccion semantica ni aplicabilidad real.
- Limitaciones de idioma: solo ingles segun los metadatos; no se garantiza calidad en castellano ni en otros idiomas.
- Limitacion de contexto: no se especifica la longitud de contexto soportada, lo que impide planificar tareas que requieran ventanas largas (por ejemplo, repositorios extensos).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `google/gemma-4-26b-a4b-it` puede tener sus propios terminos que conviene verificar antes de un despliegue comercial.
- Caveat de cuantizacion: las metricas publicadas corresponden al checkpoint BF16, no al GGUF `Q4_K_M`; la cuantizacion a 4 bits puede degradar la calidad de generacion de codigo y la validez HCL2.
- Caveat de evaluacion: los resultados provienen de un corpus sintetico con dominios disjuntos, no de infraestructura real; la generalizacion a entornos de produccion no esta validada.
- Madurez: el repositorio tiene 0 descargas y 0 likes, sin validacion externa conocida.
- No se documenta soporte de tool calling ni de modo thinking, lo que limita su integracion en flujos agenticos complejos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismTerraform-GGUF
- Modelo ajustado en BF16: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismTerraform
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset de ajuste: https://huggingface.co/datasets/flintglass/PrismTerraform-Hard-Corpus
