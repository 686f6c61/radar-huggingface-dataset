# flintglass/Gemma-4-26B-A4B-PrismCompose

## Resumen

Gemma-4-26B-A4B-PrismCompose es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base `google/gemma-4-26b-a4b-it`. Su especialidad es la generación de ficheros Docker Compose v2 conformes con la especificación oficial Compose (JSON Schema Draft 2020-12) y con requisitos de seguridad de contenedores y resiliencia operativa. El adaptador se entrenó sobre el corpus sintético `flintglass/PrismCompose-Hard-Corpus`, con dominios de entrenamiento, validación y test estrictamente disjuntos.

El modelo base es un transformer MoE de 26.000 millones de parámetros totales con 4.000 millones activos por token, lo que permite inferencia con coste computacional de un modelo de ~4B pese a su capacidad total. El adaptador ocupa 0,1 GB en el repositorio y se distribuye en formato `adapter_model.safetensors`, requiriendo cargar primero el modelo base y aplicar el LoRA con la librería PEFT.

Su relevancia radica en el salto medido sobre el modelo base en la tarea objetivo: All-Pass@1 pasa de 52,20 % a 98,40 % (+46,20 puntos) en el conjunto `hard_test` de 500 stacks, con una reducción del 38,1 % en tokens de salida medios (de 1653,0 a 1023,5). Todo el material, incluido el corpus, se publica bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base google/gemma-4-26b-a4b-it); el repositorio contiene un adaptador LoRA PEFT |
| Parametros totales | 26B (modelo base); el adaptador LoRA ocupa 0,1 GB |
| Parametros activos | 4B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio; el autor publica una version GGUF Q4_K_M en `flintglass/Gemma-4-26B-A4B-PrismCompose-GGUF` |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | adapter_model.safetensors (PEFT LoRA); GGUF Q4_K_M en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26b-a4b-it` es un transformer con arquitectura Mixture-of-Experts de 26B parámetros totales y 4B activos por token. Sobre él se aplicó un ajuste fino mediante LoRA (PEFT), que añade matrices de bajo rango a las capas del modelo sin modificar los pesos originales. El resultado se serializa como `adapter_model.safetensors` y se carga con `PeftModel.from_pretrained` sobre el modelo base.

El entrenamiento se realizó sobre el dataset `flintglass/PrismCompose-Hard-Corpus`, compuesto por stacks multi-servicio de Docker Compose v2 sintéticos, validados contra el JSON Schema oficial de Compose Specification Draft 2020-12 (Apache-2.0). Los dominios de train, validación y test son estrictamente disjuntos, y el conjunto de evaluación `hard_test` contiene 500 stacks repartidos en 4 dominios empresariales. El autor etiqueta el adaptador como "execution-verified", es decir, las salidas se verificaron mediante ejecución y validación contra el esquema. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de ficheros Docker Compose v2 conformes con la especificación oficial Compose (JSON Schema Draft 2020-12).
- Generación de stacks multi-servicio con requisitos de seguridad de contenedores (endurecimiento, configuración segura de servicios).
- Diseño orientado a resiliencia operativa (healthchecks, políticas de reinicio, dependencias entre servicios).
- Razonamiento técnico de DevOps/SRE aplicado a infraestructura de contenedores.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés (`en`).
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Generación de stacks Docker Compose en pipelines de desarrollo: el modelo produce ficheros Compose v2 validables con `docker compose config`, lo que permite integrarlos en revisiones automatizadas y en flujos de CI/CD antes de desplegar en staging.
- Auditoría y endurecimiento de configuración de contenedores: el adaptador está entrenado con criterios de seguridad de contenedores y puede proponer configuraciones más seguras para servicios existentes en un stack Compose.
- Plantillas de infraestructura para equipos SRE: generación de stacks multi-servicio con healthchecks, dependencias y políticas de reinicio orientadas a resiliencia operativa, reduciendo el tiempo de redacción manual.
- Asistencia en migraciones y refactorización de Compose: el modelo puede reescribir ficheros Compose hacia la especificación vigente y corregir desviaciones respecto al JSON Schema oficial.
- Generación de entornos de desarrollo local reproducibles: creación de stacks Compose para levantar bases de datos, colas y servicios auxiliares en máquinas de desarrollo, con configuración coherente entre servicios.
- Validación previa en staging: el autor recomienda validar las salidas con `docker compose config` antes de producción; el modelo sirve como primer filtro que reduce el número de iteraciones manuales de corrección.
- Despliegue local con cuantización: mediante la versión GGUF Q4_K_M publicada por el autor, el adaptador puede ejecutarse en Ollama, llama.cpp o LM Studio para asistencia offline en entornos sin GPU de datacenter.

## Benchmarks y rendimiento

Resultados publicados por el autor en `PrismCompose hard_test` (n=500 stacks, 4 dominios empresariales disjuntos):

| Modelo | All-Pass@1 | Official Schema | Security | Ops Resilience | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| DeepSeek-V3.2 (Frontier) | 100,00 % | 100,00 % | 100,00 % | 100,00 % | 874,9 |
| Gemma-4-31B-IT (Frontier) | 99,60 % | 99,60 % | 99,60 % | 99,60 % | 914,9 |
| Gemma-4-26B-A4B-PrismCompose (26B MoE, 4B activos) | 98,40 % | 98,40 % | 98,40 % | 98,40 % | 1023,5 |
| Qwen3.8-27B (Frontier) | 98,20 % | 98,20 % | 100,00 % | 99,80 % | 971,4 |
| Qwen3.6-35B-A3B (Frontier) | 97,80 % | 99,00 % | 99,00 % | 99,80 % | 952,6 |
| GPT-OSS-120B (Frontier) | 77,40 % | 85,60 % | 92,40 % | 82,00 % | 1676,6 |
| google/gemma-4-26b-a4b-it (Base) | 52,20 % | 52,20 % | 52,60 % | 52,60 % | 1653,0 |

El adaptador mejora al modelo base en +46,20 puntos de All-Pass@1 y reduce los tokens de salida medios en un 38,1 %. No se han publicado resultados de benchmarks en la información disponible para tareas generales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el modelo base tiene 26B parámetros totales y 4B activos; el adaptador LoRA añade 0,1 GB.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible en la información proporcionada; el autor publica una versión GGUF Q4_K_M pensada para Ollama, llama.cpp y LM Studio, lo que sugiere viabilidad en hardware de consumo con cuantización.
- Opciones de despliegue: PEFT + transformers (carga del adaptador sobre el modelo base), y GGUF Q4_K_M mediante Ollama, llama.cpp o LM Studio a través del repositorio `flintglass/Gemma-4-26B-A4B-PrismCompose-GGUF`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismCompose | 26B totales / 4B activos (base) | no disponible | 98,40 % | apache-2.0 | Adaptador PEFT + GGUF Q4_K_M |
| google/gemma-4-26b-a4b-it (base) | 26B totales / 4B activos | no disponible | 52,20 % | no disponible en la información | Modelo base en Hugging Face |
| Gemma-4-31B-IT | 31B (denso, segun denominacion) | no disponible | 99,60 % | no disponible en la información | Modelo frontier citado por el autor |
| Qwen3.6-35B-A3B | 35B totales / 3B activos | no disponible | 97,80 % | no disponible en la información | Modelo frontier citado por el autor |
| GPT-OSS-120B | 120B | no disponible | 77,40 % | no disponible en la información | Modelo frontier citado por el autor |

La comparativa se limita a la tarea específica de generación de Compose evaluada por el autor; no hay datos de benchmarks generales para comparar capacidades fuera de ese dominio.

## Limitaciones y advertencias

- Entrenamiento sobre datos sintéticos: el corpus es sintético (Apache-2.0) y validado contra el JSON Schema oficial; el autor recomienda validar con `docker compose config` en staging antes de desplegar en producción.
- Dominio estrecho: el adaptador está especializado en Docker Compose v2, seguridad de contenedores y resiliencia operativa; su rendimiento fuera de ese dominio no está caracterizado en la información disponible.
- Idioma: solo inglés (`en`); no hay evidencia de soporte multilingüe.
- Riesgo de alucinación: no se han publicado métricas de alucinación fuera del conjunto `hard_test`; la validación con el esquema oficial y con `docker compose config` es la salvaguarda recomendada.
- Sesgos conocidos: no disponible en la información proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base `google/gemma-4-26b-a4b-it` tiene su propia licencia que debe verificarse antes de uso comercial; la información proporcionada no detalla esa licencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopción ni de validación independiente por parte de la comunidad.
- El repositorio solo contiene el adaptador LoRA (0,1 GB); no es un modelo autónomo y requiere cargar el modelo base para su uso con PEFT.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCompose
- Repositorio GGUF Q4_K_M: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCompose-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCompose-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
