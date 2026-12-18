# flintglass/Gemma-4-E4B-PrismCFN-GGUF

## Resumen

Gemma-4-E4B-PrismCFN-GGUF es la cuantizacion GGUF en formato Q4_K_M del modelo flintglass/Gemma-4-E4B-PrismCFN, un ajuste fino de Gemma-4-E4B orientado especificamente a la generacion de plantillas de AWS CloudFormation validadas con `cfn-lint`. El modelo lo publica el usuario flintglass y esta pensado para inferencia local inmediata en Ollama, llama.cpp y LM Studio.

El problema que aborda es la generacion de infraestructura como codigo (IaC) que, ademas de compilar, pase validaciones de seguridad, cableado de recursos y linting estricto de CloudFormation. Segun la model card, el ajuste eleva el All-Pass@1 de un 0,00 % en el modelo base `google/gemma-4-e4b-it` a un 100,00 % sobre el conjunto de evaluacion PrismCFN hard_test (n=500), superando en esa metrica a modelos frontera como DeepSeek-V3.2 o GPT-OSS-120B.

El modelo base es Gemma-4-E4B, con aproximadamente 7,46 mil millones de parametros en el checkpoint (4,5B efectivos segun la model card, lo que sugiere una arquitectura con parametros compartidos o condicionales). La cuantizacion Q4_K_M reduce el peso a unos 5,3 GB en el repositorio, permitiendo ejecucion en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma-4-E4B (no se detalla la variante exacta en la informacion disponible) |
| Parametros totales | 7.463.013.674 (metadatos del Hub); 4,5B efectivos segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors/BF16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Gemma-4-E4B mas alla de su denominacion y del numero de parametros efectivos (4,5B). El ajuste fino se realizo sobre el modelo base `flintglass/Gemma-4-E4B-PrismCFN`, que a su vez parte de `google/gemma-4-e4b-it`, y se entreno con el corpus `flintglass/PrismCFN-Hard-Corpus`, un dataset orientado a tareas de CloudFormation con verificacion de ejecucion ("execution-verified").

La cuantizacion Q4_K_M se aplico sobre el modelo fusionado en BF16 ("BF16 merged before Q4_K_M"), segun indica la model card. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de plantillas de AWS CloudFormation orientadas a pasar `cfn-lint` sin errores.
- Generacion de infraestructura como codigo con verificacion de seguridad (Security 100,00 % en la evaluacion reportada).
- Correcto cableado de recursos (Wiring 100,00 % en la evaluacion reportada), incluyendo patrones como S3 + SQS DLQ + Lambda serverless.
- Soporte de conversacion multi-turno (tag `conversational` en el Hub).
- Capacidades de razonamiento y generacion de codigo heredadas de Gemma-4-E4B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de stacks de CloudFormation en pipelines de CI/CD: el modelo produce plantillas que pasan `cfn-lint` en el 100 % de los casos evaluados, por lo que puede integrarse como paso previo a `cfn-lint` y `cfn-nag` en un pipeline de despliegue, reduciendo iteraciones manuales de correccion.
- Asistencia a equipos SRE en la creacion de infraestructura serverless: el modelo genera patrones completos como S3 + SQS DLQ + Lambda con el cableado de permisos y colas correcto (Wiring 100,00 %), lo que acelera la redaccion de plantillas para entornos de desarrollo y staging.
- Revision y endurecimiento de plantillas existentes: dado su rendimiento en la metrica de seguridad (100,00 %), puede emplearse para reescribir plantillas con politicas IAM permisivas o buckets sin cifrado hacia configuraciones mas restrictivas.
- Generacion local de IaC sin conexion: al distribuirse como GGUF Q4_K_M de 5,3 GB, puede ejecutarse en estaciones de trabajo sin acceso a APIs externas, util en entornos con requisitos de confidencialidad o air-gapped.
- Prototipado rapido de arquitecturas AWS: un desarrollador puede describir en lenguaje natural una arquitectura (por ejemplo, "API Gateway + Lambda + DynamoDB con DLQ") y obtener una plantilla base funcional que luego refina manualmente.
- Evaluacion comparativa de modelos para tareas de IaC: el modelo sirve como referencia ligera (4,5B efectivos) frente a modelos frontera en tareas de CloudFormation, con un coste de inferencia mucho menor y ejecucion en GPU de consumo.
- Formacion y documentacion interna: puede utilizarse para generar ejemplos comentados de plantillas CloudFormation en documentacion tecnica o materiales de onboarding para equipos DevOps.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre `PrismCFN hard_test` (n=500), con el modelo fusionado en BF16 antes de cuantizar a Q4_K_M:

| Modelo | All-Pass@1 | Valid `cfn-lint` | Security | Wiring | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismCFN (E4B, 4,5B ef.) | 100,00 % | 100,00 % | 100,00 % | 100,00 % | 1172,7 |
| DeepSeek-V3.2 (Frontier) | 49,60 % | 49,60 % | 92,40 % | 93,40 % | 1471,7 |
| Qwen3.6-35B-A3B (Frontier) | 33,40 % | 34,20 % | 77,80 % | 97,00 % | 1317,9 |
| Qwen3.8-27B (Frontier) | 26,20 % | 26,80 % | 91,40 % | 93,80 % | 1348,2 |
| Gemma-4-31B-IT (Frontier) | 21,20 % | 23,00 % | 81,40 % | 96,60 % | 1143,4 |
| GPT-OSS-120B (Frontier) | 11,60 % | 22,00 % | 57,20 % | 47,60 % | 1971,0 |
| google/gemma-4-e4b-it (Base) | 0,00 % | 0,00 % | 0,00 % | 84,20 % | 1148,5 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6 GB para el archivo Q4_K_M de 5,3 GB, mas overhead de contexto KV; con contextos largos la VRAM puede superar los 8 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para el Q4_K_M completo; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 funcionan sin problemas. En GPUs de 6 GB puede requerirse descarga parcial a CPU.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismCFN-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`), LM Studio. No se mencionan vLLM ni TGI para este formato GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (PrismCFN hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismCFN-GGUF | 7,46B totales / 4,5B efectivos | no disponible | 100,00 % | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-e4b-it (base) | 4,5B efectivos | no disponible | 0,00 % | Gemma (no confirmada en la informacion) | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 49,60 % | no disponible | no disponible |
| Gemma-4-31B-IT | no disponible | no disponible | 21,20 % | no disponible | no disponible |
| GPT-OSS-120B | no disponible | no disponible | 11,60 % | no disponible | no disponible |

La comparativa se limita a la metrica especifica de la tarea PrismCFN; no hay datos de benchmarks generales para establecer comparaciones en otras dimensiones.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al ser un ajuste sobre Gemma-4-E4B, hereda los sesgos del modelo base.
- Riesgo de alucinacion: aunque el modelo reporta 100,00 % de All-Pass@1 en PrismCFN hard_test, no hay datos sobre su comportamiento fuera de ese dominio; en tareas generales puede alucinar recursos, propiedades o permisos de AWS inexistentes.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles (`language: en`); la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; el modelo base Gemma puede tener terminos adicionales que no se detallan en la informacion disponible.
- Caveat para produccion: el modelo esta especializado en CloudFormation; no debe asumirse su rendimiento en otras tareas de IaC (Terraform, Kubernetes) ni en generacion de codigo general. Las plantillas generadas deben pasar siempre por `cfn-lint`, `cfn-nag` y revision humana antes de desplegarse en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente de los resultados reportados por el autor.
- La cuantizacion Q4_K_M puede introducir degradacion respecto al modelo en BF16; los resultados reportados corresponden al modelo fusionado en BF16 antes de cuantizar, no al GGUF final.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCFN-GGUF
- Modelo base (ajuste fino): https://huggingface.co/flintglass/Gemma-4-E4B-PrismCFN
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCFN-Hard-Corpus
- Modelo original Gemma-4-E4B-IT: https://huggingface.co/google/gemma-4-e4b-it
