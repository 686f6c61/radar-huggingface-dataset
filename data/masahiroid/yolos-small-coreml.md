# masahiroid/yolos-small-coreml

## Resumen

yolos-small-coreml es una conversión no oficial a Core ML del modelo de detección de objetos hustvl/yolos-small, publicada por el usuario masahiroid. YOLOS (You Only Look at One Sequence) es un detector que reformula la detección de objetos como una tarea de predicción sobre secuencias con un transformer ViT, eliminando componentes específicos de detección como las anchor boxes o el non-maximum suppression artesanal en el diseño original. Este repositorio empaqueta esa arquitectura en formato Core ML para su ejecución nativa en iOS y macOS mediante el framework de Apple.

El modelo base es un ViT-Small de 30,7 millones de parámetros, por lo que se trata de un detector ligero orientado a dispositivos con recursos limitados. La conversión fija la entrada en 512x864 píxeles en formato NCHW y emplea precisión float16, con un tamaño de repositorio de 0,1 GB. La relevancia actual reside en la posibilidad de desplegar detección de objetos directamente en el ecosistema Apple sin depender de runtimes de Python ni de conversiones ad hoc.

La licencia es Apache 2.0, heredada del modelo original, y el autor declara explícitamente que se trata de una conversión comunitaria sin respaldo de los autores de YOLOS. El modelo está etiquetado para inglés y japonés, aunque al ser un detector de objetos la dimensión lingüística afecta únicamente a la documentación y no a las capacidades del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT-Small (YOLOS, detección como secuencia) |
| Parametros totales | 30,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 512x864) |
| Tipos de cuantizacion | float16 (Core ML mlprogram) |
| Idiomas soportados | en, ja (etiquetas del repositorio; el modelo no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML mlpackage (mlprogram, minimum_deployment_target=macOS14) |

## Arquitectura y entrenamiento

El modelo subyacente es YOLOS-small, un ViT-Small que trata la detección de objetos como una predicción de secuencia sobre parches de imagen más tokens de consulta. La conversión a Core ML parte del checkpoint hustvl/yolos-small y traza el grafo a un programa Core ML en float16. El autor documenta un problema concreto del trazado: las capas `InterpolateInitialPositionEmbeddings` e `InterpolateMidPositionEmbeddings` fuerzan interpolación bicúbica al trazar, pero a la resolución entrenada de 512x864 esa interpolación resultó ser una identidad matemática (error máximo 0,0 antes y después), por lo que ambas se omiten antes de la conversión.

No se proporcionan datos sobre el entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO), más allá de que el modelo base se entrenó sobre COCO, dado que la salida tiene 91 clases COCO más una clase "no object". La innovación técnica destacable de esta ficha es la propia conversión: la eliminación segura de las interpolaciones de posición y la validación numérica contra la referencia en PyTorch fp32.

## Capacidades

- Detección de objetos en imágenes con 91 clases COCO más la clase "no object".
- Salida de 100 predicciones por imagen, cada una con logits de clase (100, 92) y cajas normalizadas en formato (center_x, center_y, width, height).
- Inferencia nativa en iOS y macOS mediante Core ML, sin dependencias de Python en tiempo de ejecución.
- Entrada de tamaño fijo 512x864 en NCHW, con normalización ImageNet estándar (media [0.485, 0.456, 0.406], desviación [0.229, 0.224, 0.225]).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo de visión.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Detección de objetos en aplicaciones iOS: integración directa del mlpackage en una app Swift mediante Vision o Core ML, con inferencia en el dispositivo y sin llamadas a red, adecuado para privacidad y modo offline.
- Procesamiento de fotos en macOS: uso del modelo en herramientas de escritorio para etiquetar o recortar objetos automáticamente, aprovechando el target mínimo macOS 14.
- Preprocesado en pipelines de visión: generación de regiones de interés para etapas posteriores (OCR, clasificación fina) en flujos donde el detector se ejecuta localmente y solo se envían recortes a servicios remotos.
- Prototipado rápido en Xcode: validación de ideas de producto con un detector ligero de 30,7 M de parámetros antes de invertir en un modelo propio o en un detector más pesado.
- Análisis de imágenes en entornos con conectividad limitada: aplicaciones de campo, inspección o documentación visual donde no se puede depender de un servidor.
- Automatización de catalogación de imágenes: conteo y localización de objetos en lotes de fotos con un coste computacional bajo, dado el tamaño reducido del modelo y su ejecución en hardware Apple.
- Evaluación comparativa de despliegue: uso como referencia para medir latencia y precisión de Core ML frente a otros runtimes (PyTorch, ONNX) en el mismo hardware.

## Benchmarks y rendimiento

El autor publica una validación numérica contra la referencia en PyTorch fp32 sobre una imagen de validación de COCO, limitada a los 5 objetos efectivamente detectados:

| Metrica | Resultado |
|---|---|
| Similitud coseno de logits | 0,99975 |
| Tasa de coincidencia de etiquetas | 100% |
| Diferencia absoluta máxima en cajas (normalizado 0-1) | 0,0039 |

No se han publicado resultados de benchmarks estándar (mAP en COCO, latencia, throughput) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido de GPU dedicada; el modelo pesa 0,1 GB en el repositorio y se ejecuta en memoria unificada en dispositivos Apple.
- GPU recomendadas: no disponible; el destino es la Neural Engine y la GPU integrada de chips Apple (serie A y serie M).
- Cabe en cualquier dispositivo Apple compatible con Core ML mlprogram y target macOS 14 / iOS equivalente; no se especifica el requisito mínimo de iOS.
- Opciones de despliegue: Core ML mediante coremltools en Python para pruebas, y el framework Core ML o Vision en apps nativas. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| yolos-small-coreml | 30,7 M | 512x864 fija | Core ML | Apache 2.0 | Conversión comunitaria, validación numérica publicada |
| hustvl/yolos-small | 30,7 M | variable (entrenado a 512x864) | PyTorch/safetensors | Apache 2.0 | Modelo original, referencia fp32 |
| hustvl/yolos-tiny | no disponible en la información | no disponible | PyTorch | Apache 2.0 | Variante menor de la familia YOLOS |
| DETR (ResNet-50) | no disponible en la información | variable | PyTorch | Apache 2.0 | Enfoque precursor de detección como secuencia |

La comparación se limita a la familia YOLOS y al linaje DETR; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está respaldada por los autores de YOLOS ni por Hugging Face; el soporte y el mantenimiento dependen del autor de la conversión.
- Entrada de tamaño fijo 512x864: cualquier imagen debe redimensionarse a esa resolución, lo que puede degradar la detección de objetos pequeños o en relaciones de aspecto muy distintas.
- Precisión float16: aunque la validación reporta alta similitud, la cuantización a fp16 puede introducir diferencias en casos límite no cubiertos por la única imagen de validación publicada.
- Validación limitada: la comparación numérica se hizo sobre una sola imagen de COCO y solo para los 5 objetos detectados, por lo que no constituye una evaluación exhaustiva.
- Sesgos: no se documentan, pero al entrenarse sobre COCO hereda los sesgos de clase y de composición de ese dataset.
- Riesgo de alucinación: en detección de objetos se traduce en falsos positivos; el modelo emite siempre 100 predicciones y requiere umbralización y filtrado posteriores.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar la atribución y el aviso de licencia; conviene revisar también las condiciones del modelo base.
- Dependencia del ecosistema Apple: el mlpackage no es portable a otras plataformas sin reconversión.
- El autor incluye una auditoría de seguridad con model-audit-lite y un ML-BOM; se recomienda revisar SECURITY.md antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/masahiroid/yolos-small-coreml
- Modelo base: https://huggingface.co/hustvl/yolos-small
- Documentación de Core ML: https://developer.apple.com/documentation/coreml
- Herramienta de auditoría: https://github.com/masahiroid/model-audit-lite
- README en japonés: README.ja.md (referenciado en el repositorio)
- Detalles de seguridad: SECURITY.md (referenciado en el repositorio)
