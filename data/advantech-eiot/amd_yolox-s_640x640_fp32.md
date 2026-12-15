# Advantech-EIOT/AMD_yolox-s_640x640_FP32

## Resumen

Repositorio de distribución del detector de objetos YOLOX-s en formato ONNX FP32, preparado por Advantech-EIOT para su plataforma AMD VisionAI (Ryzen AI). No es un modelo entrenado por Advantech: los pesos son los oficiales de Megvii (`yolox_s.pth`), exportados a ONNX con la decodificación de rejillas y strides integrada en el propio grafo. El modelo detecta las 80 clases de COCO y se distribuye como artefacto de inferencia listo para CPU e iGPU de AMD.

La relevancia de esta ficha es práctica: se trata de un export ONNX de un detector anchor-free consolidado (YOLOX-s), con interfaz de entrada y salida documentada de forma explícita y sin cuantización. Es útil para pipelines de visión artificial en dispositivos edge con hardware AMD, donde el formato ONNX y la salida ya decodificada simplifican la integración.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño declarado de 0.0 GB, lo que sugiere que el artefacto puede no estar subido o que la métrica no se ha actualizado. No se ha publicado reevaluación de precisión para esta conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLOX-s (detector anchor-free, familia YOLO con cabeza desacoplada) |
| Parámetros totales | no disponible (YOLOX-s está en el orden de 9 M, dato no declarado en la ficha) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 640x640) |
| Tipos de cuantización | FP32 (sin cuantización; se menciona FP32 como único formato distribuido) |
| Idiomas soportados | no disponible (modelo de visión; etiquetas de clase en inglés en metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17, batch 1, 640x640, sin NMS) |

## Arquitectura y entrenamiento

YOLOX-s es un detector de objetos de una etapa, anchor-free, con cabeza desacoplada (separación entre rama de clasificación y rama de regresión) y asignación dinámica de etiquetas (SimOTA). Fue propuesto por Megvii en el artículo arXiv:2107.08430 y entrenado sobre COCO con 80 clases. El modelo original es un `yolox_s.pth` publicado por Megvii.

Advantech no ha reentrenado ni cuantizado el modelo. La conversión se realizó exportando desde el árbol de código de YOLOX (rama main, 2026-11-19) con los pesos oficiales. La decodificación de YOLOX (rejillas y strides) se mantiene dentro del grafo ONNX, de modo que la salida ya está en coordenadas de píxel de la imagen de entrada. La comprobación frente al `yolox_s.onnx` oficial de Megvii, tras su decodificación, reporta una diferencia máxima de caja de 0.0013 px. No se declara reevaluación de precisión para esta conversión.

La interfaz del modelo es: entrada `images` de tipo F32 con forma `[1, 3, 640, 640]` en NCHW, orden de canales BGR, rango 0-255 y sin normalización; salida `output0` de tipo F32 con forma `[1, 84, 8400]`, donde las cuatro primeras componentes son `cx, cy, w, h` en píxeles de entrada y las 80 restantes son puntuaciones de clase (objectness multiplicado por probabilidad de clase). No incluye NMS. Los nombres de clase de COCO están en los metadatos del modelo bajo la clave `names`.

## Capacidades

- Detección de objetos en imágenes para las 80 clases de COCO.
- Salida ya decodificada en coordenadas de píxel (`cx, cy, w, h`) y puntuaciones por clase, lo que evita implementar la decodificación de rejillas en el cliente.
- Inferencia con batch fijo de 1 y resolución fija de 640x640.
- No incluye NMS: el postprocesado (umbral de confianza, IoU y supresión de no máximos) debe aplicarse fuera del modelo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Inspección visual en línea de producción: el modelo detecta objetos y defectos genéricos de las clases COCO sobre imágenes de cámara a 640x640; al estar en ONNX FP32 y con decodificación integrada, se integra en la cadena de captura sin dependencias de frameworks de entrenamiento.
- Vigilancia y conteo en edge con hardware AMD: ejecución en CPU o iGPU de plataformas Ryzen AI, donde el formato ONNX y la ausencia de cuantización simplifican el despliegue inicial antes de optimizar.
- Automatización de inventario y logística: detección de cajas, paquetes y objetos en cintas transportadoras; el batch 1 y la resolución fija encajan con un flujo de vídeo por fotograma.
- Preprocesado para pipelines de analítica: usar las detecciones como etapa previa de recorte (ROI) para modelos de clasificación o reconocimiento posteriores.
- Prototipado y validación de cámaras: verificación rápida de calidad de imagen y encuadre mediante detecciones sobre escenas conocidas de COCO.
- Benchmark de rendimiento en dispositivos AMD: comparar latencia de CPU frente a iGPU con un artefacto FP32 de referencia y sin cuantización, antes de decidir una versión cuantizada.
- Sistemas de asistencia a la conducción en prototipos: detección de peatones, vehículos y señales de las clases COCO en entornos de laboratorio, con la advertencia de que no es un modelo validado para producción en seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha del autor solo declara una comprobación numérica frente al ONNX oficial de Megvii (diferencia máxima de caja de 0.0013 px) y no aporta métricas de precisión (mAP) ni de latencia para esta conversión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser FP32 con entrada `[1, 3, 640, 640]`, el consumo es reducido y cabe en memoria de iGPU y CPU.
- GPU recomendadas: el autor indica AMD P100 para CPU / iGPU; no se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con soporte ONNX Runtime; no se aportan medidas concretas.
- Opciones de despliegue: ONNX Runtime (CPU e iGPU AMD), con postprocesado NMS externo; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de visión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOX-s ONNX FP32 (este repo) | no disponible en la ficha (familia YOLOX-s) | Imagen 640x640, batch 1 | Sin mAP declarado; diferencia de 0.0013 px frente al ONNX oficial | Apache-2.0 | Hugging Face, ONNX |
| YOLOX-s oficial (Megvii) | no disponible en la ficha | Imagen 640x640 | Referencia del export; sin mAP en esta información | Apache-2.0 | GitHub de Megvii, `.pth` y `.onnx` |
| Otros detectores COCO de una etapa (p. ej. familias YOLO posteriores) | no disponible | Variable | no disponible | variable | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No incluye NMS: sin postprocesado externo, la salida contiene múltiples cajas solapadas por objeto.
- Preprocesado estricto: entrada NCHW, BGR, rango 0-255 y sin normalización; cualquier desviación degrada las detecciones.
- Resolución y batch fijos (640x640, batch 1): no admite entradas dinámicas sin reexportar.
- Solo 80 clases de COCO; no cubre clases personalizadas ni dominios específicos sin reentrenamiento.
- Sin reevaluación de precisión declarada para esta conversión; la única garantía es la equivalencia numérica de cajas frente al ONNX oficial.
- Sesgos conocidos: los pesos se entrenaron con imágenes de COCO procedentes de Flickr bajo licencias diversas; no se documentan análisis de sesgo.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y detecciones espurias con umbrales bajos de confianza.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación del aviso de copyright de Megvii; las imágenes de COCO tienen licencias heterogéneas.
- Repositorio con 0 descargas y tamaño declarado de 0.0 GB: conviene verificar que el archivo `yolox-s_640x640_fp32.onnx` está realmente disponible antes de integrarlo.
- No es un modelo validado para aplicaciones críticas de seguridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Advantech-EIOT/AMD_yolox-s_640x640_FP32
- Repositorio YOLOX (Megvii): https://github.com/Megvii-BaseDetection/YOLOX
- Artículo YOLOX: https://arxiv.org/abs/2107.08430
- Pesos oficiales `yolox_s.pth`: https://github.com/Megvii-BaseDetection/YOLOX/releases/download/0.1.1rc0/yolox_s.pth
- Licencia YOLOX: https://github.com/Megvii-BaseDetection/YOLOX/blob/main/LICENSE
