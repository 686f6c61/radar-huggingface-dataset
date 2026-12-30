# iky1e/LibreYOLO26s

## Resumen

LibreYOLO26s es un modelo de deteccion de objetos de la familia LibreYOLO26, en su variante small, entrenado sobre el conjunto COCO (80 clases) y distribuido originalmente en PyTorch por LibreYOLO. Esta ficha corresponde a la conversion a Core ML que ha publicado iky1e, un paquete FP16 con dimensiones de entrada fijas (640 x 640) pensado para ejecutarse en dispositivos Apple con iOS 17 o macOS 14 en adelante.

La relevancia de este artefacto no esta en el modelo base, sino en la conversion: el peso total de los paquetes Core ML es de 18,67 MB y, segun las mediciones del autor de la conversion, alcanza 6,30 ms de latencia mediana en un Apple M4 con 16 GB de memoria unificada, frente a 23,59 ms del original en PyTorch FP32 sobre MPS. El modelo resuelve la deteccion de objetos por imagen con salida de cajas axis-aligned, etiqueta de clase y puntuacion de confianza.

Los pesos conservan la licencia Apache 2.0, lo que permite uso comercial y redistribucion. La conversion solo sirve para inferencia: el entrenamiento y el ajuste fino deben hacerse sobre el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LibreYOLO26, detector de objetos; no se detalla si es transformer o CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 640 x 640 px) |
| Tipos de cuantizacion | FP16 (Core ML) |
| Idiomas soportados | no disponible (modelo de vision; no hay etiquetas linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage, compilado por Xcode a .mlmodelc) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna ni sobre el entrenamiento en la documentacion disponible. Se sabe que el modelo base es LibreYOLO/LibreYOLO26s, un detector de objetos que cubre las 80 clases de COCO y que el autor original es Xuban Ceccon. El modelo original se distribuye en PyTorch (`LibreYOLO26s.pt`) y la version de esta ficha es una conversion a Core ML FP16 realizada por Kyle Howells con dimensiones de imagen fijas y metadatos de modelo para Swift.

El paquete Core ML expone la deteccion con salida de cajas delimitadoras axis-aligned, etiqueta de clase y confianza. La biblioteca Swift asociada (LibreYOLO26 for Swift, version 0.1.0) se encarga del preprocesado y devuelve las coordenadas mapeadas a los pixeles de la imagen original medidas desde la esquina superior izquierda. No se indica si el entrenamiento del modelo base uso datos adicionales, RLHF/DPO ni tecnicas de decodificacion especulativa; tampoco se concreta la funcion de perdida o el numero de tokens o imagenes de entrenamiento.

## Capacidades

- Deteccion de objetos en imagenes: localiza instancias de las 80 clases de COCO y devuelve una caja por deteccion.
- Salida estructurada: cajas delimitadoras axis-aligned, etiqueta de clase y confianza por deteccion.
- Preprocesado integrado: la API Swift asume entradas de 640 x 640 px y gestiona el escalado y el mapeo a pixeles de origen.
- Ejecucion en dispositivo: optimizado para inferencia local en iOS 17+ y macOS 14+ mediante Core ML.
- Procesamiento en tiempo real: latencias medidas de 6,30 ms por imagen en Apple M4, compatible con flujos por fotograma.
- No dispone de generacion de texto, tool calling, capacidades multimodales conversacionales ni modo de razonamiento, al tratarse de un detector de objetos.

## Casos de uso

- Deteccion de objetos en apps iOS: integrar el `.mlpackage` en el target de Xcode y llamar a `YOLO26Detection.predict(_:)` sobre cada `CGImage` para dibujar cajas sobre la vista de camara o sobre fotos de la libreria.
- Analisis de video en tiempo real en macOS: cargar el modelo una vez fuera del hilo principal y reutilizarlo entre fotogramas, aprovechando los 6,30 ms de latencia soure un M4 para mantener un flujo fluido de deteccion.
- Etiquetado automatico de imagenes en local: generar propuestas de cajas y clases sobre un lote de imagenes antes de la revision humana, sin enviar datos a servidores externos.
- Control de calidad visual en entornos Apple: inspeccionar imagenes o fotogramas de camaras asociadas a un Mac para detectar presencia o ausencia de clases concretas y disparar alertas.
- Asistencia a la accesibilidad: describir la presencia y ubicacion de objetos en el campo de vision de la camara para aplicaciones que necesitan informar sobre el entorno.
- Prototipado de pipelines de vision: usar el modelo como referencia rapida de deteccion con API de alto nivel antes de decidir si se necesita un modelo mayor o un ajuste fino con el original en PyTorch.

## Benchmarks y rendimiento

| Pipeline | Latencia | box AP |
|---|---:|---:|
| Swift · Core ML FP16 | 6,30 ms | 59,91 |
| Python · PyTorch FP32 en MPS | 23,59 ms | 59,29 |

Las puntuaciones corresponden a 100 imagenes de validacion de COCO etiquetadas, y la latencia es la mediana de 30 llamadas en caliente con una sola imagen, en un Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado pero excluyendo la carga del modelo y la decodificacion de ficheros. El autor advierte de que estos resultados parciales y las latencias dependen del hardware y pueden diferir de la validacion completa. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM: 18,67 MB de paquetes Core ML en FP16, lo que implica una huella en memoria muy reducida; no se detalla el consumo pico en inferencia.
- Hardware recomendado: Apple Silicon (mediciones oficiales en Apple M4 con 16 GB de memoria unificada). Requiere iOS 17+ o macOS 14+.
- GPU de escritorio: no aplica de forma directa, ya que el artefacto es Core ML; para NVIDIA o AMD habria que usar el modelo original en PyTorch.
- Opciones de despliegue: Core ML en apps de Apple con la biblioteca Swift LibreYOLO26 (version 0.1.0); el modelo base puede desplegarse con PyTorch u otros runtimes, aunque no se detallan en la documentacion disponible.
- Latencia y throughput: 6,30 ms medianos por imagen en Core ML FP16 sobre M4 (aproximadamente 158 imagenes por segundo en regimen de llamada individual en caliente, segun la medicion citada), y 23,59 ms con PyTorch FP32 sobre MPS.
- Cabe en dispositivos consumer: si, en iPhone y Mac con Apple Silicon que cumplan los requisitos de sistema operativo indicados.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| LibreYOLO26s (Core ML FP16, esta ficha) | no disponible | 640 x 640 | Apache 2.0 | Core ML | 59,91 box AP (subconjunto de 100 imagenes COCO); 6,30 ms en M4 |
| LibreYOLO26s (PyTorch original) | no disponible | no disponible | Apache 2.0 | PyTorch (.pt) | 59,29 box AP (mismo subconjunto); 23,59 ms en M4 con MPS |
| Otras variantes LibreYOLO26 | no disponible | no disponible | Apache 2.0 (segun la coleccion) | no disponible | no disponible |

La coleccion del autor incluye 30 modelos de la familia LibreYOLO26; no se dispone de especificaciones ni resultados de cada variante en la informacion proporcionada. No se han encontrado comparaciones con otros detectores de la misma categoria en la documentacion disponible.

## Limitaciones y advertencias

- Alcance de clases limitado: solo detecta las 80 clases de COCO; no reconoce categorias fuera de ese conjunto.
- Resolucion de entrada fija de 640 x 640 px en la conversion Core ML, lo que condiciona objetos muy pequenos o imagenes de resolucion muy alta.
- Las puntuaciones de 59,91 y 59,29 de box AP se han medido sobre un subconjunto de 100 imagenes de validacion de COCO, no sobre el conjunto completo, por lo que no son directamente comparables con cifras publicadas sobre validacion completa.
- Las latencias son especificas de un Apple M4 con 16 GB de memoria unificada; pueden variar en otros dispositivos y versiones de sistema operativo.
- El artefacto es solo para inferencia: no permite entrenamiento ni ajuste fino; para ello debe usarse el LibreYOLO26 original en PyTorch.
- No se dispone de informacion sobre sesgos del modelo base, composicion del dataset de entrenamiento ni comportamiento en dominios distintos del de COCO.
- Riesgo de falsos positivos y falsos negativos propio de un detector de un solo estadio; la confianza devuelta por la API debe filtrarse con umbrales adecuados en produccion.
- La conversion usa FP16, lo que puede introducir pequenas diferencias numericas respecto al modelo FP32 original.
- La licencia Apache 2.0 permite uso comercial y redistribucion, pero conviene revisar el fichero NOTICE del repositorio para respetar las atribuciones de los creditos originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iky1e/LibreYOLO26s
- Modelo base: https://huggingface.co/LibreYOLO/LibreYOLO26s
- Fichero de pesos original: https://huggingface.co/LibreYOLO/LibreYOLO26s/blob/1457a12306f7685184d8f9a0270efd595de1f7b7/LibreYOLO26s.pt
- Coleccion de 30 modelos LibreYOLO26: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
- Repositorio LibreYOLO26 (upstream): https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
- Biblioteca Swift LibreYOLO26: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Resultados y protocolo de comparativa: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
