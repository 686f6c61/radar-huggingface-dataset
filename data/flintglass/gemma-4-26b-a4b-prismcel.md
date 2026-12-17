# flintglass/Gemma-4-26B-A4B-PrismCEL

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismCEL` es un adaptador PEFT LoRA publicado por el usuario flintglass sobre el modelo base `google/gemma-4-26b-a4b-it`. Su proposito es especializar el modelo en la sintesis de politicas y expresiones en Google Common Expression Language (CEL), un lenguaje de expresiones usado en Kubernetes, Envoy, IAM y flujos de policy-as-code. El adaptador se entrena mediante LoRA SFT sobre el corpus `flintglass/PrismCEL-Hard-Corpus`, con verificacion en vivo de las expresiones generadas mediante el interprete `celpy`.

El modelo hereda la arquitectura del base (Gemma 4 con 26B de parametros totales y 4B activos, segun la nomenclatura A4B) y anade un adaptador de bajo rango de 0,3 GB. La propuesta es relevante para equipos de plataforma y seguridad que necesitan generar o revisar reglas CEL correctas sin depender de un modelo generalista: el autor reporta mejoras de +4,00 puntos en la metrica All-12 Pass@1 sobre el base en su conjunto de test, con un 99,40% de CEL validas sintacticamente.

La licencia declarada es Apache-2.0 tanto para el adaptador como para el corpus, lo que facilita su uso comercial. El modelo esta orientado exclusivamente a ingles y a generacion de texto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4, variante MoE segun nomenclatura A4B) con adaptador PEFT LoRA |
| Parametros totales | 26B en el modelo base (el adaptador LoRA ocupa 0,3 GB en disco) |
| Parametros activos | 4B (segun nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio del adaptador; existe una version GGUF publicada aparte |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA); version GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26b-a4b-it`, un modelo de la familia Gemma 4 con 26B de parametros totales y 4B activos, lo que sugiere una arquitectura de mezcla de expertos (MoE) con activacion dispersa. El adaptador es un LoRA entrenado mediante SFT supervisado sobre el corpus `flintglass/PrismCEL-Hard-Corpus`, compuesto por 3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test no visto (`hard_test`), con 48.000 ejecuciones CEL en vivo mediante `celpy`.

El checkpoint se selecciono estrictamente por rendimiento en validacion, con mejor epoca 1 y un All-12 Pass@1 del 81,67% en validacion. El pipeline de sintesis del corpus usa un oraculo dual de ejecucion `celpy` con dominios de seguridad y politicas estrictamente disjuntos entre train y test. No se reporta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de expresiones y politicas en Google Common Expression Language (CEL) para Kubernetes, Envoy, IAM y policy-as-code.
- Sintesis de reglas de admision y control de acceso verificables mediante ejecucion con `celpy`.
- Generacion de texto conversacional en ingles.
- Razonamiento sobre payloads JSON adversariales visibles y ocultos (12 payloads por tarea segun la evaluacion del autor).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de politicas de admision en Kubernetes: el modelo produce expresiones CEL para ValidatingAdmissionPolicy y ValidatingWebhookConfiguration a partir de una descripcion en lenguaje natural, con la ventaja de que las expresiones se pueden validar automaticamente con `celpy` antes de aplicarlas al cluster.
- Control de acceso en IAM y Envoy: el adaptador sintetiza reglas CEL para autorizacion de peticiones HTTP en filtros de Envoy o condiciones de IAM, lo que reduce el tiempo de redaccion manual de condiciones complejas sobre atributos de usuario y recurso.
- Revision y correccion de politicas existentes: dado un fragmento CEL con errores sintacticos o logicos, el modelo puede reescribirlo; el autor reporta un 99,40% de CEL validas frente al 92,00% del base.
- Integracion en pipelines de policy-as-code: el modelo se puede invocar desde un paso de CI para generar o actualizar reglas versionadas en repositorios GitOps, con verificacion posterior mediante el interprete CEL.
- Asistente para desarrolladores de plataforma: un chat interno en ingles que explica o sugiere expresiones CEL para casos concretos de seguridad, aprovechando el entrenamiento sobre payloads JSON adversariales.
- Generacion de tests de politicas: el modelo puede producir expresiones junto con casos de prueba JSON que las ejerciten, utiles para validar reglas antes de desplegarlas en produccion.
- Analisis de reglas de seguridad: dado un conjunto de atributos de peticion, el modelo redacta condiciones CEL que expresan restricciones de acceso, con menos tokens de salida que el base (158,0 frente a 195,5 de media en la evaluacion del autor).

## Benchmarks y rendimiento

Resultados reportados por el autor en `hard_test` (n = 500, 6.000 evaluaciones CEL en vivo, decodificacion greedy con temperatura 0,0):

| Modelo | All-12 Pass@1 | CEL validas | Visible 6/6 | Oculto 6/6 | Tokens medios |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismCEL` (entrenado) | 88,60% | 99,40% | 96,20% | 88,60% | 158,0 |
| `google/gemma-4-26b-a4b-it` (base) | 84,60% | 92,00% | 88,40% | 85,00% | 195,5 |
| `Qwen3.8-27B` | 90,00% | 97,60% | 93,60% | 90,00% | 161,3 |
| `Gemma-4-31B-IT` | 88,80% | 95,80% | 91,60% | 89,00% | 198,3 |
| `DeepSeek-V3.2` | 88,80% | 99,20% | 92,60% | 88,80% | 173,0 |
| `GPT-OSS-120B` | 75,60% | 82,80% | 79,40% | 75,60% | 373,4 |
| `Qwen3.6-35B-A3B` | 71,80% | 95,00% | 78,00% | 72,40% | 161,0 |

Nota del autor: los splits de entrenamiento y `hard_test` se sintetizaron con el mismo pipeline de oraculo `celpy` sobre dominios de seguridad y politicas estrictamente disjuntos; los modelos de referencia se evaluaron zero-shot sin ajuste sobre este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con un modelo base de 26B de parametros totales y 4B activos, el requisito dependera de la cuantizacion empleada; el adaptador LoRA en si ocupa 0,3 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: el autor publica una version GGUF para `llama.cpp` y Ollama en `flintglass/Gemma-4-26B-A4B-PrismCEL-GGUF`. El adaptador PEFT se puede cargar con librerias compatibles con PEFT/safetensors; no se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. El autor reporta una reduccion del 19,2% en tokens medios de salida frente al base (158,0 frente a 195,5), lo que implica menor coste de generacion a igualdad de hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-12 Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismCEL` | 26B totales / 4B activos + LoRA | no disponible | 88,60% | apache-2.0 | adaptador PEFT y GGUF en Hugging Face |
| `google/gemma-4-26b-a4b-it` (base) | 26B totales / 4B activos | no disponible | 84,60% | no disponible en la informacion | Hugging Face |
| `Qwen3.8-27B` | 27B | no disponible | 90,00% | no disponible en la informacion | referenciado en la model card |
| `Gemma-4-31B-IT` | 31B | no disponible | 88,80% | no disponible en la informacion | referenciado en la model card |
| `DeepSeek-V3.2` | no disponible | no disponible | 88,80% | no disponible en la informacion | referenciado en la model card |

La comparativa se limita a la tarea especifica de generacion CEL evaluada por el autor; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: el modelo puede generar expresiones CEL sintacticamente validas pero semanticamente incorrectas; el autor recomienda verificacion en vivo con `celpy`, y el 0,60% de CEL invalidas reportado en test confirma que la validacion automatica es necesaria.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no se especifica en la informacion disponible.
- Restricciones de licencia: el adaptador y el corpus se declaran Apache-2.0, lo que permite uso comercial; no obstante, la licencia del modelo base `google/gemma-4-26b-a4b-it` no se detalla en la informacion proporcionada y debe verificarse antes de uso comercial.
- Caveat de evaluacion: el autor advierte que tanto el entrenamiento como `hard_test` se sintetizaron con el mismo pipeline de oraculo `celpy`, aunque sobre dominios disjuntos; los resultados pueden no generalizar a dominios CEL fuera de esa distribucion.
- Caveat de despliegue: el adaptador requiere cargar el modelo base de 26B; el adaptador por si solo (0,3 GB) no es utilizable sin el base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCEL
- Version GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCEL-GGUF
- Corpus de entrenamiento y evaluacion: https://huggingface.co/datasets/flintglass/PrismCEL-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
