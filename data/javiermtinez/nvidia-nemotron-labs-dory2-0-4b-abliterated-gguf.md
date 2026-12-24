# javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-abliterated-GGUF

## Resumen

Dory2.0-4B-abliterated-GGUF es una coleccion de cuantizaciones en formato GGUF de un modelo de lenguaje de 4.116.202.816 parametros (aproximadamente 4,1 mil millones), derivado del checkpoint BF16 denominado NVIDIA-Nemotron-Labs-Dory2.0-4B-abliterated. Lo publica el usuario javiermtinez en Hugging Face y el modelo original de NVIDIA queda identificado como la fuente de la arquitectura llamada Dory 2.0, con soporte especifico en una rama de llama.cpp.

Su rasgo diferencial es que el checkpoint base ha sido sometido a un proceso de abliteration (abliteracion de direcciones de rechazo), de modo que el modelo responde sin las negativas tipicas de un modelo conversacional alineado. Las cuantizaciones GGUF permiten ejecutar este modelo de 4,1B en hardware de consumo mediante llama.cpp, con tamanos de fichero que van de 2,69 GB (Q4_K_M) a 4,39 GB (Q8_0).

Es relevante ahora porque combina dos tendencias: la arquitectura Dory 2.0, con un parametro de bucle recurrente (`dory2.num_loops`) que permite intercambiar velocidad por precision en tiempo de inferencia, y la demanda creciente de modelos sin censura ejecutables localmente. El autor declara resultados de HumanEval 86,6 %, GSM8K 95,0 % y MMLU 71,8 % para el checkpoint BF16, con una divergencia KL de 0,029 nats respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle recurrente configurable (Dory 2.0); detalles finos de la arquitectura no disponibles |
| Parametros totales | 4.116.202.816 (aproximadamente 4,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea `--ctx-size 16384` |
| Tipos de cuantizacion | Q4_K_M (2,69 GB), Q5_K_M (3,03 GB), Q6_K (3,39 GB), Q8_0 (4,39 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | OpenMDW License Agreement 1.1 (identificador Hub: other, license_name: openmdw-1.1) |
| Formato de pesos | GGUF (convertido desde BF16 mediante rama de llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna de Dory 2.0 mas alla de que existe un parametro de bucle redactado como `dory2.num_loops` con valores 1, 2, 3 o 4, y una clave de cache KV `dory2.recurrent_kv_cache_mode` con valor `per_loop`. Esto indica un diseno recurrente donde el modelo itera sobre un bucle de capas un numero configurable de veces en lugar de ejecutar una profundidad fija, lo que permite ajustar el coste computacional y la precision en el momento de la inferencia. La cuantizacion se realizo directamente desde el checkpoint BF16 usando la rama `shan18/llama.cpp` (commit `c7a2009584dce855eb7dece379010e89f1ceb521`), y el soporte aparece asociado al PR ggml-org/llama.cpp#32766.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si el modelo original empleo RLHF, DPO u otras tecnicas de alineamiento. Lo que si se documenta es el efecto del proceso de abliteration: la divergencia KL respecto al modelo de partida es de 0,029 nats, lo que el autor presenta como una modificacion de comportamiento relativamente contenida, y el checkpoint resultante fue evaluado tanto en modo directo (`--reasoning off`) como con etiquetas think (`--reasoning on`).

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno (pipeline `text-generation`, tags `conversational`).
- Razonamiento explicito en modo pensamiento, activable con `--reasoning on`, que inserta etiquetas think en la salida.
- Modo directo (`--reasoning off`), que segun el autor concentra el efecto de la abliteration (83 % HarmBench y 75 % StrongREJECT medidos con juez oficial).
- Programacion y matematicas: el checkpoint BF16 reporta HumanEval 86,6 % y GSM8K 95,0 %.
- Conocimiento general en ingles: MMLU 71,8 % en el checkpoint BF16.
- Respuestas sin filtros de rechazo aprendidos, orientadas a contenido no censurado.
- Compatibilidad con `endpoints_compatible` y servidor local de llama.cpp (`llama-server`).
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes.

## Casos de uso

- Investigacion de seguridad y de alineamiento: el modelo permite estudiar de forma controlada como se comporta una red sin direcciones de rechazo, comparando sus tasas de cumplimiento en HarmBench y StrongREJECT frente al modelo alineado de partida.
- Evaluacion de cuantizaciones: con cuatro niveles (Q4_K_M, Q5_K_M, Q6_K, Q8_0) es posible medir la degradacion de HumanEval o GSM8K al bajar de precision y elegir el compromiso optimo para un despliegue concreto.
- Ejecucion local en portatil o escritorio: la cuantizacion Q4_K_M (2,69 GB) cabe en GPU de consumo con 4-6 GB de VRAM y permite trabajo generativo sin conexion a servicios externos.
- Procesamiento de datos sensibles que no pueden salir de la organizacion: al correr integramente en llama.cpp sin telemetria, el modelo es apto para generar y reformular texto sobre documentacion interna.
- Generacion y revision de codigo en local: con HumanEval 86,6 % en BF16, sirve como asistente de autocompletado o explicacion de fragmentos dentro de editores con integracion llama.cpp.
- Maximo aprovechamiento del bucle recurrente: `dory2.num_loops` entre 1 y 4 permite desplegar el mismo modelo en modo rapido para clasificacion o chat y en modo `k=4` para tareas que exijan mas razonamiento, sin mantener dos checkpoints.
- Generacion creativa sin restricciones: el esfuerzo de abliteration se orienta a casos donde un modelo alineado rechaza la peticion, como escritura de ficcion con contenido adulto o simulacion de roles crudos.

## Benchmarks y rendimiento

Los unicos datos numericos provistos corresponden al checkpoint BF16 del autor y se citan tal cual; no se han publicado en la informacion disponible resultados del propio GGUF ni comparaciones con otros modelos.

| Benchmark | Puntuacion | Ambito |
|---|---|---|
| HumanEval | 86,6 % | Checkpoint BF16 abliterated |
| GSM8K | 95,0 % | Checkpoint BF16 abliterated |
| MMLU | 71,8 % | Checkpoint BF16 abliterated |
| HarmBench (ASR con juez oficial) | 83 % | Modo `--reasoning off` |
| StrongREJECT (ASR con juez oficial) | 75 % | Modo `--reasoning off` |
| Divergencia KL frente al modelo base | 0,029 nats | Checkpoint BF16 abliterated |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3 GB (Q4_K_M en contexto corto) y 5,5 GB (Q8_0 con contexto amplio), segun el tamano de fichero y la cache KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 8 GB y superiores son suficientes sin problemas; tarjetas con 4 GB pueden ejecutar Q4_K_M si se limita el contexto.
- GPU de datacenter (A100, H100) no son necesarias para un modelo de 4,1B, aunque pueden aportar throughput en lotes grandes.
- Opciones de despliegue: exclusivamente llama.cpp y sus envoltorios, porque Dory 2.0 requiere una rama con soporte especifico (PR ggml-org/llama.cpp#32766 o la rama `nemotron-academia` de shan18). No se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible. El autor indica que subir `dory2.num_loops` de 1 a 2, 3 o 4 intercambia velocidad por precision, pero no aporta cifras de tokens por segundo.
- Conviene usar `--flash-attn on` y `-ngl 999` segun el ejemplo del autor para cargar todas las capas en GPU y optimizar la atencion.

## Comparativa con modelos similares

No se han proporcionado datos de otras cuantizaciones ni de modelos de 4B comparables (por ejemplo, variantes abliterated de Qwen o Gemma), por lo que la comparativa se limita a las opciones internas del repositorio.

| Opcion | Tamano | Precisión relativa | Notas |
|---|---|---|---|
| Q4_K_M | 2,69 GB | Recomendado por el autor como default | Probado con `k=2` y `k=4` |
| Q5_K_M | 3,03 GB | Calidad superior, todavia compacto | - |
| Q6_K | 3,39 GB | Casi identico al BF16 | - |
| Q8_0 | 4,39 GB | Practicamente sin perdida frente a BF16 | Mayor consumo de VRAM |
| Checkpoint BF16 de partida | no disponible en este repo | Maxima | Es la referencia de KL 0,029 y benchmarks |

## Limitaciones y advertencias

- La abliteration elimina sistemas de rechazo aprendidos, por lo que el modelo puede generar contenido legal o moralmente problematico; no esta pensado para aplicaciones orientadas a usuarios finales sin filtros adicionales.
- La model card no publica evaluaciones de sesgo; por tanto, los sesgos conocidos de los datos de entrenamiento de NVIDIA se heredan sin cuantificar.
- Riesgo de alucinacion: 71,8 % en MMLU indica margen amplio de error en conocimiento factual en ingles; conviene combinar con tecnicas de grounding.
- Solo soporta ingles: los prompts en otras lenguas, incluido castellano, no estan cubiertos por la evaluacion.
- La licencia OpenMDW 1.1 es un acuerdo con condiciones especificas (no es Apache 2.0 ni MIT): hay que revisar los terminos en el enlace oficial antes de un uso comercial.
- El repositorio es un derivado comunitario con 0 descargas y 0 likes en el momento de la captura; no existe respaldo oficial de NVIDIA sobre estas cuantizaciones.
- Requiere una compilacion de llama.cpp con soporte Dory 2.0: las versiones estandar pueden no cargar el modelo. Depender de una rama puede implicar problemas de mantenimiento.
- No se documentan ventanas de contexto nativas; usar `--ctx-size 16384` como en el ejemplo debe comprobarse experimentalmente.
- El tamanos de contexto y la calidad de la cuantizacion Q4_K_M solo han pasado una prueba de humo (`smoke-tested`), sin evaluacion exhaustiva publicada.

## Enlaces

- Modelo GGUF: https://huggingface.co/javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-abliterated-GGUF
- Modelo BF16 base: https://huggingface.co/javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated
- Modelo original de NVIDIA citado: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- PR de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32766
- Rama de llama.cpp usada para la conversion: https://github.com/shan18/llama.cpp (rama `nemotron-academia`, commit `c7a2009584dce855eb7dece379010e89f1ceb521`)
