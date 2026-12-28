# Ambarella/YOLO26

## Resumen

YOLO26 es una familia de modelos de visión en tiempo real desarrollada por Ultralytics, distribuida en este repositorio por Ambarella en su variante YOLO26s (Small) para detección de objetos. El modelo cubre un rango amplio de tareas de visión por computador, incluyendo detección, segmentación de instancias y semántica, estimación de profundidad, clasificación, estimación de pose y detección de objetos orientados.

La innovación principal de esta variante es una cabeza de detección one-to-one end-to-end por defecto que elimina la necesidad de aplicar Non-Maximum Suppression (NMS) durante la inferencia, lo que simplifica el pipeline de despliegue y reduce la latencia en plataformas edge. Está entrenado sobre COCO y procesa entradas a resolución 3x640x640.

El interés de esta publicación concreta reside en que Ambarella proporciona los binarios ya compilados para sus aceleradores de visión (N1-655, X7, CV7, CV72 y CV75) con activaciones en fp16, integrándose con Cooper SDK 3.0.0 y Cooper Foundry 3.0. El repositorio tiene un tamaño de 0.0 GB y registra 42 descargas, sin likes, en el momento de la consulta.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de detección en tiempo real (familia YOLO), cabeza one-to-one end-to-end sin NMS |
| Parámetros totales | No disponible (variante Small; no se especifica el recuento exacto) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión; resolución de entrada 3x640x640) |
| Tipos de cuantización | Activaciones en fp16 (Activation_fp16) en los binarios para dispositivos Ambarella; no se detallan otros esquemas |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (librería pytorch); binarios específicos .bin para dispositivos Ambarella |

## Arquitectura y entrenamiento

YOLO26s es la variante Small de la familia YOLO26, una arquitectura de detección de objetos en tiempo real orientada a inferencia eficiente end-to-end. La característica técnica destacable es la cabeza de detección one-to-one que, a diferencia de las cabezas one-to-many tradicionales que requieren NMS post-procesado, produce directamente las detecciones finales, eliminando el coste computacional y los parámetros de ajuste asociados a NMS en plataformas edge.

El entrenamiento se realizó sobre el conjunto de datos COCO (COCO 2017) según la model card. No se informa en la información disponible del número de tokens de entrenamiento (no aplica a modelos de visión), de la composición detallada del dataset ni de si hubo etapas de ajuste adicional. Los binarios publicados para los aceleradores Ambarella emplean activaciones en fp16 y están vinculados a Cooper SDK 3.0.0 y Cooper Foundry 3.0.

## Capacidades

- Detección de objetos en tiempo real, tarea principal de esta variante YOLO26s.
- La familia YOLO26 cubre además segmentación de instancias, segmentación semántica, estimación de profundidad, clasificación, estimación de pose y detección de objetos orientados (en variantes/heads correspondientes).
- Inferencia end-to-end sin NMS gracias a la cabeza one-to-one, que simplifica el post-procesado.
- Resolución de entrada 3x640x640, adecuada para flujos de vídeo en tiempo real.
- Compatibilidad con binarios optimizados para dispositivos Ambarella N1-655, X7, CV7, CV72 y CV75.
- No se documentan capacidades de generación de texto, tool calling, razonamiento agente ni capacidad multilingüe: el modelo es exclusivamente de visión.

## Casos de uso

- **Percepción automovilística**: detección en tiempo real de peatones, vehículos y obstáculos en placas Ambarella X7 con activaciones fp16, aprovechando la eliminación de NMS para minimizar la latencia en cámara.
- **Vigilancia y seguridad**: análisis de vídeo continuo a 640x640 donde la cabeza one-to-one end-to-end reduce el coste de post-procesado por fotograma en sistemas multi-cámara.
- **Robótica**: detección de objetos sobre plataformas embebidas con latencia baja, integrando los binarios .bin nativos para CV72 o CV75.
- **Analítica de vídeo industrial**: inspección de líneas de producción en dispositivos N1-655, usando la resolución 640x640 para detectar piezas o defectos en tiempo real.
- **Vehículos aéreos no tripulados (drones)**: detección a bordo en hardware Ambarella de bajo consumo, donde el despliegue sin NMS reduce el presupuesto de cómputo por fotograma.
- **Prototipado y validación en PyTorch**: evaluación del modelo en GPU antes de portarlo a los binarios compilados de Cooper SDK, comparando la salida one-to-one con implementaciones YOLO clásicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la variante YOLO26s con entradas 3x640x640 es una red pequeña de detección y, por su diseño edge, se espera que requiera poca memoria en comparación con modelos de lenguaje, pero no hay cifras publicadas en la información disponible.
- Dispositivos objetivo: Ambarella N1-655, X7, CV7, CV72 y CV75, con binarios dedicados en el repositorio (activaciones fp16).
- Cabe en GPU consumer: no disponible de forma confirmada; las variantes Small de YOLO suelen ejecutarse en GPU de consumo, pero no se aporta dato en la información disponible.
- Opciones de despliegue: Cooper SDK 3.0.0 y Cooper Foundry 3.0 para los dispositivos Ambarella; implementación de referencia en PyTorch mediante el fork de Ultralytics de Ambarella. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un modelo de visión).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto/resolución | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| YOLO26s (Ambarella) | Detección end-to-end sin NMS | Variante Small (parámetros no disponibles) | 3x640x640 | No disponible | Hugging Face + binarios Ambarella | Cabeza one-to-one |
| YOLO26 (Ultralytics, original) | Detección y visión unificada | Varios tamaños | 640x640 | No disponible en la información | GitHub/weights Ultralytics | Modelo de referencia del que deriva este |
| Otras variantes YOLO | Detección con NMS | Diversos | Diversos | No disponible | Varios | Requieren post-procesado NMS |

No se dispone de datos de rendimiento comparativos en la información proporcionada para cuantificar la ventaja frente a otras variantes.

## Limitaciones y advertencias

- La licencia no está indicada en la información disponible; no se puede confirmar el uso comercial sin consultar los términos del autor y de Ultralytics.
- No se han publicado métricas de precisión (mAP, latencia) en la información disponible, por lo que no es posible validar el rendimiento cuantitativo.
- El modelo está entrenado sobre COCO; el rendimiento en dominios muy alejados (industria, médico, nocturno) puede degradarse y no está documentado.
- La eliminación de NMS mediante cabeza one-to-one puede implicar diferencias de comportamiento respecto a cabezas clásicas en escenas muy densas; no hay evidencia publicada en la información disponible.
- No dispone de capacidades de lenguaje, agentes ni tool calling: debe integrarse con otros modelos para pipelines multimodales.
- Los binarios publicados son específicos de hardware Ambarella; el despliegue en otras plataformas requiere usar los pesos PyTorch originales de Ultralytics.
- El tamaño del repositorio figura como 0.0 GB, lo que sugiere que los pesos pueden no estar completos en el repo o no contabilizados; conviene verificar antes de la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/Ambarella/YOLO26
- Paper: https://arxiv.org/abs/2606.03748
- Implementación de referencia (fork Ambarella): https://github.com/Ambarella-Inc/ultralytics
- Pesos originales YOLO26s: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo26s.pt
- Dataset COCO: https://cocodataset.org/#home
- Binario N1-655: https://huggingface.co/Ambarella/YOLO26/blob/main/n1-655_yolo26_s_det_act16.bin
- Binario X7: https://huggingface.co/Ambarella/YOLO26/blob/main/x7_yolo26_s_det_act16.bin
- Binario CV7: https://huggingface.co/Ambarella/YOLO26/blob/main/cv7_yolo26_s_det_act16.bin
- Binario CV72: https://huggingface.co/Ambarella/YOLO26/blob/main/cv72_yolo26_s_det_act16.bin
- Binario CV75: https://huggingface.co/Ambarella/YOLO26/blob/main/cv75_yolo26_s_det_act16.bin
