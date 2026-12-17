# flintglass/PrismProto-9B

## Resumen

PrismProto-9B es un adaptador LoRA de PEFT sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario flintglass, especializado en la sintesis de esquemas de Protocol Buffers (proto3) y contratos de API gRPC para entornos de produccion. El adaptador se entrena mediante LoRA SFT sobre el corpus flintglass/PrismProto-Hard-Corpus, con verificacion automatica mediante el compilador real de Google `protoc` (FileDescriptorSet), reglas de lint Buf STANDARD / Google AIP y comprobaciones de seguridad de evolucion de wire format.

El modelo resuelve un problema muy concreto: la generacion de ficheros `.proto` y definiciones de servicio gRPC que compilen correctamente, cumplan estilo y sean compatibles hacia atras. Sobre el split `hard_test` de 500 dominios no vistos, el adaptador alcanza un 91,00% de All-Pass@1 frente al 12,60% del modelo base, con una reduccion del 31,0% en tokens generados. Es relevante porque demuestra que un adaptador LoRA de bajo coste (repo de 0,5 GB) puede superar a modelos frontera mucho mayores en una tarea de dominio estrecho y verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA PEFT sobre Qwen/Qwen3.5-9B |
| Parametros totales | No disponible (modelo base de 9B; el adaptador LoRA ocupa 0,5 GB en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en flintglass/PrismProto-9B-GGUF (llama.cpp / Ollama); safetensors para el adaptador |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre Qwen/Qwen3.5-9B, un transformer de 9.000 millones de parametros. El entrenamiento se realizo mediante LoRA SFT sobre el corpus flintglass/PrismProto-Hard-Corpus, compuesto por 3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test ciego (`hard_test`) sobre dominios de sistemas distribuidos estrictamente disjuntos. El checkpoint seleccionado corresponde a la mejor epoca segun validacion (epoca 2, All-Pass@1 de validacion del 89,67%).

La innovacion tecnica principal no esta en la arquitectura sino en el pipeline de verificacion: tanto la generacion del corpus como la evaluacion utilizan un oraculo dual con `protoc` real y FileDescriptorSet, junto con reglas de lint Buf STANDARD / Google AIP y comprobaciones de wire-evolution safety. El autor declara explicitamente que los splits de entrenamiento y test se sintetizaron con el mismo pipeline oraculo sobre dominios disjuntos, lo que introduce una distribucion sintetica compartida entre train y test.

## Capacidades

- Generacion de ficheros `.proto` en sintaxis proto3 verificables con `protoc`.
- Sintesis de contratos de servicio gRPC (definiciones de RPC, mensajes de peticion y respuesta).
- Cumplimiento de reglas de estilo Buf STANDARD y Google AIP.
- Comprobaciones de seguridad de evolucion de wire format (compatibilidad hacia atras).
- Generacion de texto y modo conversacional (pipeline text-generation).
- Especializacion en diseno de API para sistemas distribuidos.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Generacion de esquemas proto3 en pipelines de desarrollo: el modelo produce ficheros `.proto` que compilan con `protoc` en el 96,40% de los casos del test ciego, lo que permite integrarlo como paso previo a la validacion en CI antes de aceptar un contrato de API.
- Revision automatica de contratos gRPC: dado un esquema existente, el adaptador puede proponer correcciones de estilo Buf STANDARD y Google AIP, reduciendo el trabajo manual de revision en equipos de plataforma.
- Definicion de APIs para microservicios nuevos: con un 93,20% de cumplimiento de contrato RPC en `hard_test`, es adecuado para generar borradores de servicios gRPC completos a partir de una descripcion textual del dominio.
- Migracion y evolucion de esquemas: las comprobaciones de wire safety (94,40% en test) lo hacen util para proponer cambios compatibles hacia atras en mensajes ya desplegados.
- Generacion de codigo cliente/servidor asistida: al producir contratos validos, puede alimentar generadores de stubs en pipelines de build sin intervencion manual.
- Documentacion tecnica de APIs: el modelo puede generar descripciones de servicios y mensajes a partir de los `.proto`, aprovechando su conocimiento del dominio proto3 y gRPC.
- Formacion y prototipado interno: al ser un adaptador Apache-2.0 de 0,5 GB sobre un base de 9B, es viable desplegarlo en entornos de desarrollo con GPU de consumo para experimentar con diseno de APIs.

## Benchmarks y rendimiento

Resultados sobre `hard_test` (n = 500 dominios no vistos, decodificacion greedy con temperatura 0,0, mismo prompt y oraculo `protoc` real para todos los modelos):

| Modelo | All-Pass@1 | protoc valid | RPC contract | Buf style | Wire safety | Avg tokens |
|---|---:|---:|---:|---:|---:|---:|
| PrismProto-9B (entrenado) | 91,00% | 96,40% | 93,20% | 95,60% | 94,40% | 826,8 |
| Qwen/Qwen3.5-9B (base) | 12,60% | 50,20% | 20,20% | 47,40% | 32,80% | 1197,8 |
| DeepSeek-V3.2 | 86,60% | 93,80% | 88,20% | 92,60% | 93,20% | 707,4 |
| Qwen3.8-27B | 60,60% | 79,60% | 62,20% | 78,80% | 78,60% | 980,4 |
| Gemma-4-31B-IT | 54,40% | 98,40% | 54,60% | 98,00% | 98,00% | 738,9 |
| GPT-OSS-120B | 43,60% | 85,80% | 44,00% | 85,20% | 85,60% | 884,5 |
| Qwen3.6-35B-A3B | 17,80% | 76,20% | 19,00% | 71,00% | 73,80% | 1077,2 |

El adaptador supera al modelo base en +78,40 puntos de All-Pass@1 y reduce el numero medio de tokens generados en un 31,0%. Los baselines de modelos frontera se evaluaron zero-shot sin ajuste sobre este corpus.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,5 GB en disco; la VRAM depende del modelo base Qwen/Qwen3.5-9B sobre el que se monta.
- En cuantizacion GGUF (disponible en flintglass/PrismProto-9B-GGUF), un modelo de 9B suele requerir aproximadamente entre 6 y 8 GB de VRAM en cuantizaciones de 4 bits, aunque el autor no publica cifras concretas.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del base, cabria en GPUs de consumo como RTX 4090 (24 GB) en cuantizacion, y en GPUs de datacenter (A100, H100) en precision completa; estas estimaciones no estan confirmadas por el autor.
- Opciones de despliegue: llama.cpp y Ollama mediante la version GGUF; el adaptador PEFT puede cargarse con la libreria `peft` sobre el base en frameworks compatibles con Hugging Face. vLLM y TGI no se mencionan explicitamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismProto-9B | 9B (base) + LoRA | No disponible | 91,00% | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | 12,60% | No disponible en la ficha | Hugging Face |
| Qwen3.8-27B | 27B | No disponible | 60,60% | No disponible en la ficha | Hugging Face / OpenRouter |
| Gemma-4-31B-IT | 31B | No disponible | 54,40% | No disponible en la ficha | Hugging Face / OpenRouter |
| DeepSeek-V3.2 | No disponible | No disponible | 86,60% | No disponible en la ficha | OpenRouter |

La comparativa se limita a la tarea especifica de sintesis proto3/gRPC evaluada por el autor; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en proto3 y gRPC; su rendimiento en tareas generales de texto, codigo o razonamiento no se ha evaluado en la informacion disponible.
- Solo soporta ingles, lo que limita su uso en entornos multilingues.
- La distribucion de entrenamiento y test es sintetica y generada por el mismo pipeline oraculo sobre dominios disjuntos; el rendimiento en esquemas proto3 reales de produccion puede diferir del reportado.
- Riesgo de alucinacion en nombres de campos, tipos o servicios no presentes en el contexto, aunque el oraculo `protoc` filtra muchos errores en evaluacion.
- Los baselines de modelos frontera se evaluaron zero-shot sin ajuste, por lo que la comparativa no mide capacidad maxima de esos modelos en la tarea.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse antes de desplegar.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa por parte de la comunidad.
- No se documentan longitudes de contexto, requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismProto-9B
- Version GGUF: https://huggingface.co/flintglass/PrismProto-9B-GGUF
- Corpus de entrenamiento y evaluacion: https://huggingface.co/datasets/flintglass/PrismProto-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
