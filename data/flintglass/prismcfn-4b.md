# flintglass/PrismCFN-4B

## Resumen

PrismCFN-4B es un adaptador LoRA PEFT especializado en la generacion y validacion de plantillas de AWS CloudFormation. Lo desarrolla el usuario flintglass y se construye sobre el modelo base Qwen/Qwen3.5-4B (4B parametros). Su objetivo es resolver un problema muy concreto: producir infraestructura como codigo (IaC) que pase la validacion oficial de `cfn-lint` de AWS Labs sin errores, con endurecimiento de seguridad y cableado correcto de intrinsics (Ref, GetAtt, Sub, Join, etc.).

El adaptador se entrena sobre el corpus sintetico `flintglass/PrismCFN-Hard-Corpus`, con dominios empresariales disjuntos entre entrenamiento, validacion y test. La propuesta es relevante porque demuestra que un modelo de 4B parametros con un adaptador especializado puede superar a modelos frontera de decenas o cientos de miles de millones de parametros en una tarea vertical de validacion dura, reduciendo ademas la longitud media de salida.

El repositorio pesa 0,2 GB y contiene solo los pesos del adaptador (`adapter_model.safetensors`), no un modelo fusionado. Para inferencia local autonoma en Ollama, llama.cpp o LM Studio, el autor publica una variante GGUF cuantizada Q4_K_M en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B |
| Parametros totales | 4B en el modelo base; adaptador LoRA de tamano no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (repositorio separado `flintglass/PrismCFN-4B-GGUF`); cuantizaciones adicionales no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repo complementario |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con la libreria PEFT sobre el modelo base Qwen/Qwen3.5-4B. No se especifica en la informacion disponible la configuracion del adaptador (rango, alpha, modulos objetivo) ni el numero de tokens de entrenamiento. El dataset de entrenamiento es `flintglass/PrismCFN-Hard-Corpus`, compuesto por plantillas sinteticas de AWS CloudFormation bajo licencia Apache-2.0, verificadas con `cfn-lint v1.63.0` de AWS Labs.

La innovacion tecnica destacable es el metodo de verificacion por ejecucion: las plantillas del corpus se validan contra el linter oficial de AWS, y los dominios empresariales de entrenamiento, validacion y test son estrictamente disjuntos para evitar fuga de datos. El autor etiqueta el adaptador como "execution-verified", indicando que la senal de entrenamiento proviene de la ejecucion real del validador y no solo de juicio humano o heuristicas. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de plantillas de AWS CloudFormation validas segun `cfn-lint` (0 errores en el conjunto de test reportado).
- Endurecimiento de seguridad en plantillas: politicas IAM, cifrado, controles de red y configuraciones seguras.
- Cableado correcto de intrinsics de CloudFormation (Ref, GetAtt, Sub, Join, If, etc.).
- Razonamiento sobre esquemas de recursos de AWS y sus propiedades requeridas.
- Reduccion de la longitud de salida respecto al modelo base (1189,4 tokens medios frente a 1428,0).
- Soporte de tool calling, agentes, modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Generacion de plantillas CloudFormation en pipelines de IaC: el modelo produce YAML o JSON que pasa `cfn-lint` sin errores, adecuado para integrarse en un paso de validacion previo al despliegue con Change Sets.
- Revision de seguridad de plantillas existentes: el adaptador aplica endurecimiento de seguridad (IAM de minimo privilegio, cifrado en reposo y en transito, controles de red) sobre plantillas generadas o heredadas.
- Asistente de desarrollo para equipos SRE y DevOps: dada una descripcion de infraestructura en lenguaje natural, devuelve una plantilla con intrinsics correctamente cableados, reduciendo el ciclo de prueba y error contra el linter.
- Migracion y refactorizacion de plantillas: el modelo puede reescribir plantillas para corregir errores de esquema o mejorar su postura de seguridad manteniendo el cableado de recursos.
- Generacion de infraestructura en entornos de formacion y sandbox: al ser un adaptador pequeno (0,2 GB) sobre un base de 4B, es viable ejecutarlo en portatiles para practicar IaC sin coste de API.
- Validacion automatizada en CI/CD: combinado con `cfn-lint` como oraculo, el modelo puede generar candidatos y filtrar los que no cumplen, reduciendo la carga manual de revision en pull requests de infraestructura.
- Generacion de plantillas para dominios empresariales concretos: el entrenamiento con dominios disjuntos sugiere capacidad de generalizacion a dominios no vistos, util para equipos con requisitos regulatorios especificos.

## Benchmarks y rendimiento

Resultados publicados por el autor en `PrismCFN hard_test` (n=500 plantillas, 4 dominios empresariales disjuntos):

| Modelo | All-Pass@1 | Valid cfn-lint | Security | Wiring | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismCFN-4B (4B) | 100,00% | 100,00% | 100,00% | 100,00% | 1189,4 |
| DeepSeek-V3.2 (frontier) | 49,60% | 49,60% | 92,40% | 93,40% | 1471,7 |
| Qwen3.6-35B-A3B (frontier) | 33,40% | 34,20% | 77,80% | 97,00% | 1317,9 |
| Qwen3.8-27B (frontier) | 26,20% | 26,80% | 91,40% | 93,80% | 1348,2 |
| Gemma-4-31B-IT (frontier) | 21,20% | 23,00% | 81,40% | 96,60% | 1143,4 |
| GPT-OSS-120B (frontier) | 11,60% | 22,00% | 57,20% | 47,60% | 1971,0 |
| Qwen/Qwen3.5-4B (base) | 0,00% | 0,00% | 0,00% | 74,60% | 1428,0 |

La mejora reportada frente al modelo base es de +100,00 puntos en All-Pass@1 y una reduccion del 16,7% en tokens medios de salida. Los resultados son del propio autor y no se han verificado de forma independiente en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador PEFT requiere cargar el modelo base Qwen/Qwen3.5-4B. En precision fp16, aproximadamente 8-10 GB de VRAM; en cuantizacion Q4_K_M (GGUF del repo complementario), aproximadamente 3-4 GB.
- GPU recomendadas: A100, H100 o L40S para inferencia en fp16 con lotes grandes; RTX 4090 o RTX 3090 para uso individual en fp16; GPUs consumer de 8 GB o menos solo con la variante GGUF cuantizada.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores con la variante GGUF Q4_K_M; en fp16 requiere al menos 12 GB.
- Opciones de despliegue: vLLM y TGI para el adaptador PEFT sobre el base; llama.cpp, Ollama y LM Studio para la variante GGUF Q4_K_M; transformers + peft para integracion en Python.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCFN-4B | 4B (base) + LoRA | no disponible | 100,00% | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 0,00% | Apache-2.0 | Hugging Face |
| DeepSeek-V3.2 | frontier | no disponible | 49,60% | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | 26,20% | no disponible | no disponible |
| Gemma-4-31B-IT | 31B | no disponible | 21,20% | no disponible | no disponible |

La comparativa se limita a los datos de la model card. No se dispone de contexto, licencia ni disponibilidad de los modelos frontera citados en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza calidad en otros idiomas.
- El corpus de entrenamiento es sintetico; aunque se valida con `cfn-lint`, puede no cubrir patrones de plantillas reales de produccion.
- El autor recomienda explicitamente validar siempre con `cfn-lint` y con CloudFormation Change Sets antes de desplegar en cuentas de AWS reales.
- Riesgo de alucinacion de propiedades o recursos de AWS no presentes en el esquema; la validacion con el linter es obligatoria.
- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente.
- El repositorio contiene solo el adaptador LoRA; no es un modelo autonomo y requiere cargar el base Qwen/Qwen3.5-4B.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe revisarse.
- No se dispone de informacion sobre sesgos, longitud de contexto soportada ni configuracion del adaptador (rango, modulos objetivo).

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/PrismCFN-4B
- Variante GGUF Q4_K_M: https://huggingface.co/flintglass/PrismCFN-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCFN-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- AWS Labs cfn-lint (referenciado en la model card): no se proporciona URL en la informacion disponible.
