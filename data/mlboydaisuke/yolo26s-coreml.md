# mlboydaisuke/YOLO26s-CoreML

## Resumen

YOLO26s-CoreML es la conversión a Core ML del modelo de detección de objetos YOLO26s (variante "small") de Ultralytics, orientada a inferencia en dispositivo en iPhone, iPad y Mac. La publica el desarrollador mlboydaisuke (Daisuke Majima) dentro de su Core ML Model Zoo, una colección de conversiones de modelos abiertos para el ecosistema Apple. Resuelve un problema muy concreto: disponer de un detector en tiempo real que se ejecute localmente con Neural Engine y GPU en hardware Apple, sin depender de la nube y sin procesar imágenes fuera del dispositivo.

Técnicamente es un detector NMS-free (sin supresión de no máximos) que opera con entradas de 640×640 píxeles y devuelve detecciones sobre las 80 clases de COCO. El paquete ocupa 17 MB, requiere iOS 17.0 o superior y tiene un pico de memoria RAM de aproximadamente 300 MB. La conversión se realizó con `coremltools` a partir del repositorio upstream de Ultralytics y hereda su licencia AGPL-3.0.

Su relevancia ahora es de tipo práctico: elimina la fase de postprocesado NMS (que en dispositivos móviles añade latencia y complejidad en Swift) y ofrece un artefacto ya verificado contra una configuración concreta de `compute_units`, algo que el autor advierte explícitamente para evitar cambios numéricos silenciosos o fallos en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO26s de Ultralytics, NMS-free, entrada 640×640 (arquitectura interna detallada no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 640×640) |
| Tipos de cuantizacion | no disponible; paquete Core ML con `compute_units = all` (posible uso de FP16 según notas de conversión) |
| Idiomas soportados | no aplica (no es modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Core ML (`.mlpackage` empaquetado en ZIP) |

Datos adicionales del artefacto:

| Dato | Valor |
|---|---|
| Tarea | Object detection |
| Paquetes incluidos | 1 |
| Tamano de descarga | 17 MB |
| iOS minimo | 17.0 |
| Pico de RAM | ~300 MB |
| Clases | 80 (COCO) |
| Configuracion de compute units verificada | `all` |
| SHA-256 del ZIP | `0ec02fb0cf2dbd6e…` (prefijo) |

## Arquitectura y entrenamiento

Se trata de una conversión a Core ML de YOLO26s, la variante small de la familia YOLO26 de Ultralytics (fechada en 2026 según la model card). El rasgo diferencial declarado es que el modelo es NMS-free: la salida ya viene sin necesidad de aplicar supresión de no máximos en el postprocesado, lo que simplifica el pipeline en Swift y reduce la latencia total de extremo a extremo en móvil. El modelo consume imágenes de 640×640 píxeles y produce detecciones sobre las 80 clases del conjunto COCO.

La conversión se hizo con `coremltools` y los paquetes son stateless: todo el secuenciado y el buffering debe gestionarse en el código Swift del cliente. El autor documenta problemas encontrados durante la conversión (overflow en FP16, límites de buffer de la ANE y manejo de strides) en `docs/coreml_conversion_notes.md`, y advierte de que la configuración de `compute_units` usada en la verificación es `all`; cambiarla puede alterar la numerica o provocar fallos en GPU. No se publican detalles sobre el dataset de entrenamiento, el número de tokens/imágenes, ni sobre métodos de ajuste como RLHF/DPO, por lo que no están disponibles.

## Capacidades

- Detección de objetos en tiempo real sobre 80 clases COCO (personas, vehículos, animales, objetos cotidianos, utensilios, etc.).
- Diseño NMS-free: no requiere aplicar supresión de no máximos en el postprocesado.
- Inferencia en dispositivo en iPhone, iPad y Mac mediante Core ML.
- Aprovechamiento de los compute units disponibles (Neural Engine, GPU, CPU) según la configuración `all`, que es la verificada.
- Paquetes stateless: aptos para integrarse en pipelines controlados desde Swift (captura de cámara, Vision, etc.).
- Uso offline completo: no requiere conexión a red ni envío de imágenes a servidores.
- Compatibilidad con entornos Apple: iOS 17.0 o superior; también macOS (la model card menciona Mac como destino, aunque no se detalla la versión mínima de macOS).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- **Detección de objetos en aplicaciones iOS de cámara en vivo**: integrar `yolo26s.mlpackage.zip` en un target Xcode y ejecutar el predictor sobre los frames de `AVCaptureSession`; la ausencia de NMS simplifica la lógica de postprocesado en Swift y permite mantener latencias bajas en dispositivos recientes.
- **Aplicaciones de accesibilidad en iPhone/iPad**: detección de obstáculos, personas o señales para asistir a usuarios con discapacidad visual, aprovechando la inferencia local (privacidad de la imagen) y el bajo consumo de memoria (~300 MB de pico).
- **Procesado local de galería y fotos en macOS**: clasificación y detección por lotes en apps de gestión de fotos personales (por ejemplo, etiquetar automáticamente fotos con coches, animales o personas) sin subir contenidos a la nube.
- **Automatización del hogar en dispositivos Apple**: reconocimiento de objetos o presencia en cámaras domésticas gestionadas desde un Mac mini o un iPad fijo, con la ventaja de que todo el procesamiento permanece en local.
- **Prototipado rápido con la app Models Zoo**: la model card indica que el modelo se puede descargar y ejecutar directamente en la app Models Zoo del App Store, sin compilar nada, útil para evaluar la calidad de detección antes de integrarlo en un proyecto.
- **Apps de inventario o check-in visual**: conteo de objetos en estanterías o almacenes mediante cámara móvil, con el modelo ejecutándose en el dispositivo y sincronizando solo los resultados (no las imágenes) con un backend.
- **Punto de partida para pipeline SwiftUI**: la model card enlaza una app de muestra SwiftUI (`sample_apps/YOLO26Demo`) que sirve como referencia para integrar un detector Core ML en una app propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en dispositivo Apple: iPhone, iPad y Mac compatibles con iOS 17.0 o macOS actual; el paquete se verificó con `compute_units = all`, lo que permite delegar en Neural Engine y GPU.
- Pico de RAM estimado: ~300 MB según la model card.
- Tamano del artefacto: 17 MB (ZIP del `.mlpackage`).
- No está pensado para GPU de servidor (A100, H100, RTX 4090) ni para despliegue con vLLM, llama.cpp, Ollama o TGI: el formato es Core ML y el runtime es el de Apple.
- No cabe ni aplica en GPUs consumer convencionales; el entorno objetivo son los chips Apple (A-series y M-series).
- Latencia y throughput exactos: no disponibles en la información proporcionada (la model card describe el modelo como "real-time" pero no da números).
- Opciones de despliegue: integración directa en Xcode (compilación en tiempo de build del `.mlpackage`), compilación en runtime con `MLModel.compileModel(at:)`, o la app Models Zoo para pruebas sin compilación.

## Comparativa con modelos similares

| Modelo | Tarea | Entrada | Clases | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLO26s-CoreML (este) | Detección NMS-free | 640×640 | 80 COCO | Core ML | AGPL-3.0 | Hugging Face, 17 MB, iOS 17.0+ |
| YOLO26s upstream (Ultralytics) | Detección | 640×640 | 80 COCO | PyTorch / otros exports | AGPL-3.0 | GitHub ultralytics/ultralytics |
| Otras conversiones Core ML del Core ML Model Zoo | Variable | Variable | Variable | Core ML | Según upstream | Colección de 46 modelos del autor |
| Otros detectores Core ML (p. ej. variantes YOLO anteriores) | Detección | Variable | 80 COCO típicamente | Core ML | AGPL-3.0 (heredada de Ultralytics) | Repositorio CoreML-Models |

No se dispone de números de rendimiento comparativos en la información proporcionada, por lo que la comparación se limita a parámetros estructurales (formato, licencia, tamaño y disponibilidad).

## Limitaciones y advertencias

- **Licencia AGPL-3.0**: heredada del proyecto Ultralytics. El uso comercial en productos distribuidos puede obligar a liberar el código bajo AGPL; revisar implicaciones legales antes de integrar en apps propietarias.
- **Configuración de `compute_units`**: la model card advierte que la configuración verificada es `all`; cambiarla puede alterar la numerica (se menciona overflow en FP16) o provocar fallos en la GPU. No es un parámetro inocuo.
- **Paquetes stateless**: el modelo no mantiene estado entre inferencias; si la aplicación necesita tracking o suavizado temporal, debe implementarlo el código Swift del cliente.
- **Solo 80 clases COCO**: no detecta categorías fuera del conjunto COCO; para dominios específicos será necesario un modelo ajustado.
- **Sin datos de benchmarks ni de precisión**: no hay métricas publicadas (mAP, latencia, throughput) en la información disponible; la evaluación de calidad queda en manos del desarrollador.
- **Riesgo de alucinación de detecciones en escenas ambiguas**: como cualquier detector de objetos, puede producir falsos positivos con objetos oclusionados, con confianza baja o con dominios visuales alejados de la distribución de COCO.
- **Restricción de plataforma**: formato Core ML; no es portable a otras plataformas sin reconversión. No es utilizable con runtimes de servidor (vLLM, llama.cpp, TGI, etc.).
- **Dependencia del upstream**: los cambios en Ultralytics (licencia incluida) afectan a esta conversión, que simplemente la hereda.
- **Idiomas y texto**: el modelo no procesa texto, por lo que no aplican cuestiones multilingües.
- **Comunidad pequeña**: 7 descargas y 0 likes en el momento de la consulta; soporte y evolución del artefacto dependen del autor individual.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/YOLO26s-CoreML
- Upstream Ultralytics: https://github.com/ultralytics/ultralytics
- Repositorio CoreML-Models (john-rocky): https://github.com/john-rocky/CoreML-Models
- Notas de conversión Core ML: https://github.com/john-rocky/CoreML-Models/blob/master/docs/coreml_conversion_notes.md
- App de muestra YOLO26Demo: https://github.com/john-rocky/CoreML-Models/tree/master/sample_apps/YOLO26Demo
- App Models Zoo (App Store): https://apps.apple.com/app/id6762083207
- Colección Core ML Model Zoo: https://huggingface.co/collections/mlboydaisuke/core-ml-model-zoo-6a7078dc888e7b13efd35631
- Repositorio de peticiones de modelos on-device: https://github.com/john-rocky/on-device-requests
