# lecuong25/HEF-OmniHolisticFlowDiT-8L-ONNX

## Resumen

HEF-OmniHolisticFlowDiT-8L-ONNX es un modelo de generacion de movimiento y expresion facial para avatares 3D en formato VRM, desarrollado por el autor lecuong25 dentro del proyecto de investigacion abierta Holistic-Embodied-Flow (HEF). No es un modelo de lenguaje: es un Diffusion Transformer (DiT) de 8 capas que sintetiza de forma acoplada las 55 articulaciones oseas del esqueleto VRM (incluidos 30 joints de dedos) y 61 dimensiones de control facial y ocular (52 micro-meshes FACS asimetricos mas 9 dimensiones de mandibula, ojos y parpados) a 30 Hz.

El modelo resuelve el problema de la animacion facial y corporal coherente en tiempo real para companeros y agentes embodied: recibe una condicion de entrada de 144 dimensiones (cinematica de micro-organos HEF, un puente latente de 32 dimensiones, prosodia de audio causal y estados de bloqueo de mandibula/pose) y genera un estado de salida de 381 dimensiones mediante rectified flow con destilacion de consistencia en 2 pasos. Su relevancia practica reside en que el artefacto ONNX ocupa solo 86,09 MB y alcanza 0,240 ms por fotograma en GPU, lo que permite animacion de alta fidelidad en tiempo real en escritorio.

El repositorio incluye el ONNX y los pesos PyTorch, y la model card reporta un MPJPE de 0,80 cm en las 55 articulaciones, un MAE FACS de 0,0050 y un MAE ocular de 0,05 grados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) de 8 capas con rectified flow y destilacion de consistencia en 2 pasos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion de movimiento por fotograma, no de texto) |
| Tipos de cuantizacion | no disponible (artefacto ONNX de 86,09 MB; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (86,09 MB) y pesos PyTorch |

Dimensiones de senal documentadas: entrada de 144 dimensiones, salida de 381 dimensiones a 30 Hz, condicionamiento latente de 32 dimensiones.

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer de 8 capas que opera sobre un espacio acoplado de 381 dimensiones a 30 Hz. La entrada de 144 dimensiones combina condicionamiento cinematico de micro-organos HEF, un LatentOmniBridge de 32 dimensiones, prosodia de audio causal y senales de estado que incluyen bloqueo de mandibula en modo escucha y liberacion de pose en cambio de turno. La salida descompone el estado en 55 huesos canonicos VRM (upperChest, claviculas bilaterales, munecas de 3 grados de libertad, yaw de pelvis con pies plantados, cuerpo inferior de 3 grados de libertad y 30 articulaciones individuales de dedos con MCP/PIP/DIP, splay y oposicion de pulgar) mas 61 dimensiones de control facial y ocular directo (52 FACS asimetricos ARKit, 9 dimensiones de rotacion de mandibula y ojos, dilatacion de pupila y apertura de parpados bimodal).

El metodo de generacion es rectified flow con destilacion de consistencia en 2 pasos, lo que reduce el coste de inferencia a dos evaluaciones de red por fotograma. La model card menciona ademas un modulo de anti-autocolision bilateral de 4 capas y un SDF de superficie por avatar para evitar penetraciones entre prendas y manos/antebrazos. No se documentan el numero de tokens, la composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Sintesis acoplada de movimiento corporal completo: 55 huesos VRM, incluidos 30 joints de dedos con grados de libertad individuales.
- Animacion facial de alta fidelidad: 52 micro-meshes FACS asimetricos mas control directo de mandibula, ojos, pupila y parpados.
- Control ocular directo con dilatacion de pupila y apertura de parpados bimodal, con la model card reportando 0,00 % de ojos entreabiertos no deseados y 0,00 % de sangrado de esclera.
- Generacion condicionada por audio: prosodia causal como parte de la entrada de 144 dimensiones, lo que permite sincronizacion labial y gestual con voz.
- Modos de estado conversacional: bloqueo de mandibula en modo escucha y liberacion de pose en cambio de turno.
- Anti-autocolision y holgura SDF por avatar, con la model card reportando 0,00 % de penetracion de prendas y manos/antebrazos.
- Inferencia en 2 pasos (consistencia destilada) con paridad numerica ONNX Runtime frente a PyTorch de 4,77e-07.
- Capacidades multilingues: no disponibles (no es un modelo linguistico).

## Casos de uso

- Companeros virtuales en tiempo real: el modelo genera a 30 Hz las 55 articulaciones y la expresion facial completa a partir de audio y estado conversacional, con latencia de 0,240 ms por fotograma en GPU, adecuado para avatares interactivos de baja latencia.
- Animacion de personajes VRM en aplicaciones de escritorio: el artefacto ONNX de 86,09 MB se integra via onnxruntime con CUDA o CPU y permite animar avatares completos sin infraestructura de servidor.
- Sincronizacion labial y gestual con voz: la prosodia causal en la entrada de 144 dimensiones permite alinear mandibula, FACS y gestos de cabeza y manos con el habla generada por un TTS.
- Produccion de video y captura de movimiento virtual: la salida de 381 dimensiones a 30 Hz puede volcarse a un esqueleto VRM para renderizado offline o grabacion de clips de animacion.
- Evaluacion e investigacion en animacion embodied: el codigo del proyecto HEF incluye un estudio de 4 vistas y utilidades de evaluacion con metricas MPJPE, MAE FACS y MAE ocular, util para comparar metodos de generacion de movimiento.
- Sistemas de agentes embodied con estado conversacional: los modos de escucha con bloqueo de mandibula y cambio de turno con liberacion de pose permiten gestionar turnos de habla en agentes que alternan entre escuchar y responder.
- Prototipado de interacciones en tiempo real en CPU: la variante WebLite de 4 capas reporta 4.707 FPS en CPU (0,212 ms por fotograma), lo que permite desplegar animacion en entornos sin GPU.

## Benchmarks y rendimiento

La model card incluye una comparativa entre las dos variantes del proyecto:

| Modelo | Tamano | MPJPE 2 pasos (55 huesos) | MAE 52-FACS | MAE ocular | Latencia / throughput | Paridad ORT vs PyTorch |
|---|---|---|---|---|---|---|
| HolisticFlowDiT-8L (escritorio) | 86,09 MB | 0,80 cm | 0,0050 | 0,05 grados | 0,240 ms/fotograma (GPU) | 4,77e-07 |
| HolisticFlowDiT-4L-WebLite | 20,73 MB | 1,01 cm | 0,0060 | 0,05 grados | 4.707 FPS en CPU (0,212 ms/fotograma) | 4,77e-07 |

No se han publicado resultados de benchmarks frente a modelos externos de generacion de movimiento en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un artefacto ONNX de 86,09 MB, el modelo cabe holgadamente en cualquier GPU consumer, y la model card reporta 0,240 ms por fotograma en GPU.
- GPU recomendadas: no se especifican modelos concretos; el quickstart usa CUDAExecutionProvider con respaldo en CPUExecutionProvider, por lo que funciona en GPU NVIDIA con CUDA y en CPU.
- Cabe en GPU consumer: si, dado el tamano de 86,09 MB del artefacto ONNX.
- Opciones de despliegue: ONNX Runtime (CUDAExecutionProvider o CPUExecutionProvider); el proyecto tambien publica pesos PyTorch.
- Latencia y throughput: 0,240 ms por fotograma en GPU para la variante de 8 capas; la variante WebLite de 4 capas reporta 4.707 FPS en CPU (0,212 ms por fotograma).
- Almacenamiento: el repositorio completo ocupa 0,2 GB.

## Comparativa con modelos similares

| Modelo | Tamano | MPJPE 2 pasos | MAE FACS | MAE ocular | Latencia | Licencia |
|---|---|---|---|---|---|---|
| HolisticFlowDiT-8L (este modelo) | 86,09 MB | 0,80 cm | 0,0050 | 0,05 grados | 0,240 ms/fotograma (GPU) | Apache 2.0 |
| HolisticFlowDiT-4L-WebLite | 20,73 MB | 1,01 cm | 0,0060 | 0,05 grados | 4.707 FPS en CPU | Apache 2.0 |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es un modelo de lenguaje ni de vision general: solo genera estados de movimiento y expresion para esqueletos VRM de 55 huesos con convenciones FACS/ARKit; no procesa texto ni imagenes.
- La entrada requiere el formato especifico de 144 dimensiones del ecosistema HEF (cinematica de micro-organos, LatentOmniBridge de 32 dimensiones, prosodia y estados de turno); no se documenta compatibilidad con otras representaciones de condicionamiento.
- La model card no documenta sesgos del dataset de entrenamiento ni el origen y la licencia de los datos de movimiento utilizados, lo que limita la evaluacion de riesgos de generalizacion.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero no se documentan tasas de fallo fuera de la distribucion de entrenamiento ni en poses extremas.
- Las demostraciones visuales usan el personaje Mornye de Wuthering Waves (c) Kuro Games solo con fines de evaluacion academica no comercial; los modelos .vrm propietarios no se redistribuyen en el repositorio.
- La licencia Apache 2.0 cubre los pesos, pero el uso comercial de personajes o assets de terceros queda fuera del alcance de dicha licencia.
- No se documentan cuantizaciones alternativas ni requisitos minimos de version de ONNX Runtime.
- La fecha de creacion del repositorio (2026) y el numero reducido de descargas (0) indican un lanzamiento reciente con poca validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lecuong25/HEF-OmniHolisticFlowDiT-8L-ONNX
- Proyecto Holistic-Embodied-Flow en GitHub: https://github.com/lecuong2512/Holistic-Embodied-Flow
- Demo de video 4 vistas: https://huggingface.co/lecuong25/HEF-OmniHolisticFlowDiT-8L-ONNX/resolve/main/demo_4view.mp4
- Artefacto ONNX: https://huggingface.co/lecuong25/HEF-OmniHolisticFlowDiT-8L-ONNX/resolve/main/holistic_flow_dit_8l.onnx
