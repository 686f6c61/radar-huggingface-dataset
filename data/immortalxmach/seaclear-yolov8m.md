# immortalxmach/seaclear-yolov8m

## Resumen

SeaClear YOLOv8m es un detector de objetos para basura marina en entornos subacuaticos, desarrollado por el grupo de investigacion de Vijayalakshmi K, Karukamalesh R, Nitesh Viyas P y Adhithyaa V P en el SRM Institute of Science and Technology. Se trata de un pipeline de dos etapas sobre la arquitectura YOLOv8m de Ultralytics: una primera etapa parte de los pesos COCO y se adapta al dominio subacuatico durante 120 epocas, y una segunda etapa refina esos pesos durante 30 epocas adicionales. El modelo se publica junto al articulo "Leakage-Controlled Evaluation of a Two-Stage YOLOv8m Pipeline for Multi-Site Underwater Debris Detection", aceptado en ICECAA 2026.

El modelo aborda la deteccion de residuos y objetos de interes en imagenes capturadas por ROV (vehiculos operados remotamente) en cinco emplazamientos del Mediterraneo. Las 40 categorias originales del dataset SeaClear se consolidan en cuatro grupos gruesos: plastic, metal, foam y other. La contribucion metodologica principal es el control de fuga de datos (data leakage) mediante verificacion por nombre de fichero y MD5 antes de cada paso de entrenamiento y evaluacion, con un split a nivel de fotograma de 80/20.

Es relevante por dos motivos: primero, porque publica una evaluacion honesta que contradice parcialmente los resultados del articulo original (la mejora de la segunda etapa no se reproduce), y segundo, porque expone explicitamente las limitaciones de su protocolo de validacion. El repositorio ocupa 0,1 GB y contiene los pesos de ambas etapas en formato PyTorch (.pt), no en safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (CNN, detector de una etapa, Ultralytics) |
| Parametros totales | no disponible (YOLOv8m estandar de Ultralytics) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 640x640) |
| Tipos de cuantizacion | no disponible (pesos publicados en .pt, sin variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt), dos checkpoints: stage1_best.pt y stage2_best.pt |
| Tamano del repositorio | 0,1 GB |
| Resolucion de entrada | 640x640 (imgsz 640) |
| Numero de clases | 4 grupos (plastic, metal, foam, other) |
| Framework | Ultralytics 8.4.18, PyTorch 2.5.1 |

## Arquitectura y entrenamiento

La arquitectura es YOLOv8m, un detector de objetos de una sola etapa basado en una red troncal CNN con cuello PAN-FPN y cabecera de deteccion desacoplada. No emplea mecanismos de atencion tipo transformer ni arquitecturas hibridas; es un modelo convolucional puro optimizado para inferencia en tiempo real. La entrada se procesa a 640x640 pixeles.

El entrenamiento se estructura en dos etapas. La etapa 1 parte de yolov8m.pt preentrenado en COCO y se adapta al dataset SeaClear durante 120 epocas con el optimizador MuSGD y un learning rate inicial de 1e-2; la mejor epoca fue la 117. La etapa 2 refina los pesos de la etapa 1 durante 30 epocas con AdamW y un learning rate inicial de 1,25e-3. Se uso AMP (precision mixta automatica), batch de 8 y una unica GPU RTX 4060 Laptop. Los datos provienen del SeaClear Marine Debris Dataset (Đuraš et al., Scientific Data 11, 921, 2024): 8.610 fotogramas de ROV a 1920x1080, 31.555 cajas anotadas y 5 emplazamientos (Bistrina, Jakljan, Lokrum, Slano, Marseille). El split es a nivel de fotograma 80/20 (6.888 / 1.722) con semilla 42 y verificacion de fuga por nombre de fichero y MD5.

La innovacion metodologica destacable no es arquitectonica sino de evaluacion: el control estricto de fuga de datos y la publicacion de resultados que no reproducen la mejora de dos etapas del articulo original. En esta reconstruccion, la etapa 2 redujo ligeramente todas las metricas respecto a la etapa 1, y el articulo original habia detenido la etapa 1 prematuramente en la epoca 46.

## Capacidades

- Deteccion de objetos en imagenes subacuaticas capturadas por ROV.
- Clasificacion en cuatro grupos gruesos: plastic, metal, foam y other.
- Inferencia en tiempo real gracias a la arquitectura YOLOv8m.
- Soporte de prediccion por lotes y visualizacion de resultados mediante la API de Ultralytics.
- Exportacion potencial a otros formatos compatibles con Ultralytics (ONNX, TensorRT, etc.), aunque no se publican variantes preconvertidas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla de la deteccion visual.

## Casos de uso

- Monitorizacion de basura marina con ROV: el modelo puede procesar fotogramas en tiempo real para identificar y localizar residuos en misiones de limpieza subacuatica, aprovechando la velocidad de inferencia de YOLOv8m.
- Screening previo a revision humana: dado que las etiquetas son grupos gruesos e impuros, el modelo es adecuado como filtro inicial que marca regiones candidatas para que un operador las revise y clasifique manualmente.
- Inventario de residuos en campanas de muestreo: se puede integrar en pipelines de procesado por lotes de imagenes de ROV para generar estadisticas por grupo (plastic, metal, foam, other) en cada emplazamiento.
- Investigacion en deteccion subacuatica: sirve como baseline reproducible para comparar nuevas tecnicas de deteccion o de control de fuga de datos, dado que el codigo de entrenamiento y los informes de auditoria son publicos (MIT en GitHub).
- Educacion y prototipado: el modelo cabe en una GPU de consumo (RTX 4060 Laptop) y el repositorio es ligero (0,1 GB), lo que facilita su uso en cursos y prototipos de vision por computador.
- Despliegue en aplicaciones web de demostracion: el autor publica una web app en el repositorio de GitHub que puede servir como referencia para integrar el detector en una interfaz de usuario.
- Analisis de fauna y vegetacion subacuatica: el grupo other incluye fauna, vegetacion y partes de ROV, por lo que el modelo puede emplearse para localizar estos elementos, aunque con menor precision semantica.

## Benchmarks y rendimiento

Resultados declarados por el autor (estimaciones de validacion, 1.722 fotogramas, solapamiento train/val = 0). No verificados de forma independiente.

| Metrica | Etapa 1 | Etapa 2 | Articulo S1 | Articulo S2 |
|---|---|---|---|---|
| Precision | 0,943 | 0,923 | 0,889 | 0,930 |
| Recall | 0,909 | 0,902 | 0,866 | 0,884 |
| mAP@0.50 | 0,954 | 0,950 | 0,922 | 0,938 |
| mAP@0.50:0.95 | 0,737 | 0,728 | 0,671 | 0,707 |

Rendimiento por grupo (etapa 2), AP@0.50 / AP@0.50:0.95: plastic 0,945 / 0,731; metal 0,952 / 0,709; foam 0,962 / 0,756; other 0,942 / 0,714. El F1 maximo es 0,91 en torno a una confianza de 0,45.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; YOLOv8m en FP32 a 640x640 suele requerir del orden de 2-3 GB, pero el autor no publica la cifra.
- GPU de entrenamiento utilizada: RTX 4060 Laptop GPU (8 GB de VRAM), con batch 8 y AMP.
- Cabe en GPU de consumo: si, el propio autor entreno en una RTX 4060 Laptop.
- GPU recomendadas para produccion: no disponible; por el tamano del modelo, cualquier GPU con al menos 4-8 GB de VRAM deberia ser suficiente, pero no hay datos oficiales.
- Opciones de despliegue: Ultralytics (Python), con posibilidad de exportacion a ONNX, TensorRT u otros formatos soportados por Ultralytics; no se publican artefactos preconvertidos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@0.50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeaClear YOLOv8m (este) | no disponible (YOLOv8m) | 640x640 | 0,950 (val. estimada) | AGPL-3.0 | Hugging Face |
| YOLOv8m COCO (base) | no disponible (YOLOv8m) | 640x640 | no aplica (otro dominio) | AGPL-3.0 | Ultralytics |
| Alternativas especificas para basura marina | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables especificos para deteccion de basura marina subacuatica en la informacion proporcionada. La comparacion con YOLOv8m COCO no es directa porque el dominio y las clases difieren.

## Limitaciones y advertencias

- Estimaciones dentro de secuencia: aproximadamente el 50% de los fotogramas de validacion tienen un fotograma de entrenamiento a menos de 8 bits de pHash; en Marseille es cerca del 100%. El rendimiento en un emplazamiento no visto no se ha probado.
- No hay conjunto de test reservado: la validacion tambien se uso para seleccionar el checkpoint, lo que infla las metricas.
- Una sola ejecucion y una sola semilla, sin ablacion de aumentacion de datos y sin validacion de campo.
- Grupos de etiquetas gruesos e impuros: el grupo plastic contiene 11 categorias *_plastic mas bottle_glass, rope_fiber, cup_ceramic y snack_wrapper_paper (el 53% no es plastico); el grupo foam contiene solo animal_sponge (un organismo vivo); el grupo other incluye fauna, vegetacion, partes de ROV, desconocido y un 25% de basura no emparejada.
- La mejora de dos etapas del articulo original no se reproduce: en esta reconstruccion la etapa 2 empeora ligeramente todas las metricas.
- Riesgo de alucinacion y falsos positivos inherente a cualquier detector; el autor recomienda usarlo como ayuda de cribado con revision humana.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el codigo que integre el modelo en servicios de red; el uso comercial requiere revisar el cumplimiento. El codigo de entrenamiento es MIT, pero los pesos son AGPL-3.0.
- El dataset SeaClear no se redistribuye y mantiene su propia licencia.
- Sin validacion en campo ni en condiciones de iluminacion, turbidez o profundidad distintas a las del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/immortalxmach/seaclear-yolov8m
- Codigo, auditorias, informes y web app: https://github.com/immortalxmachine/seaclear-yolov8m
- Articulo (PDF): https://drive.google.com/file/d/1au8-MliSrQa7LJpggS-K3vKixpDEJ2Yd/view?usp=sharing
- Dataset SeaClear (referencia): Đuraš et al., Scientific Data 11, 921, 2024 (no se redistribuye en el repositorio)
- Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
