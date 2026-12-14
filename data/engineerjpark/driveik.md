# engineerJPark/DriveIK

## Resumen

DriveIK es un modelo vision-language-action (VLA) para conduccion autonoma end-to-end desarrollado por Junsung Park y Hyunjung Shim en el KAIST (Kim Jaechul Graduate School of AI), presentado en NeurIPS 2026. Se construye sobre Qwen2.5-0.5B-Instruct en un diseno tipo LLaVA y resuelve un problema concreto de los planificadores VLA: el sesgo hacia el estado del ego y el comando de conduccion en lugar de la escena visual. Para ello, el LLM predice el estado visual futuro de la escena y una red de cinematica inversa (IK) decodifica la trayectoria unicamente a partir de los estados visuales actual y predicho.

El modelo procesa las tres camaras frontales del benchmark NAVSIM (CAM_L0, CAM_F0, CAM_R0), codificadas con un DINOv3 ViT-S/16 congelado, y produce 8 waypoints (4 segundos a intervalos de 0,5 s) mediante una cabeza de difusion condicional con cross-attention. Se publican dos checkpoints: uno entrenado con SFT (world model + IK) y otro refinado con GRPO y recompensas PDM inline (RFT).

Es relevante porque demuestra que un LLM pequeno (0,5B parametros) con un anclaje visual explicito puede alcanzar 92,2 PDMS en NAVSIM-v1 y 90,6 EPDMS en NAVSIM-v2, sin LiDAR ni codificador BEV. Los checkpoints son de investigacion y estan pensados para evaluacion en benchmark, no para controlar un vehiculo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA tipo LLaVA: LLM Qwen2.5-0.5B-Instruct + encoder visual DINOv3 ViT-S/16 congelado + proyector lineal + cabeza IK de difusion condicional |
| Parametros totales | no disponible (el LLM base tiene 0,5B; el repo pesa ~2 GB en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 (DINOv3 y datos NAVSIM/nuPlan bajo sus propias licencias) |
| Formato de pesos | safetensors (`model.safetensors`, fp32, ~2 GB) |

## Arquitectura y entrenamiento

El modelo sigue un esquema LLaVA: el LLM Qwen2.5-0.5B-Instruct (24 capas, hidden size 896) recibe como prompt texto con el estado del ego, el historial de trayectoria de 2 s, el objetivo de mision y la accion previa. Las tres camaras frontales se redimensionan a 288x160 y se codifican con DINOv3 ViT-S/16 congelado, generando 180 tokens de patch por camara (540 tokens de 384 dimensiones por fotograma) que un proyector lineal mapea al ancho del LLM. No se usa LiDAR ni encoder BEV.

La innovacion central es el anclaje en cinematica inversa: el LLM regresa los 540 tokens visuales del fotograma 4 s en el futuro, y una red IK (cabeza de difusion condicional con cross-attention y 50 pasos de muestreo) decodifica 8 waypoints a partir exclusivamente de los estados visuales actual y predicho, sin poder recurrir al estado del ego ni al texto. El entrenamiento se realiza en dos etapas: SFT durante 30 epocas sobre NAVSIM navtrain (world model + IK) y refinamiento con GRPO durante 10 epocas usando recompensas PDM inline (RFT), partiendo del checkpoint SFT. La evaluacion se hace sobre navtest.

## Capacidades

- Prediccion de trayectorias de conduccion end-to-end (8 waypoints a 0,5 s, horizonte de 4 s) a partir de tres camaras frontales.
- Prediccion del estado visual futuro de la escena (world model) como paso intermedio del razonamiento.
- Decodificacion de trayectoria por cinematica inversa condicionada solo en representaciones visuales.
- Procesamiento de estado del ego, historial de trayectoria, objetivo de mision y accion previa como entrada textual.
- Refinamiento por aprendizaje por refuerzo con recompensas de planificacion (PDM) integradas inline.
- Capacidades multilingues: limitadas al ingles (idioma declarado: en).
- No soporta tool calling, function calling ni razonamiento multi-paso generico; es un modelo especializado en conduccion.

## Casos de uso

- Evaluacion en benchmark NAVSIM: los checkpoints estan disenados para reproducir los resultados del paper (92,2 PDMS en NAVSIM-v1, 90,6 EPDMS en NAVSIM-v2) sobre navtest, sirviendo como linea base para comparar planificadores VLA.
- Investigacion en planificacion anclada visualmente: permite estudiar como el anclaje en cinematica inversa elimina el atajo del estado del ego, comparando el checkpoint SFT con el RFT para aislar el efecto del RL.
- Ablaciones de world modeling: al predecir explicitamente el estado visual futuro, se puede analizar la contribucion de la prediccion visual a la calidad de la trayectoria desactivando o variando la cabeza IK.
- Desarrollo de cabezas de decodificacion alternativas: la separacion entre LLM y red IK facilita sustituir la cabeza de difusion por otros decodificadores y medir el impacto en PDMS.
- Estudio de recompensas PDM en RL: el pipeline GRPO con recompensas inline sirve de plantilla para experimentar con funciones de recompensa de conduccion.
- Prototipado de pipelines VLA con LLMs pequenos: demuestra que un modelo de 0,5B con anclaje visual puede competir en NAVSIM, util para explorar arquitecturas de bajo coste computacional.
- Analisis de robustez ante configuraciones de camara: aunque no esta validado fuera de NAVSIM, el codigo permite experimentar con variaciones de layout de sensores en entornos de investigacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (entrenamiento en NAVSIM navtrain, evaluacion en navtest):

| Checkpoint | Etapa | Epocas | NAVSIM-v1 PDMS | NAVSIM-v2 EPDMS |
|---|---|---|---|---|
| DriveIK_NAVSIM_sft | World model + IK (SFT) | 30 | 90,3 | 89,3 |
| DriveIK_NAVSIM_rft | GRPO con recompensas PDM inline (RFT) | 10 | 92,2 | 90,6 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparativas numericas con otros planificadores.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan ~2 GB en fp32; con activaciones y el encoder DINOv3 ViT-S/16 congelado, se estima un consumo moderado (no disponible cifra exacta publicada).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabe en GPUs consumer modernas con suficiente VRAM para el encoder visual y el proceso de difusion de 50 pasos.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del LLM (0,5B) y del encoder (ViT-S/16), aunque no se confirma en la model card.
- Opciones de despliegue: requiere el codigo propio de DriveIK (clonar el repositorio y cargar los checkpoints en `checkpoints/`); no es compatible con `transformers.AutoModel`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La cabeza IK realiza 50 pasos de muestreo de difusion por trayectoria, lo que anade coste frente a una decodificacion directa.
- El encoder DINOv3 es un modelo con acceso restringido: hay que aceptar su licencia y autenticarse con `huggingface-cli login`; el codigo lo descarga en el primer uso.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos numericos de modelos comparables de la misma categoria (VLA para conduccion end-to-end evaluados en NAVSIM). La model card no incluye tabla comparativa con alternativas.

| Modelo | Parametros | Contexto | PDMS NAVSIM-v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DriveIK (RFT) | LLM 0,5B + encoder ViT-S/16 | no disponible | 92,2 | Apache 2.0 | Hugging Face + GitHub |
| Alternativas VLA de conduccion | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con logs de conduccion de NAVSIM (OpenScene / nuPlan) y tres camaras frontales; otras configuraciones de camara, layouts de sensores o regiones no estan probados.
- Checkpoints de investigacion para evaluacion en benchmark: no estan destinados a controlar un vehiculo real.
- Riesgo de alucinacion en la prediccion del estado visual futuro, que puede propagarse a la trayectoria decodificada por la red IK.
- Requiere usar el codigo propio del repositorio y el launcher de la etapa correspondiente; un launcher incorrecto (distinta anchura de features del ego o precision) produce trayectorias mucho peores.
- El encoder DINOv3 no se incluye en el repo y esta sujeto a su propia licencia con acceso restringido.
- Los datos NAVSIM / nuPlan estan sujetos a sus propios terminos de uso.
- Idioma limitado al ingles.
- Sesgos conocidos: no documentados en la informacion disponible.
- No compatible con la carga estandar de `transformers.AutoModel`; la integracion en produccion requiere adaptar el codigo de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/engineerJPark/DriveIK
- Pagina del proyecto: https://engineerjpark.github.io/NeurIPS-2026-DriveIK/
- Paper (arXiv): https://arxiv.org/abs/2605.21061
- Codigo (GitHub): https://github.com/engineerJPark/DriveIK
- Encoder DINOv3 ViT-S/16: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
