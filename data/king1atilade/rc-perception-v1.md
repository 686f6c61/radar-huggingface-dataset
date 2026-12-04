# king1atilade/rc-perception-v1

## Resumen

rc-perception-v1 es un modelo de percepción visual para robótica desarrollado por el equipo Astro en el contexto del certamen Reality Check. Se trata de una red ResNet-34 con una FPN ligera que predice 33 mapas de calor (heatmaps) de keypoints a stride 4 sobre una vista RGB de 640x360 píxeles, junto con offsets sub-celda, altura de keypoint y la pose de reposo de la pieza. Los keypoints cubren los centros de 13 clases de tornillería, la cabeza y la punta del perno, las esquinas y caras de las tuercas, los asientos y esquinas del bloque del utillaje, y puntos de la muñeca del robot.

El modelo no es un LLM ni un modelo generativo de texto: es un componente de percepción para un banco de trabajo robótico (UR12e) denominado Reality Check fastener bench. Su función es estimar la pose del utillaje, las posiciones de los asientos y, para cada pieza, su clase, pose, posición y guiñada (yaw), a partir de observaciones de cámaras de muñeca y laterales. El módulo `perception/` eleva los keypoints a planos conocidos y fusiona las vistas de muñeca, izquierda y derecha.

La relevancia de este modelo es acotada: es un artefacto de competición con 0 descargas y 0 likes, entrenado íntegramente con datos sintéticos y liberado bajo CC-BY-4.0. Resulta útil como referencia para pipelines de percepción 6D en manipulación robótica con keypoints, pero no es un modelo de propósito general ni está pensado para producción fuera del banco descrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-34 con FPN ligera; cabezas de heatmaps a stride 4, offsets sub-celda, altura de keypoint y pose de reposo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 640x360 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo visual, sin procesamiento de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `model.pt` (state_dict de PyTorch, carga con `torch.load(..., weights_only=True)`); metadatos en `meta.json` |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-34 (inicializada desde `timm/resnet34.a1_in1k`, Apache-2.0) con una FPN ligera. Produce 33 mapas de calor de keypoints a stride 4 sobre una resolución de 640x360, además de offsets sub-celda, altura de keypoint y la pose de reposo de la pieza. El módulo `perception/` eleva los keypoints a planos conocidos y fusiona las vistas de muñeca, izquierda y derecha; la pose de la cámara de muñeca es exacta por propriocepción, mientras que las cámaras laterales se autocalibran a partir de puntos del robot y del utillaje.

El entrenamiento es completamente sintético, renderizado con el `rc_engine` del pack de concursantes (MuJoCo 4.0.1, EGL, sin MSAA, JPEG q90, mismo codificador que las observaciones). La aleatorización incluye el perfil público de variación más uno ampliado: iluminación, tintes, las cuatro salas, cámaras laterales con ±2 cm/±2° y utillaje con ±5 cm/±20°. Las escenas incluyen señuelos de desorden y todas las piezas del kit en posición tumbada, de pie, de canto y asentada, con puntos de vista de muñeca aleatorios. No se usaron datos ocultos de la tarea. No se documenta RLHF, DPO ni fases de ajuste fino adicionales.

## Capacidades

- Detección de keypoints densa: 33 mapas de calor que cubren 13 clases de tornillería, cabeza y punta de perno, esquinas y caras de tuerca, asientos y esquinas de bloque del utillaje y puntos de muñeca.
- Estimación de pose 6D por pieza: clase, pose, posición y yaw a partir de la fusión multivista.
- Estimación de pose del utillaje y de las posiciones de los asientos.
- Regresión de offsets sub-celda y altura de keypoint para refinamiento de precisión.
- Fusión de tres vistas (muñeca, izquierda, derecha) con autocalibración de las cámaras laterales.
- Integración con observaciones del entorno `/act` mediante `Perception(dir).estimate(obs)`.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente perceptivo.

## Casos de uso

- Localización de tornillería en banco de ensamblaje: el modelo predice los centros de las 13 clases de fastener y sus poses, lo que permite a un planificador de agarre seleccionar la pieza correcta y calcular la aproximación.
- Recogida y colocación (pick-and-place) de piezas: la estimación de posición y yaw de cada pieza asentada, tumbada o de canto permite al robot calcular el agarre con la pinza Robotiq 2F-140 sin necesidad de visión adicional.
- Calibración de cámaras laterales en célula robotizada: la autocalibración a partir de puntos del robot y del utillaje permite desplegar cámaras de bajo coste sin procedimiento de calibración manual externo.
- Verificación de estado del utillaje: la predicción de la pose del fixture y de las posiciones de los asientos permite detectar desalineaciones o piezas mal asentadas antes de la manipulación.
- Generación de datos sintéticos para percepción: el pipeline de renderizado con MuJoCo y la aleatorización documentada sirven como receta reproducible para entrenar detectores de keypoints en otros bancos de trabajo.
- Investigación en percepción 6D con keypoints: el modelo y el módulo de fusión multivista son una referencia concreta para comparar estrategias de elevación a planos conocidos y fusión de vistas.
- Integración en bucles de control: la salida estructurada (clase, pose, posición, yaw) se puede consumir directamente por un controlador de movimiento para tareas de atornillado o ensamblaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0.1 GB, lo que sugiere un modelo compacto apto para GPU de gama media, pero no se confirma.
- GPU recomendadas: no disponible. Por la arquitectura (ResNet-34 con FPN ligera sobre 640x360) es razonable esperar que quepa en GPU de consumo, pero no hay datos que lo confirmen.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del repositorio (0.1 GB) apunta a que sí, pero no se dispone de medición.
- Opciones de despliegue: PyTorch nativo (`torch.load` con `weights_only=True`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rc-perception-v1 | ResNet-34 + FPN para keypoints | no disponible | Imagen 640x360 RGB | CC-BY-4.0 | Hugging Face |
| FoundationPose | Estimación de pose 6D | no disponible | RGB-D | no disponible | Repositorio de investigación |
| MegaPose | Estimación de pose 6D | no disponible | RGB | no disponible | Repositorio de investigación |
| DOPE | Detección de pose por keypoints | no disponible | RGB | no disponible | Repositorio de investigación |

No se dispone de datos de rendimiento comparativo entre rc-perception-v1 y estas alternativas en la información proporcionada; la comparativa es únicamente categórica.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos del `rc_engine`; la transferencia a imágenes reales no está validada y el dominio de aplicación es el banco UR12e descrito.
- Depende de la geometría conocida del utillaje y de los planos de elevación; cambios en el fixture o en la disposición de cámaras requieren recalibración o reentrenamiento.
- La autocalibración de cámaras laterales asume visibilidad de puntos del robot y del utillaje; oclusiones severas pueden degradar la fusión multivista.
- Riesgo de alucinación en el sentido de detecciones espurias de keypoints en escenas con desorden no representado en el entrenamiento.
- Sin soporte de lenguaje, tool calling ni razonamiento multi-paso; no es adecuado para tareas fuera de la percepción geométrica.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es obligatorio mantener la atribución de SimReady Hardware (projectsim), la descripción UR12e (BSD-3-Clause), el modelo Robotiq 2F-140 (BSD-2-Clause), los assets de robosuite (MIT) y la inicialización `timm/resnet34.a1_in1k` (Apache-2.0).
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria ni mantenimiento documentado.
- No se documentan sesgos demográficos ni de otro tipo, pero tampoco se documenta ninguna evaluación de robustez fuera del dominio sintético.

## Enlaces

- Hugging Face: https://huggingface.co/king1atilade/rc-perception-v1
- SimReady Hardware (projectsim): https://huggingface.co/datasets/projectsim/simready-hardware
- Inicialización `timm/resnet34.a1_in1k`: https://huggingface.co/timm/resnet34.a1_in1k
