# lecuong25/HEF-OmniHolisticFlowDiT-4L-WebLite-ONNX

## Resumen

HEF-OmniHolisticFlowDiT-4L-WebLite-ONNX es un modelo de síntesis de movimiento y animación facial para avatares 3D en formato VRM, desarrollado por Le Cuong dentro del proyecto de investigación abierta Holistic-Embodied-Flow (HEF). No es un modelo de lenguaje: es un Diffusion Transformer (DiT) de flujo rectificado (rectified flow) que genera, a partir de una condición semántica y cinemática de 144 dimensiones, un estado de salida de 381 dimensiones a 30 Hz que cubre 55 huesos canónicos VRM y 61 dimensiones de control facial y ocular. Resuelve el problema de la animación holística cuerpo-cara en tiempo real en entornos de borde (navegador, escritorio), donde los modelos de animación convencionales no caben o no alcanzan la latencia necesaria.

La variante WebLite reduce el modelo a 20,73 MB en ONNX (4,15 veces más ligero que la variante de 8 capas de 86,09 MB), manteniendo una precisión de 1,01 cm de MPJPE en los 55 huesos, 0,0060 de MAE en las 52 expresiones FACS y 0,05° de error ocular. Con 4 capas y decodificación en 2 pasos de consistencia, alcanza 4.707 FPS en CPU (0,212 ms por fotograma), lo que lo hace apto para companions VRM de escritorio y web en tiempo real.

Es relevante ahora porque demuestra que un modelo generativo de animación corporal y facial acoplado puede ejecutarse íntegramente en CPU y en el navegador con una huella de menos de 21 MB, abriendo la síntesis de movimiento embodied a dispositivos sin GPU dedicada. Forma parte de la etapa 1 (HEF-Omni-Full55-v3) de la release de investigación, marcada como aceptada y bloqueada el 11 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) de flujo rectificado con decodificacion de consistencia en 2 pasos; 4 capas (WebLite) |
| Parametros totales | no disponible (huella del modelo: 20,73 MB en ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (condicion de entrada de 144 dimensiones; salida de 381 dimensiones a 30 Hz) |
| Tipos de cuantizacion | no disponible (se distribuye como grafo ONNX) |
| Idiomas soportados | no disponible (modelo no linguistico; procesa prosodia de audio) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecutable con onnxruntime) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer de flujo rectificado (rectified flow matching) con 4 capas, disenado para mapear una condicion de entrada de 144 dimensiones a un estado de salida de 381 dimensiones a 30 Hz. La condicion de entrada combina el acondicionamiento semantico y cinematico estructurado de HEF-Omni-Full55-v3, un puente latente de 32 dimensiones (LatentOmniBridge), prosodia de audio causal con una mascara estricta de bloqueo de mandibula en modo escucha y un estado de liberacion de pose del turno anterior. La salida se descompone en 55 huesos canonicos VRM (incluidos claviculas, munecas de 3 grados de libertad, pelvis con guinada de pie plantado, cadena inferior de cadera/rodilla/pie y 30 articulaciones de dedos con aduccion y oposicion de pulgar) y 61 dimensiones de control facial y ocular directo (52 micro-mallas asimetricas ARKit/FACS mas 9 dimensiones de rotacion de mandibula, ojo izquierdo y ojo derecho, dilatacion de pupila y apertura de parpado bimodal).

La generacion se realiza con decodificacion de consistencia de flujo rectificado en 2 pasos. El modelo incorpora un mecanismo bilateral de anti-autocolision en 4 capas y una holgura SDF por avatar, que segun la model card elimina la penetracion de falda y de mano/antebrazo (0,00%). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; el autor cita una destilacion multi-escala de un director embodied como parte del metodo HEF.

## Capacidades

- Sintesis de movimiento corporal completo para 55 huesos canonicos VRM, con esqueleto de cuerpo superior e inferior y 30 articulaciones de dedos.
- Animacion facial directa de 52 expresiones asimetricas ARKit/FACS y control ocular de 9 dimensiones (rotacion de ojos, dilatacion de pupila, apertura de parpado).
- Coherencia cuerpo-cara acoplada: el estado de 381 dimensiones genera cuerpo y cara de forma conjunta en cada paso.
- Sincronizacion con prosodia de audio causal y mascara estricta de bloqueo de mandibula durante la escucha.
- Gestion de estado entre turnos mediante la senal de liberacion de pose del turno anterior.
- Anti-autocolision bilateral y holgura SDF por avatar para evitar penetraciones geometricas.
- Inferencia en 2 pasos con consistencia, orientada a baja latencia.
- Ejecucion en CPU y en navegador mediante ONNX Runtime, con paridad verificada frente a PyTorch (4,77e-07).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo linguistico.

## Casos de uso

- Companero VRM en escritorio en tiempo real: el modelo genera cuerpo y cara a 30 Hz con 0,212 ms por fotograma en CPU, suficiente para animar un avatar de escritorio sin GPU dedicada y con una huella de 20,73 MB.
- Avatar web embebido en navegador: al distribuirse como ONNX y ejecutarse con onnxruntime, puede integrarse en una pagina web para animar un VRM interactivo sin servidor de inferencia.
- Agente conversacional embodied con lip-sync: la prosodia de audio causal y la mascara de bloqueo de mandibula permiten sincronizar labios y gestos con el habla del usuario en conversaciones multi-turno.
- Animacion facial expresiva para telepresencia: las 52 dimensiones FACS asimetricas y el control ocular de 9 dimensiones permiten reproducir microexpresiones y parpadeos con 0,0060 de MAE.
- Prototipado rapido de animacion 3D: el modelo puede generar clips de movimiento de 55 huesos para previsualizacion en pipelines de animacion antes de un render final de mayor calidad.
- Evaluacion e investigacion en embodied AI: sirve como referencia ligera para comparar metodos de flujo rectificado acoplado cuerpo-cara con 1,01 cm de MPJPE y 0,05° de error ocular.
- Dispositivos de borde sin GPU: el rendimiento de 4.707 FPS en CPU permite desplegar avatares animados en hardware de bajo consumo, como mini-PC o sistemas embebidos.

## Benchmarks y rendimiento

| Modelo | Huella | MPJPE 2 pasos (55 huesos) | MAE 52-FACS | MAE ocular | Latencia CPU / FPS | Paridad ORT vs PyTorch |
|---|---|---|---|---|---|---|
| OmniHolisticFlowDiT-8L (escritorio) | 86,09 MB | 0,80 cm (4,2x frente a 3,39 cm) | 0,0050 | 0,05° | ~275 ms / chunk de 32 fotogramas | 4,77e-07 |
| OmniHolisticFlowDiT-4L-WebLite | 20,73 MB (4,15x mas ligero) | 1,01 cm (3,7x frente a 3,78 cm) | 0,0060 | 0,05° | 0,212 ms/fotograma (4.707 FPS) | 4,77e-07 |

Los datos proceden de la model card del autor. No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, no aplicables a este modelo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecucion en CPU y no requiere GPU.
- GPU recomendadas: no aplica de forma obligatoria; onnxruntime permite usar CUDAExecutionProvider si hay GPU disponible, aunque el diseno apunta a CPU.
- Cabe en GPU de consumo: si, en cualquier GPU con soporte ONNX Runtime; tambien funciona sin GPU.
- Opciones de despliegue: onnxruntime (CPUExecutionProvider o CUDAExecutionProvider); el repositorio del proyecto incluye un estudio de reproduccion VRM y evaluacion de 4 vistas.
- Latencia y throughput: 0,212 ms por fotograma y 4.707 FPS en CPU para la variante WebLite; la variante de 8 capas tarda aproximadamente 275 ms por chunk de 32 fotogramas.
- Huella en disco: 20,73 MB en ONNX.

## Comparativa con modelos similares

| Modelo | Parametros / huella | Contexto o salida | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniHolisticFlowDiT-4L-WebLite | 20,73 MB ONNX | 381 dimensiones a 30 Hz | 1,01 cm MPJPE, 0,0060 FACS MAE | Apache 2.0 | Hugging Face (este repo) |
| OmniHolisticFlowDiT-8L | 86,09 MB | 381 dimensiones a 30 Hz | 0,80 cm MPJPE, 0,0050 FACS MAE | no disponible | Hugging Face (release HEF) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes; su uso esta acotado a sintesis de movimiento y animacion facial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- Las metricas de rendimiento (MPJPE, FACS MAE, FPS) proceden exclusivamente de la model card del autor y no han sido replicadas de forma externa.
- La model card no detalla el dataset de entrenamiento, el numero de tokens ni el proceso de alineacion, lo que limita la evaluacion de sesgos y de generalizacion.
- El modelo esta especializado en avatares VRM con el esqueleto canonico de 55 huesos; su aplicacion a otros rigs requiere adaptacion.
- No se especifican limitaciones de contexto ni de idioma porque el modelo no procesa lenguaje; la prosodia de audio es la unica senal de entrada no cinematica descrita.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias explicitas sobre el comportamiento en produccion.
- La fecha de creacion del repositorio (2026-12-11) y la referencia a una etapa de investigacion bloqueada sugieren que el modelo puede cambiar en futuras releases del proyecto HEF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lecuong25/HEF-OmniHolisticFlowDiT-4L-WebLite-ONNX
- Repositorio del proyecto Holistic-Embodied-Flow: https://github.com/lecuong2512/Holistic-Embodied-Flow
- Demo de sintesis de movimiento VRM en 4 vistas: https://huggingface.co/lecuong25/HEF-OmniHolisticFlowDiT-4L-WebLite-ONNX/resolve/main/demo_4view.mp4
- Keyframe de la demo: https://huggingface.co/lecuong25/HEF-OmniHolisticFlowDiT-4L-WebLite-ONNX/resolve/main/keyframe_4view.jpg
