# ali1001/contract-auditor-qwen2.5-7b-sft

## Resumen

Contract Auditor es un adaptador LoRA entrenado con QLoRA sobre el modelo base Qwen/Qwen2.5-7B-Instruct por el usuario ali1001. Su proposito es la auditoria de contratos comerciales: recibe fragmentos de contratos y devuelve una salida JSON estructurada que se valida contra un esquema Pydantic v2 denominado ContractAudit, con extraccion de clausulas y evaluacion de riesgos. El adaptador se entreno con 1.187 fragmentos contractuales equilibrados y anotados por abogados a partir del corpus CUAD.

La relevancia practica del adaptador radica en la mejora drastica de la validez de formato: el modelo base Qwen2.5-7B-Instruct obtiene un 0,0 % de tasa de exito en JSON en el conjunto de evaluacion retenido, mientras que el adaptador SFT alcanza un 99,15 %, con un Clause F1 de 0,8194 y una precision de riesgo del 68,64 %. Esto lo convierte en una pieza util para pipelines de legal-tech donde la salida debe ser parseable de forma fiable.

El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador, no un modelo completo. La licencia declarada es Apache 2.0. No se han publicado datos sobre idiomas soportados, pipeline ni resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (entrenado con QLoRA) sobre transformer Qwen2.5-7B-Instruct |
| Parametros totales | No disponible para el adaptador (el modelo base tiene 7.000 millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento con QLoRA; cuantizacion de inferencia no especificada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango sobre Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros. El entrenamiento se realizo con QLoRA, es decir, cuantizacion de los pesos base durante el ajuste fino y actualizacion de los adaptadores de bajo rango. No se especifican el rango, el alpha ni el numero de capas adaptadas.

Los datos de entrenamiento consisten en 1.187 fragmentos de contratos comerciales equilibrados y anotados por abogados, extraidos del corpus CUAD (Contract Understanding Atticus Dataset). Cada ejemplo se valido estrictamente contra el esquema Pydantic v2 ContractAudit. Se menciona tambien una ablacion con DPO (Direct Preference Optimization) sobre el mismo adaptador: mantuvo la tasa de validez JSON en el 99,15 % y redujo la latencia p95 a 30,4 segundos, pero empeoro el Clause F1 (0,7407 frente a 0,8194) y la precision de riesgo (61,02 % frente a 68,64 %), atribuido a que los negativos sinteticos de formato saturaban las recompensas. El autor recomienda el checkpoint SFT sobre el de DPO. No se indican el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de salida JSON estructurada validada contra el esquema Pydantic v2 ContractAudit.
- Extraccion de clausulas contractuales (Clause F1 de 0,8194 en evaluacion retenida).
- Evaluacion y clasificacion de riesgos en contratos comerciales (precision de riesgo del 68,64 %).
- Procesamiento de fragmentos de contratos en ingles del corpus CUAD.
- Ajuste fino de dominio legal-tech sobre un modelo de proposito general Qwen2.5-7B-Instruct.
- Capacidades heredadas del modelo base (generacion de texto, razonamiento y codigo), aunque no se documentan ni se evaluan en la model card.
- Soporte de tool calling, agentes, modo de razonamiento o vision: no disponible.

## Casos de uso

- Revision automatizada de contratos comerciales: el adaptador recibe fragmentos de contrato y devuelve JSON estructurado con clausulas extraidas y su evaluacion de riesgo, lo que permite alimentar directamente un pipeline de revision legal con datos validados por Pydantic.
- Extraccion de clausulas para sistemas de gestion documental: con un Clause F1 de 0,8194, el adaptador puede poblar bases de datos de clausulas contractuales de forma automatica en lugar de requerir revision manual.
- Clasificacion y priorizacion de riesgos en due diligence: la precision de riesgo del 68,64 % permite triar contratos y marcar los de riesgo alto para revision humana, reduciendo el volumen de lectura manual.
- Integracion en pipelines legal-tech con salida estricta: la tasa de validez JSON del 99,15 % frente al 0 % del modelo base lo hace adecuado para entornos donde el parseo fallido bloquea el flujo, con validacion adicional contra el esquema Pydantic.
- Analisis de contratos en plataformas de compliance: el adaptador puede procesar lotes de fragmentos contractuales y generar informes estructurados de riesgos para auditorias internas o regulatorias.
- Prototipado rapido de asistentes legales especializados: al ser un adaptador LoRA de 0,2 GB sobre Qwen2.5-7B-Instruct, se puede cargar y desplegar en infraestructura modesta sin necesidad de servir un modelo de 7B completo adicional, reutilizando el base ya desplegado.
- Evaluacion comparativa de tecnicas de ajuste: el repositorio incluye el checkpoint SFT y la ablacion DPO, lo que lo convierte en un caso de estudio para medir el efecto de DPO sobre tareas de formato estructurado.

## Benchmarks y rendimiento

Evaluacion retenida con n=118 y sin eliminacion de fences de codigo:

| Modelo | Tasa de exito JSON | Clause F1 | Precision de riesgo | Latencia p95 |
|---|---|---|---|---|
| Qwen2.5-7B-Instruct base | 0,0 % | 0,0 | 0,0 % | 37.862,1 ms |
| Qwen2.5-7B SFT (QLoRA) | 99,15 % | 0,8194 | 68,64 % | 31.923,0 ms |
| Qwen2.5-7B SFT + DPO (ablacion) | 99,15 % | 0,7407 | 61,02 % | 30.389,9 ms |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como orden de magnitud, el adaptador LoRA requiere cargar el modelo base Qwen2.5-7B-Instruct; en precision bf16 son aproximadamente 15-16 GB de VRAM, y en cuantizacion 4 bits del base, alrededor de 5-6 GB, mas el pequeno overhead del adaptador (0,2 GB en disco).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del base, cabe en GPU consumer de gama alta (por ejemplo RTX 4090 de 24 GB en bf16) y en GPU de datacenter como A100 o H100.
- Cabe en consumer GPU: previsiblemente si, en tarjetas con al menos 16-24 GB de VRAM en bf16 o 8-10 GB con cuantizacion del base, aunque el autor no lo documenta.
- Opciones de despliegue: no disponible. El adaptador es compatible con frameworks que soportan LoRA sobre Qwen2.5, pero no se especifica ninguno en la model card.
- Latencia y throughput: latencia p95 de 31.923,0 ms para el checkpoint SFT y 30.389,9 ms para la ablacion DPO en el entorno de evaluacion del autor (n=118). No se indica el hardware utilizado ni el throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct base | 7.000 millones | No disponible en la informacion | 0,0 % JSON, F1 0,0, riesgo 0,0 % | Apache 2.0 (segun el modelo base) | Hugging Face |
| Contract Auditor SFT (este) | 7.000 millones (base) + adaptador LoRA | No disponible | 99,15 % JSON, F1 0,8194, riesgo 68,64 % | Apache 2.0 | Hugging Face, 0 descargas |
| Contract Auditor SFT + DPO (ablacion) | 7.000 millones (base) + adaptador LoRA | No disponible | 99,15 % JSON, F1 0,7407, riesgo 61,02 % | Apache 2.0 | Incluido en el mismo repositorio |

No se dispone de informacion sobre otros adaptadores o modelos comparables de auditoria contractual en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base Qwen/Qwen2.5-7B-Instruct para funcionar.
- El conjunto de evaluacion es pequeno (n=118) y procede del mismo dominio CUAD; la generalizacion a otros tipos de contrato o jurisdicciones no esta demostrada.
- La precision de riesgo del 68,64 % implica que aproximadamente un tercio de las evaluaciones de riesgo pueden ser incorrectas; no es adecuado como unica fuente de decision legal.
- La tasa de exito JSON del 99,15 % se midio sin eliminacion de fences, pero no se documenta el comportamiento ante entradas fuera de dominio o en otros idiomas.
- No se han publicado datos de sesgos, idiomas soportados ni longitud de contexto; la model card esta orientada exclusivamente a la tarea CUAD.
- El autor advierte que la ablacion DPO empeoro el rendimiento por negativos sinteticos de formato que saturaban las recompensas; cualquier reentrenamiento con datos sinteticos similares deberia revisarse.
- Licencia Apache 2.0 segun la model card; conviene verificar las condiciones del modelo base Qwen2.5-7B-Instruct para uso comercial en produccion.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion independiente de la comunidad.
- Riesgo de alucinacion en la extraccion de clausulas no evaluado de forma especifica; la validacion contra el esquema Pydantic solo garantiza formato, no veracidad.

## Enlaces

- Hugging Face: https://huggingface.co/ali1001/contract-auditor-qwen2.5-7b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
