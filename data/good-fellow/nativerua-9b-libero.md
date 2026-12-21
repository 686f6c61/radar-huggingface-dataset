# Good-Fellow/NativeRUA-9B-Libero

## Resumen

NativeRUA-9B-Libero es un checkpoint de manipulacion robotica de un solo brazo desarrollado por Good-Fellow, derivado mediante post-entrenamiento de NativeRUA-9B-CPT (construido sobre Qwen3.5-9B). El modelo aborda el problema de controlar robots manipuladores directamente desde observaciones visuales RGB, funcionando como un "robot-use agent" que genera acciones a partir de imagenes de camara calibradas de 256x256 sin usar profundidad ni etiquetas de habilidades. Se entrena exclusivamente con datos del benchmark estandar LIBERO y se evalua de forma zero-shot en LIBERO-PRO y LIBERO-Plus.

Su relevancia actual radica en que demuestra que un modelo de 9B parametros con contexto de 32k puede superar a alternativas especializadas mas grandes (como PEAR de 27B) en tareas de manipulacion con perturbaciones, manteniendo inferencia sub-segundo por llamada en una unica RTX 5090. El checkpoint emplea un ViT congelado, precision BF16 y un regimen de SFT con rejilla visual seguido de 14 rondas de Step-GRPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en Qwen3.5-9B con ViT congelado |
| Parametros totales | 9.409.813.744 (~9,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (32k) |
| Tipos de cuantizacion | BF16 (nativo); soporte de FP4/FP8 para despliegue segun la model card |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 18,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Good-Fellow/NativeRUA-9B-CPT, a su vez basado en Qwen3.5-9B, y mantiene un codificador visual ViT congelado. La entrada consiste en vistas RGB calibradas de 256x256 procedentes de dos camaras (`agentview` y `wrist`), sin usar mapas de profundidad ni etiquetas de habilidades (`depth=False`, `skills=False`). El post-entrenamiento combina una fase de SFT con rejilla visual (Visual-Grid SFT) y 14 rondas de Step-GRPO, un esquema de optimizacion por refuerzo por pasos. Todo el entrenamiento de este checkpoint se realiza exclusivamente sobre el conjunto estandar LIBERO, sin datos de LIBERO-PRO ni LIBERO-Plus.

La decodificacion recomendada es `temperature=1.0` con `max_model_len=32768`. La model card reporta que, con cuantizacion FP4/FP8, cache de prefijos y decodificacion especulativa, el modelo alcanza 0,75 s por llamada (una mejora de 6,6x frente a los 4,96 s de la linea base en BF16) y 1.009,7 tokens por segundo en una RTX 5090.

## Capacidades

- Generacion de acciones de manipulacion robotica a partir de imagenes RGB de camara.
- Razonamiento visual y control de un solo brazo en tareas de tipo pick-and-place, apilado, apertura de cajones y similares.
- Operacion zero-shot bajo perturbaciones de objeto, posicion, intercambio, semantica y tarea (LIBERO-PRO y LIBERO-Plus).
- Contexto largo de 32k tokens para mantener historial de observaciones y acciones.
- Entrada multimodal imagen-texto (`image-text-to-text`).
- No se documentan capacidades de tool calling, function calling, agentes genericos ni audio en la informacion disponible.

## Casos de uso

- Manipulacion robotica en laboratorio: el modelo sirve como politica de control para brazos manipuladores en entornos tipo mesa con objetos, generando acciones a partir de vistas RGB de 256x256 sin necesidad de sensores de profundidad.
- Evaluacion comparativa de politicas: permite reproducir los resultados de LIBERO, LIBERO-PRO y LIBERO-Plus con el script `eval_libero.sh` del repositorio, util para benchmarking de investigacion.
- Despliegue en estaciones de trabajo con una sola GPU: la inferencia sub-segundo por llamada en RTX 5090 lo hace viable para prototipos de robotica en tiempo casi real.
- Investigacion en zero-shot con perturbaciones: el 74,2% en LIBERO-PRO lo convierte en referencia para estudiar robustez ante cambios de objeto, posicion o semantica.
- Integracion en pipelines de robot-use agent: al exponerse mediante vLLM con una API compatible con OpenAI, puede conectarse a bucles de control externos.
- Generacion de datos sinteticos de trayectorias: el modelo puede usarse para producir rollouts en entornos simulados antes de transferir a hardware real.

## Benchmarks y rendimiento

Evaluado sobre 19.930 episodios oficiales de la serie LIBERO (LIBERO estandar 2.000 episodios, LIBERO-PRO zero-shot 7.930, LIBERO-Plus zero-shot 10.000), con `T=1.0` y `max_model_len=32768`, entrenado solo en LIBERO estandar:

| Metodo | Tamano / Ctx | Spatial | Object | Goal | Long | LIBERO Avg. | Zero-Shot LIBERO-PRO (7,9k) | Zero-Shot LIBERO-Plus (10k) | 3-Bench Avg. |
|---|---|---|---|---|---|---|---|---|---|
| OpenVLA-OFT | 7B | 97,6 | 98,4 | 97,9 | 94,5 | 97,1 | 23,3 | 69,6 | 63,3 |
| pi_0.5 | 3B | 98,8 | 98,2 | 98,0 | 92,4 | 96,9 | 53,3 | 85,7 | 78,6 |
| PEAR | 27B / 256k | 85,8 | 97,0 | 61,4 | 53,2 | 74,4 | 62,1 | 62,2 | 66,2 |
| NativeRUA-9B-Libero | 9B / 32k | 95,4 | 99,2 | 95,8 | 92,6 | 95,8 | 74,2 | 83,3 | 84,4 |

Rendimiento de servicio declarado: 0,75 s por llamada y 1.009,7 tok/s en RTX 5090 con FP4/FP8, cache de prefijos y decodificacion especulativa (6,6x frente a 4,96 s en BF16).

## Requisitos de hardware

- VRAM estimada: el checkpoint en BF16 ocupa aproximadamente 18,8 GB, por lo que requiere al menos 24 GB de VRAM para inferencia en BF16.
- GPU recomendadas: RTX 5090 (referencia declarada por el autor), A100 40/80 GB, H100.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 4090, RTX 5090) en BF16; con cuantizacion FP4/FP8 el margen aumenta.
- Opciones de despliegue: vLLM (script `scripts/serve_vllm.sh` del repositorio oficial), API compatible con OpenAI (`OPENAI_API_KEY=EMPTY`).
- Latencia y throughput: 0,75 s por llamada y 1.009,7 tok/s en RTX 5090 con las optimizaciones indicadas; linea base BF16 a 4,96 s por llamada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | LIBERO Avg. | Zero-Shot PRO | Zero-Shot Plus | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| NativeRUA-9B-Libero | 9B | 32k | 95,8 | 74,2 | 83,3 | Apache 2.0 | Hugging Face |
| OpenVLA-OFT | 7B | no disponible | 97,1 | 23,3 | 69,6 | no disponible | no disponible |
| pi_0.5 | 3B | no disponible | 96,9 | 53,3 | 85,7 | no disponible | no disponible |
| PEAR | 27B | 256k | 74,4 | 62,1 | 62,2 | no disponible | no disponible |

NativeRUA-9B-Libero lidera en la media de tres benchmarks (84,4) y en LIBERO-PRO zero-shot (74,2), mientras que pi_0.5 le supera ligeramente en LIBERO estandar y LIBERO-Plus. PEAR, con 27B y 256k de contexto, queda por detras en las tres metricas.

## Limitaciones y advertencias

- Entrenado exclusivamente en LIBERO estandar; el rendimiento fuera de ese dominio no esta garantizado.
- Requiere entradas RGB calibradas de 256x256 de dos camaras (`agentview` y `wrist`); no usa profundidad ni etiquetas de habilidades.
- Solo se declara soporte de ingles en la model card.
- Riesgo de alucinacion y de acciones invalidas en configuraciones de robot distintas a las del entrenamiento.
- El checkpoint esta especializado en manipulacion de un solo brazo; no se documentan capacidades genericas de texto, codigo o vision fuera de ese contexto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B y sus condiciones deben verificarse por separado.
- El repositorio tiene 64 descargas y 0 likes en el momento de la consulta; se trata de un checkpoint de investigacion reciente, no de un modelo ampliamente validado en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Good-Fellow/NativeRUA-9B-Libero
- Modelo base: https://huggingface.co/Good-Fellow/NativeRUA-9B-CPT
- Dataset: https://huggingface.co/datasets/Good-Fellow/NativeRUA-Dataset
- Coleccion Hugging Face: https://huggingface.co/collections/Good-Fellow/nativerua
- Paper (arXiv): https://arxiv.org/abs/2612.28879
- Project page: https://wzdthu.github.io/NativeRUA/
- GitHub: https://github.com/WZDTHU/NativeRUA
- Licencia: https://github.com/WZDTHU/NativeRUA/blob/main/LICENSE
