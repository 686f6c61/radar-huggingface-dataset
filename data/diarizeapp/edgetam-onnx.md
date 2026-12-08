# diarizeapp/edgetam-onnx

## Resumen

EdgeTAM ONNX es una exportación a formato ONNX del modelo EdgeTAM de Meta (facebook/EdgeTAM), un modelo de segmentación de vídeo interactiva del tipo "Track Anything" (SAM 2 optimizado para dispositivo). El modelo original se ha dividido en dos artefactos ONNX: un codificador visual (`vision_encoder.onnx`) y un codificador de prompts junto con el decodificador de máscaras (`prompt_encoder_mask_decoder.onnx`), lo que permite ejecutar la inferencia mediante ONNX Runtime en hardware heterogéneo, incluyendo dispositivos móviles y NPU.

El modelo resuelve el problema de la segmentación y el seguimiento de objetos en vídeo a partir de prompts interactivos (puntos o cajas), lo que lo hace adecuado para tareas de rotoscopia y edición de vídeo asistida. La exportación está mantenida por el equipo de diarizeapp para su integración en la aplicación `diarize`, donde se emplea un sistema de resolución de modelos adaptado al hardware disponible.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar segmentación de vídeo interactiva en local, sin depender de infraestructura en la nube, gracias a un backbone optimizado para dispositivos de recursos limitados y a un formato de pesos ONNX ampliamente soportado. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de imagen (backbone) más codificador de prompts y decodificador de máscaras, exportado a ONNX (basado en facebook/EdgeTAM) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible (el repo principal contiene pesos ONNX; existe un repo complementario QNN para NPU) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`vision_encoder.onnx`, `prompt_encoder_mask_decoder.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la estela de SAM 2 (Segment Anything Model 2) aplicado a vídeo, con un diseño orientado a la eficiencia en dispositivos. Se compone de dos partes diferenciadas: un codificador visual que procesa cada fotograma y extrae características, y un codificador de prompts que, junto con el decodificador de máscaras, genera la máscara del objeto a partir de indicaciones del usuario (puntos o cajas). La exportación a ONNX separa ambos componentes en dos grafos independientes, lo que facilita su despliegue con ONNX Runtime y permite reutilizar el codificador visual entre fotogramas.

No se dispone de información detallada sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO, ya que la model card de esta exportación no los incluye y no se ha proporcionado la model card del modelo base. La innovación principal de esta versión es la conversión a ONNX y la división en artefactos independientes, junto con la existencia de un repositorio complementario (`diarizeapp/edgetam-onnx-qnn`) orientado a aceleración en NPU.

## Capacidades

- Segmentación de objetos en imágenes y vídeo a partir de prompts interactivos (puntos o cajas).
- Seguimiento de objetos a lo largo de secuencias de vídeo (video object segmentation).
- Generación de máscaras de alta calidad para tareas de rotoscopia y edición.
- Ejecución en dispositivo mediante ONNX Runtime, sin necesidad de GPU dedicada.
- Integración con el ecosistema `diarize` para resolución automática de modelos según el hardware.
- Compatibilidad con aceleración en NPU a través del repositorio QNN complementario.
- No soporta generación de texto, razonamiento, código ni tool calling (es un modelo puramente visual).

## Casos de uso

- Rotoscopia asistida en edición de vídeo: el modelo permite al editor seleccionar un objeto con un punto o una caja y generar una máscara que se propaga por los fotogramas, reduciendo el trabajo manual en postproducción.
- Eliminación de fondos en vídeo en tiempo real: al ejecutarse en dispositivo con ONNX Runtime, puede integrarse en aplicaciones de edición o videollamadas para separar al sujeto del fondo sin enviar datos a la nube.
- Seguimiento de objetos en aplicaciones móviles: el backbone optimizado para móvil permite segmentar y seguir objetos en la cámara del teléfono, útil en apps de realidad aumentada o análisis deportivo.
- Anotación automática de datasets de visión: el modelo puede generar máscaras iniciales que luego se revisan manualmente, acelerando la creación de datasets de segmentación.
- Análisis de vídeo de vigilancia: seguimiento de personas u objetos concretos en secuencias grabadas, con procesamiento local que evita problemas de privacidad.
- Herramientas de accesibilidad: selección y resaltado de objetos en pantalla o en vídeo mediante indicaciones simples, útil para usuarios con dificultades motoras.
- Integración en pipelines de edición automatizada: combinado con el repositorio QNN, puede desplegarse en dispositivos con NPU para procesar vídeo de forma eficiente en términos energéticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,1 GB, lo que sugiere un modelo ligero apto para dispositivos con recursos limitados.
- GPU recomendadas: no disponible; el modelo está pensado para ejecución en dispositivo (CPU, GPU integrada o NPU) mediante ONNX Runtime.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido del repositorio, aunque no se especifican requisitos exactos.
- Opciones de despliegue: ONNX Runtime (principal), con soporte adicional para NPU mediante el repositorio `diarizeapp/edgetam-onnx-qnn`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EdgeTAM ONNX (este) | no disponible | no aplica | Segmentación de vídeo interactiva | Apache 2.0 | ONNX en Hugging Face |
| facebook/EdgeTAM | no disponible | no aplica | Segmentación de vídeo interactiva | no disponible en la información | Hugging Face (modelo base) |
| SAM 2 (Meta) | no disponible | no aplica | Segmentación de imágenes y vídeo | no disponible en la información | Hugging Face |
| SAM (Meta) | no disponible | no aplica | Segmentación de imágenes | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo es exclusivamente visual: no procesa texto ni mantiene conversaciones, por lo que no debe evaluarse como un modelo de lenguaje.
- La calidad de la segmentación depende de la precisión de los prompts (puntos o cajas); indicaciones ambiguas pueden producir máscaras incorrectas.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento en dominios específicos (por ejemplo, vídeo médico o aéreo).
- El rendimiento en vídeo puede degradarse en escenas con oclusiones prolongadas, cambios bruscos de iluminación o movimiento rápido.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base facebook/EdgeTAM antes de un uso comercial, ya que esta exportación deriva de él.
- La ausencia de benchmarks publicados impide garantizar umbrales de calidad en producción; se recomienda validar con datos propios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una exportación reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/diarizeapp/edgetam-onnx
- Modelo base: https://huggingface.co/facebook/EdgeTAM
- Repositorio complementario QNN: https://huggingface.co/diarizeapp/edgetam-onnx-qnn
- Perfil del autor: https://huggingface.co/diarizeapp
