# flintglass/Gemma-4-26B-A4B-PrismCFN

## Resumen

Gemma-4-26B-A4B-PrismCFN es un adaptador LoRA (PEFT) sobre el modelo base `google/gemma-4-26b-a4b-it`, desarrollado por el usuario flintglass. Está especializado en la generación y validación de plantillas de AWS CloudFormation, con énfasis en esquemas de `cfn-lint`, cableado de intrínsecos (intrinsic wiring) y endurecimiento de seguridad en infraestructura como código (IaC). El adaptador se entrenó sobre el corpus sintético `flintglass/PrismCFN-Hard-Corpus`, con verificación de ejecución mediante `cfn-lint v1.63.0`.

El modelo hereda la arquitectura MoE del base (26B parámetros totales, 4B activos) y se distribuye como adaptador LoRA en `safetensors` bajo licencia Apache-2.0. Su relevancia radica en que, según la model card, eleva el All-Pass@1 en el conjunto `PrismCFN hard_test` (n=500) del 7,00% del base al 100,00%, superando a modelos frontera como DeepSeek-V3.2 (49,60%) o Qwen3.6-35B-A3B (33,40%) en esa tarea concreta, mientras reduce la longitud media de salida un 28,1%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) heredada de `google/gemma-4-26b-a4b-it` |
| Parametros totales | 26B (modelo base); adaptador LoRA de tamaño no disponible |
| Parametros activos | 4B (A4B, modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` disponible en el repositorio hermano `flintglass/Gemma-4-26B-A4B-PrismCFN-GGUF`; otras cuantizaciones no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT LoRA (`adapter_model.safetensors`); GGUF para inferencia local standalone |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26b-a4b-it`, un modelo MoE con 26B parámetros totales y 4B activos por token. Al tratarse de un adaptador PEFT (LoRA), la arquitectura subyacente no se modifica; el ajuste se realiza mediante matrices de bajo rango sobre el modelo base. El repositorio ocupa 0,1 GB, coherente con un adaptador compacto.

El entrenamiento se realizó sobre `flintglass/PrismCFN-Hard-Corpus`, un corpus sintético de plantillas de AWS CloudFormation bajo licencia Apache-2.0, verificado con `cfn-lint v1.63.0` y con dominios empresariales disjuntos entre train, val y test. La model card declara explícitamente la naturaleza sintética de la distribución de entrenamiento y recomienda validar siempre con `cfn-lint` y Change Sets antes de desplegar en cuentas de AWS en producción. No se especifican el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de plantillas de AWS CloudFormation conformes con el esquema de `cfn-lint` (0 errores declarados en el conjunto de test).
- Cableado correcto de intrínsecos de CloudFormation (100% en la métrica de intrinsic wiring).
- Aplicación de prácticas de endurecimiento de seguridad en IaC (100% en la métrica de security hardening).
- Razonamiento especializado en dominios DevOps, SRE y seguridad aplicados a infraestructura como código.
- Generación de salidas más concisas que el modelo base (1152,3 tokens de media frente a 1602,4).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según la etiqueta de idioma declarada.

## Casos de uso

- Generación de plantillas de CloudFormation en pipelines de IaC: el adaptador produce plantillas que pasan `cfn-lint` sin errores en el conjunto de evaluación, por lo que puede integrarse como paso previo a la validación en CI/CD y reducir iteraciones de corrección.
- Revisión y corrección automática de plantillas existentes: dado su conocimiento del esquema de `cfn-lint` y del cableado de intrínsecos, puede detectar y reescribir referencias incorrectas entre recursos, parámetros y salidas.
- Endurecimiento de seguridad de infraestructura: el 100% declarado en la métrica de security hardening lo hace adecuado para generar plantillas con configuraciones de seguridad por defecto antes de una auditoría.
- Asistencia a equipos SRE en definiciones de infraestructura: puede generar recursos y políticas coherentes con dominios empresariales disjuntos, útil como borrador que luego se revisa con Change Sets.
- Generación de plantillas para entornos de formación o pruebas: al ser un corpus sintético verificado, encaja en escenarios de laboratorio donde se necesita IaC válido sin tocar cuentas reales.
- Reducción de coste de tokens en generación de IaC: la reducción del 28,1% en tokens de salida respecto al base disminuye el coste y la latencia en pipelines de generación masiva de plantillas.
- Inferencia local en estaciones de trabajo: la disponibilidad de un GGUF `Q4_K_M` permite ejecutar el modelo con Ollama, llama.cpp o LM Studio sin depender de la nube.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre `PrismCFN hard_test` (n=500 plantillas, 4 dominios empresariales disjuntos):

| Modelo | All-Pass@1 | Valid `cfn-lint` | Security | Wiring | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismCFN (26B-A4B MoE, 4B activos) | 100,00% | 100,00% | 100,00% | 100,00% | 1152,3 |
| DeepSeek-V3.2 (Frontier) | 49,60% | 49,60% | 92,40% | 93,40% | 1471,7 |
| Qwen3.6-35B-A3B (Frontier) | 33,40% | 34,20% | 77,80% | 97,00% | 1317,9 |
| Qwen3.8-27B (Frontier) | 26,20% | 26,80% | 91,40% | 93,80% | 1348,2 |
| Gemma-4-31B-IT (Frontier) | 21,20% | 23,00% | 81,40% | 96,60% | 1143,4 |
| GPT-OSS-120B (Frontier) | 11,60% | 22,00% | 57,20% | 47,60% | 1971,0 |
| `google/gemma-4-26b-a4b-it` (Base) | 7,00% | 8,60% | 20,80% | 27,60% | 1602,4 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos anteriores proceden únicamente de la model card del autor y corresponden a un conjunto de evaluación propio y sintético.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia del modelo base (26B totales, 4B activos), la huella depende de la cuantización; el repositorio ofrece una versión GGUF `Q4_K_M`.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; la existencia de un GGUF `Q4_K_M` sugiere que el autor prevé despliegue local, pero no se detallan requisitos.
- Opciones de despliegue: PEFT con `transformers` (carga del adaptador sobre el base), y Ollama, llama.cpp o LM Studio mediante el GGUF `Q4_K_M` del repositorio `flintglass/Gemma-4-26B-A4B-PrismCFN-GGUF`. vLLM y TGI no se mencionan.
- Latencia y throughput estimados: no disponibles. La model card reporta una reducción del 28,1% en tokens de salida frente al base (1152,3 frente a 1602,4), lo que implica menor coste de decodificación, pero sin cifras de latencia absoluta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (PrismCFN hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismCFN | 26B totales / 4B activos (MoE) | no disponible | 100,00% | Apache-2.0 | Adaptador PEFT y GGUF en Hugging Face |
| `google/gemma-4-26b-a4b-it` (base) | 26B totales / 4B activos (MoE) | no disponible | 7,00% | Apache-2.0 (según el adaptador) | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 49,60% | no disponible | no disponible |
| Qwen3.6-35B-A3B | 35B totales / 3B activos (MoE) | no disponible | 33,40% | no disponible | no disponible |
| Gemma-4-31B-IT | 31B | no disponible | 21,20% | no disponible | no disponible |

La comparativa se limita a la tarea específica de CloudFormation evaluada por el autor; no hay datos de contexto ni de rendimiento general para los modelos alternativos en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: el autor advierte explícitamente de que el corpus de entrenamiento es sintético y recomienda validar siempre con `cfn-lint` y CloudFormation Change Sets antes de desplegar en cuentas de AWS en producción.
- Limitaciones de idioma: el modelo declara únicamente inglés (`en`); no hay soporte multilingüe documentado.
- Limitaciones de dominio: la especialización es exclusivamente AWS CloudFormation; el rendimiento fuera de esa tarea no está documentado y podría degradarse respecto al modelo base.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial; el modelo base `google/gemma-4-26b-a4b-it` debe verificarse por separado, ya que la model card no detalla sus términos.
- Caveat de producción: los resultados del 100% proceden de un conjunto de test sintético propio del autor (n=500) y no de benchmarks independientes; deben interpretarse como rendimiento en la distribución de entrenamiento, no como garantía en plantillas reales.
- El repositorio no incluye pesos fusionados; para inferencia standalone es necesario usar el GGUF del repositorio hermano o fusionar el adaptador con el modelo base.
- No se documentan capacidades de tool calling, agentes ni contexto largo, lo que limita su uso en flujos agénticos sin validación previa.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCFN
- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCFN-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCFN-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
