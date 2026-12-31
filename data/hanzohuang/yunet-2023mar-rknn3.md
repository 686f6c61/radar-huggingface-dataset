# HanzoHuang/YuNet-2023mar-RKNN3

## Resumen

YuNet-2023mar-RKNN3 es una conversión del detector de rostros YuNet de marzo de 2023, publicado en OpenCV Zoo, a formato RKNN3 en FP16 para ejecutarse en la NPU nativa del SoC Rockchip RK3572. El autor del repositorio es HanzoHuang y el artefacto se distribuye como un grafo `yunet.rknn` acompañado de los pesos `yunet.weight`, con licencia MIT.

El modelo resuelve la detección de rostros en imágenes: devuelve, por cada cara, una caja delimitadora, una puntuación de confianza y cinco puntos clave faciales (landmarks). No realiza reconocimiento de identidad ni identificación biométrica de personas. Su relevancia es de despliegue en el borde: permite ejecutar detección facial sobre hardware Rockchip sin pasar por GPU ni CPU de propósito general.

La ficha se basa únicamente en la model card del repositorio. No se proporcionan datos de tamaño de parámetros, longitud de contexto (es un detector de imágenes, no un modelo de lenguaje), idiomas ni benchmarks generales de precisión o rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de rostros YuNet (OpenCV Zoo, marzo de 2023), red de detección con cabezas múltiples a tres escalas (strides 8, 16 y 32) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión sobre imagen de entrada; no es un modelo de lenguaje) |
| Tipos de cuantizacion | FP16 (grafo RKNN3 con pesos separados) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; la detección facial es independiente del idioma) |
| Licencia | MIT (incluye aviso `UPSTREAM-LICENSE.txt` del proyecto original) |
| Formato de pesos | `.rknn` (grafo) y `.weight` (pesos), para runtime RKNN3 1.1.0 |

## Arquitectura y entrenamiento

El modelo es una conversión del YuNet de marzo de 2023 de OpenCV Zoo a un grafo RKNN3 con precisión FP16 y pesos separados. La entrada esperada es un tensor `uint8` en orden de canales BGR con forma `(1, 3, 640, 640)`, con valores de píxel en el rango [0, 255]; la CLI de prueba 1.1 espera NCHW y convierte el layout internamente. La red produce 12 cabezales agrupados en clasificación, objectness, offset de caja y offset de 10 valores de landmarks, con strides 8, 16 y 32 en ese orden.

El postprocesado indicado por el autor combina clasificación y objectness mediante media geométrica, filtra puntuaciones por encima de 0,6 y aplica supresión de cajas solapadas con IoU de 0,3. Se verifica la fidelidad de la conversión comparando con la implementación ONNX en CPU: diferencia máxima de caja de 0,1034 px y diferencia máxima de landmark de 0,0444 px. El autor no detalla los datos de entrenamiento originales de YuNet, el número de tokens ni si hubo ajuste por refuerzo; esos datos no están disponibles en la información proporcionada.

## Capacidades

- Detección de rostros en imágenes: devuelve caja delimitadora por cara.
- Puntuación de confianza por detección (los ejemplos muestran 0,945049 para una única cara).
- Cinco landmarks faciales por rostro, con coordenadas referidas a la imagen original.
- Procesamiento de imágenes de entrada de 640 × 640 píxeles en formato BGR `uint8`.
- Ejecución sobre la NPU nativa del SoC Rockchip RK3572 con el runtime RKNN3 1.1.
- Inferencia vía el ejecutable de proveedor `rknn3_model_test`, que debe instalarse por separado y estar en `PATH`.

## Casos de uso

- Detección facial en dispositivos empotrados Rockchip RK3572: integración del grafo `yunet.rknn` en una aplicación que capture fotogramas de cámara y llame al runtime RKNN3 para obtener cajas y landmarks sin depender de GPU.
- Aplicaciones de control de acceso o verificación de presencia: obtener la caja del rostro y los cinco landmarks como paso previo a un módulo de reconocimiento o de verificación de vitalidad, teniendo en cuenta que el modelo no identifica personas.
- Procesado de galerías de imágenes en el borde: aplicar el filtro de confianza de 0,6 y la supresión con IoU de 0,3 para descartar detecciones débiles en lotes de fotos almacenadas localmente.
- Anonimización de rostros: usar las cajas detectadas para aplicar desenfoque o difuminado sobre caras antes de exportar o publicar imágenes.
- Alineación facial previa a etapas posteriores: los cinco puntos clave permiten estimar rotación y escala para normalizar recortes antes de alimentar otro modelo de análisis facial.
- Validación de pipelines de conversión de modelos a RKNN3: comparar las salidas en NPU con la referencia ONNX en CPU usando las diferencias reportadas (0,1034 px en caja y 0,0444 px en landmark) como criterio de aceptación.
- Prototipado local en placas de desarrollo: el autor incluye un script de demostración en Python 3 con NumPy y OpenCV que invoca `rknn3_model_test` y decodifica los 12 cabezales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales en la información disponible. El autor solo documenta verificaciones acotadas a entradas concretas:

| Entrada | Resultado verificado |
|---|---|
| Imagen con una cara | Una detección con confianza 0,945049 |
| Imagen en negro | Cero detecciones |
| Comparación con ONNX en CPU | Diferencia máxima de caja de 0,1034 px y diferencia máxima de landmark de 0,0444 px |

El propio autor advierte que estos resultados describen únicamente las entradas listadas y que la precisión general y el throughput no se han medido.

## Requisitos de hardware

- Hardware de destino: SoC Rockchip RK3572 con NPU nativa; runtime Rockchip RKNN3 1.1.0.
- VRAM: no disponible (modelo de borde para NPU integrada, no requiere VRAM de GPU dedicada).
- GPU recomendadas: no aplica; el artefacto está compilado para la NPU del RK3572 y no se ofrece variante ONNX ni de otro backend en este repositorio.
- Ejecución en GPU de consumo: no disponible; no consta soporte en este paquete.
- Opciones de despliegue: runtime RKNN3 con el ejecutable `rknn3_model_test` (a instalar por separado y añadir a `PATH`), o integración directa del grafo `yunet.rknn` y los pesos `yunet.weight` en una aplicación que use la API RKNN3. La carga del grafo requiere los pesos correspondientes de la misma revisión.
- Latencia y throughput: no disponibles; el autor no midió rendimiento general.

## Comparativa con modelos similares

| Modelo | Formato / destino | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| YuNet-2023mar-RKNN3 (este repositorio) | RKNN3 FP16 para NPU Rockchip RK3572 | BGR `uint8`, `(1, 3, 640, 640)` | MIT | Hugging Face; 0 descargas y 0 likes en el momento de la consulta |
| YuNet marzo 2023 (OpenCV Zoo, origen) | ONNX y opciones del repositorio OpenCV Zoo | Imagen redimensionada; interfaz `FaceDetectorYN` | MIT | GitHub OpenCV Zoo |
| Otras variantes RKNN de YuNet para Rockchip | RKNN para otras generaciones de NPU | No disponible en esta ficha | No disponible | No disponible |

La información disponible no permite comparar métricas de precisión ni de rendimiento con terceros.

## Limitaciones y advertencias

- El modelo solo detecta rostros: no identifica ni verifica personas.
- El autor no ha medido precisión general ni throughput; las únicas cifras verificadas corresponden a una imagen con una cara y a una imagen en negro.
- El tamaño del repositorio aparece como 0,0 GB y el paquete está atado al runtime RKNN3 1.1.0 y al SoC RK3572; no se garantiza compatibilidad con otras versiones del runtime ni con otras NPU de Rockchip.
- El grafo y los pesos deben proceder de la misma revisión; mezclarlos puede producir resultados incorrectos.
- La entrada debe redimensionarse directamente a 640 × 640 sin normalizar los píxeles (rango [0, 255]) y en BGR; cualquier otra preparación altera las salidas.
- Los umbrales recomendados (0,6 de confianza y 0,3 de IoU) son los usados en la verificación del autor; no se documenta sensibilidad ni calibración para otros umbrales.
- No se documentan sesgos demográficos ni el comportamiento ante caras ocluidas, de perfil o de baja resolución.
- Licencia MIT: permite uso comercial con atribución y sin garantía; el repositorio incluye el aviso de licencia original del proyecto upstream.
- El repositorio tiene 0 descargas y 0 likes, y se creó y actualizó el 2026-12-31; no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HanzoHuang/YuNet-2023mar-RKNN3
- Directorio de artefactos RK3572 FP16: https://huggingface.co/HanzoHuang/YuNet-2023mar-RKNN3/tree/main/RK3572/fp16
- Aviso de licencia del proyecto original: https://huggingface.co/HanzoHuang/YuNet-2023mar-RKNN3/blob/main/UPSTREAM-LICENSE.txt
- Modelo original YuNet en OpenCV Zoo: https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet
