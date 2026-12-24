# goldnode/Nemotron-3.5-Bolt-E2B-gnde-GGUF

## Resumen

Nemotron 3.5 Bolt E2B es un modelo de generacion de texto desarrollado por NVIDIA como continuacion del entrenamiento de Gemma 4 E2B de Google, orientado a asistentes de voz y de dispositivo, uso de herramientas y seguimiento de instrucciones. Este repositorio concreto, publicado por goldnode, no es un fine-tune sino una cuantizacion GGUF del modelo base en precision completa (BF16), con dos variantes: `Q4_K_S` (mas rapida) y `Q4_K_M` (mas precisa).

El modelo cuenta con 4.647.450.147 parametros segun los metadatos del Hub, un tamano de repo de 5,8 GB y una arquitectura basada en Gemma 4 (etiquetada como `gemma4` en los tags). Las cuantizaciones emplean una matriz de importancia (`imatrix`) derivada de los primeros 600 KB de WikiText-103 y un esquema de formatos denominado "gnde" que el autor optimiza por medicion para acercarse al modelo original a igual tamano que las cuantizaciones estandar.

Su relevancia actual radica en que ofrece, en 2,45 GB y 3,35 GB respectivamente, una fidelidad al modelo original superior a la propia cuantizacion 4-bit de NVIDIA (4,09 GB), con un 93,3% y un 97,7% de coincidencia en el siguiente token frente a la BF16. Esto lo hace atractivo para despliegue en CPU o en GPU de consumo, especialmente en asistentes de voz donde la latencia es critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetada como gemma4; no se detalla mas en la informacion disponible) |
| Parametros totales | 4.647.450.147 (aproximadamente 4,65 mil millones) |
| Parametros activos | No es MoE segun la informacion disponible |
| Longitud de contexto | No disponible (las mediciones de memoria se realizan con contexto de 8k) |
| Tipos de cuantizacion | Q4_K_S (gnde, 2,45 GB) y Q4_K_M (gnde, 3,35 GB) |
| Idiomas soportados | No disponible (el modelo base se entrenó a partir de Gemma 4 E2B; se incluyen pruebas de conocimiento general en espanol) |
| Licencia | OpenMDW License Agreement 1.1 (`openmdw-1.1`), con licencia "other" en el Hub |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

La informacion disponible indica que este modelo es una cuantizacion GGUF del modelo `nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16`, que a su vez es un entrenamiento adicional de NVIDIA sobre Gemma 4 E2B de Google. Los tags del repositorio incluyen `gemma4` y `nemotron-3.5`, lo que situa la arquitectura en la familia Gemma 4. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se emplearon tecnicas como RLHF o DPO.

La innovacion tecnica principal de esta publicacion es el metodo de cuantizacion. El autor denomina "gnde" a un conjunto de formatos por matriz elegidos experimentalmente sobre Gemma 4 E2B y verificados sobre Nemotron 3.5 Bolt E2B. Se usa una matriz de importancia (`Nemotron-3.5-Bolt-E2B-gnde.imatrix.gguf`) generada a partir de los primeros 600 KB de WikiText-103 (Merity et al., CC BY-SA 4.0). El autor advierte que cerca de 1 GB de cada archivo corresponde a una tabla de la que solo se lee una pequena parte por token, por lo que el tamano del archivo no determina directamente la velocidad.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Orientado a asistentes de voz y de dispositivo, segun la descripcion del modelo base.
- Uso de herramientas (tool calling) y seguimiento de instrucciones, segun la descripcion del autor de la ficha.
- El modelo acepta solo texto ("The model takes text only").
- Soporta etiquetas think (mencionadas en la model card como "thinking", que el autor desactiva en sus mediciones).
- Multilingue: no se detalla el listado de idiomas; las pruebas del autor incluyen conocimiento general en espanol.
- No dispone de capacidades de vision ni audio segun la informacion disponible.

## Casos de uso

- Asistente de voz local: el modelo puede ejecutarse en CPU a 19 tokens por segundo (Q4_K_S) y con GPU a 203 tokens por segundo, lo que permite respuestas con baja latencia en aplicaciones de voz sin depender de la nube.
- Asistente en dispositivo con recursos limitados: con 2,45 GB de peso y 1,6 GB de VRAM para contexto de 8k, cabe en tarjetas de 4 GB o en portatiles sin GPU dedicada.
- Chat conversacional en escritorio: con la variante Q4_K_M (3,35 GB) se obtiene un 97,7% de coincidencia con el modelo original, adecuado para asistentes locales en LM Studio u Ollama.
- Automatizacion de seguimiento de instrucciones: las pruebas del autor sobre 1.600 preguntas verificables incluyen seguimiento de instrucciones, con un 75,9% de acierto en la variante precisa.
- Integracion en pipelines de codigo con llama.cpp: el servidor `llama-server` expone una API compatible con endpoints, permitiendo su uso como backend de texto en aplicaciones existentes.
- Investigacion de cuantizacion: el repositorio sirve como caso de estudio reproducible de metodos gnde frente a cuantizaciones estandar, con metricas de divergencia KL publicadas.
- Prototipado rapido de agentes con tool calling: el modelo soporta uso de herramientas segun su descripcion, aunque las pruebas publicadas no cubren conversaciones largas ni tool use.

## Benchmarks y rendimiento

| Archivo | Tamano | Divergencia KL media | Mismo siguiente token |
|---|---|---|---|
| gnde Q4_K_S (rapida) | 2,45 GB | 0,043 | 93,3% |
| gnde Q4_K_M (precisa) | 3,35 GB | 0,006 | 97,7% |
| Q4_K_S estandar | 3,37 GB | 0,073 | 91,8% |
| Q4_K_M estandar | 3,43 GB | 0,065 | 92,3% |
| Q4_K_M de NVIDIA | 4,09 GB | 0,065 | 92,1% |

| Archivo | Tamano | Acierto en 1.600 preguntas verificables |
|---|---|---|
| Original (BF16) | 9,28 GB | 76,5% |
| gnde Q4_K_M (precisa) | 3,35 GB | 75,9% |
| gnde Q4_K_S (rapida) | 2,45 GB | 75,4% |
| Q4_K_M de NVIDIA | 4,09 GB | 74,2% |

Las pruebas se realizaron sobre 120 conversaciones (ventanas de 512 tokens) para la divergencia KL y sobre 1.600 preguntas (400 de aritmetica, 400 de conocimiento general, 400 de conocimiento general en espanol y 400 de seguimiento de instrucciones, con modo thinking desactivado). El autor advierte que diferencias inferiores a 2 puntos pueden ser casuales y que estas pruebas no informan sobre conversaciones largas, uso de herramientas ni escritura. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Velocidad y memoria medidas por el autor (llama.cpp, 8 hilos en Intel i7-10700K y GPU RTX 5060 Ti, Linux):

| Archivo | Tam. archivo | Tokens/s sin GPU | Tokens/s con GPU | Memoria GPU (contexto 8k) |
|---|---|---|---|---|
| Q4_K_S | 2,45 GB | 19 | 203 | 1,6 GB (1,9 GB en tensrun) |
| Q4_K_M | 3,35 GB | 14 | 155 | 2,2 GB (2,5 GB en tensrun) |

- Cabe en tarjetas consumer de 4 GB o mas: el autor indica que, con cualquier GPU de 4 GB o superior, ambas variantes son rapidas y recomienda Q4_K_M.
- Sin GPU, la variante Q4_K_S es preferible por su mayor velocidad (19 tokens/s frente a 14).
- Opciones de despliegue: llama.cpp (`llama-server -hf ...`), Ollama (`ollama run hf.co/...`), LM Studio, tensrun y cualquier programa que lea GGUF.
- Latencia estimada: no se proporcionan datos de latencia por token ni de throughput en batch; solo las cifras de generacion anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano 4-bit | Contexto | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Nemotron 3.5 Bolt E2B gnde Q4_K_M (este) | 4,65 mil millones | 3,35 GB | No disponible | OpenMDW 1.1 | 75,9% en 1.600 preguntas; KL 0,006 |
| Nemotron 3.5 Bolt E2B gnde Q4_K_S (este) | 4,65 mil millones | 2,45 GB | No disponible | OpenMDW 1.1 | 75,4%; KL 0,043 |
| Cuantizacion Q4_K_M de NVIDIA | No disponible | 4,09 GB | No disponible | OpenMDW 1.1 | 74,2%; KL 0,065 |
| Gemma 4 E2B-it (modelo origen, Google) | No disponible | No disponible | No disponible | Apache 2.0 | No disponible |
| Nemotron 3.5 Bolt E2B BF16 (original) | 4,65 mil millones | 9,28 GB | No disponible | OpenMDW 1.1 | 76,5% |

No se dispone de datos de benchmarks comparables frente a otros modelos de la misma categoria (por ejemplo, Qwen o Llama de 4 a 5 mil millones de parametros) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: no procesa imagenes ni audio, a pesar de estar orientado a asistentes de voz.
- Los benchmarks publicados son cuestionarios cortos (1.600 preguntas) y no evalúan conversaciones largas, tool use ni escritura; los resultados no deben extrapolarse a esos usos.
- Riesgo de alucinacion: no se aportan datos especificos; el modelo hereda el comportamiento del modelo original, incluidas sus guardrails de seguridad.
- Idiomas: no se detalla el listado de idiomas soportados; las pruebas en espanol son de conocimiento general y no de conversacion.
- Licencia OpenMDW 1.1: es una licencia abierta con condiciones; conviene revisar el texto completo antes de un uso comercial. El modelo deriva de Gemma 4 E2B (Apache 2.0).
- La matriz de importancia se genero con WikiText-103 (CC BY-SA 4.0), lo que puede implicar obligaciones de atribucion segun el uso.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente de las mediciones del autor.
- El autor advierte que diferencias inferiores a 2 puntos en las pruebas pueden deberse al azar.
- No se documenta la longitud de contexto real del modelo; solo se menciona el uso de ventanas de 512 tokens en las evaluaciones y de contexto 8k en las mediciones de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/Nemotron-3.5-Bolt-E2B-gnde-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Modelo origen (Gemma 4 E2B-it): https://huggingface.co/google/gemma-4-E2B-it
- Licencia OpenMDW 1.1: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- Herramienta tensrun: https://github.com/goldnode/tensrun
