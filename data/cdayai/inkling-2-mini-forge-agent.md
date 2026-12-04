# cdayai/Inkling-2-Mini-Forge-Agent

## Resumen

Inkling-2-Mini-Forge-Agent es un adaptador LoRA publicado por el usuario cdayai (referenciado en la model card como Texasreaper62) sobre el modelo base thinkingmachines/Inkling-2-Mini. No se trata de un modelo completo, sino de un conjunto de pesos de adaptacion de rango 32 entrenados para mejorar el uso de herramientas en entornos sandbox a traves del arnes de agente Forge. El repositorio ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0.

El adaptador aborda un problema concreto: la fiabilidad de los modelos pequenos a la hora de emitir llamadas a herramientas validas en tareas multi-turno de revision de autorizacion (Cedar y OpenFGA). Segun la model card, el ajuste reduce la tasa de llamadas invalidas del 8,19 % al 0,44 % y eleva la tasa de resolucion en tareas de agente del 56,0 % del modelo base al 75,8 % combinado con el arnes Forge.

La relevancia actual reside en que demuestra que un ajuste LoRA ligero (95 pasos, unos 992k tokens, 19,4 minutos en una H100) puede mejorar de forma medible el comportamiento agentico de un modelo multimodal pequeno sin reentrenar el modelo completo. La informacion disponible no detalla la arquitectura ni el tamano del modelo base, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre thinkingmachines/Inkling-2-Mini; arquitectura del base no disponible |
| Parametros totales | no disponible (repo de 0,2 GB; el adaptador usa r=32, alpha=64) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion usa un presupuesto de 32.768 tokens de salida) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el base admite bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato PEFT y conversion para vLLM en el subdirectorio vllm/ |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 32 y alpha 64 sobre las proyecciones de atencion del modelo de lenguaje (q_proj, k_proj, v_proj, o_proj), segun el patron de modulos objetivo `.*language_model.*self_attn\.(q_proj|k_proj|v_proj|o_proj)\.linear`. El dropout es 0,0 y la perdida se calcula solo sobre los tokens del asistente. Se entreno durante 1 epoca (95 pasos, aproximadamente 992k tokens) con AdamW, learning rate 1e-4 con schedule coseno y 10 pasos de calentamiento, batch efectivo de 8, en una unica H100 de 80 GB durante 19,4 minutos.

Los datos de entrenamiento de forge-v1 combinan 265 trayectorias resueltas y limpias (las mas baratas) del split de entrenamiento de cyber_authorization con 600 filas de function calling procedentes de ToolACE y Hermes, sumando 758 filas de hasta 6.144 tokens. Existe una segunda version, forge-v2, entrenada con 293 trayectorias limpias (2x el limite de Cedar, es decir, 118 filas de Cedar) y 800 filas de function calling (350 de abstoicion de ToolACE y 450 de llamada/JSON), con lr=8e-5 y 120 pasos, cuya perdida de validacion bajo de 0,6885 a 0,1661. forge-v2 esta entrenada pero no evaluada en H100 segun la model card.

## Capacidades

- Uso de herramientas en multiples turnos dentro de entornos sandbox, con enfasis en tareas de revision de autorizacion (modelos Cedar y OpenFGA).
- Function calling y generacion de salidas conformes a esquema JSON.
- Capacidad de abstoicion ante prompts que no requieren herramienta (presente en el entrenamiento, aunque degradada en forge-v1).
- Razonamiento multi-paso orientado a agentes, con soporte de niveles de esfuerzo de razonamiento (reasoning_effort high y none en la evaluacion).
- Integracion con el arnes de agente Forge y con el parser de herramientas y de razonamiento de Inkling en vLLM.
- Capacidades multimodales heredadas del modelo base (la carga se hace con AutoModelForMultimodalLM), si bien no se detallan en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Revision de autorizacion automatizada: el adaptador esta entrenado especificamente sobre tareas Cedar y OpenFGA, por lo que puede integrarse en pipelines que validen politicas de acceso y consulten permisos mediante llamadas a herramientas, reduciendo llamadas invalidas a menos del 0,5 %.
- Agentes de terminal en sandbox: con el arnes Forge, el modelo ejecuta secuencias de comandos y consultas de forma iterativa; la mejora de 2,95 llamadas por tarea resuelta frente a 3,74 del base reduce el coste de ejecucion.
- Asistentes con function calling en produccion: sirve como capa de seleccion y formateo de herramientas en aplicaciones que requieran salidas JSON validadas contra esquema.
- Automatizacion de tareas de IAM: consultas de listado de objetos y comprobaciones de permisos (OpenFGA check y list-objects) con tasas de exito del 86,0 % y 89,7 % respectivamente en el conjunto de prueba.
- Evaluacion comparativa de agentes: util como punto de referencia para medir el impacto de un ajuste LoRA ligero frente al modelo base en tareas de tool use.
- Despliegue con multiples adaptadores en vLLM: al servirse como modulo LoRA (`--lora-modules forge-v1=./vllm`), permite alternar entre el comportamiento base y el ajustado sin duplicar los pesos del modelo.
- Prototipado rapido en una sola GPU: el entrenamiento completo cabe en una H100 en menos de 20 minutos, lo que facilita iterar sobre nuevos dominios de herramientas.

## Benchmarks y rendimiento

Resultados en el conjunto de prueba reservado de forge-v1 (182 tareas de cyber_authorization y 494 elementos de function calling):

| Metrica (test reservado) | Base (sin arnes) | Base + Forge v0 | forge-v1 + Forge v0 |
|---|---|---|---|
| Tasa de resolucion de agente (182 tareas) | 56,0 % (102/182) | 71,4 % (130/182) | 75,8 % (138/182) |
| Subconjunto Cedar (54 tareas) | 9,3 % (5/54) | 24,1 % (13/54) | 46,3 % (25/54) |
| OpenFGA check (50 tareas) | 72,0 % (36/50) | 90,0 % (45/50) | 86,0 % (43/50) |
| OpenFGA list-objects (78 tareas) | 78,2 % (61/78) | 92,3 % (72/78) | 89,7 % (70/78) |
| Tasa de llamadas invalidas | no disponible | 8,19 % | 0,44 % |
| Llamadas por tarea resuelta | no disponible | 3,74 | 2,95 |
| Tokens por tarea resuelta | 2.820 | 4.693 | 4.259 |
| Function calling (494 elementos, effort none) | 63,6 % | no disponible | 65,2 % |

Desglose de function calling: llamadas a herramienta del 65,0 % al 71,1 %, salidas conformes a esquema JSON del 38,8 % al 46,3 % y abstoicion del 85,3 % al 57,4 %. La ganancia en Cedar frente a base + Forge es de 15 tareas ganadas y 3 perdidas (McNemar exacto, p = 0,0075).

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; depende del modelo base Inkling-2-Mini, cuyos parametros no se detallan. El adaptador en si ocupa 0,2 GB en disco.
- GPU recomendadas: la model card documenta entrenamiento en 1x H100 80 GB y servicio con vLLM en H100 (compute capability >= 9.0). No se especifican requisitos para otras GPU.
- GPU de consumo: no disponible; no hay datos sobre ejecucion en RTX 4090 u otras tarjetas consumer.
- Despliegue: soportado con PEFT (carga y merge_and_unload con transformers) y con vLLM mediante `--enable-lora --max-lora-rank 32`, `--enable-auto-tool-choice`, `--tool-call-parser inkling` y `--reasoning-parser inkling`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Como referencia de coste, el entrenamiento de 95 pasos tardo 19,4 minutos en una H100.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Resolucion agente (182 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Forge-Agent (forge-v1) | LoRA sobre Inkling-2-Mini | no disponible | no disponible | 75,8 % | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | Modelo multimodal | no disponible | no disponible | 56,0 % | no disponible | Hugging Face |
| Inkling-2-Mini + Forge v0 (sin LoRA) | Base con arnes | no disponible | no disponible | 71,4 % | no disponible | Hugging Face |

No se dispone de datos de otros adaptadores o modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de agente cubre unicamente tareas de revision de autorizacion (Cedar y OpenFGA); la generalizacion a otros dominios de codigo o terminal no esta medida.
- En forge-v1 la precision de abstoicion ante prompts sin herramienta cae del 85,3 % al 57,4 %, porque el adaptador tiende a invocar herramientas con mas agresividad. forge-v2 se entreno para corregirlo pero no se ha evaluado en H100.
- forge-v2 esta entrenada pero no evaluada; no debe desplegarse en produccion sin validacion previa.
- El rendimiento en OpenFGA check y list-objects empeora ligeramente respecto a base + Forge v0 (90,0 % a 86,0 % y 92,3 % a 89,7 %), por lo que la mejora no es uniforme en todas las subtareas.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del adaptador; estos dependen del modelo base.
- El adaptador solo modifica las proyecciones de atencion del modelo de lenguaje; no afecta a otras partes del modelo base.
- La licencia Apache 2.0 se declara para el adaptador, pero no se detalla la licencia del modelo base, que debe verificarse antes de un uso comercial.
- La carga en vLLM requiere compute capability >= 9.0 (H100 o superior) segun la model card.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/cdayai/Inkling-2-Mini-Forge-Agent
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Referencia alternativa del autor citada en la model card: https://huggingface.co/Texasreaper62/Inkling-2-Mini-Forge-Agent
- Documentacion de PEFT: no disponible en la informacion proporcionada
- Documentacion de vLLM sobre LoRA: no disponible en la informacion proporcionada
