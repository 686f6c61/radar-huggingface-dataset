# mobilint/YOLOv8s-pose

## Resumen

YOLOv8s-pose es la variante "small" del modelo de estimación de pose (detección de keypoints) de la familia YOLOv8 desarrollada por Ultralytics, compilada y cuantizada por Mobilint para su plataforma de aceleración ARIES-RB. El modelo detecta personas y sus puntos clave corporales (17 keypoints por instancia) en imágenes, resolviendo el problema de estimación de pose multi-persona en tiempo real sobre hardware de borde.

Esta ficha corresponde a la versión publicada en el repositorio de Mobilint en formato MXQv7 (formato propietario de su toolchain de compilación), con soporte para los modos de ejecución `single`, `multi`, `global4` y `global8`. El artefacto ocupa aproximadamente 14,2 MB y está pensado para desplegarse en el acelerador ARIES-RB, no como un checkpoint estándar de PyTorch o ONNX para inferencia genérica.

La relevancia de esta publicación es acotada: se trata de un artefacto de verificación de release del toolchain de Mobilint, con métricas de validación sobre COCO val2017, más que de un modelo de propósito general listo para usar fuera de ese ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s-pose (CNN de detección de keypoints, familia Ultralytics YOLOv8) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | Cuantización propia del toolchain Mobilint (variante `c0923-nobc`, formato MXQv7); no se detallan esquemas (INT8/FP16) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el tag indica también `onnx` como formato de origen |
| Tamano del artefacto | 14 209 165 bytes (~14,2 MB), SHA-256 `fc7346a3ed9655461a1ef48bba546aca9e9566295dca13f17a416151ca716811` |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |
| Modelo base | Ultralytics/YOLOv8 (relación: quantized) |
| Pipeline | keypoint-detection |

## Arquitectura y entrenamiento

El modelo base es YOLOv8s-pose de Ultralytics, una red convolucional de una sola etapa que predice simultáneamente cajas delimitadoras de personas y 17 keypoints por instancia (esquema COCO: nariz, ojos, orejas, hombros, codos, muñecas, caderas, rodillas y tobillos). La variante "s" (small) reduce el número de canales respecto a las variantes m/l/x para priorizar latencia en dispositivos de borde. No se dispone en la información proporcionada de detalles sobre el número exacto de parámetros, la composición del dataset de entrenamiento ni si hubo fases de ajuste adicionales.

La contribución específica de Mobilint es la compilación del modelo al formato MXQv7 mediante su toolchain (hash `2ce0bc8a4676`, release 1.5.1) para el acelerador ARIES-RB, con la variante `c0923-nobc` y esquema de inferencia `all`. El artefacto se valida mediante un "release check" que mide la retención de precisión respecto al modelo de referencia: se reporta una retención del 98,04 % en mAP50-95 sobre COCO.

## Capacidades

- Detección de personas y estimación de pose multi-persona en imágenes (17 keypoints por instancia, esquema COCO).
- Salida de cajas delimitadoras junto con coordenadas de keypoints y puntuaciones de confianza.
- Ejecución en cuatro modos de compilación (`single`, `multi`, `global4`, `global8`), orientados a distintos esquemas de procesamiento por lotes o de agregación en el acelerador ARIES-RB.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es un modelo exclusivamente de visión.
- No se documentan capacidades de segmentación, tracking temporal ni estimación de pose 3D.

## Casos de uso

- Análisis de ejercicio y ergonomía en gimnasios o entornos industriales: el modelo extrae los 17 keypoints por persona y permite calcular ángulos articulares para corregir posturas o detectar movimientos de riesgo, con la ventaja de que el artefacto de 14 MB cabe en hardware de borde.
- Control de aforo y análisis de comportamiento en retail: la detección multi-persona con cajas y keypoints permite contar personas y clasificar orientación o gestos básicos en cámaras fijas, desplegando el MXQ sobre ARIES-RB.
- Monitorización de caídas en residencias o entornos sanitarios: la pose permite detectar transiciones súbitas a posición horizontal; el modelo es adecuado por su baja latencia esperada en acelerador dedicado, aunque requiere validación propia del umbral de caída.
- Animación y captura de movimiento de bajo coste: los keypoints 2D sirven como entrada para rigs 2D o como base para reconstrucción 3D con múltiples cámaras, en pipelines de creación de contenido.
- Robótica e interacción persona-máquina: un robot equipado con ARIES-RB puede usar la pose para localizar personas, estimar su orientación y adaptar la navegación o la interacción, sin depender de la nube.
- Deporte y análisis técnico de vídeo: procesando fotogramas con el modo `multi` o los modos `global`, se pueden extraer secuencias de keypoints para analizar técnica de carrera, lanzamiento o gesto deportivo en aplicaciones de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Protocolo |
|---|---|---|---|
| mAP50-95 (keypoints) | 0,58233 | COCO val2017 (5000 muestras) | coco/coco-keypoint-map@1 |
| Retención de mAP50-95 | 98,04 % | COCO val2017 | respecto al modelo de referencia |

Los datos provienen del release check 1.5.1 (run `20261205T101716Z-149bc6bc`, toolchain `2ce0bc8a4676`). No se han publicado en la información disponible resultados comparativos con otros modelos ni métricas de latencia o throughput.

## Requisitos de hardware

- El artefacto está compilado para el acelerador ARIES-RB de Mobilint; no se documenta su ejecución en GPU convencionales (NVIDIA/AMD) ni en CPU.
- VRAM estimada: no disponible. El tamaño del fichero MXQ es de ~14,2 MB, pero la memoria de trabajo del acelerador no se especifica.
- GPU recomendadas: no aplica para el formato MXQv7; para el modelo base Ultralytics YOLOv8s-pose en formato estándar, cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior) es suficiente, aunque este dato no está confirmado en la información proporcionada.
- Opciones de despliegue: runtime de Mobilint sobre ARIES-RB; para el modelo base, Ultralytics ofrece exportación a ONNX, TensorRT y OpenVINO, pero no se confirma que este repositorio incluya esos formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (mAP keypoints COCO) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv8s-pose (MXQv7) | no disponible | no aplica | 0,58233 (mAP50-95, release check) | AGPL-3.0 | Hugging Face (artefacto MXQ para ARIES-RB) |
| Ultralytics YOLOv8s-pose (base) | no disponible en la información | no aplica | no disponible en la información | AGPL-3.0 | GitHub Ultralytics / pip |
| Otras variantes YOLOv8-pose (m/l/x) | no disponible | no aplica | no disponible en la información | AGPL-3.0 | GitHub Ultralytics |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas como MediaPipe Pose, OpenPose o RTMPose.

## Limitaciones y advertencias

- El artefacto está ligado al acelerador ARIES-RB y al toolchain de Mobilint; no es directamente utilizable en PyTorch, ONNX Runtime o TensorRT sin pasar por el modelo base.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos cerrados requiere evaluar el cumplimiento o negociar licencia con Ultralytics.
- Modelo de visión 2D: no estima profundidad, pose 3D ni tracking temporal; los keypoints ocluidos tienen menor fiabilidad.
- Riesgo de falsos positivos y negativos en escenas con oclusiones severas, multitudes densas o condiciones de iluminación adversas, habitual en modelos YOLOv8s de tamaño reducido.
- No se documentan sesgos específicos, pero al entrenarse sobre COCO hereda los sesgos de representación de ese conjunto (predominio de personas en contextos occidentales y deportivos).
- El número de descargas (8) y likes (0) indica un artefacto de nicho con poca validación comunitaria; conviene verificar el SHA-256 antes de desplegarlo.
- No hay información sobre cuantización exacta (INT8, FP16) ni sobre degradación esperada en dominios distintos de COCO.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv8s-pose
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/pose_estimation/YOLOv8s_pose
- Ultralytics (modelo base): https://github.com/ultralytics/ultralytics
