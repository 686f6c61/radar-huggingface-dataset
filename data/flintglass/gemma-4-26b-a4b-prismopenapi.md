# flintglass/Gemma-4-26B-A4B-PrismOpenAPI

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismOpenAPI` es un adaptador PEFT LoRA de ajuste fino supervisado (SFT) sobre el modelo base `google/gemma-4-26b-a4b-it`, desarrollado por el usuario flintglass. Su proposito concreto es la sintesis de especificaciones REST OpenAPI 3.1.0: dado un dominio de API, el modelo genera documentos OpenAPI validos, limpios respecto al esquema 3.1 y con contratos estructurales verificables. El adaptador se entrena exclusivamente sobre `flintglass/PrismOpenAPI-Hard-Corpus`, un corpus 100 % sintetico verificado por ejecucion que cubre 14 dominios de API.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 26B parametros totales y 4B activos por token, segun se deduce de la nomenclatura `26B-A4B` del identificador. El adaptador se distribuye como `adapter_model.safetensors` (0,3 GB de repositorio) bajo licencia Apache-2.0, y existe una version GGUF independiente para inferencia local con llama.cpp u Ollama. Es relevante ahora porque demuestra que un ajuste LoRA compacto sobre un MoE abierto puede superar a modelos frontera mucho mayores en una tarea estructurada y verificable, reduciendo ademas el numero medio de tokens generados en un 58,2 % respecto al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (heredada de `google/gemma-4-26b-a4b-it`) |
| Parametros totales | 26B (modelo base); adaptador LoRA de ~0,3 GB |
| Parametros activos | 4B (segun nomenclatura `A4B` del base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio del adaptador; existe version GGUF en `flintglass/Gemma-4-26B-A4B-PrismOpenAPI-GGUF` |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); GGUF en el repositorio hermano |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26b-a4b-it`, un modelo Mixture-of-Experts con 26B parametros totales y 4B activos. El ajuste es un SFT con LoRA entrenado de forma exclusiva sobre `flintglass/PrismOpenAPI-Hard-Corpus`, un dataset 100 % sintetico generado por un pipeline oraculo dual que combina `openapi-spec-validator` (`OpenAPIV31SpecValidator`) y `Draft202012Validator`, usando `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b` como modelos generadores. El corpus cubre 14 dominios de API en entrenamiento, con splits disjuntos por dominio.

El checkpoint seleccionado es la epoca 2, elegida estrictamente sobre `validation.jsonl` (300 tareas), donde alcanza un All-Pass@1 de 92,33 %. La evaluacion se realiza con `temperature=0.0` y `max_tokens=1536`, aplicando validacion OpenAPI 3.1 estricta (cero `nullable: true` heredado), verificacion de contrato estructural y validacion de payloads con `Draft202012Validator` sobre 4 payloads visibles y 4 ocultos por endpoint. No se reporta uso de RLHF ni DPO.

## Capacidades

- Generacion de especificaciones OpenAPI 3.1.0 validas y limpias respecto al esquema 3.1 (sin `nullable: true` heredado).
- Sintesis de contratos REST: endpoints, esquemas JSON, request/response payloads validables con JSON Schema Draft 2020-12.
- Generacion de payloads de ejemplo que pasan validacion estructural contra el esquema generado.
- Razonamiento de diseno de API dentro de dominios REST (14 dominios vistos en entrenamiento, 4 dominios no vistos en evaluacion).
- Capacidades heredadas del modelo base Gemma-4 (generacion de texto general, conversacion), aunque el ajuste esta especializado en OpenAPI.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles (`language: en`).
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion automatica de especificaciones OpenAPI en pipelines de diseno de API: dado un dominio y una descripcion de recursos, el modelo produce un documento OpenAPI 3.1.0 que pasa `openapi-spec-validator` en el 99,00 % de los casos evaluados, listo para revision humana o publicacion en un portal de desarrolladores.
- Validacion y reparacion de contratos REST en CI/CD: integrado como paso de generacion en un pipeline, permite sintetizar o completar especificaciones con contratos estructurales verificables y payloads que validan contra JSON Schema Draft 2020-12.
- Generacion de mocks y payloads de prueba: el modelo produce 4 payloads visibles y 4 ocultos por endpoint con una tasa de exito del 98,40 % y 94,80 % respectivamente, utiles para alimentar suites de pruebas contractuales.
- Documentacion de APIs existentes: a partir de una descripcion de dominio, generar borradores de especificacion que reduzcan el trabajo manual de documentacion y mantengan consistencia de esquemas.
- Estandarizacion de APIs en organizaciones con multiples equipos: el ajuste impone higiene OpenAPI 3.1 (elimina `nullable: true` heredado) y reduce la variabilidad de estilo entre especificaciones generadas por distintos equipos.
- Inferencia local en entornos con requisitos de privacidad: la version GGUF del adaptador permite ejecutar la generacion de especificaciones en infraestructura propia sin enviar descripciones de API a servicios externos.
- Evaluacion comparativa de modelos para tareas estructuradas: el modelo sirve como referencia de que un LoRA compacto sobre un MoE abierto supera a modelos frontera en una tarea verificable, con un 58,2 % menos de tokens generados que el base.

## Benchmarks y rendimiento

Evaluacion sobre `PrismOpenAPI-Hard` (`hard_test`, n = 500 especificaciones / 4.000 validaciones de payload, 4 dominios no vistos), `temperature=0.0`, `max_tokens=1536`:

| Modelo | All-Pass@1 | Valid 3.1.0 | 3.1 Clean | Vis-4 | Hid-4 | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismOpenAPI` (Ep 2) | 94,80 % | 99,00 % | 99,00 % | 98,40 % | 94,80 % | 451,8 |
| `google/gemma-4-26b-a4b-it` (base sin ajustar) | 91,00 % | 96,80 % | 96,80 % | 94,00 % | 91,60 % | 1080,4 |
| `Qwen3.8-27B` | 93,20 % | 98,20 % | 98,20 % | 97,00 % | 94,00 % | 1107,0 |
| `Gemma-4-31B-IT` | 89,00 % | 94,80 % | 94,80 % | 92,00 % | 89,60 % | 1071,6 |
| `DeepSeek-V3.2` | 88,60 % | 98,60 % | 98,40 % | 96,00 % | 89,80 % | 1049,5 |
| `GPT-OSS-120B` | 88,40 % | 98,60 % | 98,40 % | 94,60 % | 89,60 % | 1029,7 |
| `Qwen3.6-35B-A3B` | 7,60 % | 68,40 % | 67,80 % | 8,00 % | 7,80 % | 1143,8 |

Nota del autor: todos los splits usan dominios REST estrictamente disjuntos sintetizados por el mismo pipeline oraculo; los baselines frontera se evaluaron zero-shot sin ajuste sobre este corpus. El checkpoint se selecciono sobre `validation.jsonl` (300 tareas) con mejor All-Pass@1 de validacion de 92,33 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador LoRA ocupa ~0,3 GB, pero la inferencia requiere cargar el modelo base de 26B parametros totales (4B activos por token).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: PEFT + Transformers (`PeftModel.from_pretrained` sobre el base), y la version GGUF para `ollama` / `llama.cpp`. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada. Como referencia indirecta, el modelo genera una media de 451,8 tokens por tarea frente a 1080,4 del base sin ajustar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (PrismOpenAPI-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismOpenAPI` | 26B totales / 4B activos + LoRA | no disponible | 94,80 % | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| `google/gemma-4-26b-a4b-it` (base) | 26B totales / 4B activos | no disponible | 91,00 % | no disponible en la informacion | Hugging Face |
| `Qwen3.8-27B` | 27B | no disponible | 93,20 % | no disponible en la informacion | Hugging Face |
| `Gemma-4-31B-IT` | 31B | no disponible | 89,00 % | no disponible en la informacion | Hugging Face |
| `DeepSeek-V3.2` | no disponible | no disponible | 88,60 % | no disponible en la informacion | Hugging Face |
| `GPT-OSS-120B` | 120B | no disponible | 88,40 % | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada. El entrenamiento es 100 % sintetico y limitado a 14 dominios de API, lo que puede sesgar el modelo hacia los patrones de esos dominios.
- Riesgo de alucinacion: el modelo puede generar esquemas sintacticamente validos pero semanticamente incorrectos respecto al dominio real; la evaluacion mide validez de esquema y contratos estructurales, no correccion funcional de la API.
- Limitaciones de contexto o idioma: solo ingles (`language: en`); la longitud de contexto no esta disponible.
- Restricciones de licencia: Apache-2.0, uso comercial permitido con atribucion y aviso de licencia; el modelo base `google/gemma-4-26b-a4b-it` puede tener condiciones propias no detalladas en la informacion proporcionada.
- Caveat para produccion: el corpus de entrenamiento y evaluacion es sintetico y generado por el mismo pipeline oraculo (modelos `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`), por lo que los resultados pueden no transferir directamente a APIs reales; se recomienda validacion con especificaciones reales antes de desplegar.
- Los baselines frontera se evaluaron zero-shot sin ajuste sobre el corpus, lo que favorece la comparacion al modelo ajustado; la comparativa no mide rendimiento en tareas generales fuera de OpenAPI.
- El repositorio es un adaptador LoRA, no un modelo autonomo: requiere cargar el base `google/gemma-4-26b-a4b-it` o usar la version GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismOpenAPI
- Version GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismOpenAPI-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismOpenAPI-Hard-Corpus
