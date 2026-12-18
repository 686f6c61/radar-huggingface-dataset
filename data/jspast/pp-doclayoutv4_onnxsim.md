# jspast/PP-DocLayoutV4_onnxsim

## Resumen

PP-DocLayoutV4_onnxsim es una versión simplificada con onnxsim del modelo de detección de layout documental PP-DocLayoutV4 de PaddlePaddle, exportado a ONNX y publicado por el usuario jspast. El modelo detecta regiones de layout en páginas de documentos (títulos, párrafos, tablas, figuras, fórmulas, referencias, etc.) y calcula el orden de lectura relativo entre las regiones detectadas, una tarea clave en pipelines de OCR y extracción de documentos.

Se trata de un modelo de detección de objetos con 25 clases de layout, entrada fija de 800×800 píxeles y salidas que incluyen detecciones, logits de orden de lectura y geometría de página. La versión publicada mantiene exactamente los mismos pesos, entradas y salidas que el original, pero reduce el grafo de 6759 a 1844 nodos eliminando inicializadores no usados, lo que acelera la carga y la inferencia con OpenCV DNN.

Es relevante porque permite desplegar el modelo con ONNX Runtime o OpenCV DNN sin dependencias de PaddlePaddle, con un coste de inferencia de unos 420 ms en CPU (i5-10400, batch 1), y con una licencia Apache-2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos basado en transformer con decoder de queries (DETR-like), según las salidas de queries y logits de orden de lectura |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (pesos ONNX en precisión original) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafo simplificado con onnxsim v0.8.1) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de detección de objetos tipo DETR: un backbone de visión procesa la imagen de entrada de 800×800 píxeles y un decoder con 300 queries produce las detecciones. Las salidas incluyen, además de las detecciones (clase, score y cuatro esquinas de un cuadrilátero), matrices de logits de orden de lectura relativo y de sucesor directo entre queries, así como la geometría de página (roll, shear, perspectiva kx y ky). Esta combinación permite resolver detección de layout y orden de lectura en una sola pasada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; el modelo base es PaddlePaddle/PP-DocLayoutV4_onnx (commit 70eac53). La única modificación respecto al original es la simplificación del grafo con onnxsim v0.8.1: se pasa de 6759 a 1844 nodos, se eliminan inicializadores no usados y las salidas coinciden con las del original dentro de 1.3e-3 (redondeo de coma flotante por constant folding).

## Capacidades

- Detección de layout documental con 25 clases: abstract, algorithm, aside_text, chart, content, display_formula, doc_title, figure_title, footer, footer_image, footnote, formula_number, header, header_image, image, inline_formula, number, paragraph_title, reference, reference_content, seal, table, text, vertical_text y vision_footnote.
- Detección de regiones con coordenadas en píxeles de la imagen original (cuadriláteros de cuatro esquinas, no solo cajas axis-aligned).
- Cálculo de orden de lectura relativo entre regiones mediante logits antisimétricos (`[i, j] > 0` indica que i se lee antes que j).
- Cálculo de sucesor directo entre regiones mediante logits de sucesión.
- Estimación de geometría de página: rotación (roll), shear, perspectiva (kx, ky) y confianza de cuadrante.
- No incluye reconocimiento de texto (OCR); es exclusivamente un detector de layout.
- No dispone de tool calling, modo thinking, visión generativa ni capacidades multilingües declaradas.

## Casos de uso

- Digitalización de documentos escaneados: el modelo detecta las regiones de layout (texto, tablas, figuras, encabezados) y su orden de lectura, lo que permite segmentar la página antes de pasar cada región por un motor de OCR y reconstruir el documento en orden correcto.
- Extracción de tablas y fórmulas en documentos técnicos: al identificar las clases table, display_formula e inline_formula con coordenadas precisas, se pueden recortar esas regiones y enviarlas a módulos especializados de reconocimiento de tablas o de fórmulas.
- Procesamiento de artículos científicos: las clases abstract, reference, reference_content y formula_number permiten separar secciones y referencias bibliográficas para indexación o extracción de citas.
- Pipeline de OCR en producción con OpenCV DNN: al ser un ONNX simplificado, puede integrarse en aplicaciones C++ o Python que ya usan OpenCV DNN sin añadir PaddlePaddle, con una carga de 0.38 s y una inferencia de 504 ms en CPU (i5-10400, batch 1).
- Análisis de documentos con orientación incorrecta: la salida de geometría de página (roll, shear, perspectiva) permite detectar páginas rotadas o con perspectiva y corregirlas antes del OCR.
- Indexación y búsqueda documental: el orden de lectura calculado a partir de los logits permite generar texto lineal coherente a partir de páginas complejas, útil para motores de búsqueda o RAG sobre documentos escaneados.
- Verificación de sellos y firmas: la clase seal permite localizar sellos en documentos administrativos para validación o auditoría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP u otras métricas) en la información disponible. Sí se publican medidas de latencia en CPU (i5-10400, batch 1) comparando la versión original con la simplificada:

| Escenario | Original | Simplificada |
|---|---:|---:|
| ONNX Runtime: carga | 0.56 s | 0.35 s |
| ONNX Runtime: inferencia | 427 ms | 420 ms |
| OpenCV DNN: carga | 1.21 s | 0.38 s |
| OpenCV DNN: inferencia | 688 ms | 504 ms |

Las salidas de la versión simplificada coinciden con las del original dentro de 1.3e-3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 0.1 GB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; al ser un modelo de 0.1 GB, cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 4090, A100, H100) puede ejecutarlo, aunque los datos publicados son de CPU.
- Cabe en GPU consumer: sí, dado el tamaño del repositorio (0.1 GB).
- Opciones de despliegue: ONNX Runtime y OpenCV DNN (ambos medidos en la model card); también es posible usar el modelo original con PaddleOCR o la implementación de Transformers (PPDocLayoutV4ImageProcessor).
- Latencia y throughput estimados: en CPU i5-10400 con batch 1, 420 ms por imagen con ONNX Runtime y 504 ms con OpenCV DNN. No hay datos de latencia en GPU ni de throughput con batch mayor.
- Entrada fija de 800×800 píxeles RGB, reescalada con interpolación bicúbica sin mantener el ratio de aspecto, escalada a [0, 1] y sin normalización mean/std.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas con otros modelos de detección de layout en la información proporcionada. Como referencia estructural, el modelo base es PaddlePaddle/PP-DocLayoutV4_onnx (mismo modelo sin simplificar, con 6759 nodos frente a 1844); no se dispone de información sobre alternativas como DocLayout-YOLO, LayoutLMv3 o DiT para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No realiza reconocimiento de texto: solo detecta regiones y orden de lectura; necesita un motor de OCR adicional para extraer contenido.
- La entrada es fija a 800×800 con reescalado que no mantiene el ratio de aspecto, lo que puede degradar la detección en documentos con proporciones extremas.
- Las detecciones no aplican umbral ni NMS: se devuelven las 300 mejores parejas (query, clase) por imagen, sin recortar coordenadas a los límites de la imagen; el usuario debe aplicar su propio umbral (por ejemplo, 0.5) y postprocesado.
- El orden de lectura se obtiene a partir de matrices de logits de 300×300; la decodificación correcta requiere seguir la implementación de PPDocLayoutV4ImageProcessor.post_process_object_detection.
- Si solo se necesitan las detecciones, ONNX Runtime sigue calculando las seis salidas; se puede podar el grafo para eliminar las salidas 2 a 5 y ahorrar aproximadamente un 2 % del tiempo de inferencia.
- No se declaran idiomas soportados ni sesgos conocidos; al ser un modelo de visión, el rendimiento puede variar según el tipo de documento y la calidad del escaneo.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; el modelo se distribuye tal cual, sin soporte del autor.
- No hay información sobre el dataset de entrenamiento ni sobre posibles sesgos en la detección de ciertas clases o tipos de documento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jspast/PP-DocLayoutV4_onnxsim
- Modelo base: https://huggingface.co/PaddlePaddle/PP-DocLayoutV4_onnx
- Herramienta onnxsim: https://github.com/onnxsim/onnxsim
