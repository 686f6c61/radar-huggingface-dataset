# Kim2091/ClearRealityV1

## Resumen

ClearRealityV1 es un modelo de superresolución de imágenes (upscaling x4) desarrollado por Kim2091, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de una red neuronal especializada en image-to-image que toma una imagen de baja resolución y la escala cuatro veces, generando resultados realistas orientados a fotografía de personas, follaje, árboles y edificios. El modelo se distribuye en dos variantes: una "Normal" y una "Soft", esta última entrenada con un subconjunto de datos más limitado y orientada a contenido renderizado o videojuegos.

La arquitectura empleada es SPAN (Swift Parameter-free Attention Network), una familia de redes de superresolución eficiente en parámetros que, en el momento del lanzamiento, requería la versión nightly de chaiNNer para su ejecución. El autor entrenó el modelo durante aproximadamente 300.000 iteraciones sobre un conjunto de 19.000 tiles procedente de su propio dataset UltraSharpV2, un dataset 8K propio (v2), Nomos8k y FaceUp.

El modelo es relevante para flujos de restauración y mejora de imagen en producción porque combina una licencia permisiva (Apache 2.0) con un enfoque explícito en la reducción de artefactos y en una estética natural, no sobresaturada, algo poco habitual en modelos de upscaling orientados únicamente a métricas PSNR. Su tamaño de repositorio es de 0,1 GB y admite exportación a ONNX además de PyTorch.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SPAN (Swift Parameter-free Attention Network) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible (pesos en FP32/FP16 según el runtime; exportación ONNX disponible) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y ONNX (tags del repositorio) |
| Escala de superresolución | x4 |
| Tamaño del repositorio | 0,1 GB |
| Variantes | Normal y Soft |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

ClearRealityV1 utiliza SPAN, una arquitectura de superresolución que combina bloques convolucionales con mecanismos de atención sin parámetros adicionales, lo que reduce el coste computacional frente a transformers de visión equivalentes. El entrenamiento se realizó sobre parches de alta resolución (HR_size) de entre 128 y 256 píxeles, con un batch_size de 12 a 20, a lo largo de aproximadamente 40 épocas y 300.000 iteraciones acumuladas en varios modelos. No se empleó entrenamiento on-the-fly (OTF): la degradación de las imágenes de entrada se generó con datasetDestroyer, una herramienta habitual en la comunidad de restauración de imagen para sintetizar pares de baja y alta resolución realistas.

El conjunto de datos suma 19.000 tiles y combina el dataset UltraSharpV2 del propio autor, un dataset 8K propio (v2), Nomos8k y FaceUp, lo que explica el buen comportamiento declarado en rostros, cabello y escenas naturales. El modelo parte del pretrain oficial de SPAN. La variante Soft corresponde a una versión anterior con un dataset más restringido, pensada para contenido renderizado. No se documenta uso de RLHF ni de ajuste por preferencias humanas, algo esperable en un modelo de visión de este tipo.

## Capacidades

- Superresolución de imagen x4 sobre fotografías de personas, retratos, cabello, follaje, árboles y edificios.
- Reducción de artefactos orientada a una estética natural y suave, no agresiva en nitidez.
- Variante Soft para contenido de videojuegos, renders 3D y material sintético.
- Ejecución en PyTorch y exportación a ONNX para integración en pipelines de inferencia.
- Procesamiento por tiles, lo que permite escalar imágenes de gran tamaño por bloques.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo thinking, visión semántica, audio ni generación de texto.

## Casos de uso

- Restauración de archivo fotográfico: digitalización de fotografías antiguas o de baja resolución con escalado x4 y preservación de texturas naturales en rostros y ropa.
- Mejora de retratos para impresión: ampliación de recortes de retrato antes de imprimir en tamaños grandes, aprovechando el entrenamiento específico sobre el dataset FaceUp para evitar piel artificial.
- Postproducción de fotografía de naturaleza: ampliación de recortes de fauna y vegetación donde el modelo ha sido entrenado para reproducir follaje y ramas sin patrones repetitivos.
- Upscaling de material renderizado en motores de videojuegos: uso de la variante Soft para texturas y capturas de juego, donde la variante Normal introduce más artefactos.
- Pipeline de preprocesado para visión por computador: aumento de resolución de imágenes de entrada antes de pasarlas a detectores o clasificadores que rinden mejor con más detalle.
- Integración en herramientas de edición gráfica: mediante exportación ONNX o nodos de chaiNNer, para ofrecer upscaling local sin depender de servicios en la nube.
- Restauración de capturas de pantalla y material de bajo bitrate: la variante Soft suaviza bloques de compresión en contenido sintético.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamaño del repositorio (0,1 GB) y la arquitectura SPAN, la inferencia cabe holgadamente en GPU de consumo, aunque el consumo real depende de la resolución de entrada y del procesamiento por tiles.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA (RTX 2060 o superior) es suficiente; para imágenes de muy alta resolución conviene partir de 8 GB de VRAM o procesar por tiles.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con 4-8 GB de VRAM, procesando por bloques.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime, chaiNNer (versión nightly en el momento del lanzamiento para soportar SPAN), y herramientas de la comunidad compatibles con modelos SPAN.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Escala | Licencia | Enfoque |
|---|---|---|---|---|
| ClearRealityV1 | SPAN | x4 | Apache 2.0 | Realismo fotográfico, rostros y naturaleza |
| Real-ESRGAN | RRDB | x4 | BSD-3-Clause | Uso general, tendencia a suavizar y a veces a sobreenfocar |
| SwinIR | Swin Transformer | x2/x4 | Apache 2.0 | Métricas PSNR/SSIM altas, más coste computacional |
| 4x-UltraSharp | ESRGAN | x4 | no disponible | Nitidez agresiva, popular en la comunidad de upscaling |

La comparación cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Artefactos en imágenes con profundidad de campo (DOF) o bokeh: el propio autor lo advierte explícitamente.
- La variante Soft rinde peor en contenido fotorrealista que la Normal, aunque es más adecuada para renders y juegos.
- Riesgo de alucinación visual: como todo modelo generativo de superresolución, puede inventar texturas o detalles que no existen en la imagen original, especialmente en zonas muy degradadas.
- No está entrenado para texto, documentos escaneados ni ilustraciones lineales; su dominio declarado son fotos realistas.
- No se documentan sesgos demográficos ni de otro tipo; el entrenamiento con FaceUp puede introducir un sesgo hacia ciertos tipos de rostro presentes en ese dataset.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar el aviso de licencia y atribución.
- Requiere chaiNNer nightly (en la fecha de publicación) para cargar SPAN; verificar compatibilidad con la versión actual antes de integrarlo en producción.
- No se especifican requisitos de memoria ni límites de resolución de entrada; el procesamiento por tiles es responsabilidad del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/Kim2091/ClearRealityV1
- Pesos y variantes (Mega del autor): https://mega.nz/folder/Xc4wnC7T#yUS5-9-AbRxLhpdPW_8f2w
- chaiNNer (herramienta de inferencia): https://github.com/chaiNNer-org/chaiNNer
- datasetDestroyer (herramienta de degradación): https://github.com/Kim2091/datasetDestroyer
- SPAN (paper de referencia): https://arxiv.org/abs/2311.12770
