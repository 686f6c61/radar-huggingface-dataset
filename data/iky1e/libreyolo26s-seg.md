# iky1e/LibreYOLO26s-seg

## Resumen

LibreYOLO26s-seg es un modelo de segmentación de instancias sobre imágenes, perteneciente a la familia LibreYOLO26, que detecta objetos en 80 clases de COCO y genera una máscara binaria independiente para cada instancia, incluso cuando varias comparten etiqueta. El modelo original en PyTorch, de autoría de Xuban Ceccon, se publica bajo la organización LibreYOLO.

La variante catalogada aquí, con ID `iky1e/LibreYOLO26s-seg`, es una conversión a Core ML FP16 realizada por Kyle Howells con dimensiones de imagen fijas y metadatos de modelo Swift. El objetivo es la inferencia de segmentación de instancias directamente en iOS 17+ y macOS 14+ con el paquete Swift LibreYOLO26, devolviendo caja, etiqueta de clase y máscara binaria recortada por objeto.

Es relevante ahora porque permite ejecutar segmentación de instancias de calidad cercana al PyTorch FP32 original (49,78 frente a 49,81 mask AP sobre 100 imágenes de validación de COCO) en dispositivos Apple con un binario de 19,82 MB y 8,20 ms de latencia mediana en M4 de 16 GB, frente a 33,58 ms del PyTorch FP32 sobre MPS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no detalla backbone ni cabezales); YOLO de segmentación de instancias, conversión Core ML con dimensiones fijas |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen fija de 640 × 640 píxeles |
| Tipos de cuantizacion | FP16 (Core ML); el modelo base PyTorch se distribuye en FP32 |
| Idiomas soportados | No disponible (modelo de visión; 80 clases COCO) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlpackage` (compilado a `.mlmodelc` por Xcode); el modelo base en PyTorch `.pt` |

## Arquitectura y entrenamiento

No se ofrece información en la documentación disponible sobre la arquitectura interna de LibreYOLO26s-seg (backbone, número de capas, cabezales de detección y de máscara ni resolución de las máscaras). Por el nombre y la tarea (instancia de segmentación con 80 clases COCO, variante "small") se trata de un detector-segmentador del tipo YOLO moderno, pero no hay detalle publicado en la información proporcionada.

Tampoco se detallan los datos de entrenamiento, el número de tokens (no aplica al ser visión), la composición del dataset, ni si se usaron técnicas de ajuste por refuerzo. La contribución de esta publicación concreta es exclusivamente la conversión a Core ML FP16 con imagen fija de 640 × 640 y metadatos para Swift, manteniendo los pesos originales de `LibreYOLO26s-seg.pt` para inferencia. Para entrenamiento o ajuste fino se remite al repositorio upstream LibreYOLO26.

## Capacidades

- Segmentación de instancias sobre imágenes: detecta objetos de 80 clases COCO y produce una máscara binaria independiente por instancia.
- Detección con caja delimitadora (bounding box) y etiqueta de clase por objeto.
- Salida de máscaras recortadas en coordenadas de la imagen fuente medidas desde la esquina superior izquierda; los píxeles de primer plano valen 1 y los de fondo 0.
- Ejecución en dispositivo en iOS 17+ y macOS 14+ mediante el paquete Swift LibreYOLO26 versión 0.1.0.
- API Swift que gestiona el preprocesado y devuelve, por objeto, caja, etiqueta y máscara recortada (`mask.rect`, `mask.pixels`).
- Entrada de imagen fija de 640 × 640 píxeles.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión general más allá de segmentación COCO, audio ni modo "pensamiento".

## Casos de uso

- **Cámaras y vídeo en iOS/macOS con segmentación por instancia en tiempo real**: el modelo se carga una vez fuera del hilo principal y se reutiliza entre fotogramas; con 8,20 ms de latencia mediana en M4, permite segmentar objetos individuales (por ejemplo, varias personas o varios vehículos distinguidos entre sí) a frecuencia de vídeo.
- **Edición de imagen en apps nativas**: al devolver máscaras recortadas en coordenadas de la imagen fuente, la app puede aplicar selecciones por objeto (recortar, sustituir fondo, retocar) colocando cada recorte en `mask.rect` sobre la imagen original.
- **Análisis de inventario o aforos desde dispositivo**: conteo de instancias de clases COCO (personas, vehículos, animales, mobiliario) sin enviar la imagen a la nube, útil en entornos con requisitos de privacidad.
- **Asistencia visual en accesibilidad**: localizar y delinear objetos para verbalizar su cantidad, posición y contorno en aplicaciones de apoyo a personas con discapacidad visual, con inferencia local en iPhone/iPad/Mac.
- **Automatización de flujos macOS con atajos o scripts Swift**: segmentar capturas o lotes de imágenes en un Mac para tareas de organización de archivos, medición de áreas o recorte automático.
- **Prototipado rápido de pipelines de visión**: usar la versión Core ML para validar en dispositivo antes de integrar la versión PyTorch en producción, manteniendo coherencia de salida (mask AP 49,78 frente a 49,81).

## Benchmarks y rendimiento

| Pipeline | Latencia mediana | mask AP |
|---|---:|---:|
| Swift · Core ML FP16 | 8,20 ms | 49,78 |
| Python · PyTorch FP32 sobre MPS | 33,58 ms | 49,81 |

Condiciones de medida: las puntuaciones se calculan sobre 100 imágenes etiquetadas de la validación de COCO; la latencia es la mediana de 30 llamadas en caliente sobre una sola imagen en un Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado, pero excluyendo decodificación de archivo y carga del modelo. La model card advierte que estos subconjuntos y tiempos dependen del hardware y pueden diferir de la validación completa y de otros dispositivos. No se han publicado resultados de benchmarks adicionales (box AP, máscara por clase, MMLU, HumanEval u otros) en la información disponible.

## Requisitos de hardware

- **VRAM/memoria**: el paquete Core ML ocupa 19,82 MB en disco; el consumo de memoria en ejecución no está publicado, pero cabe holgadamente en la memoria unificada de cualquier dispositivo Apple compatible.
- **GPU/hardware recomendado**: Apple Silicon en general; las medidas se tomaron en un Apple M4 de 16 GB con memoria unificada.
- **Compatibilidad mínima**: iOS 17+ o macOS 14+ (requisito de la ruta de inferencia con Core ML y Swift).
- **Plataformas no Apple**: esta variante concreta (.mlpackage) no es directamente ejecutable en GPUs NVIDIA; para Linux/Windows se debe usar el modelo base PyTorch (`LibreYOLO/LibreYOLO26s-seg`).
- **Opciones de despliegue**: Core ML con el paquete Swift LibreYOLO26 0.1.0 (y apps de ejemplo LibreYOLO26-Swift-Examples); en el modelo base, PyTorch (posiblemente con MPS, como se usó en la comparación). No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- **Latencia y throughput**: 8,20 ms por imagen de 640 × 640 en Swift/Core ML FP16 sobre M4 (mediana de 30 ejecuciones); 33,58 ms en Python/PyTorch FP32 sobre MPS en el mismo equipo. El throughput no está publicado explícitamente.

## Comparativa con modelos similares

| Modelo | Tarea | Entrada | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| iky1e/LibreYOLO26s-seg (Core ML FP16) | Segmentación de instancias, 80 clases COCO | 640 × 640 | Apache 2.0 | Core ML para iOS/macOS; 19,82 MB | mask AP 49,78 (100 imgs), 8,20 ms en M4 |
| LibreYOLO/LibreYOLO26s-seg (PyTorch FP32) | Segmentación de instancias, 80 clases COCO | No disponible | Apache 2.0 | PyTorch (multiplataforma) | mask AP 49,81 (100 imgs), 33,58 ms en MPS sobre M4 |
| Otras variantes de la colección LibreYOLO26 (30 modelos según la model card) | Segmentación de instancias | No disponible | No disponible | Core ML/Swift | No disponible |
| Modelos alternativos de segmentación COCO (p. ej. familias YOLO-Seg o Mask R-CNN) | Segmentación de instancias | Variable | Variable | Variable | No disponible en la información proporcionada |

No se han proporcionado datos suficientes para comparar con otros modelos de la misma categoría fuera de la familia LibreYOLO26.

## Limitaciones y advertencias

- La entrada es fija de 640 × 640 píxeles; las imágenes de otras resoluciones deben redimensionarse, lo que puede afectar a objetos pequeños o muy grandes.
- Solo cubre las 80 clases de COCO; no reconoce categorías fuera de ese conjunto ni texto, rostros ni atributos.
- Las puntuaciones están medidas sobre un subconjunto de 100 imágenes de validación y no sobre el conjunto completo; pueden no reflejar el rendimiento real en escenarios de producción.
- El modelo devuelve máscaras binarias recortadas; la reconstrucción a la imagen fuente depende de colocar cada recorte en `mask.rect` correctamente.
- La conversión Core ML es solo para inferencia; no sirve para entrenamiento o ajuste fino. Para ello se debe usar el repositorio upstream LibreYOLO26.
- La licencia Apache 2.0 permite uso comercial, pero requiere conservar la licencia y los avisos; véase `NOTICE` para créditos. No se documentan restricciones adicionales.
- Este repositorio es un paquete reempaquetado por un tercero (iky1e / Kyle Howells) a partir del modelo de LibreYOLO; la mantenibilidad y actualizaciones dependen del autor de la conversión.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; aparte de las clases COCO, el modelo puede heredar sesgos de los datos de entrenamiento originales, no detallados.
- Riesgo de alucinación: no aplica en el sentido de un LLM, pero pueden producirse detecciones falsas o máscaras imprecisas, especialmente con oclusiones o clases poco representadas. No hay umbrales de confianza documentados en la model card.
- No se especifican requisitos de rendimiento mínimo ni perfil de memoria en ejecución para dispositivos más antiguos que M4.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/iky1e/LibreYOLO26s-seg
- Modelo base en PyTorch: https://huggingface.co/LibreYOLO/LibreYOLO26s-seg
- Repositorio upstream LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paquete Swift LibreYOLO26: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos de benchmarks: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Colección de los 30 modelos LibreYOLO26: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
- Pesos originales `.pt` (referencia de commit): https://huggingface.co/LibreYOLO/LibreYOLO26s-seg/blob/d6341bd430c5267758dcbd1cbe54de6fc27ff361/LibreYOLO26s-seg.pt
