# irhamtri/liveportrait-onnx

## Resumen

`irhamtri/liveportrait-onnx` es un paquete de modelos ONNX derivado de LivePortrait (KwaiVGI) y de la exportación FasterLivePortrait, modificado para ejecutarse en navegador mediante `onnxruntime-web` con backend WebGPU. No es un modelo de lenguaje ni un generador de texto: es un pipeline de animación y retoque facial por imagen (image-to-image) que transfiere movimientos y expresiones de un rostro conductor a una imagen fija, y que en este caso concreto se emplea para abrir ojos cerrados en una sola fotografía.

El repositorio contiene cinco grafos ONNX que cubren la extracción de características de apariencia, la extracción de movimiento (pose de cabeza, expresión y keypoints), el warping con SPADE, y dos módulos de stitching (general y específico de ojos). El autor ha reescrito las operaciones incompatibles con el backend WebGPU de `onnxruntime-web` y ha convertido los pesos a float16 para reducir el tamaño total del paquete a unos 0,3 GB.

Su relevancia práctica es de despliegue: permite llevar un pipeline de retargeting facial a un entorno cliente (navegador) sin servidor GPU, algo poco habitual en modelos de esta familia, que suelen requerir PyTorch y CUDA. La licencia MIT de todo el linaje facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de redes neuronales para retargeting facial (extractor de apariencia, extractor de movimiento, warper con SPADE, módulos de stitching); grafos ONNX |
| Parametros totales | no disponible (el repo ocupa 0,3 GB, mayoritariamente pesos en float16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | float16 (pesos) con operaciones críticas en float32; no se documentan cuantizaciones int8/int4 |
| Idiomas soportados | no disponible (no aplica; entrada y salida son imágenes) |
| Licencia | MIT |
| Formato de pesos | ONNX (`appearance-feature-extractor.onnx`, `motion-extractor-fp16.onnx`, `warping-spade-4d-mixed.onnx`, `stitching.onnx`, `stitching-eye.onnx`) |

## Arquitectura y entrenamiento

El pipeline reproduce la arquitectura de LivePortrait (Guo et al., 2024): un extractor de apariencia que convierte la imagen fuente (1×3×256×256, RGB en rango 0-1) en un volumen de características 1×32×16×64×64; un extractor de movimiento que predice parámetros de pose de cabeza (pitch, yaw, roll con 66 bins cada uno), traslación, expresión, escala y keypoints; un warper con módulos SPADE que deforma las características de apariencia según los keypoints de origen y de conducción (1×21×3 cada uno) y produce la imagen final de 1×3×512×512; y dos cabezas de stitching que combinan keypoints y ratios oculares (entradas 1×66 y 1×126) para recomponer la región facial y ocular.

Los cambios respecto a los ONNX originales de FasterLivePortrait (revisión `eb937f4bec7186598df2d1f68e1ddbb488ae1de5`) son de compatibilidad y precisión numérica. En `warping-spade-4d-mixed.onnx`, los dos nodos GridSample 5D se sustituyen por pares de GridSample 4D plegando la profundidad en las filas del volumen, con una fila de ceros entre cortes y mezcla posterior según la fracción de profundidad; la diferencia máxima frente al grafo original en CPU es de 2,5e-4. Los pesos se almacenan en float16 mientras la aritmética de rejilla, los heatmaps de keypoints, InstanceNormalization, Softmax, Exp, Pow, ReduceSum, GridSample y Resize permanecen en float32; la PSNR de la salida 512×512 frente al original float32 es de 55 dB en WebGPU (62 dB en CPU). En `motion-extractor-fp16.onnx` la salida de expresión difiere como máximo 1,5e-4 respecto a float32. No se documenta el entrenamiento original (número de tokens o imágenes, composición del dataset, ni uso de RLHF/DPO), que corresponde a los trabajos de KwaiVGI y FasterLivePortrait.

## Capacidades

- Retargeting facial imagen-a-imagen: transfiere pose de cabeza, expresión y movimiento ocular de un rostro conductor a una imagen fuente.
- Edición específica de ojos: los módulos `stitching-eye` y los ratios oculares permiten abrir ojos cerrados en una fotografía, caso de uso declarado por el autor.
- Entrada de imagen fija a 256×256 para los extractores y salida a 512×512 en el warper.
- Ejecución en navegador con `onnxruntime-web` sobre WebGPU, sin dependencia de CUDA.
- No incluye detección de rostro ni landmarks: el autor sustituye InsightFace y el `landmark.onnx` de 203 puntos por MediaPipe Face Landmarker, del que además se derivan los ratios oculares.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Herramienta web de apertura de ojos en retratos: el pipeline completo se ejecuta en el cliente con WebGPU y el módulo `stitching-eye` corrige la zona ocular, evitando enviar fotografías personales a un servidor.
- Animación de retratos para avatares: usando el extractor de movimiento sobre un vídeo o secuencia de conductor y el warper sobre una foto fija, se generan avatares animados en aplicaciones de videollamada o marketing.
- Edición fotográfica en el navegador: integración en editores de imagen web que necesiten reanimar una expresión facial sin subir el archivo a la nube.
- Prototipado de investigación en retargeting facial: los grafos ONNX permiten validar variantes de warping o stitching sin montar el entorno PyTorch de LivePortrait.
- Sistemas de privacidad por diseño: aplicaciones donde la normativa impide procesar biometría en servidor y se exige inferencia local en el dispositivo del usuario.
- Filtros y efectos en tiempo real en aplicaciones web: al ser un paquete de 0,3 GB con pesos float16, puede cargarse de forma diferida y ejecutarse por lotes pequeños en GPU integradas o dedicadas del cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta métricas de fidelidad numérica frente a los grafos originales en float32: diferencia máxima de 2,5e-4 en el warper (CPU), PSNR de 55 dB en WebGPU y 62 dB en CPU para la salida 512×512, y diferencia máxima de 1,5e-4 en la salida de expresión del extractor de movimiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete completo pesa 0,3 GB, con el warper (220 MB) como grafo dominante. En float16, la huella de pesos ronda los 0,3 GB y el pico de activaciones para una entrada 512×512 es moderado, pero no se publica una cifra medida.
- GPU recomendadas: el destino declarado es WebGPU en navegador; no se especifican modelos de GPU concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: por tamaño, es plausible su ejecución en GPU integradas o de gama media con WebGPU, aunque no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: `onnxruntime-web` con backend WebGPU (soporte probado en la versión 1.31.1); también ejecutable en `onnxruntime` CPU, donde el autor reporta mayor PSNR. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `irhamtri/liveportrait-onnx` | Pipeline ONNX para retargeting facial en navegador | no disponible (repo de 0,3 GB) | no aplica | MIT | Hugging Face, 0 descargas, 0 likes |
| `KwaiVGI/LivePortrait` | Modelo original de retargeting facial (PyTorch) | no disponible en la información | no aplica | MIT | Hugging Face y GitHub de KlingAIResearch |
| `warmshao/FasterLivePortrait` | Exportación ONNX optimizada del anterior | no disponible en la información | no aplica | MIT | Hugging Face (revisión `eb937f4…`) |

La diferencia principal frente a los dos anteriores es el objetivo de despliegue: los originales están pensados para inferencia en servidor con PyTorch u ONNX Runtime estándar, mientras que esta variante reescribe las operaciones incompatibles con WebGPU y reduce pesos a float16 para ejecutarse en navegador. No se dispone de comparativas de calidad subjetiva ni de latencia entre las tres variantes.

## Limitaciones y advertencias

- Dependencia externa no incluida: el repositorio no contiene el detector de rostro ni los landmarks de InsightFace, ni el `landmark.onnx` de 203 puntos; es obligatorio aportar MediaPipe Face Landmarker y derivar los ratios oculares de sus puntos.
- Precisión numérica reducida: los pesos en float16 introducen diferencias de hasta 2,5e-4 en el warper y 1,5e-4 en la expresión frente a float32; aceptable para edición visual, pero no verificada en todos los casos de uso.
- Compatibilidad de backend: el warper modificado depende de que el backend WebGPU de `onnxruntime-web` solo acepte GridSample 4D; versiones distintas de la librería pueden requerir revalidación.
- Sesgos y alucinaciones: no se documentan sesgos; al ser un modelo de imagen, el riesgo relevante es la generación de artefactos o deformaciones faciales en identidades, poses o iluminaciones alejadas de los datos de entrenamiento originales.
- Restricciones de licencia: MIT en todo el linaje (LivePortrait, FasterLivePortrait y esta variante), lo que permite uso comercial con atribución; deben conservarse los avisos de copyright.
- Caveat de producción: el modelo no incluye detección de rostro, control de calidad ni verificación de que la imagen contenga una cara; el pipeline consumidor debe implementar esas comprobaciones. El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de robustez en producción.
- Idiomas: no aplica, pero tampoco se documenta el comportamiento con rostros de distintos grupos demográficos.

## Enlaces

- Hugging Face: https://huggingface.co/irhamtri/liveportrait-onnx
- Modelo base LivePortrait: https://huggingface.co/KwaiVGI/LivePortrait
- Exportación ONNX de referencia: https://huggingface.co/warmshao/FasterLivePortrait
- Repositorio LivePortrait: https://github.com/KlingAIResearch/LivePortrait
