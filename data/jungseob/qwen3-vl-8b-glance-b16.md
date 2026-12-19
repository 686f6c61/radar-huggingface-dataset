# jungseob/Qwen3-VL-8B-GLANCE-b16

## Resumen

Qwen3-VL-8B-GLANCE-b16 es un cabezal de borrador (draft head) de difusion por bloques disenado para decodificacion especulativa sin perdida sobre el modelo objetivo Qwen/Qwen3-VL-8B-Instruct. Lo publica el autor jungseob (Jungseob Lee y colaboradores) como parte del proyecto GLANCE, una tecnica de decodificacion especulativa para modelos de vision-lenguaje que lee los estados ocultos fusionados del modelo objetivo congelado, rellena un bloque completo de tokens candidatos en una sola pasada y construye un arbol de candidatos que el objetivo verifica en una unica pasada.

El modelo no es un VLM autonomo: es un componente auxiliar de 1,05 mil millones de parametros (bf16) que debe emparejarse con Qwen3-VL-8B-Instruct. Su relevancia radica en que acelera la inferencia de un VLM de 8B sin alterar la salida: a temperatura 0 reproduce token a token la salida codiciosa del objetivo, y en fp32 es bit a bit identica en las 60 prompts auditadas. Frente a alternativas como EAGLE3-VL o ViSpec, consigue longitudes de aceptacion mayores con una sola pasada de borrador por ronda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal de borrador de difusion por bloques (`DFlashDraftModel`), 5 capas, tamano de bloque 16 |
| Parametros totales | 1,05B (bf16); 1.048.626.432 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo objetivo Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos en bf16; el repo ocupa 2,1 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

GLANCE es un metodo de decodificacion especulativa sin perdida para modelos de vision-lenguaje. El cabezal de borrador de difusion por bloques lee los estados ocultos fusionados de vision y lenguaje del objetivo congelado (capas 1, 9, 17, 25 y 33), rellena un bloque completo de tokens borrador en una sola pasada y convierte las marginales por posicion del bloque en un arbol de candidatos amplio que el objetivo verifica de una vez. El punto de operacion del checkpoint es un arbol de candidatos con presupuesto 63 y branch-k 8.

El entrenamiento uso 16.000 filas con teacher forcing de las salidas codiciosas del objetivo (256 tokens nuevos) sobre 8.000 prompts de COCO y 8.000 de TextVQA, durante 1 epoca con AdamW, tasa de aprendizaje 4e-5, arranque en caliente desde el cabezal DFlash de Qwen3-8B, entropia cruzada de cobertura con peso de desplazamiento 0,8^j y prefijo de bloque con mascara variable. El cabezal se apoya en la clase `DFlashDraftModel` del paquete DFlash (MIT), que se incluye como `dflash.py` para carga con `trust_remote_code`.

## Capacidades

- Decodificacion especulativa sin perdida sobre Qwen3-VL-8B-Instruct: a temperatura 0 la salida es identica token a token a la decodificacion codiciosa del objetivo.
- Borrador de bloques completos en una sola pasada (tamano de bloque 16) con arbol de candidatos de presupuesto 63.
- Verificacion en una unica pasada del objetivo, con metricas de aceptacion (`tau`) y milisegundos por token expuestas por la API.
- Integracion con el pipeline `image-text-to-text` de Qwen3-VL (procesador y plantilla de chat del objetivo).
- Compatibilidad con SGLang 0.5.6 para despliegue en produccion.
- No genera texto por si mismo: requiere siempre el modelo objetivo para verificar y emitir tokens.

## Casos de uso

- Aceleracion de inferencia de Qwen3-VL-8B-Instruct en produccion: el cabezal se empareja con el objetivo para reducir el numero de pasadas de verificacion; en ChartQA alcanza 3,05x la velocidad de la decodificacion autorregresiva.
- Servicio de VQA documental (DocVQA, ChartQA, InfographicVQA): en SGLang 0.5.6 sobre una RTX A6000 con presupuesto de verificacion de 32 tokens decodifica entre un 10,6 % y un 11,0 % mas rapido que EAGLE3-VL en estas tareas.
- Pipelines de extraccion de informacion de imagenes donde se exige salida determinista: al ser sin perdida a temperatura 0, sustituye al modelo objetivo sin cambiar resultados.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repo incluye scripts en GitHub para reproducir los resultados de la tabla principal del paper.
- Despliegue con Transformers y `trust_remote_code`: el cabezal se carga con `AutoModel.from_pretrained` en una GPU y se usa con la API `glance.generate`.
- Investigacion en difusion por bloques para VLMs: sirve como referencia para entrenar cabezales de borrador sobre otros objetivos (existe un checkpoint hermano para Qwen2.5-VL-7B-Instruct).

## Benchmarks y rendimiento

Longitud de aceptacion (tokens confirmados por pasada del objetivo) sobre Qwen3-VL-8B con decodificacion codiciosa, segun la tabla principal del paper. GLANCE usa el arbol de presupuesto 63.

| Borrador (pasadas de borrador por ronda) | Parametros | Caption | TextVQA | InfoVQA | DocVQA | ChartQA | Sin perdida |
|---|---:|---:|---:|---:|---:|---:|---|
| EAGLE3-VL (5) | 0,40B | 2,13 | 2,66 | 2,48 | 2,56 | 2,92 | exacto |
| EAGLE-2, base ViSpec (3) | 0,23B | 2,41 | 2,45 | 2,38 | 2,54 | 2,89 | exacto, auditado |
| ViSpec, receta oficial (3) | 0,31B | 2,45 | 2,43 | 2,45 | 2,46 | 2,95 | exacto, auditado |
| Medusa, base ViSpec (1) | 0,08B | 1,51 | 1,52 | 1,47 | 1,53 | 1,61 | exacto, auditado |
| GLANCE (1) | 1,05B | 3,09 | 3,46 | 3,75 | 3,76 | 5,12 | exacto, auditado |

En SGLang 0.5.6 sobre una RTX A6000, con el mismo presupuesto de verificacion de 32 tokens que EAGLE3-VL, decodifica entre un 10,6 % y un 11,0 % mas rapido que EAGLE3-VL en InfographicVQA, DocVQA y ChartQA, y alcanza 3,05x la velocidad de la decodificacion autorregresiva en ChartQA. En fp32 su salida es bit a bit identica a la decodificacion codiciosa en las 60 prompts auditadas.

## Requisitos de hardware

- El cabezal pesa 1,05B parametros en bf16 (repo de 2,1 GB); debe sumarse al modelo objetivo Qwen3-VL-8B-Instruct, que domina el consumo de VRAM.
- VRAM estimada del cabezal: aproximadamente 2-2,5 GB en bf16, mas las estructuras del arbol de candidatos (presupuesto 63).
- GPU recomendadas: el paper reporta mediciones en una RTX A6000 (48 GB) con SGLang 0.5.6; el conjunto objetivo mas cabezal cabe tambien en GPUs de 24 GB (RTX 3090/4090) si el objetivo se cuantiza.
- Opciones de despliegue: SGLang 0.5.6 (medido en el paper), Transformers con `trust_remote_code` y el paquete `glance-vlm[decode]` instalado desde el repositorio GitHub.
- Latencia y throughput: 3,05x respecto a decodificacion autorregresiva en ChartQA; 10,6-11,0 % mas rapido que EAGLE3-VL en tareas documentales; el resto de cifras de latencia no esta disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Pasadas de borrador | Aceptacion media (5 tareas) | Licencia |
|---|---|---:|---:|---:|---|
| GLANCE (este checkpoint) | Borrador de difusion por bloques | 1,05B | 1 | 3,84 | MIT |
| EAGLE3-VL | Borrador autoregresivo | 0,40B | 5 | 2,55 | no disponible |
| ViSpec (receta oficial) | Borrador autoregresivo | 0,31B | 3 | 2,55 | no disponible |
| EAGLE-2 (base ViSpec) | Borrador autoregresivo | 0,23B | 3 | 2,53 | no disponible |
| Medusa (base ViSpec) | Cabezales multiples | 0,08B | 1 | 1,53 | no disponible |

La aceptacion media es la media aritmetica de las cinco columnas de la tabla de benchmarks. GLANCE es el unico de los comparados con licencia MIT declarada en la informacion disponible y el de mayor numero de parametros.

## Limitaciones y advertencias

- No es un modelo autonomo: sin Qwen3-VL-8B-Instruct cargado y verificado no produce salida util.
- La garantia de salida identica a la decodificacion codiciosa se declara a temperatura 0 y en fp32; a temperaturas mayores o en otras precisiones no se documenta.
- Requiere `trust_remote_code=True` y la dependencia externa `glance-vlm[decode]` instalada desde GitHub, ademas de la clase `DFlashDraftModel` del paquete DFlash.
- El arbol de candidatos de presupuesto 63 anade memoria y computo de verificacion; el equilibrio entre velocidad y presupuesto debe ajustarse por carga de trabajo.
- El entrenamiento se limito a 16.000 filas de COCO y TextVQA con 256 tokens nuevos por fila; el comportamiento fuera de dominios visuales similares no esta documentado.
- No hay datos publicados de sesgos, idiomas soportados ni cuantizaciones; la evaluacion se limita a cinco tareas de VQA y captioning.
- El checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; es un artefacto de investigacion reciente.

## Enlaces

- Hugging Face: https://huggingface.co/jungseob/Qwen3-VL-8B-GLANCE-b16
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Checkpoint hermano (Qwen2.5-VL-7B): https://huggingface.co/jungseob/Qwen2.5-VL-7B-GLANCE-b16
- Paper GLANCE: https://arxiv.org/abs/2609.00355
- Paper DFlash: https://arxiv.org/abs/2602.06036
- Repositorio GitHub: https://github.com/js-lee-AI/GLANCE
- Pagina del proyecto: https://js-lee-ai.github.io/GLANCE/
- Proyecto DFlash: https://z-lab.ai/projects/dflash/
