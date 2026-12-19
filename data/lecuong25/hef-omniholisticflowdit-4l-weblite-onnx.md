# lecuong25/HEF-OmniHolisticFlowDiT-4L-WebLite-ONNX

## Resumen

HEF-OmniHolisticFlowDiT-4L-WebLite-ONNX es un modelo generativo de movimiento corporal y expresiones faciales para avatares 3D en formato VRM, desarrollado por Le Cuong dentro del proyecto de investigación abierto Holistic-Embodied-Flow (HEF). A diferencia de los modelos de lenguaje, este sistema sintetiza animación: a partir de una condición de entrada de 144 dimensiones (cinemática micro-orgánica HEF, un puente latente de 32D, prosodia de audio causal y estados de bloqueo de mandíbula y liberación de pose) genera un estado de salida de 381 dimensiones a 30 Hz que controla 55 huesos canónicos VRM y 61 dimensiones de control facial y ocular.

La arquitectura es un Diffusion Transformer (DiT) de 4 capas con rectified flow y muestreo de consistencia en 2 pasos, empaquetado como ONNX de 20,73 MB (aproximadamente 4,15 veces más ligero que la variante de escritorio de 8 capas). El modelo está orientado a edge AI y animación en tiempo real: el autor reporta 4.707 FPS en CPU (0,212 ms por fotograma), 1,01 cm de MPJPE sobre 55 huesos, 0,0060 de MAE en 52 expresiones FACS y 0,05 grados de precisión ocular.

Su relevancia radica en que combina cuerpo completo (incluidos 30 articulaciones de dedos) y cara (52 micro-mallas ARKit/FACS más 9 grados de libertad de mandíbula y ojos) en un único modelo acoplado, con resolución de auto-colisión y SDF de superficie por avatar, algo poco habitual en modelos de animación de este tamaño. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) de 4 capas con rectified flow y muestreo de consistencia en 2 pasos |
| Parametros totales | no disponible (peso ONNX de 20,73 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de síntesis de movimiento, no de texto) |
| Tipos de cuantizacion | no disponible (distribución ONNX; el autor no detalla cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (archivo `holistic_flow_dit_4l_weblite.onnx`) |

Dimensiones de entrada y salida declaradas por el autor:

| Aspecto | Valor |
|---|---|
| Condición de entrada | 144D (cinemática HEF + 32D LatentOmniBridge + prosodia de audio + estados de bloqueo) |
| Estado de salida | 381D a 30 Hz |
| Huesos VRM controlados | 55 (cuerpo completo, incluidos 30 joints de dedos) |
| Control facial y ocular | 61D (52D ARKit/FACS + 9D mandíbula y ojos) |
| Pasos de muestreo | 2 (consistency rectified flow) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer de 4 capas que opera sobre un espacio de estado de 381 dimensiones a 30 Hz, entrenado con rectified flow matching y destilación a un muestreador de consistencia de 2 pasos. La condición de entrada (144D) combina señales cinemáticas estructuradas del esquema HEF, un puente latente de 32 dimensiones (LatentOmniBridge), prosodia de audio causal y señales de estado que imponen un bloqueo estricto de mandíbula en el intervalo de escucha y una liberación de pose en el turno previo.

La salida cubre 55 huesos canónicos VRM (upperChest, clavículas bilaterales, muñecas de 3 grados de libertad, yaw de pelvis con pies plantados, tren inferior de 3 grados de libertad y 30 articulaciones de dedos con MCP/PIP/DIP, splay y oposición del pulgar) junto con 61 dimensiones faciales y oculares: 52 micro-mallas asimétricas ARKit/FACS, 9 grados de libertad de rotación directa de mandíbula y ojos, dilatación de pupila y una barrera bimodal de apertura de párpados. El autor declara un módulo de anti-auto-colisión bilateral de 4 capas y un SDF de superficie por avatar para evitar penetraciones entre prendas y manos/antebrazos.

No se detallan en la información disponible el número de tokens, la composición del dataset de entrenamiento, ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de síntesis de movimiento). Tampoco se especifica el número exacto de parámetros, solo el tamaño del artefacto ONNX.

## Capacidades

- Síntesis de movimiento corporal completo para avatares VRM: 55 huesos, incluidos 30 joints de dedos con MCP/PIP/DIP, splay y oposición del pulgar.
- Síntesis de expresiones faciales: 52 micro-mallas asimétricas ARKit/FACS.
- Control ocular directo: 9 grados de libertad de rotación de mandíbula y ojos, dilatación de pupila y apertura de párpados con barrera bimodal.
- Acoplamiento cuerpo-cara en un único modelo (no dos modelos separados).
- Condicionamiento por prosodia de audio causal, lo que permite sincronizar habla y gesto.
- Máquina de estados de escucha/habla: bloqueo de mandíbula en `[listen]` y liberación de pose en `[PREV_TURN]`.
- Anti-auto-colisión bilateral y SDF de superficie por avatar para evitar penetraciones de prendas y manos.
- Inferencia en 2 pasos de rectified flow (consistency sampling), apta para tiempo real.
- Exportación ONNX con paridad frente a PyTorch declarada en 4,77e-07.
- No es un modelo de lenguaje: no genera texto, código ni razonamiento, y no soporta tool calling ni agentes.

## Casos de uso

- Avatares de compañía en tiempo real en navegador o escritorio: el modelo cabe en 20,73 MB y corre a 4.707 FPS en CPU, por lo que puede animar un avatar VRM en el cliente sin GPU dedicada, sincronizando gesto y expresión con la prosodia del audio de entrada.
- Animación de personajes para videojuegos indie: integración en pipelines de Unity o Unreal mediante ONNX Runtime para generar clips de cuerpo y cara a 30 Hz a partir de guiones de movimiento y audio, reduciendo la necesidad de captura de movimiento manual.
- Locución virtual y presentadores digitales: el condicionamiento por prosodia causal y el bloqueo de mandíbula en escucha permiten alternar turnos de habla y escucha con sincronía labial y expresiones FACS coherentes.
- Telepresencia y agentes encarnados en edge: al ejecutarse en CPU con latencia de 0,212 ms por fotograma, es adecuado para dispositivos de borde, kioscos o robots sociales que necesitan un avatar reactivo sin servidor GPU.
- Prototipado académico de investigación en animación: el repositorio Holistic-Embodied-Flow incluye código de evaluación y estudio de 4 vistas, lo que facilita reproducir benchmarks de MPJPE, FACS MAE y precisión ocular frente a otros métodos.
- Evaluación de calidad de rigging VRM: el modelo puede usarse como generador de referencia para comprobar que un avatar VRM soporta los 55 huesos y las 52 expresiones FACS antes de publicarlo, detectando huesos o blendshapes ausentes.
- Filtrado de penetraciones en prendas: el módulo de SDF por avatar y anti-colisión permite usar el modelo como capa de corrección en pipelines de animación existentes para eliminar clipping de manos y ropa.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Modelo | Huella | MPJPE 2 pasos (55 huesos) | MAE 52-FACS | MAE ocular | Throughput / latencia | Paridad ORT vs PyTorch |
|---|---|---|---|---|---|---|
| HolisticFlowDiT-8L (escritorio) | 86,09 MB | 0,80 cm | 0,0050 | 0,05° | 0,240 ms/fotograma (GPU) | 4,77e-07 |
| HolisticFlowDiT-4L-WebLite (este) | 20,73 MB (4,15× más ligero) | 1,01 cm | 0,0060 | 0,05° | 4.707 FPS CPU (0,212 ms/fotograma) | 4,77e-07 |

Otras métricas declaradas por el autor: 0,00 % de ojos entrecerrados no naturales en sonrisa, 0,00 % de sangrado de esclerótica y 0,00 % de penetración de prendas y manos/antebrazos. No se han publicado resultados de benchmarks frente a modelos externos de la comunidad en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un artefacto ONNX de 20,73 MB, el consumo de memoria es del orden de decenas de megabytes, muy por debajo de cualquier GPU consumer.
- GPU recomendadas: el autor demuestra ejecución con `CUDAExecutionProvider` y `CPUExecutionProvider` de ONNX Runtime; funciona en cualquier GPU NVIDIA compatible con CUDA, así como en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en CPU; el autor reporta 4.707 FPS en CPU (0,212 ms por fotograma).
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), con descarga vía `huggingface_hub`; el repositorio GitHub del proyecto incluye el estudio de 4 vistas y el código de evaluación.
- Latencia y throughput: 0,212 ms por fotograma en CPU (4.707 FPS); la variante de escritorio de 8 capas reporta 0,240 ms por fotograma en GPU.

## Comparativa con modelos similares

| Modelo | Huella | MPJPE (55 huesos) | MAE 52-FACS | MAE ocular | Throughput | Licencia |
|---|---|---|---|---|---|---|
| HolisticFlowDiT-4L-WebLite (este) | 20,73 MB | 1,01 cm | 0,0060 | 0,05° | 4.707 FPS CPU | Apache 2.0 |
| HolisticFlowDiT-8L (escritorio, mismo proyecto) | 86,09 MB | 0,80 cm | 0,0050 | 0,05° | 0,240 ms/fotograma GPU | Apache 2.0 |
| Otros modelos de animación cuerpo-cara | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con la variante de escritorio del mismo proyecto; no se han publicado comparativas con modelos externos de síntesis de movimiento o expresión facial.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código, razonamiento ni respuestas conversacionales; su uso está limitado a síntesis de movimiento y expresión para avatares VRM.
- Los datos de entrenamiento (tokens, composición del dataset, número de parámetros) no están disponibles, lo que dificulta evaluar sesgos y cobertura de dominios de movimiento.
- Los benchmarks reportados (MPJPE, FACS MAE, precisión ocular, FPS) provienen del propio autor y no han sido replicados de forma independiente en la información disponible.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es mínima.
- Los archivos `.vrm` propietarios de los personajes de demostración (Mornye, de Wuthering Waves, © Kuro Games) no se incluyen ni redistribuyen; las demostraciones visuales son solo para evaluación académica no comercial.
- Aunque la licencia del modelo es Apache 2.0, el uso de personajes o assets de terceros en demostraciones queda sujeto a los derechos de sus propietarios.
- No se especifican cuantizaciones alternativas ni requisitos de memoria detallados, por lo que el despliegue en entornos muy restringidos requiere medir el consumo real de ONNX Runtime.
- El modelo está acoplado a un esquema de entrada de 144D y a un espacio de salida de 381D específicos de HEF; integrarlo en pipelines ajenos exige respetar ese contrato de entrada y salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lecuong25/HEF-OmniHolisticFlowDiT-4L-WebLite-ONNX
- Repositorio GitHub del proyecto: https://github.com/lecuong2512/Holistic-Embodied-Flow
- Demo en vídeo (4 vistas): https://huggingface.co/lecuong25/HEF-OmniHolisticFlowDiT-4L-WebLite-ONNX/resolve/main/demo_4view.mp4
- Keyframe de demostración: https://huggingface.co/lecuong25/HEF-OmniHolisticFlowDiT-4L-WebLite-ONNX/resolve/main/keyframe_4view.jpg
- Peso ONNX: https://huggingface.co/lecuong25/HEF-OmniHolisticFlowDiT-4L-WebLite-ONNX/resolve/main/holistic_flow_dit_4l_weblite.onnx
