# flintglass/PrismAgent-4B

## Resumen

PrismAgent-4B es un modelo de lenguaje especializado en uso de herramientas y agentes, desarrollado por Flintglass Labs sobre el modelo base Qwen/Qwen3.5-4B. Se trata de un ajuste fino mediante GRPO (Group Relative Policy Optimization) con verificación de ejecución determinista, orientado a mejorar el function calling, la generación de JSON conforme a esquema, la ejecución de SQL y la generación de código Python. Con 4.659.865.088 parámetros totales y licencia Apache 2.0, se posiciona como una opción ultraligera para despliegue local en entornos agénticos.

La propuesta diferencial del modelo es su metodología de entrenamiento: refuerzo on-policy con cuatro verificadores deterministas (AST y argumentos de BFCL, validación con jsonschema, ejecución real en SQLite en memoria y tests unitarios de Python aislados), sin uso de LLM-as-a-judge ni destilación off-policy. Según la model card, esto produce mejoras simultáneas en cinco benchmarks de ejecución sin regresiones, con un incremento medio de +2,35 puntos y una reducción de la verbosidad de salida de entre el 23 % y el 37 %.

El modelo es relevante ahora porque demuestra que un ajuste fino pequeño y bien dirigido puede mejorar capacidades agénticas concretas en un modelo de 4B que cabe en GPUs de consumo (aproximadamente 2,7 GB de VRAM en cuantización Q4_K_M), manteniendo licencia permisiva y compatibilidad con el ecosistema transformers, llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), ajuste fino con GRPO/RLVR |
| Parametros totales | 4.659.865.088 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (incluye Q4_K_M, ~2,7 GB); pesos completos en bfloat16 |
| Idiomas soportados | Ingles y multilingue (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF en repositorio separado; adaptador PEFT LoRA (rank=64, atencion+MLP) incluido en `lora/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4,66 mil millones de parametros, y se ajusta mediante GRPO con PPO-clipped sobre un dataset RLVR propio de 39.706 tareas (PrismAgent-RLVR-Dataset). La innovacion principal es el uso exclusivo de verificadores de ejecucion deterministas como senal de recompensa: comprobacion AST y de argumentos de BFCL (incluyendo abstencion), validacion estricta con jsonschema, ejecucion real en SQLite en memoria y tests unitarios de Python aislados. No se emplea LLM-as-a-judge ni destilacion off-policy, lo que elimina el sesgo del evaluador y reduce el riesgo de filtracion de datos.

El entrenamiento se realizo en modo on-policy puro. La model card reporta el checkpoint final (frente al paso 25) y documenta mejoras en cinco benchmarks de ejecucion mantenidos fuera del entrenamiento, con decodificacion greedy determinista (temperature=0, enable_thinking=False). El repositorio incluye tambien el adaptador LoRA independiente, lo que permite reproducir o adaptar el ajuste sobre el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento general heredado del modelo base.
- Function calling y tool use con esquemas JSON: genera llamadas conformes a la definicion de herramientas.
- Cumplimiento estricto de JSON Schema (93,40 % en la evaluacion reportada).
- Generacion y ejecucion de SQL sobre SQLite (79,60 % en ejecucion real).
- Generacion de codigo Python (HumanEval+ 78,05 %, MBPP+ 69,58 %).
- Llamadas paralelas a herramientas (87,50 % en live_parallel de BFCL).
- Manejo de irrelevancia y abstencion en peticiones de herramientas (80,05 % en live_irrelevance).
- Capacidades multilingues segun la model card (idiomas declarados: ingles y multilingue).
- Soporte de modo thinking del modelo base (desactivable via `enable_thinking`), aunque las evaluaciones se realizaron con thinking desactivado.
- Entrada image-text-to-text segun los tags del repositorio (capacidad multimodal heredada del base, no detallada en la model card).

## Casos de uso

- Orquestacion de agentes locales: el modelo puede decidir que herramienta invocar, con que argumentos y en que orden, gracias a su entrenamiento especifico en BFCL y su bajo consumo de VRAM; adecuado para asistentes de escritorio o pipelines embebidos.
- Generacion de llamadas a API conformes a esquema: util en pasarelas que transforman lenguaje natural en peticiones JSON validadas, donde el 93,40 % de cumplimiento estricto reduce errores en produccion.
- Agentes de consulta a bases de datos: traduccion de preguntas en lenguaje natural a SQL ejecutable sobre SQLite, con verificacion de ejecucion real durante el entrenamiento que reduce consultas invalidas.
- Automatizacion de tareas de codigo: generacion de funciones Python y tests unitarios en pipelines de CI/CD, apoyandose en su rendimiento en HumanEval+ y MBPP+.
- Asistentes de atencion al cliente con herramientas: integracion de consultas a sistemas internos (clima, pedidos, CRM) mediante function calling con llamadas paralelas para reducir latencia percibida.
- Despliegue en dispositivos con recursos limitados: con Q4_K_M en aproximadamente 2,7 GB, puede ejecutarse en portatiles y mini-PC con llama.cpp u Ollama para tareas agenticas sin conexion.
- Evaluacion y prototipado de agentes: su licencia Apache 2.0 y su adaptador LoRA permiten experimentar y reajustar sobre el base sin restricciones comerciales.

## Benchmarks y rendimiento

Evaluacion determinista sobre 4.775 tareas mantenidas fuera del entrenamiento (greedy, temperature=0, thinking desactivado):

| Modelo | Avg 5-Bench | BFCL Live (Overall / Macro) | JSONSchema (1.000) | SQLite Exec (1.000) | HumanEval+ (164) | MBPP+ (378) |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B (base) | 76,47 % | 72,15 % / 70,11 % | 85,20 % | 78,80 % | 77,44 % | 68,78 % |
| PrismAgent-4B (paso 25) | 78,85 % | 72,77 % / 71,79 % | 93,10 % | 79,60 % | 76,83 % | 71,96 % |
| PrismAgent-4B (final) | 78,82 % | 73,49 % / 74,86 % | 93,40 % | 79,60 % | 78,05 % | 69,58 % |
| Ganancia vs. base | +2,35 pts | +1,34 / +4,75 pts | +8,20 pts | +0,80 pts | +0,61 pts | +0,80 pts |

Desglose BFCL Live (2.233 tareas):

| Modelo | live_simple | live_multiple | live_parallel | live_parallel_multiple | live_irrelevance | BFCL Macro |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B (base) | 68,99 % | 68,47 % | 68,75 % | 66,67 % | 77,66 % | 70,11 % |
| PrismAgent-4B | 71,71 % | 68,38 % | 87,50 % | 66,67 % | 80,05 % | 74,86 % |

La model card indica ademas una reduccion de verbosidad de salida del 23 % al 37 % respecto al base.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,7 GB en cuantizacion Q4_K_M; alrededor de 9,3 GB en bfloat16 (tamano del repo de 9,9 GB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M (RTX 3050, RTX 4060, GTX 1660); A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 4 GB o mas en cuantizacion; en bfloat16 requiere 12 GB o mas (RTX 3060 12 GB, RTX 4070, etc.).
- Opciones de despliegue: transformers (bfloat16), llama.cpp, Ollama y LM Studio mediante el repositorio GGUF; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg 5-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismAgent-4B | 4,66 B | No disponible | 78,82 % | Apache 2.0 | HF (transformers + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4,66 B | No disponible | 76,47 % | Apache 2.0 | HF |
| PrismAgent-8B | No disponible | No disponible | 80,11 % | Apache 2.0 | HF |
| PrismAgent-9B | No disponible | No disponible | 81,70 % | Apache 2.0 | HF |

Dentro de la propia familia PrismAgent, el modelo de 4B es la variante mas ligera; sus hermanos mayores (8B, 9B, 27B, 35B-A3B e Inkling-2-Mini) alcanzan entre 80,11 % y 84,59 % en el mismo promedio de cinco benchmarks, a costa de mayor huella de memoria. No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados en la model card; al derivar de Qwen3.5-4B, hereda los sesgos del corpus de entrenamiento del base.
- Alucinacion: el modelo puede generar llamadas a herramientas o SQL sintacticamente validos pero semanticamente incorrectos; la evaluacion mide ejecucion, no correccion de intencion.
- Contexto: la longitud de contexto no se especifica en la informacion disponible; conviene verificarla en el modelo base antes de usos con documentos largos.
- Idiomas: las evaluaciones se centran en ingles; el rendimiento multilingue no esta cuantificado.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-4B.
- Produccion: las cifras de benchmarks provienen del propio autor y no de una evaluacion independiente; deben tratarse como orientativas.
- Modo thinking: las evaluaciones se realizaron con thinking desactivado; el comportamiento con thinking activo no esta reportado.
- Capacidad multimodal: los tags indican image-text-to-text, pero la model card no detalla el soporte de vision ni su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismAgent-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismAgent-4B-GGUF
- Dataset RLVR: https://huggingface.co/datasets/flintglass/PrismAgent-RLVR-Dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Hermano Inkling-2-Mini-PrismAgent: https://huggingface.co/flintglass/Inkling-2-Mini-PrismAgent
- Hermano PrismAgent-27B: https://huggingface.co/flintglass/PrismAgent-27B
- Hermano PrismAgent-35B-A3B: https://huggingface.co/flintglass/PrismAgent-35B-A3B
- Hermano PrismAgent-9B: https://huggingface.co/flintglass/PrismAgent-9B
- Hermano PrismAgent-8B: https://huggingface.co/flintglass/PrismAgent-8B
