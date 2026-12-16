# 336labs/Qwen3.5-4B-TurboRUA-RL

## Resumen

Qwen3.5-4B-TurboRUA-RL es un modelo de lenguaje y vision (VLM) de 4.539 millones de parametros desarrollado por 336labs, presentado como el checkpoint final del proyecto TurboRUA. Se trata de un agente robotico "tool-free": controla un brazo robotico directamente a partir de imagenes de camara, sin pila de percepcion externa ni primitivas de movimiento. En cada turno lee el estado del robot y dos imagenes (vista de agente y vista de muneca), razona y emite una unica accion en formato JSON.

El modelo parte de Qwen/Qwen3.5-4B, pasa por un SFT sobre el dataset TurboRUA-Data y se somete despues a RL online en el simulador LIBERO. Su relevancia actual reside en que iguala el rendimiento de agentes de 27B (PEAR, 74,4% en LIBERO) con un modelo 6,7 veces menor, a 8,62 s por accion en una RTX 5090 frente a 31,02 s del 27B, y con solo 344 horas-GPU A100 de entrenamiento (8 h de SFT y 35 h de RL en un nodo de 8xA100).

La ficha describe el checkpoint RL (step global 85), distribuido en formato safetensors bajo licencia Apache 2.0, con pesos de vision y parametros `A_log` en FP32 y el resto en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3.5), con modulo de vision y parametros `A_log` (posible atencion lineal/hibrida; no detallado en la informacion disponible) |
| Parametros totales | 4.539.265.536 (~4,54B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16 + FP32 parcial) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`, pipeline `image-text-to-text`) |
| Modelo base | 336labs/Qwen3.5-4B-TurboRUA-SFT (finetune de Qwen/Qwen3.5-4B) |
| Dataset de entrenamiento | 336labs/TurboRUA-Data |
| Tamano del repositorio | 9,8 GB |
| Transformers validado | 5.10.4 |
| Paper | arXiv:2612.21840 |

## Arquitectura y entrenamiento

El modelo es un VLM construido sobre Qwen3.5-4B. Recibe en cada turno el estado del robot en JSON (posicion del brazo en cm, orientacion en rad, apertura de la pinza en cm) junto con dos imagenes etiquetadas `[agentview]` y `[wrist]`, y produce razonamiento seguido de un unico bloque JSON cercado con el cambio de cada magnitud (por ejemplo `{"arm": {"x": 18, "y": -1, "z": -8, "roll": 0.0, "pitch": 0.0, "yaw": 0.0}, "gripper": {"width": 1}}`). La plantilla de chat incluida (`chat_template.jinja`) conserva el razonamiento de todos los turnos previos del asistente en el contexto, tal como en entrenamiento.

El entrenamiento tiene tres fases: partida de Qwen/Qwen3.5-4B, SFT sobre TurboRUA-Data (8 h en 8xA100) hasta el checkpoint `Qwen3.5-4B-TurboRUA-SFT` (epoch 4), y RL online en el simulador LIBERO (35 h) hasta el step global 85 que corresponde a este checkpoint. El coste total es de 344 horas-GPU A100. La exportacion mantiene los pesos de vision y `A_log` en FP32 y el resto en BF16; la model card recomienda conservar esa precision en el backend de inferencia para reproducir las condiciones de los rollouts de entrenamiento. Los pesos MTP y el estado del optimizador no se incluyen, y MTP queda desactivado en la configuracion.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa texto e imagenes en el mismo turno.
- Control de brazo robotico de extremo a extremo: emite acciones directamente en JSON sin herramientas ni primitivas externas.
- Razonamiento multi-turno con memoria del razonamiento previo en el contexto.
- Interpretacion de estado numerico del robot (posicion, orientacion, pinza) junto con dos vistas de camara.
- Salida estructurada estricta: un unico bloque JSON cercado por turno con los deltas de cada magnitud.
- Capacidad de agente: bucle observacion-razonamiento-accion iterativo.
- Multilingue: solo ingles.
- Modo thinking: la model card describe razonamiento explicito por turno (etiquetas think en el formato de conversacion).
- No se documentan tool calling, function calling ni capacidades de audio.

## Casos de uso

- Manipulacion robotica en simulador LIBERO: el modelo ejecuta tareas de Spatial, Object, Goal y Long directamente sobre observaciones de camara, sin pila de percepcion; encaja por su 74,7% de exito en LIBERO con 8,62 s por accion.
- Investigacion en agentes roboticos tool-free: sirve como linea base reproducible (checkpoint RL con receta publica) para comparar metodos de RL online en entornos simulados.
- Evaluacion de robustez ante perturbaciones: sus resultados en LIBERO-Plus (68,9%) y LIBERO-Para (63,3%) lo hacen util para medir generalizacion ante cambios no vistos de objetos y parafraseo.
- Prototipado en hardware consumer: con 4,54B de parametros y 8,62 s por accion en una RTX 5090, permite iterar en un solo equipo sin clúster.
- Generacion de trayectorias sinteticas: el modelo puede usarse para producir episodios etiquetados (estado, imagenes, accion JSON) que alimenten datasets de robotica o entrenamiento por imitacion.
- Despliegue en entornos con latencia acotada: al ser 3,6 veces mas rapido que PEAR (27B), es adecuado para bucles de control donde el tiempo por accion es critico.
- Integracion en pipelines de evaluacion automatica: la salida JSON estricta facilita el parseo y la verificacion programatica de acciones en tests de CI.

## Benchmarks y rendimiento

Resultados publicados en la model card (tasa de exito en %, sin herramientas externas; latencia media por accion en una RTX 5090):

| Modelo | Spatial | Object | Goal | Long | LIBERO | LIBERO-Plus | LIBERO-Para | Latencia (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PEAR (27B) | 85,8 | 97,0 | 61,4 | 53,2 | 74,4 | 63,9 | 60,2 | 31,02 |
| TurboRUA-SFT | 87,6 | 95,2 | 63,2 | 43,0 | 72,3 | 66,4 | 58,3 | 11,79 |
| TurboRUA-RL (este modelo) | 86,0 | 95,4 | 66,0 | 51,2 | 74,7 | 68,9 | 63,3 | 8,62 |

LIBERO usa los 2.000 episodios completos; LIBERO-Plus, un subconjunto de 280 episodios con perturbaciones no vistas; LIBERO-Para, el conjunto de parafraseo de objetos. La evaluacion muestrea con temperatura 1,0 y top-p 0,95.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4,54B de parametros en BF16 el peso ronda los 9 GB, y el repositorio completo ocupa 9,8 GB (incluye tokenizer, processor y plantilla).
- GPU recomendadas: la model card reporta latencia en una RTX 5090 (8,62 s por accion); el entrenamiento se realizo en 8xA100.
- Cabe en GPU consumer: si, segun el dato de la RTX 5090; no se especifican otras tarjetas.
- Opciones de despliegue: Transformers (validado con 5.10.4) mediante `AutoModelForImageTextToText` y `AutoProcessor`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 8,62 s por accion en RTX 5090; throughput no disponible.
- Precision recomendada: mantener modulo de vision y `A_log` en FP32 y el resto en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | LIBERO | LIBERO-Plus | LIBERO-Para | Latencia (s) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| PEAR | 27B | 74,4 | 63,9 | 60,2 | 31,02 | No disponible | No disponible |
| TurboRUA-SFT | ~4,54B | 72,3 | 66,4 | 58,3 | 11,79 | Apache 2.0 | Hugging Face |
| TurboRUA-RL | ~4,54B | 74,7 | 68,9 | 63,3 | 8,62 | Apache 2.0 | Hugging Face |

PEAR es el unico comparador con datos en la informacion disponible; no se dispone de otros agentes roboticos comparables con cifras publicadas en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo solo se ha evaluado en el simulador LIBERO, no en robots fisicos.
- Riesgo de alucinacion: no cuantificado; al emitir acciones JSON, una salida mal formada o fuera de rango puede romper el bucle de control.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos de Qwen3.5-4B como modelo base.
- Caveats de produccion: hay que conservar vision y `A_log` en FP32 para replicar la precision de entrenamiento; MTP esta desactivado y no se incluyen pesos MTP ni estado del optimizador; el modelo depende de la plantilla de chat incluida para mantener el razonamiento previo en contexto; la evaluacion usa temperatura 1,0 y top-p 0,95; no se documentan cuantizaciones ni soporte en backends distintos de Transformers.
- El checkpoint corresponde al step global 85 de RL; no se documenta el numero total de pasos ni la curva de entrenamiento en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/336labs/Qwen3.5-4B-TurboRUA-RL
- Modelo base SFT: https://huggingface.co/336labs/Qwen3.5-4B-TurboRUA-SFT
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/336labs/TurboRUA-Data
- Coleccion TurboRUA: https://huggingface.co/collections/336labs/turborua
- Repositorio GitHub: https://github.com/Littleor/TurboRUA
- Pagina del proyecto: https://littleor.github.io/TurboRUA/
- Paper (arXiv): https://arxiv.org/abs/2612.21840
