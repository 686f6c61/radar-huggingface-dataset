# AmSach/Inkling-2-Mini-MAPLE-8GB-GGUF

## Resumen

Inkling-2-Mini MAPLE 108-Expert es una version podada y cuantizada del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario AmSach en Hugging Face. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 22.247.223.552 parametros totales, del que se han retenido 108 de los 128 expertos por capa (84,4 % de retencion) mediante la tecnica de poda MAPLE con `beta = 0.50`, y se ha cuantizado a `UD-Q2_K_XL` para producir un archivo GGUF de 7,90 GB (7.901.740.992 bytes).

El objetivo del modelo es ofrecer una variante sub-8 GB que quepa integramente en la VRAM de GPUs de 10-12 GB o mas (con `ncmoe=0`) y que pueda ejecutarse en GPUs consumer de 6 GB en modo hibrido CPU+GPU. La model card destaca que se trata de una poda conservadora del 15,6 % de expertos, no del 50 %, con el fin de preservar el rendimiento en lenguaje general, matematicas, codigo y tool calling mejor que variantes mas agresivas como `56exp` o `64exp-Work`.

La relevancia actual radica en que permite desplegar un modelo MoE de 22B parametros en hardware de consumo mediante llama.cpp u Ollama, con licencia Apache 2.0 y soporte de etiquetas think para razonamiento con presupuesto configurable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; 108 de 128 expertos por capa retenidos (84,4 %) |
| Parametros totales | 22.247.223.552 |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (configuracion verificada en los benchmarks; no se indica contexto nativo maximo) |
| Tipos de cuantizacion | `UD-Q2_K_XL` (GGUF); cuantizacion de cache KV `q8_0` en los ejemplos de ejecucion |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (7,90 GB / 7.901.740.992 bytes) |

## Arquitectura y entrenamiento

El modelo deriva de `thinkingmachines/Inkling-2-Mini`, un modelo MoE de 22,25 mil millones de parametros totales. La variante publicada aplica poda de expertos mediante MAPLE con `beta = 0.50`, reteniendo 108 de 128 expertos por capa. La calibracion se realizo con una imatrix de TechAgent con un minimo de 163.000 llamadas (`min_calls = 11`, `med_calls = 1.524`, `sparse = 0.2/128`), en lugar de la imatrix defectuosa de 12,7 KB empleada en la release Sub-5GB anterior.

La model card reconoce explicitamente una limitacion metodologica: el script legado `maple_profile_inkling2.py` utilizo estadisticas de `counts`/`in_sum2` en lugar de la puntuacion REAP basada en hooks de forward en tiempo de ejecucion `E[g_e * ||W_down(act(x))||]`, y no se incluye una linea base sin podar de `UD-Q2_K_XL` para comparar tareas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo think y presupuesto configurable (`--reasoning-effort low --reasoning-budget 384` en los ejemplos de la model card).
- Generacion de codigo: 89,02 % pass@1 en HumanEval (`N=164`).
- Matematicas: 98,0 % de exact match en GSM8K (`N=100`).
- Tool calling y uso de herramientas: suite TechAgent@20 con 95,0 % (`N=20`), incluyendo tool_use `5/6`, planning `4/4`, needle_find `5/5` y research `5/5`.
- Razonamiento multi-paso y grafos: GraphWalks BFS con F1 55,53 % y EM 44,0 % en cadenas de hasta 20k caracteres (`N=25`).
- Compatibilidad con el ecosistema llama.cpp (`b12774+`) y Ollama.
- Soporte de endpoints compatibles (`endpoints_compatible` en los tags del Hub).

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede mantener conversaciones multi-turno con 8192 tokens de contexto en GPUs de 10-12 GB con `ncmoe=0`, lo que permite desplegarlo en estaciones de trabajo sin depender de la nube.
- Generacion de codigo asistida en entornos con recursos limitados: con 89,02 % pass@1 en HumanEval y soporte de tool calling, es adecuado para autocompletado y generacion de funciones en portatiles con GPU de 6 GB usando `-ncmoe 18`.
- Resolucion de problemas matematicos paso a paso: el 98 % en GSM8K y el modo think con presupuesto de 384 tokens lo hacen util para tutoria o verificacion de calculos en pipelines educativos.
- Agentes con uso de herramientas: la puntuacion de 95 % en TechAgent@20, con buen desempeno en planificacion y busqueda de informacion, permite construir agentes que invocan APIs y encadenan pasos.
- Prototipado de aplicaciones MoE en llama.cpp: sirve como banco de pruebas para evaluar tecnicas de poda MAPLE y cuantizacion `UD-Q2_K_XL` en hardware consumer antes de escalar a modelos mayores.
- Analisis de grafos y recorridos BFS sobre textos largos: con F1 55,53 % en GraphWalks hasta 20k caracteres, puede emplearse en tareas de navegacion de conocimiento estructurado, siempre con validacion humana por la varianza del intervalo de confianza.
- Despliegue via Ollama: el autor proporciona un `Modelfile` para crear el modelo con `ollama create`, lo que facilita la integracion en flujos de desarrollo local.

## Benchmarks y rendimiento

Resultados verificados por el autor con `llama.cpp` `b12774`, RTX 4050 de 6 GB, `-c 8192` y presupuesto de razonamiento `low` (384 tokens):

| Metrica | Resultado | Notas |
|---|---|---|
| Tamano de archivo | 7,90 GB (7.901.740.992 B) | 108/128 expertos (84,4 % retencion) |
| WikiText-2 PPL (`40ch`, `c=512`) | 7,3856 +/- 0,18305 | Frente a 30,01 (`64exp-Work`) y 26,94 (`56exp-Blended`) |
| HumanEval (`N=164`, pass@1) | 89,02 % (146/164) | IC 95 % [83,54; 93,9] |
| GSM8K (`N=100`, exact match) | 98,0 % (98/100) | IC 95 % [95,0; 100,0] |
| TechAgent@20 (`N=20`) | 95,0 % (19/20) | tool_use 5/6, planning 4/4, needle_find 5/5, research 5/5 |
| GraphWalks BFS (`<=20k` chars, `N=25`) | F1 55,53 % / EM 44,0 % | IC 95 % F1 [37,87; 73,2] |
| ARC-AGI v1/v2 (`N=40`) | 0,0 % (0/40) | Razonamiento visual en rejilla falla con 2 bits y 8k de contexto |
| DeepSearchQA cerrado (`N=50`) | 2,0 % (1/50) | Sin herramienta de busqueda conectada |
| RTX 4050 hibrido (`-ncmoe 18`, `r=10`) | 44,72 pp / 9,37 tg t/s | Hibrido CPU+GPU; GPUs de 10-12 GB o mas usan `ncmoe=0` |

No se incluye una linea base sin podar de `UD-Q2_K_XL` para comparar tareas, segun reconoce la propia model card.

## Requisitos de hardware

- VRAM estimada: 7,90 GB de pesos; con cache KV `q8_0` y contexto de 8192 tokens el modelo cabe integramente en GPUs de 10-12 GB o mas con `ncmoe=0`.
- GPUs recomendadas: cualquier GPU con 10-12 GB o mas de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, A100, H100) ejecuta el modelo completo en VRAM.
- GPUs consumer de 6 GB: RTX 3050 o RTX 4050 requieren modo hibrido con `-ncmoe 14` a `-ncmoe 18`, `--load-mode none --cache-ram 0 -ctxcp 0` y `--no-op-offload`.
- Opciones de despliegue: `llama.cpp` `b12774+` (via `llama-server`), Ollama (mediante `Modelfile`), y endpoints compatibles.
- Latencia y throughput: en RTX 4050 de 6 GB en modo hibrido con `-ncmoe 18` y `r=10`, 44,72 pp (prompt processing) y 9,37 tg t/s (generacion). No se reportan datos para GPUs de 10-12 GB o superiores.
- Parametros de ejecucion recomendados por el autor: `--temp 1.0 --top-p 1.0 --top-k 0 --min-p 0.0 --reasoning-effort low --reasoning-budget 384 --jinja`, con `-ctk q8_0 -ctv q8_0 -np 1 --cache-ram 0 -ctxcp 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini MAPLE 108exp (este) | 22,25 B totales (108/128 expertos) | 8192 (verificado) | WikiText-2 PPL 7,39; HumanEval 89,02 %; GSM8K 98,0 % | Apache 2.0 | GGUF en HF |
| Inkling-2-Mini MAPLE 64exp-Work | no disponible | no disponible | WikiText-2 PPL 30,01 | Apache 2.0 | GGUF en HF (referenciado) |
| Inkling-2-Mini MAPLE 56exp-Blended | no disponible | no disponible | WikiText-2 PPL 26,94 | Apache 2.0 | GGUF en HF (referenciado) |
| Inkling-2-Mini MAPLE Sub-5GB | no disponible | no disponible | no disponible (imatrix defectuosa de 12,7 KB) | Apache 2.0 | GGUF en HF (aviso de auditoria) |
| `thinkingmachines/Inkling-2-Mini` (base) | 22,25 B totales | no disponible | no disponible en esta ficha | Apache 2.0 | HF |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Poda y cuantizacion agresivas: la combinacion de poda del 15,6 % de expertos y cuantizacion `UD-Q2_K_XL` degrada tareas de razonamiento visual y busqueda cerrada.
- Razonamiento visual en rejilla: 0,0 % en ARC-AGI v1/v2 (`N=40`, `-c 8192`), por lo que no es apto para tareas visuales o espaciales.
- Busqueda de informacion sin herramientas: 2,0 % en DeepSearchQA en modo cerrado (`N=50`), lo que exige conectar un motor de busqueda para tareas de investigacion.
- Metodologia de poda cuestionable: el autor reconoce que el perfilado MAPLE uso estadisticas `counts`/`in_sum2` en lugar de puntuacion REAP con hooks de forward, y no hay linea base sin podar de `UD-Q2_K_XL` para aislar el efecto de la poda.
- Varianza alta en tareas de grafos: GraphWalks BFS presenta un IC 95 % de F1 [37,87; 73,2] con `N=25`, insuficiente para conclusiones firmes.
- Solo ingles: el modelo esta etiquetado unicamente con `en`; no hay soporte multilingue declarado.
- Contexto limitado: los benchmarks se ejecutan con 8192 tokens; no se especifica contexto nativo maximo y las tareas de contexto largo pueden degradarse.
- Riesgo de alucinacion: inherente a modelos de 2 bits; se recomienda validacion en produccion, especialmente en dominios factuales.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las tecnicas de poda deben verificarse por separado en el repositorio de origen.
- Advertencia de auditoria: la release Sub-5GB previa del mismo autor tenia una imatrix defectuosa de 12,7 KB, lo que sugiere cautela al evaluar releases anteriores.
- Hardware: en GPUs de 6 GB el rendimiento cae a 9,37 tg t/s en modo hibrido, lo que puede ser insuficiente para aplicaciones interactivas exigentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AmSach/Inkling-2-Mini-MAPLE-8GB-GGUF
- Repositorio de codigo MAPLE: https://github.com/AmSach/maple
- Release Sub-5GB con aviso de auditoria: https://huggingface.co/AmSach/Inkling-2-Mini-MAPLE-Sub5GB-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de referencia de unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
