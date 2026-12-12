# mikemoz/is-this-ai-models

## Resumen

`mikemoz/is-this-ai-models` no es un modelo único, sino un paquete de cuatro detectores de imágenes generadas por IA convertidos a ONNX en precisión media (fp16) para su ejecución en navegador mediante `onnxruntime-web`. Lo publica el desarrollador Mike Heavers (usuario `mikemoz`) como artefacto de soporte de su prototipo personal "Is this image AI?", una aplicación web que clasifica una imagen como real o generada por IA. Cada detector conserva la licencia de su modelo original, por lo que el paquete agrupa cuatro licencias distintas.

Los cuatro detectores subyacentes son SwinV2 (procedente de `haywoodsloan/ai-image-detector-deploy`), SigLIP (`Ateeqq/ai-vs-human-image-detector`), un detector SDXL (`Organika/sdxl-detector`) y CommFor (`OwensLab/commfor-model-384`, con paper asociado). Todos son clasificadores de imagen binarios: reciben un tensor `pixel_values` en formato NCHW float32 y devuelven `p_ai`, la probabilidad de que la imagen sea sintética.

Su relevancia es acotada pero práctica: demuestra cómo llevar detectores de IA a inferencia 100 % en cliente (sin servidor), con validación frente a los modelos PyTorch originales sobre 363 imágenes de prueba. No es un modelo de propósito general ni un detector nuevo entrenado por el autor, sino una conversión y empaquetado de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro clasificadores de imagen independientes: SwinV2, SigLIP, detector SDXL y CommFor (arquitecturas de los modelos originales) |
| Parametros totales | No disponible (cuatro modelos; el repo ocupa 0,8 GB en fp16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación de imagen) |
| Tipos de cuantizacion | fp16 (ONNX); no se ofrecen otras variantes |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | Mixta: Apache-2.0 (SwinV2, SigLIP), CC BY-NC 3.0 no comercial (SDXL), MIT (CommFor) |
| Formato de pesos | ONNX (`model_fp16.onnx`) más `prep.json` con el preprocesado por carpeta |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: empaqueta cuatro detectores ya existentes, cada uno en su propia carpeta (`swinv2`, `siglip`, `sdxl`, `commfor`), con un fichero `model_fp16.onnx` y un `prep.json` que define el preprocesado (redimensionado, normalización) que debe replicarse exactamente. La entrada es un tensor `pixel_values` en formato NCHW float32 y la salida es un único valor `p_ai`, la probabilidad de que la imagen sea AI. SwinV2 es un transformer jerárquico con atención por ventanas; SigLIP es un codificador visión-lenguaje con pérdida sigmoide; CommFor está asociado al paper arXiv:2411.04125 sobre detección de imágenes generadas; el detector SDXL está especializado en salidas de Stable Diffusion XL.

El autor documenta una validación de equivalencia frente a los modelos PyTorch originales sobre 363 imágenes de prueba: ningún veredicto cambió en la línea de confianza del 95 %, salvo una imagen límite de SwinV2 (0,933 → 0,956). No se detallan datos de entrenamiento, número de tokens ni procesos de RLHF/DPO, ya que corresponden a los modelos originales y no se reproducen en esta model card.

## Capacidades

- Clasificación binaria de imagen: estima la probabilidad de que una imagen haya sido generada por IA (`p_ai`).
- Detección especializada en salidas de Stable Diffusion XL mediante el detector `sdxl`.
- Detección genérica de imágenes sintéticas con SwinV2, SigLIP y CommFor, con distintos puntos fuertes según el generador.
- Inferencia en navegador con `onnxruntime-web`, sin backend ni GPU de servidor.
- Ejecución local y offline una vez cargados los pesos, lo que permite privacidad de la imagen procesada.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de texto; es exclusivamente visión.

## Casos de uso

- Moderación en cliente: integrar el detector en un formulario web para marcar imágenes sospechosas antes de subirlas, aprovechando que la inferencia ocurre en el navegador y no requiere enviar la imagen a un servidor.
- Verificación periodística: comprobar de forma rápida si una imagen recibida por redes sociales es probablemente sintética, usando la probabilidad `p_ai` como señal orientativa.
- Filtrado en plataformas de contenido generado: preclasificar subidas de usuarios y derivar solo los casos dudosos a revisión humana, reduciendo coste de moderación.
- Investigación sobre detección de IA: comparar el comportamiento de cuatro detectores distintos (SwinV2, SigLIP, SDXL, CommFor) sobre el mismo conjunto de imágenes para estudiar sus discrepancias.
- Educación y divulgación: demostración interactiva en el aula o en un artículo sobre cómo funcionan los detectores de imágenes generadas, sin infraestructura.
- Prototipado de extensiones de navegador: usar los ONNX fp16 como base para una extensión que advierta al usuario de imágenes sintéticas en una página.
- Automatización de curaduría de datasets: descartar imágenes generadas por IA de un corpus recolectado antes de usarlo para entrenamiento, con revisión manual de los casos límite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica documentada es la validación de equivalencia frente a los modelos PyTorch originales sobre 363 imágenes de prueba: ningún veredicto cambió en el umbral del 95 % de confianza, salvo una imagen límite de SwinV2 (0,933 → 0,956).

## Requisitos de hardware

- Inferencia en navegador: los cuatro modelos en fp16 suman 0,8 GB en el repo; cada detector individual es sustancialmente menor, por lo que puede cargarse bajo demanda.
- Sin requisitos de GPU dedicada: `onnxruntime-web` puede ejecutar en CPU o con aceleración WebGPU/WASM según el navegador.
- GPU de servidor: no aplica para el caso de uso previsto; si se despliega con `onnxruntime` nativo, cualquier GPU consumer moderna (RTX 3060 o superior) es más que suficiente para clasificación de imagen.
- Opciones de despliegue: `onnxruntime-web` en navegador (caso previsto), `onnxruntime` en Python/C++ para servidor, o conversión a otros runtimes ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Formato | Ejecución en navegador | Disponibilidad |
|---|---|---|---|---|---|
| `mikemoz/is-this-ai-models` | Paquete de 4 detectores | Mixta (Apache-2.0, CC BY-NC 3.0, MIT) | ONNX fp16 | Sí (`onnxruntime-web`) | Hugging Face |
| `haywoodsloan/ai-image-detector-deploy` | Detector SwinV2 | Apache-2.0 | PyTorch | No directamente | Hugging Face |
| `Ateeqq/ai-vs-human-image-detector` | Detector SigLIP | Apache-2.0 | PyTorch | No directamente | Hugging Face |
| `Organika/sdxl-detector` | Detector SDXL | CC BY-NC 3.0 | PyTorch | No directamente | Hugging Face |

La ventaja diferencial del paquete es el formato ONNX fp16 listo para navegador y la validación de equivalencia; los originales ofrecen pesos PyTorch y requieren conversión para uso web.

## Limitaciones y advertencias

- Licencia mixta: el detector `sdxl` es CC BY-NC 3.0, por lo que su uso comercial está restringido; el resto son Apache-2.0 o MIT.
- No es un modelo entrenado por el autor: cualquier sesgo o limitación de los detectores originales se hereda sin cambios.
- Los detectores de imágenes generadas son sensibles al generador concreto y pueden degradarse ante modelos de difusión nuevos o desconocidos.
- Riesgo de falsos positivos en imágenes reales con estética muy procesada o retocada, y de falsos negativos en imágenes sintéticas con postprocesado.
- Umbral de decisión: la salida es una probabilidad; el usuario debe fijar su propio umbral y no tratar la clasificación como veredicto definitivo.
- Sin soporte de texto ni multilingüe; no es adecuado para tareas de NLP.
- El prototipo asociado es personal y de investigación, no un servicio con garantías de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikemoz/is-this-ai-models
- Demo "Is this image AI?": https://is-this-image-ai.netlify.app
- Código del prototipo: https://github.com/heaversm/is-this-ai
- Modelo original SwinV2: https://huggingface.co/haywoodsloan/ai-image-detector-deploy
- Modelo original SigLIP: https://huggingface.co/Ateeqq/ai-vs-human-image-detector
- Modelo original SDXL: https://huggingface.co/Organika/sdxl-detector
- Modelo original CommFor: https://huggingface.co/OwensLab/commfor-model-384
- Paper CommFor: https://arxiv.org/abs/2411.04125
