# gatilin/Kinesis-JEPA-v2

## Resumen

Kinesis-JEPA v2 es un modelo del mundo latente visuomotor de 5,93 millones de parametros desarrollado por el usuario gatilin, que actua como nucleo de percepcion y prediccion del proyecto Kinesis, un agente robotico de doble canal en tiempo real. El modelo toma como entrada dos vistas espaciales-semanticas generadas con DINOv2 (896 dimensiones: 448 de vista externa y 448 de vista de muneca), propiocepcion de un Franka Panda (9 dimensiones) y embeddings de texto de BERT con fundamento en lenguaje (768 dimensiones) para producir representaciones latentes de 256 dimensiones, objetivos condicionados por lenguaje y trozos de accion de 16 pasos.

La relevancia de este modelo reside en su enfoque de arquitectura JEPA (Joint Embedding Predictive Architecture) aplicada a robotica: en lugar de predecir pixeles, predice representaciones latentes futuras, lo que permite razonamiento a largo plazo en tareas de manipulacion con un coste computacional muy bajo. La version publicada se presenta como un modelo de produccion robusto, entrenado con randomizacion de dominio, que mantiene el 37,5 % de exito en LIBERO con vision pura bajo corrupciones simultaneas de camara (20 % de apagado), ruido gaussiano y oclusion aleatoria, sin caida respecto a RGB limpio.

El checkpoint publicado ocupa 0,1 GB en el repositorio y esta disponible en formato PyTorch y safetensors bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA visuomotor latente (encoder dual-view DINOv2 + predictor de rollout factorizado temporalmente 4x4 BPTT + actor de chunks de intencion de 16 pasos) |
| Parametros totales | 5.935.394 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica en el sentido de LLM; rollout latente de 16 pasos temporales; dimension latente 256 |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en F32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (usa embeddings de BERT para instrucciones de texto en ingles presumiblemente, no especificado) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) y safetensors (.safetensors, F32) |

## Arquitectura y entrenamiento

Kinesis-JEPA v2 es un modelo del mundo latente que combina varias piezas: un encoder objetivo con actualizacion EMA (media movil exponencial) para evitar el colapso dimensional, una guarda de varianza-covarianza VICReg de rango completo, y un predictor de rollout con factorizacion temporal 4x4 mediante BPTT (backpropagation through time) con un residuo de dinamica de un paso. Las entradas son representaciones precomputadas de DINOv2 para dos vistas (externa y de muneca, 448 dimensiones cada una), propiocepcion del brazo Franka Panda (9 dimensiones) y embeddings de texto de BERT (768 dimensiones). El encoder produce un latente de 256 dimensiones.

La innovacion principal es la alineacion tangente centrada sin plantillas (ZT-CTA), que sintetiza objetivos latentes condicionados por lenguaje mediante z_goal = z_t + m_hat, sin necesidad de coordenadas 3D privilegiadas, logrando un 58,3 % de precision en la inversion de verbos antonimos no vistos. El actor predice chunks de accion de 16 pasos con chunking de intencion libre de confusion causal, y se apoya en "latent coasting" activado por sorpresa para mantener el control bajo corrupcion visual. El entrenamiento incluye randomizacion de dominio y un esquema de ablacion controlado de cuatro modelos (M0 a M3) documentado en la model card. No se especifica el numero total de tokens o frames de entrenamiento para esta version, aunque la model card de la version v3 menciona 78.893 frames para el modelo sucesor.

## Capacidades

- Prediccion de dinamica latente visuomotora a 16 pasos temporales: cos(t+16) = 0,9758 y error relativo L2 de 0,1213.
- Sintesis de objetivos latentes condicionados por instrucciones de texto en lenguaje natural (ZT-CTA), con inversion de verbos antonimos no vistos del 58,3 %.
- Deteccion de eventos anomalos mediante sorpresa latente: ROC-AUC de 0,9976 en teleport y 0,9952 en grasp slip.
- Generacion de chunks de accion de 16 pasos y 7 dimensiones para manipulacion robotica.
- Control en lazo cerrado con vision pura, manteniendo 37,5 % (3/8) de exito en LIBERO bajo 20 % de apagado de camara, ruido gaussiano (sigma=18) y oclusion aleatoria.
- Mecanismo de "latent coasting" activado por sorpresa que reduce la sorpresa visual media en un 46,2 % (de 0,5110 a 0,2748) bajo corrupcion.
- Integracion de propiocepcion del robot (Franka Panda, 9 grados de libertad).
- Inferencia rapida: 4,06 ms (246,3 Hz) en Apple M3 Max con MPS, 8,87 ms (112,7 Hz) con el wrapper diagnostico completo.

## Casos de uso

- Manipulacion robotica en entorno de laboratorio: el modelo genera chunks de accion de 16 pasos a partir de vision y propriocepcion, adecuado para tareas de pick-and-place en Franka Panda, con latencias de 4 ms que permiten control en lazo cerrado a alta frecuencia.
- Control robusto ante fallos de sensores: la capacidad de mantener el 37,5 % de exito en LIBERO con vision pura bajo apagado de camara y ruido permite desplegar el modelo en robots donde las camaras pueden fallar o degradarse, usando latent coasting para mantener la trayectoria.
- Deteccion de fallos en agarre y deslizamiento: la sorpresa latente con ROC-AUC de 0,9952 en grasp slip permite monitorizar la ejecucion y activar recuperacion o reagarre cuando la tarea se desvia, sin necesidad de sensores de fuerza.
- Filtrado de instrucciones en lenguaje natural: mediante ZT-CTA se pueden generar objetivos latentes a partir de instrucciones de texto, lo que permite interfaces de control por voz o texto en robots de servicio, aunque con precision limitada (58,3 %) en cambios de verbo.
- Planificacion de trayectorias a corto plazo: el predictor de rollout latente a 16 pasos sirve para evaluar mentalmente trayectorias candidatas antes de ejecutarlas, util en tareas con obstaculos o cambios de objetivo.
- Prototipado rapido de agentes visuomotores en simulacion MuJoCo/LIBERO: el modelo es ligero (5,93 M) y se ejecuta en CPU o MPS, lo que facilita iteracion rapida en investigacion academica con presupuesto limitado.
- Integracion en pipelines de investigacion de modelos del mundo: la familia Kinesis (v2, v3, v3.1, v3.2) permite comparar ablaciones y usar v2 como baseline de 5,93 M frente a versiones mayores.

## Benchmarks y rendimiento

Ablacion controlada de cuatro modelos (M0 a M3) reportada en la model card:

| Modelo | Parametros | cos(t+16) | rel_L2(t+16) | EffRank (ID / OOD) | Val Action MAE | Surprise AUC (Slip) | Unseen Verb Rev | LIBERO SR (Clean / Corrupted) |
|---|---|---|---|---|---|---|---|---|
| M0 Online Linear | 0,36M | 0,5625 | 1,5841 | 24,60 | 0,1243 | 0,7517 (0,5069) | 0,0 % | 0,0 % (0/8) / — |
| M1 Roll-JEPA (h=4x4, sin EMA) | 2,84M | 0,9561 | 0,2698 | 4,48 / 7,67 | 0,0966 | 0,9756 (0,9907) | 0,0 % | 12,5 % (1/8) / — |
| M2 OpenSolved-JEPA (ZT-CTA) | 4,53M | 0,8837 | 0,4561 | 7,01 / 7,29 | 0,1050 | 0,9601 (0,9213) | 16,7 % | 0,0 % (0/8) / — |
| M3 Kinesis-JEPA v2 (ablacion limpia) | 5,93M | 0,9751 | 0,1692 | 19,87 / 20,52 | 0,0994 | 0,9224 (0,8447) | 50,0 % | 25,0 % (2/8) / — |
| M3 Kinesis-JEPA v2 (produccion robusta) | 5,93M | 0,9758 | 0,1213 | 24,95 / 25,25 | 0,0750 | 0,9976 (0,9952) | 58,3 % | 37,5 % (3/8) / 37,5 % (3/8) (0,0 pp drop) |

Metricas adicionales de la model card: velocidad de inferencia de 4,06 ms (246,3 Hz) en Apple M3 Max MPS y 8,87 ms (112,7 Hz) con el wrapper completo de diagnostico. La sorpresa visual media bajo 20 % de apagado, ruido y oclusion cae un 46,2 % (0,5110 a 0,2748) con latent coasting activo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,5 GB en FP32 para el modelo de 5,93 M de parametros, mas el almacenamiento de los embeddings precomputados DINOv2 y BERT si no se cachean.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En Apple M3 Max MPS alcanza 246,3 Hz. No se publican mediciones en NVIDIA A100, H100 o RTX 4090, por lo que no hay datos de rendimiento en esas plataformas.
- Cabe en cualquier GPU de consumo (incluso integradas) y en CPU, dado que el checkpoint pesa 0,1 GB.
- Opciones de despliegue: PyTorch nativo (via el repositorio Kinesis en GitHub), carga directa con huggingface_hub y safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 4,06 ms (246,3 Hz) en M3 Max MPS para inferencia base; 8,87 ms (112,7 Hz) con wrapper diagnostico completo de doble canal.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension latente | Contexto/rollout | Rendimiento LIBERO SR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kinesis-JEPA v2 | 5,93M | 256 | 16 pasos | 37,5 % (3/8) pura vision, robusta | Apache 2.0 | Hugging Face |
| Kinesis-JEPA v3 | 11,76M | 384 | no disponible | no disponible en la card | Apache 2.0 (presumible) | Hugging Face |
| Kinesis-JEPA v3.1 | 12,52M | 384 | 4 ticks | no disponible en la card | Apache 2.0 (presumible) | Hugging Face |
| Kinesis-JEPA v3.2 | 0,33M (cabeza de control sobre v3.1) | 384 | no disponible | 16,7 % MPC emparejado en LIBERO | Apache 2.0 (presumible) | Hugging Face |

No se dispone en la informacion proporcionada de modelos competitivos externos de la misma categoria (world models visuomotores ligeros) con los que comparar directamente. Las versiones v3 y superiores de la misma familia son alternativas directas con mayor capacidad, pero sus metricas no estan documentadas en el material disponible.

## Limitaciones y advertencias

- El porcentaje de exito en LIBERO es del 37,5 % (3/8) con vision pura, lo que indica que la tarea no esta resuelta en general y el modelo debe combinarse con politicas o controladores adicionales en produccion.
- La inversion de verbos antonimos no vistos alcanza solo el 58,3 %, de modo que las instrucciones de lenguaje pueden interpretarse de forma incorrecta en una parte significativa de los casos.
- Depende de embeddings precomputados de DINOv2 (896-D) y BERT (768-D); cualquier integracion real debe replicar ese pipeline de extraccion y mantener coherencia de versiones.
- Las metricas se reportan sobre LIBERO y MuJoCo; no hay validacion publicada en robots reales para esta version v2 (la version v3 es la que menciona dominios reales).
- No se documentan sesgos ni limitaciones idiomaticas; los embeddings de texto son de BERT en ingles presumiblemente, pero no se especifica.
- La licencia Apache 2.0 permite uso comercial con atribucion, pero el modelo depende del codigo de Kinesis en GitHub cuya licencia no se detalla en la info proporcionada.
- La model card no especifica el numero de frames ni la composicion del dataset de entrenamiento para v2, lo que limita la reproducibilidad completa del entrenamiento.
- El checkpoint tiene muy pocas descargas (39) y ningun "like", por lo que la validacion independiente por la comunidad es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/Kinesis-JEPA-v2
- Repositorio Kinesis en GitHub: https://github.com/isLinXu/Kinesis
- Pagina del proyecto Kinesis: https://islinxu.github.io/Kinesis/
- Diagrama de arquitectura: https://islinxu.github.io/Kinesis/assets/system_architecture.png
- Kinesis-JEPA v3: https://huggingface.co/gatilin/Kinesis-JEPA-v3
- Kinesis-JEPA v3.1: https://huggingface.co/gatilin/Kinesis-JEPA-v3.1
- Kinesis-JEPA v3.2: https://huggingface.co/gatilin/Kinesis-JEPA-v3.2
