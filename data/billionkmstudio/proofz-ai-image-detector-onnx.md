# billionkmstudio/proofz-ai-image-detector-onnx

## Resumen

`billionkmstudio/proofz-ai-image-detector-onnx` es un espejo (mirror) sin modificaciones de un clasificador de imágenes basado en SwinV2-base, exportado a ONNX y pensado para ejecutarse íntegramente en el navegador del usuario mediante transformers.js. Su tarea es binaria: determinar si una imagen ha sido generada por inteligencia artificial (`artificial`) o si es una fotografía real (`real`). El modelo original es `haywoodsloan/ai-image-detector-deploy` de Sloan Haywood, y la conversión a ONNX la realizó el usuario `SoldadoXara`; Billion Studio mantiene esta copia para garantizar la disponibilidad de su producto Proofz, un verificador gratuito de fotos de reembolso.

El interés de esta ficha radica en que ejemplifica un patrón de despliegue muy concreto: un clasificador de visión de tamaño medio (SwinV2-base, ~88 M de parámetros en su forma original) comprimido a 199 MB en uint8 y 393 MB en fp16 para inferencia local en cliente, sin servidor ni API. La entrada es una imagen de 256×256 píxeles normalizada con media y desviación estándar de ImageNet, y la salida son dos logits que, tras softmax, corresponden a las clases `artificial` (índice 0) y `real` (índice 1).

Es relevante ahora porque la detección de contenido sintético se ha convertido en una necesidad operativa (verificación de documentación, moderación, antifraude) y los modelos pequeños exportados a ONNX permiten integrar esa señal en el propio navegador, con coste de infraestructura cero y sin enviar imágenes a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SwinV2 (Swin Transformer V2), variante base; clasificador de imágenes |
| Parametros totales | No disponible en la información proporcionada (la variante SwinV2-base del modelo original ronda los 88 M, dato no confirmado en la ficha) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 256×256×3) |
| Tipos de cuantizacion | fp16 (operaciones sensibles en fp32) y uint8 con cuantización dinámica solo de pesos MatMul |
| Idiomas soportados | No disponible (modelo de clasificación de imágenes, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_fp16.onnx`, 393 MB; `onnx/model_uint8.onnx`, 199 MB) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes SwinV2-base. Swin Transformer V2 es una arquitectura de visión jerárquica que aplica atención por ventanas desplazadas sobre parches de la imagen, con mecanismos de estabilización numérica (residual-post-norm y cosine attention) introducidos en la versión V2 para permitir entrenamientos más estables a mayor resolución. En este despliegue la entrada se fija en 256×256 píxeles, con reescalado a rango 0..1 y normalización estándar de ImageNet (media `[0.485, 0.456, 0.406]`, desviación `[0.229, 0.224, 0.225]`).

No se dispone en la información proporcionada de detalles sobre el conjunto de datos de entrenamiento, el número de tokens o imágenes vistas, ni sobre si se aplicó ajuste fino con RLHF/DPO (no aplica habitualmente a clasificación). La model card indica explícitamente que la conversión a ONNX no altera los pesos del modelo original y remite a la ficha de `SoldadoXara/ai-image-detector-deploy-ONNX` para los detalles de exportación y las mediciones de deriva de precisión. La única optimización documentada es la cuantización: fp16 con operaciones sensibles mantenidas en fp32, y uint8 con cuantización dinámica restringida a los pesos de las operaciones MatMul, que es la variante que usa Proofz.

## Capacidades

- Clasificación binaria de imágenes en dos clases: `artificial` (generada por IA) y `real` (fotografía).
- Inferencia totalmente local en el navegador mediante transformers.js y ONNX Runtime Web, sin envío de datos a servidor.
- Entrada de imagen de 256×256 píxeles en formato tensor `[batch, 3, 256, 256]`.
- Salida de logits `[batch, 2]` convertibles a probabilidad con softmax.
- Ejecución por lotes (dimensión `batch` en la entrada y la salida).
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imágenes.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Verificación de fotos en solicitudes de reembolso: es el caso de uso real de Proofz; el modelo puntúa la imagen aportada por el usuario y devuelve una probabilidad de que sea sintética, ejecutándose en el navegador para no transferir documentos personales a un servidor.
- Moderación de contenido en aplicaciones web: integrado como paso previo en un formulario de subida, permite marcar imágenes sospechosas de ser generadas por IA antes de almacenarlas, con 199 MB de descarga única en caché del navegador.
- Detección de perfiles falsos en plataformas sociales: clasificación automática de avatares y fotos de perfil para señalar cuentas que usan imágenes generadas, con la ventaja de que el análisis puede hacerse en el cliente.
- Verificación de anuncios y marketplace: comprobación de fotos de producto en publicaciones de segunda mano para detectar imágenes de catálogo generadas o manipuladas.
- Filtrado en pipelines de datos de entrenamiento: descarte de imágenes sintéticas en conjuntos de datos recopilados de la web antes de usarlos para entrenar otros modelos, ejecutando el ONNX en un servidor con ONNX Runtime.
- Pruebas de robustez de generadores de imagen: uso del clasificador como referencia para medir qué proporción de imágenes de un generador concreto supera la detección, útil en evaluación de modelos generativos.
- Aplicación de escritorio o extensión de navegador: al ser un ONNX de 199 MB en uint8, puede empaquetarse en una extensión o app Electron para análisis offline sin backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la ficha de la conversión ONNX original (`SoldadoXara/ai-image-detector-deploy-ONNX`) para las mediciones de deriva de precisión (accuracy drift) entre el modelo original y las versiones cuantizadas, pero esos valores no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los ficheros, la variante uint8 (199 MB) y la fp16 (393 MB) caben holgadamente en cualquier GPU con 1-2 GB de memoria libre, y también en CPU.
- GPU recomendadas: no se especifican; al ser un modelo pequeño de visión, cualquier GPU consumer reciente (RTX 3060 o superior) es sobrada. El caso de uso principal es CPU o GPU integrada en el navegador vía WebGPU/WebGL.
- Cabe en GPU consumer: sí, en cualquier GPU consumer de los últimos años, y también en CPU.
- Opciones de despliegue: transformers.js (navegador, vía ONNX Runtime Web), ONNX Runtime (Python, C++, C#), y cualquier runtime compatible con ONNX. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de visión.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La entrada fija de 256×256 y el tamaño reducido del modelo sugieren latencias de decenas de milisegundos en GPU y de cientos de milisegundos en CPU, pero son estimaciones no confirmadas por el autor.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Entrada | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| billionkmstudio/proofz-ai-image-detector-onnx | SwinV2-base | No disponible (base original ~88 M, no confirmado) | Imagen 256×256 | Apache 2.0 | ONNX (fp16, uint8), transformers.js |
| haywoodsloan/ai-image-detector-deploy | SwinV2-base | No disponible | Imagen 256×256 | Apache 2.0 | Pesos originales (modelo base del anterior) |
| SoldadoXara/ai-image-detector-deploy-ONNX | SwinV2-base | No disponible | Imagen 256×256 | Apache 2.0 | ONNX (conversión de referencia) |

Los tres modelos comparados son esencialmente el mismo modelo en distintas etapas de distribución: el original de Sloan Haywood, la conversión ONNX de SoldadoXara y este espejo de Billion Studio. No se dispone en la información proporcionada de comparativas con otros detectores de imágenes generadas por IA (por ejemplo, clasificadores basados en CLIP o en ViT), por lo que no se incluyen cifras de rendimiento comparado.

## Limitaciones y advertencias

- La propia model card advierte de que el detector puede equivocarse en ambas direcciones (falsos positivos y falsos negativos) y de que los generadores de imagen más recientes pueden engañarlo. Su puntuación debe tratarse como una señal más, nunca como prueba.
- No se documentan sesgos específicos, pero al ser un clasificador entrenado sobre un conjunto no descrito en la ficha, el comportamiento frente a dominios concretos (fotografía de producto, documentos, imágenes médicas, ilustración) es desconocido.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea con confianza alta; no se documenta calibración de probabilidades.
- Limitación de resolución: la entrada está fijada a 256×256, por lo que detalles finos de la imagen original se pierden en el reescalado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; el repositorio solo redistribuye una copia sin modificar.
- Es un espejo no oficial: si el repositorio original o la conversión de SoldadoXara cambian, esta copia no se actualizará necesariamente. La model card indica que se mantiene para que Proofz siga funcionando si el origen desaparece.
- El repositorio tiene un uso muy bajo (12 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de mantenimiento continuado ni de validación independiente.
- La variante uint8 cuantiza solo los pesos MatMul, por lo que la deriva de precisión respecto al modelo original debe consultarse en la ficha de la conversión ONNX antes de usarla en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/billionkmstudio/proofz-ai-image-detector-onnx
- Modelo original: https://huggingface.co/haywoodsloan/ai-image-detector-deploy
- Conversión ONNX de referencia: https://huggingface.co/SoldadoXara/ai-image-detector-deploy-ONNX
- Producto Proofz: https://proofz.billionstudio.app/
- Contacto del espejo: info@billionstudio.app
