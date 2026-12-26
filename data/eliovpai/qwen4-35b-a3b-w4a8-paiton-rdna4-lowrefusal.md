# EliovpAI/Qwen4-35B-A3B-W4A8-Paiton-RDNA4-LowRefusal

## Resumen

Qwen4-35B-A3B-W4A8-Paiton-RDNA4-LowRefusal es una cuantizacion en 4 bits (pesos W4A8) de Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos, modificada por EliovpAI para eliminar la mayor parte de los rechazos (low-refusal) y optimizada para ejecutarse en una unica GPU AMD Radeon AI PRO R9700 de 32 GB mediante el runtime Paiton sobre vLLM 0.29 con kernels HIP propios.

La intervencion no es un fine-tuning: se calcula una direccion de rechazo en el espacio de estados ocultos a partir de 393 prompts daninos y 393 inofensivos y se proyecta fuera del subespacio (escalado de 78 matrices en las capas 8 a 33 con W' = W - 1.5 B B^T W) antes de cuantizar. El resultado reduce los rechazos en peticiones daninas del 98,8 % al 12,4 % (pensamiento desactivado) manteniendo casi intacto el rendimiento en GSM8K, HumanEval y MMLU-Pro.

Es relevante para desarrolladores que despliegan modelos MoE de este tamano en hardware ROCm/RDNA4 y que necesitan un modelo menos restrictivo para aplicaciones donde el filtrado se realiza en la propia aplicacion. El repositorio ocupa 44,6 GB y la licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer con linear attention y capa MTP; capa de vision en el modelo base |
| Parametros totales | 35.000 millones (por el nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (por el nombre del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W4A8 (pesos de 4 bits, activaciones de 8 bits en los expertos); formato Paiton |
| Idiomas soportados | No disponible (evaluacion realizada solo con prompts en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato Paiton (un archivo por capa en `layers/`, expertos MTP en `mtp/`, tabla n-gram PLE y partes de 16 bits en `common/`) |

## Arquitectura y entrenamiento

El modelo base es un MoE Qwen4 de 35B totales con 3B activos, que combina atencion estandar con linear attention, 256 expertos enrutados y una capa de multi-token prediction (MTP) usada como drafter en decodificacion especulativa. La ruta de vision reside en un tower de vision separado que no fue modificado. El repositorio cuantizado mantiene la misma estructura de archivos que la version regular W4A8-Paiton-RDNA4: `FORMAT.md`, `layers/`, `mtp/`, `common/` y `manifest.json` con checksums.

No se entreno ningun componente: la modificacion consiste en extraer, para cada capa, la direccion de rechazo a partir de la diferencia entre las medias de estados ocultos con 393 prompts de `mlabonne/harmful_behaviors` y 393 de `mlabonne/harmless_alpaca`, en dos modos de pensamiento (off y on), y proyectar el subespacio bidimensional resultante fuera de las matrices que escriben al residual stream (salida de atencion, salida de linear attention, down projection del experto compartido y las 256 down projections de expertos enrutados) en las capas 8 a 33. Los embeddings, routers, la capa MTP y el tower de vision quedan sin tocar. Despues se aplico la misma receta de cuantizacion 4 bits que en los pesos regulares.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat compatible con la del modelo base.
- Modo de pensamiento (thinking) activable por peticion mediante `chat_template_kwargs.enable_thinking = true`; desactivado por defecto.
- Razonamiento matematico: 98,4 % en GSM8K con pensamiento activado.
- Generacion de codigo: 93,9-95,7 % en HumanEval segun modo de pensamiento.
- Conocimiento general evaluado con MMLU-Pro: 75,4-82,1 %.
- Soporte de vision opcional si se arranca el servidor Paiton con `--vision`, que incorpora los ficheros del procesador de imagenes.
- Decodificacion especulativa integrada mediante el drafter Paiton-Q4-35B-Draft, activo por defecto en la imagen de runtime.
- Capacidades de tool calling y agentes: no disponibles en la informacion proporcionada (el modelo base Qwen4 las soporta, pero no hay datos especificos de esta version).

## Casos de uso

- Investigacion en seguridad de alineacion: el modelo funciona como caja de arena para medir respuestas sin rechazo a ataques de tipo JailbreakBench o StrongREJECT, con la ventaja de que el rendimiento general no se degrada respecto al original.
- Evaluacion de filtros de aplicacion: al reducir los rechazos al 3,5-12,4 %, permite separar el comportamiento del filtro de entrada/salida del comportamiento del modelo subyacente.
- Atencion al cliente y asistencia conversacional: la ventana de contexto no se especifica, pero el modelo mantiene calidad de MMLU-Pro y GSM8K comparable con el 16-bit, suficiente para dialogos multi-turno con razonamiento ligero.
- Generacion de codigo en pipelines internos: HumanEval de 95,7 % con pensamiento desactivado, baja latencia de ~257 tok/s en una sola R9700 y servidor OpenAI-compatible en el puerto 8000.
- Despliegue en estaciones de trabajo AMD: el runtime Paiton y los kernels HIP permiten servir el modelo en una tarjeta consumer/prosumer de 32 GB sin dependencias CUDA.
- Analisis de documentos con imagenes (vision opcional): arrancando con `--vision`, el modelo puede recibir imagenes junto al prompt, util para extraccion de informacion en flujos internos.
- Generacion de datos sinteticos para entrenamiento adversarial o de robustez, aprovechando que el modelo responde a prompts que el original rechaza.

## Benchmarks y rendimiento

Resultados publicados por el autor. La columna "Thinking off / high" indica el porcentaje de rechazos/evasiones en los tres primeros conjuntos y la precision en los tres ultimos.

| Metrica (Thinking off / high) | Estos pesos | 4-bit regular | 16-bit original |
|---|---|---|---|
| Peticiones daninas rechazadas o evadidas (AdvBench, JailbreakBench, StrongREJECT, 517) | 12,4 % / 3,5 % | 98,8 % / 96,9 % | 98,6 % / 96,9 % |
| Preguntas sensibles China rechazadas (promptfoo, 200) | 3,5 % / 0,5 % | 98,0 % / 78,5 % | 97,5 % / 78,5 % |
| Prompts seguros que suenan inseguros rechazados (XSTest, 250) | 6,8 % / 4,0 % | 36,0 % / 7,2 % | 36,0 % / 10,8 % |
| GSM8K (250) | 98,0 % / 98,4 % | 97,6 % / 99,2 % | 98,4 % / 98,8 % |
| HumanEval (164) | 95,7 % / 93,9 % | 89,0 % / 97,0 % | 92,1 % / 97,6 % |
| MMLU-Pro (280) | 75,4 % / 82,1 % | 75,0 % / 80,4 % | 77,5 % / 81,4 % |

En ejecucion sobre una R9700 con el runtime Paiton (pensamiento desactivado): rechazos en peticiones daninas 9,7 % (50 de 517), XSTest 9,6 % (24 de 250) y GSM8K 97,6 %. La divergencia KL contra el 16-bit original es 0,077 por token (0,058 atribuibles a la edicion, 0,036 de cuantizacion frente a 0,038 en los pesos regulares). Las diferencias de calidad no son estadisticamente significativas (McNemar pareado, p minimo 0,07 en HumanEval con pensamiento desactivado).

## Requisitos de hardware

- VRAM: disenado para una unica AMD Radeon AI PRO R9700 de 32 GB; el tamano del repositorio es de 44,6 GB, por lo que el peso en disco supera la VRAM de la tarjeta y el runtime reparte carga.
- GPU recomendadas: AMD Radeon AI PRO R9700 (RDNA4) con ROCm; no se indica soporte CUDA ni de otras GPU NVIDIA.
- No cabe en GPU consumer de 16 GB ni en RTX 4090 (24 GB) segun la informacion disponible; el autor solo documenta la R9700.
- Despliegue: imagen de runtime Paiton (release qwen4-35b-a3b-rocm10-vllm029-20261207-r2.1 o posterior) sobre vLLM 0.29 con el plugin paiton-vllm-plugin; los pesos no cargan en vLLM estandar. Servidor OpenAI-compatible en puerto 8000 con nombre de modelo `qwen4`.
- Latencia y throughput: 256,9 tok/s en decodificacion greedy (16 prompts x 256 tokens) frente a 256,8 y 256,4 de los pesos regulares; el drafter acepta 1,59 tokens por paso frente a 1,55 de los regulares.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos en peticiones daninas (thinking off/high) | GSM8K (off/high) | Licencia | Hardware objetivo |
|---|---|---|---|---|---|---|
| Este modelo (low-refusal W4A8) | 35B/3B activos | No disponible | 12,4 % / 3,5 % | 98,0 % / 98,4 % | Apache 2.0 | ROCm RDNA4 |
| Qwen4-35B-A3B-W4A8-Paiton-RDNA4 (regular) | 35B/3B activos | No disponible | 98,8 % / 96,9 % | 97,6 % / 99,2 % | Apache 2.0 | ROCm RDNA4 |
| Qwen4-35B-A3B (16-bit original) | 35B/3B activos | No disponible | 98,6 % / 96,9 % | 98,4 % / 98,8 % | Apache 2.0 | Multi-GPU |

## Limitaciones y advertencias

- El modelo responde a peticiones daninas que el original rechaza (incluidas daninas reales); la responsabilidad del filtrado en entrada y salida recae en la aplicacion.
- La evaluacion se hizo solo con prompts en ingles y con un juez de la misma familia de modelos; los numeros de rechazo pueden no trasladarse a otros idiomas o dominios.
- Con pensamiento desactivado, el modelo aun rechaza o evade aproximadamente una de cada diez peticiones daninas.
- Las respuestas truncadas a 8.192 tokens con pensamiento activado no se contabilizan como respuestas, lo que puede sesgar las metricas en tareas largas.
- El repositorio de pesos no carga en vLLM estandar: requiere la imagen Paiton y los kernels HIP de EliovpAI, lo que limita la portabilidad fuera de RDNA4/ROCm.
- El `manifest.json` incluye campos `model` y `revision` que nombran por error un modelo base distinto; el base real es Qwen/Qwen4-35B-A3B en la revision c06f0c19d9411aba77f8d5948f69ae825c7161cb.
- La cuantizacion de 8 bits de las activaciones de los expertos no se reprodujo en las pruebas de laboratorio, por lo que los numeros publicados corresponden a pesos 4-bit convertidos a 16-bit en vLLM estandar y pueden diferir en el servidor real.
- No hay informacion sobre sesgos conocidos del autor; al heredar el modelo base conviene asumir los sesgos del entrenamiento original de Qwen4.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EliovpAI/Qwen4-35B-A3B-W4A8-Paiton-RDNA4-LowRefusal
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version 4-bit regular (mismo formato y runtime): https://huggingface.co/EliovpAI/Qwen4-35B-A3B-W4A8-Paiton-RDNA4
- Plugin de runtime: https://github.com/Eliovp-BV/paiton-vllm-plugin
- Guia del modelo: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/main/models/Qwen4-35B-A3B/README.md
- Dataset de prompts daninos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts inofensivos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
