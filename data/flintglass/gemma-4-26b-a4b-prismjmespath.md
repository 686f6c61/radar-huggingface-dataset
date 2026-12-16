# flintglass/Gemma-4-26B-A4B-PrismJMESPath

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismJMESPath` es un adaptador LoRA PEFT de ajuste fino supervisado (SFT) sobre el modelo base `google/gemma-4-26b-a4b-it`, publicado por el usuario flintglass. Su proposito es especializar al modelo en la generacion de expresiones JMESPath correctas y ejecutables sobre cargas JSON reales, orientadas a dominios de Cloud y DevOps (AWS CLI, Azure CLI, Kubernetes, entre otros). El adaptador se entrena exclusivamente con el corpus sintetico `flintglass/PrismJMESPath-Hard-Corpus`, cuyas consultas han sido verificadas mediante ejecucion real con la libreria Python `jmespath`.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 26.000 millones de parametros totales y 4.000 millones activos por token, segun se deduce de la nomenclatura `26B-A4B`. El adaptador ocupa 0,3 GB en el repositorio y se distribuye en formato `safetensors` compatible con PEFT. La relevancia de esta ficha radica en que muestra un caso de especializacion muy acotada (generacion de consultas JMESPath) donde un ajuste LoRA sobre un modelo abierto mejora de forma medible a baselines fronterizos mas grandes en una tarea concreta, con una licencia permisiva Apache-2.0.

El autor publica ademas una version cuantizada en GGUF para inferencia local y forma parte de una suite de cinco corpus estructurados (PrismJQ, PrismRegex, PrismJSONSchema, PrismXPath y PrismJMESPath).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (base `google/gemma-4-26b-a4b-it`) |
| Parametros totales | 26.000 millones (modelo base); adaptador LoRA de 0,3 GB |
| Parametros activos | 4.000 millones (segun nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (`Gemma-4-26B-A4B-PrismJMESPath-GGUF`); el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (adaptador PEFT LoRA); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26b-a4b-it`, un transformer MoE con 26.000 millones de parametros totales y 4.000 millones activos por token. El ajuste es un LoRA SFT entrenado unicamente con el corpus `flintglass/PrismJMESPath-Hard-Corpus`, de naturaleza 100% sintetica, con consultas JMESPath verificadas por ejecucion sobre tres cargas JSON por tarea (una visible y dos ocultas con casos limite: valores nulos, claves opcionales ausentes, arrays vacios y valores frontera).

El corpus cubre 14 dominios de Cloud y DevOps en entrenamiento, con particiones disjuntas entre train, validation y test, y cuatro dominios no vistos en el conjunto de test. El pipeline de sintesis emplea un oraculo de ejecucion `jmespath` con dos modelos (Gemma-4-26b-a4b-it y GPT-OSS-120B). El checkpoint seleccionado es la epoca 2, elegida estrictamente por el mejor Pass@1 en validacion (300 tareas, 75,67% en All-3-Payload). No se documentan detalles sobre hiperparametros del LoRA, numero de tokens de entrenamiento ni uso de RLHF o DPO.

## Capacidades

- Generacion de expresiones JMESPath ejecutables sobre documentos JSON, con verificacion por ejecucion real.
- Especializacion en dominios Cloud y DevOps: AWS CLI, Azure CLI y Kubernetes.
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento estructurado sobre cargas JSON con casos limite (nulos, claves ausentes, arrays vacios).
- Capacidad multilingue limitada al ingles segun la model card.
- No se documenta soporte explicito de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de consultas JMESPath para AWS CLI: el modelo produce filtros `--query` correctos sobre salidas JSON de comandos como `aws ec2 describe-instances`, reduciendo la iteracion manual en scripts de automatizacion.
- Automatizacion de Azure CLI: construccion de expresiones JMESPath para extraer campos concretos de `az vm list`, `az group list` y similares, con manejo de claves opcionales ausentes.
- Auditoria y extraccion de manifiestos de Kubernetes: consultas para extraer imagenes, etiquetas, limites de recursos o estados de pods a partir de salidas JSON de `kubectl get -o json`.
- Pipelines de CI/CD con filtrado de metadatos: extraccion de campos de respuestas JSON de APIs de despliegue o de informes de estado para alimentar decisiones condicionales.
- Asistente de desarrollo para operaciones con JSON: ayuda a ingenieros a escribir expresiones JMESPath complejas sobre documentos anidados, con menor tasa de expresiones invalidas que los modelos base.
- Generacion de codigo de extraccion en scripts DevOps: integracion del adaptador en herramientas internas que traducen una peticion en lenguaje natural a una consulta JMESPath ejecutable, con validacion posterior mediante la libreria `jmespath`.

## Benchmarks y rendimiento

Evaluacion sobre `PrismJMESPath-Hard` (`hard_test`, 500 tareas, 1.500 ejecuciones JSON, 4 dominios no vistos, `temperature=0.0`, `max_tokens=256`):

| Modelo | All-3-Payload Pass@1 | Sample Exact | Hidden-2 Exact | Valid JMESPath | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismJMESPath` (Ep 2) | 85,20% | 92,60% | 85,40% | 94,80% | 56,8 |
| `google/gemma-4-26b-a4b-it` (base sin ajustar) | 54,80% | 62,60% | 55,20% | 66,60% | 83,9 |
| `Gemma-4-31B-IT` | 47,20% | 54,20% | 47,40% | 58,20% | 64,5 |
| `DeepSeek-V3.2` | 40,80% | 47,20% | 40,80% | 58,20% | 54,0 |
| `GPT-OSS-120B` | 39,60% | 46,20% | 40,00% | 44,60% | 222,4 |
| `Qwen3.6-35B-A3B` | 27,60% | 32,40% | 27,80% | 58,80% | 56,0 |
| `Qwen3.8-27B` | 10,20% | 11,80% | 10,20% | 34,80% | 54,4 |

El adaptador mejora al modelo base en 30,40 puntos en All-3-Payload Pass@1 y reduce el consumo medio de tokens un 32,3%. Los baselines fronterizos se evaluaron zero-shot sin ajuste sobre este corpus.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB, pero la inferencia requiere cargar el modelo base `google/gemma-4-26b-a4b-it` (26.000 millones de parametros totales, 4.000 millones activos).
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende de la cuantizacion del modelo base.
- GPU recomendadas: no disponible. Por el tamano del modelo base, se requeririan GPU de datacenter (A100, H100) o configuraciones multi-GPU para precision completa; el repositorio GGUF permite despliegue en hardware mas modesto.
- Opciones de despliegue: PEFT con `transformers` para el adaptador; `llama.cpp` y `ollama` mediante el repositorio GGUF `flintglass/Gemma-4-26B-A4B-PrismJMESPath-GGUF`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-3-Payload Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismJMESPath` | 26B totales / 4B activos (base) | no disponible | 85,20% | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| `google/gemma-4-26b-a4b-it` | 26B totales / 4B activos | no disponible | 54,80% | no disponible | Hugging Face |
| `Gemma-4-31B-IT` | 31B | no disponible | 47,20% | no disponible | Hugging Face |
| `GPT-OSS-120B` | 120B | no disponible | 39,60% | no disponible | no disponible |

Los tres modelos comparables son alternativas de proposito general; el adaptador esta especializado en JMESPath y supera a todos ellos en esa tarea concreta.

## Limitaciones y advertencias

- Especializacion muy estrecha: el rendimiento fuera de tareas de generacion de JMESPath no esta evaluado y puede degradarse respecto al modelo base.
- Sesgo de dominio: el entrenamiento se limita a 14 dominios de Cloud y DevOps sinteticos; el comportamiento en dominios fuera de esa distribucion no esta validado.
- Riesgo de alucinacion: aunque la evaluacion mide ejecucion real, el modelo puede generar expresiones sintacticamente validas pero semanticamente incorrectas en cargas no vistas.
- Idioma: solo se declara ingles (`en`); no hay datos sobre rendimiento en castellano.
- Datos sinteticos: el corpus es 100% sintetico, generado por un pipeline de dos modelos; puede heredar sesgos o patrones de esos modelos.
- Licencia: Apache-2.0 en el adaptador; conviene verificar las condiciones del modelo base `google/gemma-4-26b-a4b-it` antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- Longitud de contexto no documentada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismJMESPath
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Version GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismJMESPath-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJMESPath-Hard-Corpus
- Corpus relacionado PrismJQ: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Corpus relacionado PrismRegex: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- Corpus relacionado PrismJSONSchema: https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus
- Corpus relacionado PrismXPath: https://huggingface.co/datasets/flintglass/PrismXPath-Hard-Corpus
