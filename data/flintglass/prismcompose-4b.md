# flintglass/PrismCompose-4B

## Resumen

PrismCompose-4B es un adaptador LoRA de tipo PEFT entrenado por el usuario flintglass sobre el modelo base Qwen/Qwen3.5-4B. Está especializado en la generación de ficheros Docker Compose v2 conformes con la especificación oficial (Compose Specification Draft 2020-12 JSON Schema) y en la aplicación de buenas prácticas de seguridad de contenedores y resiliencia operativa (SRE). El problema que resuelve es la producción de stacks multi-servicio válidos y seguros sin necesidad de un modelo de frontera de decenas o cientos de miles de millones de parámetros.

El adaptador se entrenó sobre el corpus sintético flintglass/PrismCompose-Hard-Corpus (licencia Apache-2.0), con dominios de entrenamiento, validación y test estrictamente disjuntos. La propuesta de valor es que un modelo de 4B parámetros alcance tasas de aprobación del 100% en su suite de evaluación hard_test (n=500 stacks, 4 dominios empresariales), igualando o superando a modelos de frontera mucho más grandes como DeepSeek-V3.2 o Gemma-4-31B-IT en esa tarea concreta, y reduciendo además la longitud media de salida un 10,7%.

Es relevante ahora porque demuestra que la especialización mediante LoRA sobre un modelo pequeño permite obtener rendimiento de frontera en un dominio técnico acotado (DevOps/SRE) con un coste de inferencia muy inferior. El repositorio principal contiene solo el adaptador (0,2 GB); para inferencia local autónoma existe una versión GGUF Q4_K_M publicada en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA PEFT sobre Qwen/Qwen3.5-4B) |
| Parametros totales | 4B (modelo base); el adaptador LoRA es de rango bajo, tamano del repo 0,2 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en repositorio separado (flintglass/PrismCompose-4B-GGUF); el adaptador PEFT se distribuye en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT LoRA); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre Qwen/Qwen3.5-4B, un transformer causal de 4B parámetros. El adaptador se entrena sobre el corpus sintético flintglass/PrismCompose-Hard-Corpus, compuesto por stacks Docker Compose v2 multi-servicio generados de forma sintética y validados contra el JSON Schema oficial de la Compose Specification (Draft 2020-12). Los dominios de entrenamiento, validación y test son estrictamente disjuntos, lo que reduce el riesgo de fuga de datos en la evaluación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es el pipeline de verificación de ejecución ("execution-verified"): los stacks generados se validan contra el esquema oficial y contra criterios de seguridad de contenedores y resiliencia operativa, lo que permite construir un conjunto de evaluación con etiquetas objetivas y medir All-Pass@1 de forma automática.

## Capacidades

- Generación de ficheros Docker Compose v2 conformes con la Compose Specification oficial (Draft 2020-12 JSON Schema).
- Aplicación de buenas prácticas de seguridad de contenedores (etiquetas security, SRE).
- Generación de stacks multi-servicio con criterios de resiliencia operativa (Ops Resilience).
- Especialización en dominios DevOps, SRE y seguridad de contenedores.
- Capacidad de razonamiento y generación de código heredada del modelo base Qwen/Qwen3.5-4B.
- Soporte de tool calling / function calling: no disponible (no se menciona en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Modo thinking: no disponible (no se menciona).
- Visión o audio: no disponible.

## Casos de uso

- Generación automática de ficheros docker-compose.yml en pipelines de CI/CD: el modelo produce stacks conformes al esquema oficial, lo que permite validarlos con `docker compose config` antes de desplegar y reducir errores de sintaxis o de esquema en entornos de integración continua.
- Asistencia a desarrolladores en entornos de desarrollo local: un modelo de 4B permite inferencia en portátil o estación de trabajo para autocompletar y corregir ficheros Compose sin depender de APIs externas.
- Revisión de seguridad de stacks existentes: el adaptador está entrenado con criterios de seguridad de contenedores, por lo que puede proponer configuraciones más seguras (usuarios no root, límites de recursos, redes aisladas) en revisiones de código.
- Generación de plantillas para equipos de plataforma: los stacks multi-servicio con criterios de resiliencia operativa sirven como base para plantillas estandarizadas de despliegue en Kubernetes o Docker Swarm.
- Documentación y onboarding de infraestructura: el modelo puede explicar y generar ejemplos de stacks Compose para formación de equipos SRE.
- Prototipado rápido de arquitecturas de microservicios: permite generar y comparar variantes de un stack (bases de datos, colas, proxies) en segundos, con validación automática del esquema.
- Integración en asistentes de código con tool calling: aunque no se documenta soporte explícito de function calling, el modelo base Qwen3.5-4B puede habilitarlo; su uso en asistentes de IDE es viable por su tamaño reducido.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre PrismCompose hard_test (n=500 stacks, 4 dominios empresariales disjuntos):

| Modelo | All-Pass@1 | Official Schema | Security | Ops Resilience | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismCompose-4B (4B) | 100,00% | 100,00% | 100,00% | 100,00% | 927,9 |
| DeepSeek-V3.2 (Frontier) | 100,00% | 100,00% | 100,00% | 100,00% | 874,9 |
| Gemma-4-31B-IT (Frontier) | 99,60% | 99,60% | 99,60% | 99,60% | 914,9 |
| Qwen3.8-27B (Frontier) | 98,20% | 98,20% | 100,00% | 99,80% | 971,4 |
| Qwen3.6-35B-A3B (Frontier) | 97,80% | 99,00% | 99,00% | 99,80% | 952,6 |
| Qwen/Qwen3.5-4B (Base) | 90,60% | 93,60% | 99,20% | 99,00% | 1039,2 |
| GPT-OSS-120B (Frontier) | 77,40% | 85,60% | 92,40% | 82,00% | 1676,6 |

La mejora del adaptador sobre el modelo base es de +9,40 puntos en All-Pass@1 y una reducción del 10,7% en tokens de salida medios. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade un coste mínimo sobre el modelo base de 4B. En FP16, el modelo base requiere aproximadamente 8 GB de VRAM; en cuantización Q4_K_M (GGUF), alrededor de 2,5-3 GB.
- GPU recomendadas: RTX 4090, RTX 3090, A100, H100 para FP16; cualquier GPU consumer con 6-8 GB de VRAM es suficiente en cuantización Q4_K_M.
- Cabe en GPU consumer: sí, en tarjetas con 6 GB o más en cuantización Q4_K_M, y en 8-10 GB en FP16.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio mediante el GGUF de flintglass/PrismCompose-4B-GGUF; vLLM y TGI mediante el adaptador PEFT cargado con transformers + peft; también es posible fusionar el adaptador en el modelo base para despliegue estándar.
- Latencia y throughput estimados: no disponible (no se publican datos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCompose-4B | 4B (base) + LoRA | no disponible | 100,00% | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 90,60% | Apache-2.0 | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 99,60% | no disponible | no disponible |
| DeepSeek-V3.2 | Frontera | no disponible | 100,00% | no disponible | no disponible |
| GPT-OSS-120B | 120B | no disponible | 77,40% | no disponible | no disponible |

La comparativa se limita a la tarea específica de generación de Docker Compose evaluada en hard_test; no hay datos de benchmarks generales para comparar en otras dimensiones. La ventaja principal de PrismCompose-4B es la relación rendimiento/tamaño: iguala a modelos de frontera de 27B-120B en esta tarea con un modelo base de 4B.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos: los stacks generados pueden no reflejar configuraciones reales complejas de producción; la model card recomienda validar con `docker compose config` en staging antes de desplegar.
- Sesgos conocidos: no disponible (no se documentan).
- Riesgo de alucinación: el modelo puede generar directivas Compose plausibles pero no soportadas o configuraciones de seguridad incorrectas; la validación automática contra el esquema es imprescindible.
- Limitaciones de idioma: solo inglés según la etiqueta del repositorio; el rendimiento en castellano no está evaluado.
- Limitaciones de contexto: no se documenta la longitud de contexto del modelo base.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribución; el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse.
- El repositorio principal contiene solo el adaptador LoRA; para inferencia directa en llama.cpp/Ollama es necesario descargar el GGUF del repositorio separado o fusionar el adaptador.
- El modelo está especializado en Docker Compose; su rendimiento en tareas generales de código o razonamiento no está evaluado y puede degradarse respecto al modelo base.
- Los benchmarks publicados provienen del propio autor y de su suite hard_test; no hay evaluación independiente.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/PrismCompose-4B
- Repositorio GGUF: https://huggingface.co/flintglass/PrismCompose-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCompose-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Compose Specification (Draft 2020-12 JSON Schema): https://github.com/compose-spec/compose-spec (referencia citada en la model card)
