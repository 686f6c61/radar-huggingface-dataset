# ivamic/geocalib-pinhole-onnx

## Resumen

GeoCalib (pinhole) en ONNX es una exportación del modelo de calibración de cámara de una sola imagen GeoCalib, publicado por el autor original en el repositorio cvg/GeoCalib (ECCV 2024). Esta versión concreta, alojada por el usuario ivamic, convierte la red a formato ONNX para poder ejecutarse directamente con OpenCV DNN 5.x sin dependencias de PyTorch ni ONNX Runtime. Su propósito es estimar la orientación de la cámara (roll, pitch) y la longitud focal a partir de una única fotografía, lo que permite, entre otras cosas, nivelar el horizonte en presentaciones de diapositivas.

La exportación elimina el optimizador Levenberg-Marquardt original y conserva únicamente la red neuronal (backbone, codificador de bajo nivel y decodificador de perspectiva), con altura y anchura dinámicas y opset 17. El fichero pesa unos 116 MB y se distribuye bajo licencia CC BY 4.0, la misma que los pesos originales. Es relevante para desarrolladores que necesitan una solución ligera y reproducible de calibración geométrica dentro de pipelines de procesado de imagen en C++ o Python con OpenCV, sin infraestructura de deep learning adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de calibración de cámara de una sola imagen (backbone + codificador de bajo nivel + decodificador de perspectiva), exportada a ONNX sin el optimizador Levenberg-Marquardt |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (el fichero distribuido es float32 ONNX) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (opset 17), fichero `geocalib_net.onnx` de 116 376 948 bytes |

## Arquitectura y entrenamiento

El modelo es la red de GeoCalib descrita en el artículo "GeoCalib: Learning Single-image Calibration with Geometric Optimization" (Veicht, Sarlin, Lindenberger, Pollefeys, ECCV 2024). La red predice campos por píxel: vectores "up" unitarios (salida `up`), su confianza (`upc`), latitud en radianes (`lat`) y su confianza (`latc`). A partir de esos campos, el optimizador original de GeoCalib ajusta una cámara pinhole para obtener roll, pitch y longitud focal; en esta exportación ese paso de optimización se realiza fuera del grafo ONNX (el autor proporciona una implementación en NumPy en `showrunner/slideshow/horizon.py`).

La exportación se hizo con `tools/export_geocalib.py` sobre el commit `1dedb29f94fc11b896c5f572005978aeebccd67f` de GeoCalib, con torch 2.15.0 y onnx 1.23.2, y es reproducible byte a byte. La única modificación funcional respecto al original es que la capa NMF, que en el modelo original genera bases aleatorias en cada llamada, aquí se fija con semilla 0 y se almacena en el fichero, de modo que la salida es determinista. No se dispone de información sobre el dataset de entrenamiento, número de tokens o técnicas de ajuste fino en la información proporcionada.

## Capacidades

- Estimación de la orientación de la cámara (roll y pitch) a partir de una sola imagen.
- Estimación de la longitud focal y calibración pinhole mediante ajuste posterior sobre los campos predichos.
- Predicción de campos densos por píxel: vectores "up" y latitud, con mapas de confianza asociados.
- Detección implícita del horizonte en fotografías, útil para nivelación automática.
- Ejecución en OpenCV DNN 5.x sin PyTorch ni ONNX Runtime.
- Entrada con altura y anchura dinámicas (lado corto 320, ambos lados múltiplos de 32).
- Salida determinista gracias a la fijación de la semilla de la capa NMF.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Nivelación automática del horizonte en presentaciones de diapositivas: el modelo predice los campos "up" y latitud, y el ajuste posterior calcula el roll para rotar cada foto y alinear el horizonte, que es exactamente el uso para el que se exportó (Showrunner for Immich).
- Corrección de inclinación en galerías de fotos personales: integrado en un pipeline de gestión de imágenes, permite enderezar automáticamente fotos de paisaje sin intervención del usuario.
- Preprocesado para fotogrametría y reconstrucción 3D: la estimación de roll, pitch y focal sirve como inicialización de la pose de cámara antes de un pipeline de estructura a partir del movimiento.
- Calibración aproximada en aplicaciones móviles o embebidas: al ejecutarse con OpenCV DNN y un fichero de 116 MB, puede desplegarse en dispositivos con recursos limitados sin stack de deep learning completo.
- Análisis de orientación en grandes archivos fotográficos: la inferencia por imagen es ligera y determinista, adecuada para procesar lotes de cientos o miles de fotos de forma reproducible.
- Control de calidad en captura de imágenes: detectar fotografías con horizonte muy inclinado o con focal anómala para marcarlas o solicitar recaptura en flujos de documentación y catalogación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que, sobre 200 fotos, el roll obtenido coincide con el del modelo original dentro de 0,03° (mediana), lo que valida la fidelidad de la exportación frente a GeoCalib original, pero no aporta métricas absolutas de precisión frente a verdad de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero ONNX ocupa unos 116 MB en float32, por lo que la huella en memoria es del orden de unos cientos de MB incluyendo activaciones.
- GPU recomendadas: no disponible; al ejecutarse con OpenCV DNN, puede usar CPU o GPU según el backend disponible en OpenCV.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1 GB de VRAM, aunque no se especifican modelos concretos.
- Opciones de despliegue: OpenCV DNN 5.x (vía principal), y en principio cualquier runtime compatible con ONNX opset 17 (ONNX Runtime, etc.), aunque la model card enfatiza el uso con OpenCV.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| GeoCalib pinhole ONNX (este) | Red de calibración exportada a ONNX | Imagen RGB, lado corto 320, lados múltiplos de 32 | CC BY 4.0 (pesos) | Hugging Face, 116 MB |
| GeoCalib original (cvg/GeoCalib) | Red + optimizador Levenberg-Marquardt en PyTorch | Imagen RGB | Pesos CC BY 4.0, código Apache-2.0 | GitHub |
| Otros métodos de calibración de una imagen (p. ej. DeepCalib, Perspective Fields) | Redes de calibración de una imagen | Imagen RGB | no disponible | no disponible |

La ventaja diferencial de esta versión frente al GeoCalib original es la ausencia de dependencias de PyTorch y ONNX Runtime y la salida determinista; la contrapartida es que el paso de optimización debe reimplementarse fuera del grafo (el autor incluye una versión en NumPy).

## Limitaciones y advertencias

- El modelo no incluye el optimizador Levenberg-Marquardt; obtener roll, pitch y focal requiere implementar el ajuste posterior a partir de los campos de salida.
- Está restringido al modelo de cámara pinhole; no cubre modelos de distorsión complejos.
- La entrada debe prepararse con cuidado: RGB en 0..1, lado corto 320 y ambos lados múltiplos de 32 (redimensionar y recortar el centro).
- El determinismo depende de la semilla fijada (0) en la capa NMF; otras exportaciones podrían no ser deterministas.
- No se dispone de información sobre sesgos, dominios de imagen problemáticos (p. ej. escenas sin horizonte claro) ni métricas absolutas de precisión.
- Licencia CC BY 4.0: permite uso comercial con atribución; el código original de GeoCalib es Apache-2.0, por lo que conviene respetar ambas atribuciones.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay evidencia comunitaria de uso en producción.
- Al ser un modelo de visión, no ofrece capacidades de texto, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/ivamic/geocalib-pinhole-onnx
- Repositorio GeoCalib original: https://github.com/cvg/GeoCalib
- Showrunner for Immich: https://github.com/Ivamic/immich-showrunner
- Script de exportación: https://github.com/Ivamic/immich-showrunner/blob/main/tools/export_geocalib.py
- Implementación NumPy del ajuste de horizonte: https://github.com/Ivamic/immich-showrunner/blob/main/src/showrunner/slideshow/horizon.py
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
