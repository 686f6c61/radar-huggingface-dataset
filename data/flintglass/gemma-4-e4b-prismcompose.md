# flintglass/Gemma-4-E4B-PrismCompose

## Resumen

Gemma-4-E4B-PrismCompose es un adaptador LoRA (PEFT) construido sobre `google/gemma-4-e4b-it` por el usuario flintglass. Su especialidad es la generacion de ficheros Docker Compose v2 conformes con la especificacion oficial (Draft 2020-12 JSON Schema) y con requisitos de seguridad de contenedores y resiliencia operativa. El adaptador se entreno sobre el corpus sintetico `flintglass/PrismCompose-Hard-Corpus`, compuesto por stacks multi-servicio validados contra el esquema oficial y con dominios de entrenamiento, validacion y prueba disjuntos.

El modelo base Gemma-4-E4B-IT es un modelo de ~4.5B parametros efectivos de la familia Gemma 4 de Google, con licencia Apache-2.0. Sobre esa base, el adaptador LoRA anade conocimiento de dominio DevOps/SRE sin modificar los pesos originales, lo que permite cargarlo con `peft` sobre el modelo base o usar la version GGUF Q4_K_M publicada por el mismo autor para inferencia local en Ollama, llama.cpp o LM Studio.

La relevancia actual es que el autor reporta un salto de 81.00% a 100.00% en All-Pass@1 sobre su benchmark interno `PrismCompose hard_test` (n=500 stacks), superando en esa metrica a modelos frontera como DeepSeek-V3.2, Gemma-4-31B-IT o Qwen3.8-27B en la tarea concreta de generar Compose valido y seguro. Es un ejemplo de especializacion por LoRA de bajo coste (repo de 0.3 GB) para una tarea tecnica acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma-4-E4B-IT) + adaptador LoRA PEFT |
| Parametros totales | ~4.5B efectivos (modelo base E4B); parametros del adaptador LoRA no disponibles |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en repo separado (`flintglass/Gemma-4-E4B-PrismCompose-GGUF`); otros no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA, `adapter_model.safetensors`); GGUF en repo separado |

## Arquitectura y entrenamiento

El adaptador se construye sobre `google/gemma-4-e4b-it`, un transformer de la familia Gemma 4 con ~4.5B parametros efectivos. Se trata de un LoRA PEFT que no altera los pesos base: el repositorio contiene unicamente el adaptador (`adapter_model.safetensors`, 0.3 GB de tamano total del repo), que se carga con `PeftModel.from_pretrained` sobre el modelo base en transformers.

El entrenamiento se realizo sobre `flintglass/PrismCompose-Hard-Corpus`, un corpus sintetico 100% Apache-2.0 de stacks Docker Compose v2 multi-servicio validados contra el JSON Schema oficial de la Compose Specification (Draft 2020-12). Los dominios de train, validacion y test son estrictamente disjuntos, y el benchmark de evaluacion cubre 4 dominios empresariales disjuntos con n=500 stacks. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO; la model card solo indica validacion de ejecucion ("execution-verified") y conformidad con el esquema.

## Capacidades

- Generacion de ficheros Docker Compose v2 conformes con la especificacion oficial (Draft 2020-12 JSON Schema).
- Generacion de stacks multi-servicio con requisitos de seguridad de contenedores (endurecimiento, aislamiento, configuracion segura).
- Generacion de configuraciones orientadas a resiliencia operativa (reinicios, healthchecks, politicas de despliegue, dependencias).
- Especializacion DevOps/SRE: infraestructura como codigo en el dominio de contenedores.
- Capacidades heredadas del modelo base Gemma-4-E4B-IT (razonamiento, codigo general, conversacion), aunque el adaptador esta orientado a Compose.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de `docker-compose.yml` para stacks multi-servicio en entornos de staging: el modelo produce ficheros validos contra el esquema oficial, lo que reduce el ciclo de correccion manual antes de ejecutar `docker compose config`.
- Revision y endurecimiento de seguridad de Compose existentes: el adaptador fue entrenado con requisitos de seguridad de contenedores y puede proponer configuraciones mas restrictivas (usuarios no root, redes aisladas, limites de recursos) en pipelines de revision de infraestructura.
- Plantillas de infraestructura como codigo para equipos SRE: generacion de stacks con healthchecks, politicas de reinicio y dependencias entre servicios para entornos de desarrollo y pruebas.
- Integracion en pipelines de CI/CD: validacion automatica de Compose generados o propuestos en pull requests, usando el modelo como generador y `docker compose config` como verificador en staging.
- Asistencia en migraciones de Compose v1/v2 a la especificacion Draft 2020-12: el modelo conoce el esquema oficial y puede reescribir ficheros legacy a formato conforme.
- Generacion de entornos de desarrollo local reproducibles para proyectos con multiples servicios (bases de datos, colas, proxies) a partir de una descripcion textual del stack.
- Inferencia local en estaciones de trabajo: al existir GGUF Q4_K_M, se puede desplegar en Ollama, llama.cpp o LM Studio sin GPU dedicada para tareas de generacion de Compose en desarrollo.

## Benchmarks y rendimiento

Resultados reportados por el autor en `PrismCompose hard_test` (n=500 stacks, 4 dominios empresariales disjuntos):

| Modelo | All-Pass@1 | Official Schema | Security | Ops Resilience | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismCompose (E4B, 4.5B eff.) | 100.00% | 100.00% | 100.00% | 100.00% | 1017.5 |
| DeepSeek-V3.2 (Frontier) | 100.00% | 100.00% | 100.00% | 100.00% | 874.9 |
| Gemma-4-31B-IT (Frontier) | 99.60% | 99.60% | 99.60% | 99.60% | 914.9 |
| Qwen3.8-27B (Frontier) | 98.20% | 98.20% | 100.00% | 99.80% | 971.4 |
| Qwen3.6-35B-A3B (Frontier) | 97.80% | 99.00% | 99.00% | 99.80% | 952.6 |
| google/gemma-4-e4b-it (Base) | 81.00% | 93.00% | 82.60% | 94.20% | 970.1 |
| GPT-OSS-120B (Frontier) | 77.40% | 85.60% | 92.40% | 82.00% | 1676.6 |

Nota: estos resultados son los publicados por el autor del adaptador en su model card; no se dispone de evaluacion independiente en la informacion proporcionada. El autor indica un incremento de +19.00 puntos en All-Pass@1 respecto al modelo base y una reduccion del 4.9% en tokens medios de salida (970.1 -> 1017.5 se reporta como "-4.9% reduction" en la model card, aunque numericamente la cifra es mayor; se reproduce tal cual aparece en la fuente).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para el modelo base de ~4.5B parametros efectivos, la inferencia en fp16 requiere del orden de 9-10 GB de VRAM; en cuantizacion Q4_K_M (GGUF) cabe en torno a 3-4 GB, aunque estos valores son estimaciones genericas y no estan confirmados en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 8 GB o mas en cuantizacion Q4_K_M; no confirmado en la fuente.
- Opciones de despliegue: PEFT + transformers sobre `google/gemma-4-e4b-it`; GGUF Q4_K_M en Ollama, llama.cpp y LM Studio segun la model card. vLLM, TGI u otras no se mencionan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (PrismCompose hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismCompose | ~4.5B eff. (base) + LoRA | no disponible | 100.00% | Apache-2.0 | Hugging Face (adaptador PEFT y GGUF) |
| google/gemma-4-e4b-it (base) | ~4.5B eff. | no disponible | 81.00% | Apache-2.0 | Hugging Face |
| Gemma-4-31B-IT | 31B (aprox.) | no disponible | 99.60% | no disponible | no disponible |
| Qwen3.8-27B | 27B (aprox.) | no disponible | 98.20% | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 100.00% | no disponible | no disponible |

La comparativa se limita a los datos del benchmark del autor; no se dispone de contexto, licencia ni disponibilidad de los modelos frontera en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en Docker Compose v2 y seguridad de contenedores; su rendimiento en tareas generales de codigo o conversacion no esta evaluado en la informacion disponible.
- Entrenado solo en ingles; no se garantiza calidad en otros idiomas.
- El corpus de entrenamiento es sintetico; el autor recomienda validar con `docker compose config` en staging antes de desplegar en produccion.
- Riesgo de alucinacion en configuraciones no cubiertas por el esquema o en stacks con servicios poco frecuentes; no hay evaluacion independiente publicada.
- No se dispone de datos sobre sesgos, longitud de contexto efectiva ni comportamiento en conversaciones multi-turno largas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Gemma-4-E4B-IT tiene su propia licencia (Apache-2.0 segun la model card) que debe verificarse en el repositorio de Google.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- Los resultados de benchmark son autoinformados por el autor y no han sido replicados de forma independiente.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCompose
- Repositorio GGUF Q4_K_M: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCompose-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCompose-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
