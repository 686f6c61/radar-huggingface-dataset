# ernestchu/jetlink-diorama

## Resumen

Jetlink Diorama es un repositorio de artefactos de inferencia para el sistema de segmentación semántica del proyecto de código abierto Jetlink, una herramienta de asistencia a la conducción derivada del ecosistema openpilot. El autor, ernestchu, publica aquí los pesos exportados del modelo Mask2Former con backbone ResNet-50, entrenado sobre el dataset Mapillary Vistas, junto con el manifiesto `diorama.json` que consumen las aplicaciones nativas de Jetlink para macOS e iPhone. No se trata de un modelo de lenguaje, sino de un modelo de visión por computador orientado a la segmentación de escenas viales sobre fotogramas de cámara corregidos geométricamente.

El repositorio incluye dos formatos de despliegue: un grafo ONNX (`diorama_seg.onnx`) y un programa CoreML en precisión fp16 (`diorama_seg.mlpackage`), además de una conversión a la librería `transformers` bajo el directorio `r50-semantic/mask2former/`. El modelo recibe un fotograma YUV empaquetado de dimensiones 6×128×256 en float16 y ejecuta el post-procesado internamente, de modo que la salida llega ya resuelta al consumidor.

La relevancia de esta ficha es acotada: se trata de un artefacto de distribución de pesos de terceros con licencia mixta, con solo 6 descargas y sin pipeline declarado. Resulta útil como referencia para quienes integren Jetlink o quieran reutilizar un Mask2Former ResNet-50 preentrenado en Mapillary Vistas en formato ONNX o CoreML, pero no constituye un modelo novedoso ni publica evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mask2Former con backbone ResNet-50 (segmentación semántica) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | fp16 en la exportación CoreML; ONNX en el grafo publicado (precisión no detallada) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | mixta: código MIT, pesos CC BY-NC 4.0 sujetos además a los términos de Mapillary Vistas; DD3D bajo MIT |
| Formato de pesos | ONNX, CoreML (`.mlpackage`), safetensors y configuración de `transformers` en `r50-semantic/` |
| Entrada | fotograma YUV empaquetado 6×128×256 en float16 |
| Dataset de entrenamiento | Mapillary Vistas (segmentación semántica) |
| Tamaño del repositorio | 2.5 GB |

## Arquitectura y entrenamiento

El modelo principal es un Mask2Former con backbone ResNet-50, una arquitectura de segmentación basada en transformers con consultas de máscara y atención enmascarada sobre características multi-escala. Los pesos provienen del model zoo oficial de Mask2Former (identificador 49189528_1) y fueron entrenados por el equipo de Facebook Research sobre Mapillary Vistas en su variante semántica. Jetlink no ha reentrenado el modelo: se limita a exportarlo y a adaptar el preprocesado y el post-procesado al formato de fotograma de openpilot.

El pipeline de exportación consta de dos pasos documentados en el repositorio de Jetlink: `python -m diorama.convert_r50` convierte los pesos originales al formato de la librería `transformers`, y `python -m diorama export` genera los artefactos ONNX y CoreML que se publican aquí. El grafo incorpora el post-procesado interno, lo que simplifica la integración en las aplicaciones cliente. El repositorio conserva además artefactos históricos de DD3D (VoVNet-99, KITTI, del TRI-ML) que ya no se ejecutan, y en el historial del repositorio quedan ficheros de una versión anterior basada en Mask2Former Swin-L con panóptico de Mapillary Vistas.

## Capacidades

- Segmentación semántica de escenas viales sobre fotogramas de cámara corregidos (warped) de openpilot.
- Clasificación por píxel de las clases definidas en `diorama.json`, junto con la definición de la cámara asociada.
- Preprocesado y post-procesado integrados en el grafo: la entrada es un tensor YUV 6×128×256 en float16 y la salida ya viene resuelta.
- Ejecución nativa en dispositivos Apple mediante CoreML en fp16, y ejecución portable mediante ONNX Runtime.
- Conversión disponible a `transformers` para inspección o reutilización fuera del pipeline de Jetlink.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Asistencia a la conducción en el ecosistema openpilot: el modelo segmenta la escena para alimentar la lógica de percepción de Jetlink en macOS e iPhone, aprovechando el formato de fotograma nativo del sistema.
- Prototipado de percepción vial en dispositivos Apple: el `.mlpackage` en fp16 permite ejecutar segmentación en tiempo real en iPhone o Mac sin infraestructura de servidor.
- Evaluación de Mask2Former ResNet-50 sobre Mapillary Vistas: los pesos en `r50-semantic/mask2former/` sirven como punto de partida reproducible para comparar variantes de backbone o de resolución de entrada.
- Integración en pipelines ONNX multiplataforma: `diorama_seg.onnx` puede desplegarse con ONNX Runtime en Linux o Windows para tareas de segmentación de escenas viales en vehículos o simuladores.
- Investigación en conducción autónoma de bajo coste: al ser un modelo pequeño con backbone ResNet-50, encaja en vehículos experimentales con cómputo limitado.
- Docencia y demostraciones de segmentación semántica: el par ONNX/CoreML y el manifiesto `diorama.json` facilitan montar una demo funcional sin entrenar nada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de mIoU, latencia ni throughput, ni comparaciones con otras variantes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Por el tamaño del backbone (ResNet-50) y la resolución de entrada (128×256), la huella es reducida, pero no se publica cifra.
- GPU recomendadas: no disponibles. El formato CoreML está pensado para Apple Silicon y iPhone; el ONNX puede ejecutarse en CPU o en GPU discreta mediante ONNX Runtime.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo y la resolución de entrada, aunque no hay confirmación oficial.
- Opciones de despliegue: CoreML (apps nativas de Jetlink), ONNX Runtime y la librería `transformers` para la conversión publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jetlink Diorama (este repo) | Mask2Former + ResNet-50 | YUV 6×128×256 fp16 | Mixta (MIT + CC BY-NC 4.0) | ONNX, CoreML, `transformers` |
| Mask2Former oficial (model zoo) | Mask2Former + ResNet-50 / Swin-L | RGB variable | CC BY-NC 4.0 | PyTorch |
| Versión previa del repo (Swin-L panóptico) | Mask2Former + Swin-L | RGB variable | CC BY-NC 4.0 | Solo en el historial del repositorio |
| DD3D (VoVNet-99, KITTI) | Detección 3D monocular | RGB | MIT | ONNX/CoreML en este repo, sin uso |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Los pesos están bajo CC BY-NC 4.0: no se permite uso comercial sin licencia adicional, y además aplican los términos de Mapillary Vistas sobre los datos de entrenamiento.
- La licencia del repositorio es mixta; conviene revisar cada artefacto por separado antes de redistribuirlo.
- El modelo está entrenado exclusivamente sobre Mapillary Vistas, por lo que su dominio se limita a escenas viales y su generalización a otros entornos no está documentada.
- La resolución de entrada es muy baja (128×256), lo que limita la precisión en objetos pequeños o lejanos.
- No hay métricas publicadas de calidad ni de robustez frente a condiciones adversas (lluvia, noche, deslumbramiento).
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí de segmentación errónea en clases poco representadas del dataset.
- Los artefactos DD3D incluidos ya no se ejecutan y no deben considerarse parte funcional del sistema.
- El repositorio tiene un mantenimiento incierto (6 descargas, 0 likes) y depende del proyecto Jetlink para su documentación y pipeline de exportación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ernestchu/jetlink-diorama
- Repositorio de Jetlink: https://github.com/zoompilot/jetlink
- Documentación de Diorama: `docs/diorama.md` en el repositorio de Jetlink
- Model zoo de Mask2Former: https://github.com/facebookresearch/Mask2Former/blob/main/MODEL_ZOO.md
- Dataset Mapillary Vistas: https://www.mapillary.com/dataset/vistas
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- DD3D (TRI-ML): https://github.com/TRI-ML/dd3d
