# flintglass/Gemma-4-E4B-PrismCFN

## Resumen
Gemma-4-E4B-PrismCFN es un adaptador LoRA (PEFT) entrenado sobre el modelo base `google/gemma-4-e4b-it`, especializado en la generacion y validacion de plantillas de AWS CloudFormation. Lo desarrolla el usuario `flintglass` y se distribuye bajo licencia Apache-2.0. Resuelve un problema muy concreto: que un modelo de tamano contenido (4.5B parametros efectivos) produzca infraestructura como codigo (IaC) que pase la validacion oficial de `cfn-lint` sin errores, con endurecimiento de seguridad y cableado correcto de recursos e intrínsecos.

El adaptador se entrena sobre el dataset sintetico `flintglass/PrismCFN-Hard-Corpus`, verificado con `cfn-lint v1.63.0` y con dominios empresariales disjuntos entre entrenamiento, validacion y test. El autor reporta una mejora de All-Pass@1 del 0% al 100% en su conjunto `hard_test` (n=500), superando a modelos frontera mucho mayores en esa tarea especifica. Es relevante ahora porque demuestra que un ajuste fino pequeño y verificado por ejecucion puede convertir un modelo generalista en un especialista fiable de dominio, con un coste de despliegue muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma-4-E4B-IT) con adaptador LoRA PEFT |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene ~4.5B parametros efectivos) |
| Parametros activos | No disponible (no se indica configuracion MoE en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; el autor publica una version GGUF `Q4_K_M` en un repo separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de bajo rango aplicado sobre `google/gemma-4-e4b-it`, un transformer de la familia Gemma 4 con aproximadamente 4.5B parametros efectivos. El repositorio solo contiene el adaptador (`adapter_model.safetensors`, ~0.3 GB), no los pesos completos del modelo base, por lo que la inferencia requiere cargar el base y aplicar el adaptador con `peft`.

El entrenamiento se realizo sobre `flintglass/PrismCFN-Hard-Corpus`, un corpus sintetico de plantillas de AWS CloudFormation bajo licencia Apache-2.0. Las plantillas se verificaron con la herramienta oficial AWS Labs `cfn-lint v1.63.0`, y los dominios empresariales de entrenamiento, validacion y test son estrictamente disjuntos. El autor etiqueta el resultado como "execution-verified", es decir, la calidad se mide por la validacion real de las plantillas generadas, no solo por similitud textual. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades
- Generacion de plantillas de AWS CloudFormation en YAML/JSON validas segun `cfn-lint`.
- Cableado correcto de recursos, referencias e intrínsecos (`Ref`, `Fn::GetAtt`, `Fn::Sub`, etc.).
- Aplicacion de practicas de endurecimiento de seguridad en recursos AWS.
- Razonamiento sobre infraestructura como codigo y DevOps/SRE.
- Capacidad de seguir instrucciones heredada del modelo base Gemma-4-E4B-IT.
- Generacion de texto general y codigo, en la medida en que lo soporte el modelo base.
- Soporte de tool calling y agentes: no disponible (no se documenta en la informacion proporcionada).
- Capacidades multilingues: no disponible; el modelo esta declarado solo en ingles.
- Modo thinking o vision: no disponible en la informacion proporcionada.

## Casos de uso
- Generacion de plantillas CloudFormation en pipelines de CI/CD: el adaptador produce plantillas que pasan `cfn-lint` sin errores, lo que permite integrarlo como paso previo a la validacion y al despliegue de stacks, reduciendo iteraciones manuales.
- Revision automatica de IaC en pull requests: dado un diff o una plantilla propuesta, el modelo puede generar versiones corregidas que cumplan el esquema de `cfn-lint` y las reglas de seguridad, actuando como asistente de revision para equipos de plataforma.
- Asistencia a equipos SRE en definicion de infraestructura: el modelo traduce requisitos en recursos AWS concretos con referencias correctamente cableadas, util para prototipar arquitecturas antes de llevarlas a produccion.
- Migracion y refactor de plantillas legacy: puede reescribir plantillas con errores de esquema o de seguridad hacia versiones validadas, manteniendo el cableado de intrínsecos.
- Formacion y documentacion interna: generar ejemplos didacticos de CloudFormation conformes al esquema oficial para guias de onboarding de desarrolladores.
- Evaluacion de politicas de seguridad en IaC: el modelo aplica endurecimiento de seguridad en los recursos generados, util como primera capa de comprobacion antes de un analisis formal con herramientas como Checkov o cfn-nag.
- Despliegue local en entornos con requisitos de privacidad: al existir una version GGUF `Q4_K_M`, puede ejecutarse en Ollama o llama.cpp sin enviar plantillas de infraestructura a servicios externos.

## Benchmarks y rendimiento
Resultados reportados por el autor en `PrismCFN hard_test` (n=500 plantillas, 4 dominios empresariales disjuntos):

| Modelo | All-Pass@1 | Valid cfn-lint | Security | Wiring | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismCFN (4.5B eff.) | 100.00% | 100.00% | 100.00% | 100.00% | 1172.7 |
| DeepSeek-V3.2 (frontera) | 49.60% | 49.60% | 92.40% | 93.40% | 1471.7 |
| Qwen3.6-35B-A3B (frontera) | 33.40% | 34.20% | 77.80% | 97.00% | 1317.9 |
| Qwen3.8-27B (frontera) | 26.20% | 26.80% | 91.40% | 93.80% | 1348.2 |
| Gemma-4-31B-IT (frontera) | 21.20% | 23.00% | 81.40% | 96.60% | 1143.4 |
| GPT-OSS-120B (frontera) | 11.60% | 22.00% | 57.20% | 47.60% | 1971.0 |
| google/gemma-4-e4b-it (base) | 0.00% | 0.00% | 0.00% | 84.20% | 1148.5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son mediciones del autor sobre su propio conjunto de evaluacion y deben interpretarse como tales.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo de ~4.5B parametros efectivos, el consumo sera el del modelo base mas el del adaptador (~0.3 GB).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible de forma confirmada; el autor ofrece una version GGUF `Q4_K_M` destinada a Ollama, llama.cpp y LM Studio, lo que sugiere viabilidad en hardware de consumo, aunque no se especifican requisitos minimos.
- Opciones de despliegue: PEFT + Transformers (carga del adaptador sobre el base), y version GGUF independiente para Ollama, llama.cpp y LM Studio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismCFN | ~4.5B eff. (LoRA) | No disponible | 100.00% | Apache-2.0 | HF (adaptador PEFT y GGUF) |
| DeepSeek-V3.2 | No disponible | No disponible | 49.60% | No disponible | Frontera |
| Qwen3.8-27B | 27B | No disponible | 26.20% | No disponible | Frontera |
| Gemma-4-31B-IT | 31B | No disponible | 21.20% | No disponible | Frontera |
| google/gemma-4-e4b-it (base) | ~4.5B eff. | No disponible | 0.00% | Apache-2.0 | HF |

La comparativa se limita a los datos del autor en su conjunto `hard_test`; no hay comparaciones en benchmarks generalistas en la informacion disponible.

## Limitaciones y advertencias
- El modelo esta especializado exclusivamente en AWS CloudFormation; fuera de ese dominio su comportamiento dependera del modelo base y no hay evaluacion publicada.
- Entrenado sobre datos sinteticos: aunque verificados con `cfn-lint`, pueden no cubrir todos los patrones reales de produccion. El autor recomienda validar siempre con `cfn-lint` y Change Sets antes de desplegar.
- Riesgo de alucinacion: como cualquier LLM, puede generar recursos, propiedades o referencias inexistentes; la validacion con herramientas oficiales es imprescindible.
- Idioma: declarado solo en ingles; el rendimiento en castellano no esta evaluado.
- Longitud de contexto: no disponible, lo que limita planificar el uso con plantillas muy extensas.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo base Gemma-4-E4B-IT tiene sus propios terminos que deben respetarse al combinarlo con el adaptador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente de los resultados reportados.
- Los benchmarks son autoinformados por el autor sobre su propio conjunto de evaluacion; no han sido replicados de forma independiente.

## Enlaces
- Repositorio del adaptador: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCFN
- Version GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCFN-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCFN-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
