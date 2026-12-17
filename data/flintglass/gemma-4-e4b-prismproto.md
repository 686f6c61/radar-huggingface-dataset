# flintglass/Gemma-4-E4B-PrismProto

## Resumen

`flintglass/Gemma-4-E4B-PrismProto` es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base `google/gemma-4-e4b-it`. Está especializado en la síntesis de esquemas Protocol Buffers (`proto3`) y contratos de API gRPC para entornos de producción, con validación mediante `protoc` real y reglas de estilo Buf STANDARD / Google AIP.

El adaptador se entrenó mediante LoRA SFT sobre el corpus sintético `flintglass/PrismProto-Hard-Corpus` (3.200 ejemplos de entrenamiento, 300 de validación y 500 de test retenido en dominios no vistos). El checkpoint seleccionado (época 2, con un All-Pass@1 de validación del 90,33 %) alcanza un 92,60 % de All-Pass@1 en el conjunto `hard_test`, frente al 3,20 % del modelo base sin ajustar.

Su relevancia radica en que demuestra que un adaptador LoRA de bajo coste sobre un modelo pequeño (E4B) puede superar en una tarea de nicho altamente estructurada a modelos frontera de decenas o cientos de miles de millones de parámetros evaluados zero-shot, siempre que el entrenamiento se apoye en un oráculo verificable (`protoc` + `FileDescriptorSet`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `google/gemma-4-e4b-it`; arquitectura interna del base no disponible |
| Parametros totales | No disponible (repo del adaptador: 0,6 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en repo separado (`flintglass/Gemma-4-E4B-PrismProto-GGUF`); niveles concretos no disponibles |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT); GGUF en repo derivado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de tipo PEFT acoplado al modelo base `google/gemma-4-e4b-it`. No se dispone de detalles sobre la arquitectura interna del base (tipo de atención, número de capas, mecanismos de atención lineal o híbridos) en la información proporcionada. El adaptador se entrenó mediante LoRA SFT sobre el corpus `flintglass/PrismProto-Hard-Corpus`, compuesto por 3.200 ejemplos de entrenamiento, 300 de validación y 500 de test retenido en dominios de sistemas distribuidos no vistos.

La innovación técnica destacable es el pipeline de generación y evaluación del corpus: los datos se sintetizaron mediante un oráculo dual (Apache-2.0) que combina `protoc` real con `FileDescriptorSet`, aplicando reglas de lint Buf STANDARD / Google AIP y comprobaciones de seguridad de evolución de wire format. El entrenamiento y el `hard_test` se generaron con el mismo pipeline pero sobre dominios de sistemas distribuidos estrictamente disjuntos. No se menciona uso de RLHF, DPO ni otras técnicas de alineación adicionales.

## Capacidades

- Generación de definiciones `proto3` válidas sintácticamente y verificables por `protoc`.
- Síntesis de contratos de servicio gRPC (definición de RPC, mensajes de petición y respuesta).
- Cumplimiento de reglas de estilo Buf STANDARD y Google AIP en los esquemas generados.
- Comprobaciones de seguridad de evolución de wire format (compatibilidad hacia delante y hacia atrás).
- Generación de texto conversacional heredada del modelo base `gemma-4-e4b-it`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitado a inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Generación de esquemas `.proto` para nuevos servicios: el modelo produce definiciones `proto3` que pasan `protoc` en el 97,40 % de los casos del `hard_test`, lo que permite usarlo como primer borrador en pipelines de diseño de API antes de revisión humana.
- Revisión y corrección de contratos gRPC existentes: con un 93,80 % de acierto en contrato RPC, puede proponer correcciones de mensajes y servicios que cumplan las reglas Buf STANDARD.
- Migración de esquemas con seguridad de evolución: su 97,00 % en wire safety lo hace adecuado para asistir en cambios de campos (renumeración, deprecación, reserva de tags) sin romper compatibilidad.
- Generación de stubs y scaffolding de API en pipelines de CI/CD: al integrarse como adaptador PEFT sobre un base pequeño, puede desplegarse en un runner para validar o autogenerar `.proto` en pull requests.
- Asistencia en diseño de API para equipos backend: integrado en un IDE o chat interno, ayuda a redactar contratos gRPC coherentes con las guías de estilo de Google.
- Evaluación comparativa de calidad de esquemas: el propio corpus y el oráculo `protoc` permiten usar el adaptador como referencia para medir otros generadores de código en tareas de proto3/gRPC.
- Generación de documentación derivada de esquemas: a partir de un `.proto`, el modelo puede producir descripciones de mensajes y RPC en inglés, aprovechando su naturaleza conversacional.

## Benchmarks y rendimiento

Resultados en `hard_test` (n = 500 dominios de sistemas distribuidos no vistos, decodificación greedy con `temp = 0.0`):

| Modelo | All-Pass@1 | `protoc` válido | Contrato RPC | Estilo Buf | Wire safety | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-E4B-PrismProto` (entrenado) | 92,60 % | 97,40 % | 93,80 % | 96,20 % | 97,00 % | 877,0 |
| `google/gemma-4-e4b-it` (base) | 3,20 % | 54,40 % | 14,80 % | 14,00 % | 31,60 % | 804,5 |
| `DeepSeek-V3.2` | 86,60 % | 93,80 % | 88,20 % | 92,60 % | 93,20 % | 707,4 |
| `Qwen3.8-27B` | 60,60 % | 79,60 % | 62,20 % | 78,80 % | 78,60 % | 980,4 |
| `Gemma-4-31B-IT` | 54,40 % | 98,40 % | 54,60 % | 98,00 % | 98,00 % | 738,9 |
| `GPT-OSS-120B` | 43,60 % | 85,80 % | 44,00 % | 85,20 % | 85,60 % | 884,5 |
| `Qwen3.6-35B-A3B` | 17,80 % | 76,20 % | 19,00 % | 71,00 % | 73,80 % | 1077,2 |

Nota del autor: los baselines frontera se evaluaron zero-shot sin fine-tuning sobre este corpus; tanto el entrenamiento como el `hard_test` se sintetizaron con el mismo pipeline de oráculo `protoc` + `FileDescriptorSet` sobre dominios disjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base `gemma-4-e4b-it` y de la cuantización elegida.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible explícitamente; existe una versión GGUF orientada a `llama.cpp` / Ollama, lo que sugiere viabilidad en GPU de consumo, pero no se detallan modelos concretos.
- Opciones de despliegue: `llama.cpp` y Ollama mediante el repo GGUF (`flintglass/Gemma-4-E4B-PrismProto-GGUF`); para el adaptador PEFT se requiere cargar el base `google/gemma-4-e4b-it` junto con el LoRA. vLLM y TGI no se mencionan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-E4B-PrismProto` | No disponible (adaptador LoRA sobre E4B) | No disponible | 92,60 % | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| `google/gemma-4-e4b-it` (base) | No disponible | No disponible | 3,20 % | No disponible en la información | Hugging Face |
| `DeepSeek-V3.2` | No disponible | No disponible | 86,60 % | No disponible en la información | OpenRouter (según la model card) |
| `Gemma-4-31B-IT` | 31B (según nombre) | No disponible | 54,40 % | No disponible en la información | Hugging Face |

La comparativa se limita a la tarea específica de síntesis proto3/gRPC evaluada en `hard_test`; no se dispone de datos de benchmarks generales (MMLU, HumanEval, GSM8K) para estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles explícitamente; al estar entrenado sobre un corpus sintético generado por un pipeline propio, puede heredar los sesgos de ese generador y de las reglas Buf/AIP aplicadas.
- Riesgo de alucinación: aunque el 97,40 % de las salidas pasan `protoc`, existe un 2,60 % de esquemas inválidos y un 7,40 % de fallos en All-Pass@1; en producción conviene validar siempre con `protoc` antes de aceptar la salida.
- Limitación de idioma: la model card declara únicamente inglés; no hay evidencia de soporte multilingüe.
- Dominio acotado: el rendimiento demostrado se limita a generación de esquemas proto3/gRPC; no hay benchmarks de capacidades generales del modelo base tras el ajuste.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base `google/gemma-4-e4b-it` puede tener sus propias condiciones que deben verificarse por separado.
- Caveat de distribución sintética: el propio autor advierte que entrenamiento y `hard_test` provienen del mismo pipeline de síntesis; los resultados pueden no transferirse íntegramente a esquemas proto3 reales de producción con patrones distintos.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación independiente.
- El adaptador requiere cargar el modelo base junto con el LoRA; no es un modelo autónomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismProto
- Versión GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismProto-GGUF
- Corpus de entrenamiento y evaluación: https://huggingface.co/datasets/flintglass/PrismProto-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
