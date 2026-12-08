# alivecat/yoloe-11l-pf-mnn

## Resumen

YOLOE-11L-PF para MNN es una conversión a formato MNN del modelo de detección de objetos YOLOE-11L-Seg-PF, publicado por el usuario alivecat. Se trata de una exportación "detection-only" en FP16 que elimina la rama de segmentación y la capacidad de prompts de texto del modelo original, fijando un vocabulario cerrado de 4.585 nombres de clase. El resultado es un grafo MNN con formas estáticas (640x640 de entrada, 8.400 detecciones candidatas) pensado para inferencia eficiente en entornos MNN.

El modelo base es jameslahm/yoloe, desarrollado por los autores de YOLOE (THU-MIG), una familia de detectores abiertos que unifica detección, segmentación y vocabulario abierto. Esta conversión concreta parte de un grafo ONNX intermedio publicado por talmago y aplica un adaptador que selecciona los tensores de detección y sustituye el postprocesado dinámico por formas fijas. Es relevante para desarrolladores que necesitan desplegar detección de objetos con vocabulario cerrado sobre el runtime MNN, especialmente en dispositivos con recursos limitados, a cambio de renunciar a máscaras de instancia y a prompts personalizados.

El repositorio es pequeño (0,1 GB) y contiene únicamente el detector en FP16 junto con el fichero de etiquetas. No es un modelo entrenado desde cero ni un fine-tune en sentido estricto: es un cambio de formato con recorte funcional, distribuido bajo licencia AGPL-3.0 heredada del proyecto original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLOE (detector de vocabulario cerrado, familia YOLO), exportado a MNN |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantización | FP16 (exportación principal); no se documentan otras variantes |
| Idiomas soportados | no disponible (las clases del vocabulario fijo están en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MNN (`detector.mnn`) + `labels.txt` |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLOE-11L-Seg-PF, un detector de la familia YOLO con cabeza de segmentación y modo "prompt-free" (vocabulario fijo predefinido en lugar de prompts de texto en tiempo de inferencia). El modelo original se entrena sobre datasets de detección y segmentación estándar, pero esta conversión no aporta información sobre el proceso de entrenamiento, el número de tokens ni la composición del dataset; esos datos corresponden al modelo base jameslahm/yoloe y no se detallan en la model card de esta exportación.

La innovación técnica de esta ficha es el cambio de formato: el adaptador `prepare_yoloe11l_pf.py` verifica cada etiqueta contra el grafo ONNX intermedio (SHA-256 `11de39944111e4d36f76916f9096a7e393028152503a5d112ee0bef1feb0599c`), selecciona los tensores de detección y reemplaza el postprocesado dinámico por formas fijas. La entrada se letterboxea a 640x640 con padding 114 y se escala a [0, 1]. La salida son tres tensores: `boxes` [1, 8400, 4] en coordenadas de píxel de entrada (izquierda, arriba, derecha, abajo), `scores` [1, 8400] y `class_codes` [1, 8400, 5]. El ID de clase se decodifica como `block * 1024 + 1024 - rank` para el bloque ganador con rank positivo, iterando los bloques en orden. El decodificador de referencia usa umbral de score 0,25, NMS class-aware con IoU 0,70 y hasta 300 detecciones por imagen.

## Capacidades

- Detección de objetos con vocabulario cerrado de 4.585 clases, sin necesidad de prompts en tiempo de inferencia.
- Salida de cajas delimitadoras en coordenadas de la imagen de entrada, con scores por detección.
- Postprocesado determinista con formas fijas, adecuado para runtimes embebidos y móviles vía MNN.
- No produce máscaras de instancia (la rama de segmentación fue eliminada en la conversión).
- No acepta prompts de texto personalizados ni vocabulario abierto.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la visión.
- Capacidades multilingües: no disponibles; las etiquetas del vocabulario fijo están en inglés.

## Casos de uso

- Detección de objetos en dispositivos móviles y embebidos: el formato MNN y la entrada fija de 640x640 permiten desplegar el detector en Android, iOS o Linux embebido con el runtime MNN, sin dependencias de PyTorch.
- Moderación de contenido visual: con 4.585 clases cerradas se pueden filtrar categorías concretas (personas, armas, objetos prohibidos) en pipelines de subida de imágenes, usando el umbral de score 0,25 como filtro inicial.
- Análisis de inventario y retail: detección de productos en estanterías o almacenes, aprovechando el vocabulario amplio y la salida de hasta 300 detecciones por imagen.
- Automatización de control de calidad industrial: inspección de piezas o defectos visibles en líneas de producción, con inferencia local de baja latencia sobre hardware modesto.
- Preprocesado para pipelines de visión: generación de regiones de interés (cajas) que alimentan etapas posteriores de OCR, clasificación o seguimiento, al ser un detector "detection-only" rápido y ligero.
- Prototipado rápido en investigación: evaluación de un detector de vocabulario cerrado en formato MNN para comparar latencia y precisión frente a otras exportaciones (ONNX, TensorRT) sin reentrenar.
- Aplicaciones de accesibilidad: descripción de escenas basada en las clases detectadas, integrada en apps móviles que ya usan MNN para otras tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repo pesa 0,1 GB en FP16, por lo que la inferencia cabe holgadamente en GPUs de consumo y en muchos SoCs móviles.
- GPU recomendadas: no se especifican; al ser un modelo de detección pequeño en FP16, es apto para GPUs de consumo (RTX 3060 en adelante) y para aceleradores integrados compatibles con MNN.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de memoria libre, aunque no se documentan cifras exactas.
- Opciones de despliegue: runtime MNN (versión 3.6.0 del conversor Python para la exportación); no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOE-11L-PF (MNN, esta ficha) | no disponible | 640x640 fijo | no disponible | AGPL-3.0 | Hugging Face (alivecat) |
| YOLOE-11L-Seg-PF (original, jameslahm/yoloe) | no disponible | dinámico, con segmentación y prompts | no disponible | AGPL-3.0 | Hugging Face (jameslahm) |
| YOLOE-11L-Seg-PF ONNX (talmago) | no disponible | dinámico | no disponible | AGPL-3.0 | Hugging Face (talmago) |

No se dispone de datos de benchmarks para establecer comparaciones cuantitativas con alternativas como YOLOv8 o YOLO11 estándar; la comparativa se limita a variantes de la misma familia.

## Limitaciones y advertencias

- La conversión elimina la rama de segmentación: no genera máscaras de instancia, solo cajas.
- No acepta prompts de texto personalizados; el vocabulario está fijado a 4.585 clases y el orden del fichero `labels.txt` forma parte de la interfaz, por lo que un desajuste rompe la decodificación de clases.
- La decodificación de `class_codes` es no trivial (fórmula `block * 1024 + 1024 - rank`); implementaciones incorrectas producen etiquetas erróneas.
- Riesgo de alucinación inherente a los detectores: pueden aparecer falsos positivos, mitigables con el umbral de score 0,25 y NMS IoU 0,70 del decodificador de referencia.
- Sesgos: no documentados en la model card; dependen del dataset de entrenamiento del modelo base jameslahm/yoloe.
- Licencia AGPL-3.0: impone obligaciones copyleft fuertes para uso en red y distribución; revisar antes de integrar en productos comerciales cerrados.
- El modelo tiene 0 descargas y 1 like en el momento de la ficha; no hay evidencia de validación comunitaria ni de pruebas de producción.
- No se documentan idiomas soportados ni métricas de latencia; la idoneidad para un despliegue concreto debe validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alivecat/yoloe-11l-pf-mnn
- Modelo base YOLOE: https://huggingface.co/jameslahm/yoloe
- Checkpoint original YOLOE-11L-Seg-PF: https://huggingface.co/jameslahm/yoloe/blob/b584da188a198a2e6aa0e013d3fef6d55b212603/yoloe-11l-seg-pf.pt
- Grafo ONNX intermedio (talmago): https://huggingface.co/talmago/yoloe.onnx/blob/4ea526e5f1962d756e5cc7e13360ba5008a0d672/yoloe-11l-seg-pf.onnx
- Repositorio YOLOE (THU-MIG): https://github.com/THU-MIG/yoloe
