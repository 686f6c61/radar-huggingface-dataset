# kstoyanov99/PortfolioFinQwen-27B-BF16

## Resumen

PortfolioFinQwen-27B es un ajuste fino supervisado del modelo Qwen3.8-27B orientado a razonamiento financiero, mecanica de opciones y gestion de carteras. Lo desarrolla el usuario independiente kstoyanov99 y se publica bajo licencia Apache 2.0, tanto en formato BF16 completo (este repositorio) como en una exportacion NVFP4 de aproximadamente 19,8 GB. El objetivo declarado es asistir en flujos de investigacion de inversion: interpretar posiciones con signo, conciliar flujos de caja y exposiciones, razonar sobre estructuras de opciones conectadas y detectar cuando una suposicion o una fuente ausente cambia una decision.

El modelo conserva la arquitectura y el procesador multimodal heredados del modelo base (familia `qwen3_5`, pipeline `image-text-to-text`), aunque el autor indica explicitamente que la adaptacion y las evaluaciones publicadas se refieren unicamente a texto y que no se reclama ninguna capacidad multimodal nueva. Cuenta con 27.356.728.560 parametros (aproximadamente 27,36B) y el repositorio ocupa 54,7 GB en safetensors BF16. La ventana de contexto no se declara en la model card; el ejemplo de servicio usa `--context-length 32768`.

Su relevancia es doble: por un lado, es un ejemplo de especializacion vertical de un modelo grande sobre dominios financieros con correcciones mecanicas supervisadas; por otro, publica una evaluacion comparativa honesta frente al modelo base, con resultados mixtos que incluyen mejoras en mecanica de cartera y en respuestas exactas de TAT-QA, pero caidas en FinQA y en el F1 de TAT-QA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia `qwen3_5` (heredada de Qwen3.8-27B) |
| Parametros totales | 27.356.728.560 (aprox. 27,36B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de servicio usa 32768 tokens |
| Tipos de cuantizacion | BF16 (este repo) y NVFP4 (repo hermano, aprox. 19,8 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, checkpoint completo fusionado) |
| Libreria | transformers |
| Pipeline | image-text-to-text (procesador/vision heredados; evaluaciones solo de texto) |
| Modelo base | Qwen/Qwen3.8-27B (finetune) |
| Tamano del repositorio | 54,7 GB |
| Descargas / likes | 62 / 0 |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3.8-27B: un transformer denso de aproximadamente 27,36B parametros, con los componentes de procesador y vision heredados del release original. El autor no detalla en la model card la configuracion interna (numero de capas, dimensiones, cabezas de atencion ni tipo exacto de atencion), por lo que esos datos deben consultarse en la documentacion del modelo base. El identificador de familia `qwen3_5` es el mismo que usa el release Qwen3.8.

El entrenamiento consistio en adaptacion mediante ejemplos supervisados de decisiones financieras y correcciones mecanicas, seguido de exportacion a BF16 completo y a NVFP4 con ModelOpt. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO; la model card solo menciona "supervised examples". Tampoco se publican datos sobre decodificacion especulativa u otras optimizaciones de inferencia. La plantilla de chat incluida acepta `reasoning_effort` con valores `"low"`, `"medium"` y `"xhigh"` (por defecto), rechaza `"high"` y permite `enable_thinking=False`; el autor advierte que estos son controles de esfuerzo basados en instrucciones, no presupuestos fijos de tokens de razonamiento.

## Capacidades

- Generacion de texto y razonamiento financiero: interpretacion de posiciones con signo, conciliacion de flujos de caja y exposiciones, y analisis de mecanica de opciones.
- Razonamiento con modo thinking: la plantilla soporta `reasoning_effort` en tres niveles (`low`, `medium`, `xhigh`) y modo sin thinking (`enable_thinking=False`).
- Deteccion de supuestos faltantes: el modelo esta entrenado para identificar cuando una suposicion o una fuente ausente altera una decision.
- Respuesta a preguntas sobre documentos financieros: evaluado en FinQA y TAT-QA.
- Soporte de tool calling y function calling: la plantilla de chat y el ejemplo de SGLang incluyen `--tool-call-parser qwen3_coder`, lo que indica soporte de llamadas a herramientas en el runtime.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades multimodales: el pipeline es `image-text-to-text` y se conservan los componentes de vision heredados, pero el autor no reclama ninguna capacidad multimodal nueva ni la evalua.

## Casos de uso

- Investigacion de carteras con opciones: el modelo puede interpretar posiciones con signo, conciliar primas y flujos de caja, y razonar sobre estructuras de opciones conectadas (por ejemplo, spreads y patas cubiertas), lo que encaja con su entrenamiento especifico en mecanica de opciones.
- Revision de decisiones de asignacion de capital: dado un conjunto de supuestos y fuentes, el modelo puede senalar que dato falta o que hipotesis, si cambia, invalidaria la decision, util como paso de control previo a una decision humana.
- Analisis de documentos financieros: con 250 casos de FinQA y 250 de TAT-QA evaluados, es adecuado para extraer y razonar sobre cifras en informes, aunque con precision moderada (52,8% en FinQA) que exige verificacion.
- Asistente de investigacion con tool calling: integrado en SGLang con `--tool-call-parser qwen3_coder`, puede conectarse a herramientas de calculo, consulta de datos o registro de evidencia dentro de un runtime multi-agente como el que el autor enlaza.
- Generacion de informes de analisis con trazabilidad: el modelo esta disenado para registrar evidencia y supuestos; puede usarse para redactar borradores de tesis de inversion que citen las fuentes y marquen explicitamente las lagunas.
- Formacion y simulacion: al no ejecutar ordenes ni acceder a datos en vivo, es apto para entornos de practica donde se simulan decisiones de cartera y se comparan con correcciones mecanicas.
- Preprocesamiento en pipelines de riesgo: puede clasificar y estructurar exposiciones descritas en texto libre antes de pasarlas a un motor de calculo determinista.

## Benchmarks y rendimiento

Los resultados publicados se midieron sobre la exportacion NVFP4 del mismo checkpoint, no sobre este BF16. El autor advierte que las puntuaciones del BF16 no deben asumirse identicas.

Evaluacion de desarrollo en mecanica de cartera (160 peticiones congeladas, agrupadas en 11 clusters, no 160 carteras independientes):

| Metrica | Qwen3.8-27B NVFP4 | PortfolioFinQwen-27B NVFP4 |
|---|---:|---:|
| Credito parcial semantico | 76,99% | 81,31% |
| Aprobaciones estrictas | 88 / 160 | 96 / 160 |
| Decisiones correctas | 137 / 160 | 147 / 160 |
| Campos numericos correctos | 414 / 560 | 438 / 560 |
| Aprobaciones inseguras | 9 | 4 |

Evaluacion publica de QA financiero (250 FinQA y 250 TAT-QA):

| Metrica | Qwen3.8-27B NVFP4 | PortfolioFinQwen-27B NVFP4 |
|---|---:|---:|
| FinQA correctas | 141 / 250 (56,4%) | 132 / 250 (52,8%) |
| FinQA incorrectas / sin puntuar | 51 / 58 | 58 / 60 |
| TAT-QA respuestas exactas | 190 / 250 (76,0%) | 193 / 250 (77,2%) |
| TAT-QA F1 | 0,85644 | 0,85236 |
| TAT-QA incorrectas / sin puntuar | 58 / 2 | 53 / 4 |

En una suite de decision separada, la exportacion NVFP4 ajustada obtuvo 45/45 aprobaciones estrictas en casos basicos y 44/45 en casos dificiles con thinking activado. Un protocolo heredado sin thinking solo alcanzo 2/30 aprobaciones estrictas (43,33% de credito parcial), por lo que el autor advierte que los resultados con thinking no deben extrapolarse al modo sin thinking.

## Requisitos de hardware

- VRAM para BF16: el checkpoint completo ocupa aproximadamente 54,7 GB, por lo que se necesita al menos una GPU de 80 GB (A100 80 GB, H100 80 GB) o varias GPUs con tensor parallelism.
- VRAM para NVFP4: la exportacion cuantizada ocupa aproximadamente 19,8 GB, lo que permite ejecucion en una sola GPU de 24 GB (RTX 4090, L40S) o en GPUs de 32 GB con margen para cache KV.
- GPU consumer: el BF16 no cabe en GPUs consumer de 24 GB; el NVFP4 si cabe en RTX 4090 (24 GB) y en RTX 5090 (32 GB), siempre con runtime compatible con ModelOpt NVFP4 y hardware NVIDIA soportado.
- Opciones de despliegue: SGLang es el runtime documentado en la model card (con `--reasoning-parser qwen3 --tool-call-parser qwen3_coder`); tambien es compatible con transformers. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El autor indica que las condiciones de hardware y runtime difieren entre las ejecuciones almacenadas y que la comparacion no es un benchmark controlado de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PortfolioFinQwen-27B | 27,36B | No disponible (ejemplo a 32768) | Finanzas y carteras, finetune supervisado | Apache 2.0 | Hugging Face (BF16 y NVFP4) |
| Qwen3.8-27B (base) | 27,36B | No disponible | Proposito general | Segun release de Qwen | Hugging Face |
| Modelos financieros de 7B-13B (familia generica) | 7B-13B | Variable | Finanzas | Variable | Hugging Face |

La comparacion directa solo es posible con el modelo base, del que se dispone de resultados en las mismas condiciones de evaluacion. Frente a el, PortfolioFinQwen mejora en mecanica de cartera (81,31% vs 76,99% de credito parcial) y en respuestas exactas de TAT-QA (77,2% vs 76,0%), pero empeora en FinQA (52,8% vs 56,4%) y en F1 de TAT-QA (0,85236 vs 0,85644). No se dispone de datos de otros modelos financieros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigacion: no ejecuta ordenes, no proporciona datos de mercado en vivo ni establece capacidad de margen con brokers.
- Resultados de evaluacion mixtos: pierde precision en FinQA y en F1 de TAT-QA respecto al modelo base, lo que sugiere que la especializacion no es uniforme.
- Evaluaciones de desarrollo: los fallos de la familia de tareas evaluada informaron la adaptacion y la seleccion, por lo que no constituyen un benchmark de generalizacion intacto.
- Benchmarks medidos sobre NVFP4: las puntuaciones de este BF16 no se han evaluado de forma independiente y no deben asumirse identicas.
- Modo sin thinking fragil: el protocolo sin thinking solo logro 2/30 aprobaciones estrictas, por lo que ese modo requiere validacion separada antes de usarse en produccion.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta evaluado.
- Multimodalidad no evaluada: aunque se conservan los componentes de vision, no se reclama ni se evalua capacidad multimodal.
- Riesgo de alucinacion: no se publican tasas de alucinacion; en dominio financiero, cualquier cifra debe verificarse contra la fuente original.
- Sesgos: no se documentan sesgos conocidos en la model card.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el autor no ofrece garantias y lo describe como modelo experimental.
- Contexto: la longitud de contexto no se declara; el valor de 32768 aparece solo como ejemplo de configuracion de servicio.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/kstoyanov99/PortfolioFinQwen-27B-BF16
- Hugging Face (NVFP4): https://huggingface.co/kstoyanov99/PortfolioFinQwen-27B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime multi-agente del autor: https://github.com/krisitown/multiagent-portfolio-management
