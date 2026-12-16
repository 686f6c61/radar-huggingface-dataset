# cgb/triposg-onnx-webgpu

## Resumen

`cgb/triposg-onnx-webgpu` es una exportación a ONNX del modelo TripoSG (VAST-AI-Research, SIGGRAPH 2025), un pipeline de generación de malla 3D a partir de una sola imagen basado en un diffusion transformer de flujo rectificado de 1.5B de parámetros sobre un VAE de campos de distancia con signo (SDF). El trabajo de cgb comprime el export original de 7.8 GB a 3.5 GB y lo prepara para ejecutarse íntegramente en el navegador mediante `onnxruntime-web` y WebGPU, sin subir datos a un servidor.

La relevancia de esta ficha no está en el modelo base, sino en la ingeniería de cuantización selectiva: los grafos que se ejecutan una sola vez por generación (encoder de imagen y encoder del VAE) se cuantizan a int8 por bloques de 32, mientras que el DiT, que se evalúa 100 veces por generación con classifier-free guidance, se mantiene en float16 para evitar la acumulación de error. El decoder del campo SDF permanece en float32 porque su signo determina en qué lado de la superficie cae cada punto.

El resultado es un pipeline de image-to-3D ejecutable en un navegador con GPU, con licencia MIT en pesos y código, y con la advertencia de que el matting de la pipeline de referencia original (BriaRMBG) es no comercial y aquí se sustituye por cualquier modelo de recorte con licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) de flujo rectificado sobre VAE de SDF; encoder de imagen DINOv2-large |
| Parametros totales | 1.5B (modelo base TripoSG) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a 3D, no de texto) |
| Tipos de cuantizacion | int8 block 32 (encoder de imagen y encoder del VAE), float16 (DiT), float32 (decoder del campo SDF) |
| Idiomas soportados | No disponible (entrada multimodal imagen, sin texto) |
| Licencia | MIT (pesos y codigo); DINOv2-large bajo Apache-2.0 |
| Formato de pesos | ONNX (con ficheros `.data` externos) |
| Tamano del repositorio | 3.5 GB (frente a 7.8 GB del export original) |
| Pipeline | image-to-3d |
| Libreria | onnx |

## Arquitectura y entrenamiento

TripoSG es un diffusion transformer de flujo rectificado que opera sobre el espacio latente de un VAE de campos de distancia con signo. La entrada es una imagen RGB que pasa por un encoder DINOv2-large para producir un embedding de `[1, 257, 1024]`. El DiT parte de latentes gaussianos `[1, 2048, 64]` y aplica 50 pasos de integración con classifier-free guidance de escala 7.0, usando un embedding nulo (vector de ceros) para la rama incondicional. El VAE convierte los latentes en una caché de clave-valor que el decoder evalúa por lotes de hasta 8192 puntos para obtener el valor SDF, y finalmente se extrae la malla con marching cubes a nivel 0 sobre el rango `(-1.005, 1.005)`.

El export de cgb no reentrena el modelo: redistribuye los grafos con precisión distinta según su patrón de uso. Los grafos de una sola ejecución (encoder de imagen, 345 MB en int8; encoder del VAE, 227 MB en int8) toleran la cuantización con cosenos de 0.999899 y 0.999554 respectivamente frente a los originales en float32. El DiT (2881 MB en float16) alcanza un coseno de 0.999993 sin NaN, y el decoder del campo (51 MB en float32) se deja sin comprimir porque se evalúa en cada punto de muestreo y su signo decide la topología de la superficie.

## Capacidades

- Generación de geometría 3D de alta fidelidad a partir de una única imagen RGB (image-to-3D).
- Extracción de malla mediante marching cubes sobre el campo SDF, con rango normalizado `(-1.005, 1.005)`.
- Ejecución íntegra en navegador sobre WebGPU con `onnxruntime-web`, sin envío de datos a servidor.
- Inferencia con classifier-free guidance (escala 7.0) y 50 pasos de integración de flujo rectificado.
- Procesado de imagen integrado en el grafo: recorte del sujeto, composición sobre fondo blanco, padding del 10 %, redimensionado a 256 en el lado corto, recorte central a 224 y normalización ImageNet dentro del propio grafo.
- No soporta tool calling, agentes, texto ni razonamiento multi-paso: es un modelo puramente de imagen a geometría.

## Casos de uso

- Generación de assets 3D en el navegador para prototipado rápido: un diseñador sube una foto de un objeto y obtiene una malla sin instalar nada ni enviar la imagen a un servidor, gracias a la ejecución WebGPU con los 3.5 GB de pesos descargados una sola vez.
- Herramientas de e-commerce con vista 3D: a partir de la foto de producto se genera una malla para un visor interactivo, aprovechando que el pipeline compone sobre fondo blanco y recorta el sujeto automáticamente.
- Integración en editores de malla como QtMeshEditor: el export ONNX deriva del trabajo de fernandotonon para ese editor, por lo que encaja en flujos de edición y retopología que ya consumen ONNX.
- Aplicaciones educativas o demos sin backend: al no requerir cuenta ni coste por uso, es adecuado para entornos donde no se puede desplegar infraestructura GPU en servidor.
- Generación de geometría para impresión 3D o visualización científica: la salida es una malla extraída por marching cubes a nivel 0, directamente consumible por herramientas de slicing o render.
- Pipelines de aumento de datos 3D: se puede procesar un lote de imágenes de objetos recortados para obtener mallas de referencia en un entorno local con GPU de consumo, siempre que el sujeto esté aislado sobre fondo blanco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de fidelidad de la compresión frente a los grafos originales en float32:

| Grafo | Precision | Coseno frente a float32 |
|---|---|---|
| Image encoder | int8, bloque 32 | 0.999899 |
| VAE latents | int8, bloque 32 | 0.999554 |
| DiT step | float16 | 0.999993 (sin NaN) |
| VAE decoder | float32 | sin compresion |

Como verificación cualitativa, en una silla recortada el campo final es negativo sobre el 4.8 % de su caja delimitadora, y el 95.2 % restante es positivo (el export es "outside positive").

## Requisitos de hardware

- VRAM estimada: el repo pesa 3.5 GB; en ejecución hay que sumar los buffers de activación del DiT en float16 y la caché de puntos del decoder por lotes de hasta 8192 puntos. No se proporciona una cifra de VRAM pico medida.
- GPU recomendadas: cualquier GPU con soporte WebGPU y suficiente memoria para cargar 3.5 GB de pesos más activaciones; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- GPU de consumo: el objetivo declarado es ejecución en navegador sobre WebGPU, lo que implica GPUs de consumo compatibles con WebGPU; no se detalla qué modelos exactos cumplen el requisito de memoria.
- Opciones de despliegue: `onnxruntime-web` con backend WebGPU para navegador; los ficheros ONNX también son consumibles por otros runtimes ONNX, aunque la model card solo documenta el camino web.
- Latencia y throughput: no disponibles. La model card indica que el DiT se ejecuta 100 veces por generación (50 pasos con dos ramas de guidance) y el decoder se evalúa por lotes de 8192 puntos, pero no publica tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| cgb/triposg-onnx-webgpu | 1.5B (DiT + VAE SDF) | Imagen RGB, salida malla 3D | MIT (DINOv2 Apache-2.0) | Hugging Face, ONNX para navegador |
| VAST-AI/TripoSG | 1.5B | Imagen RGB, salida malla 3D | MIT (pesos y codigo) | Hugging Face, PyTorch |
| Export ONNX de fernandotonon | 1.5B | Imagen RGB, salida malla 3D | MIT | Hugging Face, ONNX sin comprimir (7.8 GB) |
| TripoSR | No disponible en la informacion | Imagen RGB, salida malla 3D | No disponible en la informacion | Mencionado en la model card (requiere fondo gris) |

La diferencia clave frente al TripoSG original es que este export comprime el pipeline a 3.5 GB y lo prepara para WebGPU, con un contrato de inferencia distinto en dos puntos críticos: fondo blanco en lugar de gris y actualización aditiva `(sigma_i - sigma_next) * v` en lugar de la convención de signo de `FlowMatchEulerDiscreteScheduler` de diffusers.

## Limitaciones y advertencias

- El sujeto debe estar recortado: si se entrega una fotografía con fondo (una habitación, por ejemplo), el modelo reconstruye el fondo y el campo SDF sale mitad dentro y mitad fuera, produciendo ruido. Es el fallo que más se confunde con un port roto.
- El fondo debe ser blanco, no el gris que espera TripoSR.
- La actualización de latentes suma `(sigma_i - sigma_next) * v`; el `FlowMatchEulerDiscreteScheduler` de diffusers usa el signo opuesto porque sus modelos predicen `noise - x0` y este predice `x0 - noise`.
- La rama incondicional debe ser un embedding de ceros, no una imagen negra codificada: DINOv2 convierte un cuadrado negro en un embedding muy no nulo y el guidance de 7.0 contra él produce ruido.
- Polaridad del campo: este export es "outside positive"; hay que negarlo o considerar el objeto donde el campo es negativo. Las notas del export upstream y la model card original se contradicen en este punto.
- La pipeline de referencia de TripoSG usa BriaRMBG para el matting, que es no comercial; aquí no se usa, pero cualquiera que reproduzca el flujo completo debe sustituirlo por un modelo de recorte con licencia permisiva.
- La licencia MIT cubre pesos y código, pero el encoder DINOv2-large es Apache-2.0 con atribución a Meta AI; ambos permiten uso comercial.
- No hay datos de benchmarks, latencia ni VRAM pico publicados, por lo que la evaluación en producción debe medirse directamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay evidencia de mantenimiento más allá de la actualización del 24 de noviembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cgb/triposg-onnx-webgpu
- Modelo base TripoSG: https://huggingface.co/VAST-AI/TripoSG
- Demo en navegador: https://freegen.ai/shape
- Blog de FreeGen: https://freegen.ai/blog
- Export ONNX upstream de fernandotonon: https://huggingface.co/fernandotonon
- Notas de export de TripoSG en QtMeshEditor: https://github.com/fernandotonon/QtMeshEditor (fichero `docs/TRIPOSG_EXPORT_NOTES.md`)
- Otras demos de FreeGen: https://freegen.ai/video, https://freegen.ai/imagine, https://freegen.ai/chat, https://freegen.ai/transcribe, https://freegen.ai/speak, https://freegen.ai/look, https://freegen.ai/edit
