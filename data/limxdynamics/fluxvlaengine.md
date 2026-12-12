# limxdynamics/FluxVLAEngine

## Resumen

FluxVLAEngine es una plataforma de ingeniería integrada para aplicaciones de inteligencia corporizada (embodied intelligence), desarrollada por limxdynamics. No se trata de un modelo único, sino de un repositorio que agrupa un zoo de modelos VLA (Vision-Language-Action) junto con herramientas de entrenamiento, evaluación, inferencia y despliegue. El objetivo declarado es reducir el umbral de ingeniería para el desarrollo de investigación en VLA, ofreciendo una base estandarizada que cubre el ciclo completo desde la recogida de datos hasta el despliegue en robots reales.

La plataforma da soporte a familias de modelos consolidadas como OpenVLA, LLaVA-VLA, GR00T, Pi0, Pi0.5 y DreamZero, con tamaños que van desde los 3B hasta los 23B parámetros. Incluye checkpoints preentrenados y ajustados por el propio equipo, con resultados publicados en el benchmark LIBERO. La propuesta de valor se centra en la configuración unificada, las interfaces estandarizadas, el desacoplamiento de módulos y la capacidad de despliegue real.

El repositorio de Hugging Face tiene un tamaño de 1906,7 GB, lo que refleja la acumulación de múltiples checkpoints de gran tamaño. La licencia indicada en la model card es Apache-2.0, aunque el campo de licencia del Hub aparece como no disponible. La fecha de creación es el 26 de marzo de 2026 y la última actualización el 8 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Plataforma VLA multimodal; incluye familias basadas en transformers (OpenVLA, LLaVA-VLA), flow-matching (Pi0/Pi0.5) y difusión/flow (DreamZero); no es una arquitectura única |
| Parametros totales | Variable según modelo: 3B (GR00T, Pi0, Pi0.5), 3B-7B (LLaVA-VLA), 7B (OpenVLA), 23B (DreamZero) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (según badge de la model card); campo del Hub no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

FluxVLAEngine no define una arquitectura monolítica, sino que integra varias familias de modelos VLA bajo una interfaz común. Entre ellas se incluyen arquitecturas basadas en transformers multimodales (OpenVLA, LLaVA-VLA), modelos de flow-matching para generación de trayectorias (Pi0 y Pi0.5) y modelos de difusión/flow para planificación de movimiento (DreamZero). La plataforma permite configurar distintos backbones visuales, LLM, VLM y VLA, y admite la creación de modelos personalizados.

El entrenamiento se realiza mediante pipelines escalables con soporte de DDP y FSDP, ajuste fino con LoRA, evaluación tras entrenamiento y reanudación desde checkpoints. Los checkpoints publicados incluyen ajustes sobre LIBERO-10 y suites mixtas del benchmark LIBERO. Por ejemplo, PI0.5 PaliGemma se entrenó sobre LIBERO-10 con full fine-tuning y batch size 64, alcanzando un 96,0% de media; Cosmos3-Edge se entrenó sobre suites mixtas de LIBERO con batch size 2048, logrando un 94,4%; y GR00T Eagle 3B se entrenó sobre LIBERO-10 con batch size 64, obteniendo un 89,4%. No se especifica el número total de tokens de entrenamiento ni la composición detallada de los datasets más allá de las suites LIBERO.

Entre las innovaciones técnicas destacadas figuran la fusión de operadores acelerada por CUDA, que permite alcanzar 42,8 Hz con GR00T-N1.5 en una RTX 5090, la guía de trayectoria RTC para movimiento suave a más de 40 Hz, y un marco de inferencia remota basado en ZMQ que permite descargar la inferencia a GPU en dispositivos robóticos con recursos limitados.

## Capacidades

- Control de robots en tiempo real: predicción de acciones de alta frecuencia con GR00T y soporte de despliegue en Aloha, Tron2 y UR3.
- Manipulación y trayectorias continuas: modelos Pi0 y Pi0.5 basados en flow-matching para control continuo y tareas de manipulación.
- Planificación de movimiento compleja: DreamZero, de 23B parámetros, orientado a tareas de largo horizonte en LIBERO.
- Grounding visión-lenguaje: LLaVA-VLA para seguimiento de instrucciones y anclaje visual.
- Comparación y ajuste fino: OpenVLA como baseline open source para benchmarking y fine-tuning.
- Entrenamiento distribuido: soporte de DDP y FSDP, LoRA y reanudación desde checkpoint.
- Inferencia remota: framework servidor/cliente con ZMQ para descargar cómputo a GPU.
- Evaluación estandarizada: resultados en LIBERO para tareas espaciales, de objeto, de meta y de largo horizonte.
- Configuración unificada: un único archivo gestiona datos, modelo, entrenamiento, evaluación, inferencia y despliegue.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni modo thinking.

## Casos de uso

- Control de robots manipuladores en tiempo real: GR00T-N1.5 permite predicción de acciones a 42,8 Hz en RTX 5090, adecuado para bucles de control que requieren latencia baja y movimiento continuo.
- Manipulación de objetos con trayectorias suaves: Pi0 y Pi0.5, basados en flow-matching, generan trayectorias continuas para tareas de pick-and-place y ensamblaje donde la suavidad del movimiento es crítica.
- Planificación de tareas de largo horizonte: DreamZero, con 23B parámetros, se orienta a secuencias de acciones complejas en entornos LIBERO, útil para investigación en planificación jerárquica.
- Investigación comparativa de arquitecturas VLA: el zoo integra OpenVLA, LLaVA-VLA, GR00T, Pi0 y DreamZero bajo una interfaz común, lo que facilita la comparación controlada de arquitecturas con el mismo pipeline de evaluación.
- Despliegue en robots con recursos limitados: el marco de inferencia remota basado en ZMQ permite ejecutar el modelo en una GPU externa mientras el robot solo gestiona la comunicación, útil en plataformas embebidas.
- Ajuste fino con datos propios: el pipeline soporta LoRA y full fine-tuning con DDP/FSDP, lo que permite adaptar checkpoints como PI0.5 o GR00T a tareas específicas de un laboratorio o planta.
- Evaluación estandarizada en investigación académica: los resultados LIBERO publicados permiten situar nuevos modelos frente a baselines conocidos sin reimplementar la infraestructura.
- Formación y prototipado docente: la configuración unificada y los scripts de despliegue para Aloha, Tron2 y UR3 reducen la barrera para montar un entorno de prácticas de robótica con VLA.

## Benchmarks y rendimiento

Los datos disponibles en la model card se limitan al benchmark LIBERO. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje en la información disponible.

| Modelo | Datos de entrenamiento | Rendimiento (LIBERO) |
|---|---|---|
| PI0.5 PaliGemma | LIBERO-10 | 96,0% media |
| Cosmos3-Edge | Suites mixtas LIBERO | 94,4% media |
| GR00T Eagle 3B | LIBERO-10 | 89,4% media |

Además, se reporta una frecuencia de inferencia de 42,8 Hz con GR00T-N1.5 en una RTX 5090. No se detallan resultados desagregados por tarea (espacial, objeto, meta, largo horizonte) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo. Un modelo de 3B en precisión completa requiere del orden de 6-12 GB, y uno de 7B del orden de 14-28 GB; DreamZero de 23B requeriría bastante más, pero no se confirman cifras oficiales.
- GPU recomendadas: RTX 5090 confirmada para GR00T-N1.5 a 42,8 Hz. No se especifican A100, H100 ni otras GPU en la información disponible.
- Cabe en GPU de consumo: sí para modelos de 3B-7B según el tamaño; la RTX 5090 se cita explícitamente. Para DreamZero de 23B no se confirma.
- Opciones de despliegue: scripts de despliegue para Aloha, Tron2 y UR3; inferencia remota con ZMQ; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 42,8 Hz con GR00T-N1.5 en RTX 5090; guía RTC para mantener movimiento suave a más de 40 Hz. No se publican cifras de latencia para el resto de modelos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FluxVLAEngine (PI0.5 PaliGemma) | 3B | No disponible | 96,0% media | Apache-2.0 | Hugging Face |
| FluxVLAEngine (GR00T Eagle 3B) | 3B | No disponible | 89,4% media | Apache-2.0 | Hugging Face |
| OpenVLA | 7B | No disponible | No disponible en esta ficha | No disponible | Hugging Face (openvla/openvla-7b-finetuned-libero-10) |
| GR00T N1.5 | 3B | No disponible | No disponible en esta ficha | No disponible | Hugging Face (nvidia/GR00T-N1.5-3B) |

No se dispone de datos de contexto ni de benchmarks comparables adicionales en la información proporcionada para completar una comparativa más amplia.

## Limitaciones y advertencias

- No es un modelo único: FluxVLAEngine es una plataforma que agrupa varios modelos; las capacidades y requisitos dependen del checkpoint concreto que se utilice.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado en la información disponible; en modelos VLA el riesgo se traslada a acciones incorrectas sobre el robot, con implicaciones de seguridad física.
- Limitaciones de contexto e idioma: no se especifican longitudes de contexto ni idiomas soportados.
- Restricciones de licencia: la model card muestra Apache-2.0, pero el campo de licencia del Hub figura como no disponible; conviene verificar la licencia de cada checkpoint y de los modelos de terceros referenciados (OpenVLA, GR00T, etc.) antes de uso comercial.
- Tamaño del repositorio: 1906,7 GB, lo que implica requisitos de almacenamiento considerables y descargas parciales por subcarpeta.
- Resultados de benchmark limitados a LIBERO; no hay evidencia publicada de rendimiento en tareas fuera de simulación o en dominios distintos.
- Madurez: el repositorio tiene 0 descargas y 12 likes en el momento de la consulta, lo que sugiere adopción temprana y poca validación externa.
- No se documentan procesos de RLHF/DPO ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/limxdynamics/FluxVLAEngine
- Repositorio GitHub: https://github.com/limxdynamics/FluxVLA
- Documentación (inglés): https://fluxvla.limxdynamics.com
- Documentación (chino): https://fluxvla.limxdynamics.com/zh/
- GR00T N1.5 3B: https://huggingface.co/nvidia/GR00T-N1.5-3B
- OpenVLA 7B fine-tuned LIBERO-10: https://huggingface.co/openvla/openvla-7b-finetuned-libero-10
- Checkpoint PI0 Base: https://huggingface.co/limxdynamics/FluxVLAEngine/tree/main/pi0_base
- Checkpoint PI0.5 Base: https://huggingface.co/limxdynamics/FluxVLAEngine/tree/main/pi05_base
- Checkpoint PI0.5 LIBERO: https://huggingface.co/limxdynamics/FluxVLAEngine/tree/main/pi05_libero
- Checkpoint PI0.5 PaliGemma (LIBERO-10): https://huggingface.co/limxdynamics/FluxVLAEngine/tree/main/pi05_paligemma_libero_10_full_finetune_bs64
- Checkpoint Cosmos3-Edge (LIBERO mixto): https://huggingface.co/limxdynamics/FluxVLAEngine/tree/main/cosmos3_edge_libero_full_finetune_bs2048
- Checkpoint GR00T Eagle 3B (LIBERO-10): https://huggingface.co/limxdynamics/FluxVLAEngine/tree/main/gr00t_eagle_3b_libero_10_full_finetune_bs64
- Issues / contacto WeChat y Feishu: https://github.com/limxdynamics/FluxVLA/issues/1
