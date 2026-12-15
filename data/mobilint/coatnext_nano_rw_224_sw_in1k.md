# mobilint/coatnext_nano_rw_224_sw_in1k

## Resumen

`coatnext_nano_rw_224_sw_in1k` es una conversión y empaquetado del modelo de clasificación de imágenes CoAtNet-Next Nano (`coatnext_nano_rw_224.sw_in1k`) original de la librería timm, publicado por Mobilint en su formato propietario MXQv7 para su plataforma de aceleración Aries-RB. El modelo resuelve la tarea de clasificación de imágenes en 1.000 clases (ImageNet-1k) a partir de entradas de 224x224 píxeles, y su interés radica en que permite ejecutar una red de arquitectura híbrida convolucional-transformer en hardware de borde con modos de compilación específicos (`single`, `multi`, `global4`, `global8`).

La arquitectura subyacente es CoAtNet-Next, una familia que combina bloques convolucionales y de atención con mejoras de diseño introducidas en la variante "Next" (atención con profundidad variable, normalización y bloques de convolución más eficientes). El checkpoint está entrenado sobre ImageNet-1k y reporta una precisión top-1 de 0,80984 sobre las 50.000 muestras de validación, con una retención del 98,82 % respecto al modelo de referencia tras la compilación.

La publicación es relevante para desarrolladores que integran modelos de visión en dispositivos con aceleradores Aries-RB de Mobilint, ya que el artefacto incluye el binario MXQv7 verificado (SHA-256 y tamaño de 25.655.584 bytes) y metadatos de evaluación reproducibles, aunque no se acompaña de documentación sobre parámetros, cuantización o requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CoAtNet-Next (híbrida convolucional + atención), variante nano, resolución 224 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario; no se detalla el esquema) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el original de timm es safetensors/PyTorch |
| Entrada | Imagen 224x224 píxeles, 3 canales (RGB) |
| Salida | 1.000 clases (ImageNet-1k) |
| Modos de compilación soportados | single, multi, global4, global8 |
| Tamaño del artefacto | 25.655.584 bytes |
| SHA-256 | f7fb2f38e664756163887eaf5c95385585ad20db7979d1a935dbe178ec037a74 |

## Arquitectura y entrenamiento

CoAtNet-Next es una arquitectura híbrida que intercala bloques de convolución (para extraer características locales de forma eficiente) con bloques de atención (para modelar dependencias globales). La variante "Next" introduce mejoras sobre CoAtNet original, como atención con profundidad variable por cabeza, normalización de capas revisada y bloques convolucionales más eficientes en cómputo. El modelo opera sobre imágenes de 224x224 y produce una distribución de probabilidad sobre 1.000 clases.

El entrenamiento se realizó sobre ImageNet-1k, según declara la model card del upstream de timm. No se dispone de información sobre el número de épocas, composición exacta del dataset, técnicas de aumento de datos, regularización, ni si se aplicaron métodos de ajuste fino o destilación. Tampoco se documenta el proceso de compilación a MXQv7 ni los detalles del esquema de cuantización empleado por Mobilint.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k a resolución 224x224.
- Extracción de características visuales (representaciones intermedias) para tareas downstream, aunque no se documenta explícitamente la interfaz para ello.
- Ejecución en hardware Aries-RB de Mobilint mediante el formato MXQv7 y los modos de compilación `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo "thinking", visión generativa, audio ni otras modalidades más allá de la clasificación de imagen.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde con acelerador Aries-RB: el modelo se despliega en formato MXQv7 y se ejecuta con los modos de compilación soportados, lo que permite inferencia local sin depender de la nube en aplicaciones de cámara o sensores.
- Filtrado y moderación de contenido visual: al clasificar en 1.000 categorías de ImageNet, puede usarse como primera etapa para detectar categorías sensibles o no deseadas en pipelines de subida de imágenes.
- Etiquetado automático de datasets: el modelo puede preetiquetar imágenes con clases de ImageNet para acelerar la anotación manual en proyectos de visión por computador.
- Control de calidad en líneas de producción: clasificación de piezas o productos en categorías predefinidas (siempre que las clases coincidan con las de ImageNet o se haya hecho un ajuste fino previo, no documentado aquí).
- Indexación y búsqueda visual: extracción de etiquetas para organizar bibliotecas de imágenes o catálogos en aplicaciones de gestión documental.
- Prototipado de pipelines de visión: como punto de partida para comparar el rendimiento de la plataforma Aries-RB frente a ejecuciones en GPU o CPU, usando la métrica top-1 reportada (0,80984) como referencia.
- Validación de compilación en CI: el artefacto incluye metadatos de release check (release 1.5.1, run 20261205T111608Z-81d16d70) que permiten verificar integridad y reproducibilidad en pipelines de integración.

## Benchmarks y rendimiento

| Dataset | Métrica | Valor | Muestras | Protocolo |
|---|---|---|---|---|
| ImageNet-1k (val) | Top-1 accuracy | 0,80984 | 50.000 | imagenet/imagenet-top1@1 |
| ImageNet-1k (val) | Retención top-1 tras compilación | 98,82 % | 50.000 | respect to baseline-setcal |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 ocupa 25.655.584 bytes (aproximadamente 24,5 MiB), pero no se especifica el consumo de memoria en ejecución.
- GPU recomendadas: no disponible. El modelo está orientado a la plataforma Aries-RB de Mobilint, no a GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible. No se documenta ejecución en RTX 4090, RTX 3090 u otras GPUs consumer.
- Opciones de despliegue: runtime de Mobilint para Aries-RB con formatos MXQv7 y modos `single`, `multi`, `global4`, `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime, pese a que la etiqueta `onnx` aparece en los tags del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/Entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| coatnext_nano_rw_224_sw_in1k (Mobilint, MXQv7) | CoAtNet-Next nano | no disponible | 224x224 | 0,80984 | Apache-2.0 | Hugging Face (mobilint) |
| coatnext_nano_rw_224.sw_in1k (timm, original) | CoAtNet-Next nano | no disponible | 224x224 | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |
| ConvNeXt-Nano / Tiny (timm) | ConvNeXt | no disponible | 224x224 | no disponible | Apache-2.0 | Hugging Face (timm) |
| ViT-Small/16 (timm) | Vision Transformer | no disponible | 224x224 | no disponible | Apache-2.0 | Hugging Face (timm) |

La comparación cuantitativa con alternativas no puede completarse porque la información proporcionada no incluye métricas de los modelos comparables. La diferencia principal frente al checkpoint original de timm es el formato de empaquetado (MXQv7 frente a safetensors/PyTorch) y la orientación a hardware Aries-RB.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo. Al estar entrenado sobre ImageNet-1k, hereda los sesgos de etiquetado y distribución de ese dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede asignar clases incorrectas con alta confianza en imágenes fuera de distribución.
- Limitaciones de contexto o idioma: no procesa texto ni lenguaje; su dominio es exclusivamente visual y de 1.000 clases fijas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia del código de timm (Apache-2.0) sigue aplicando y la publicación no otorga derechos adicionales. No se registraron términos específicos del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que supone un caveat para uso comercial en producción.
- Formato propietario: el artefacto MXQv7 solo es ejecutable con el runtime de Mobilint para Aries-RB; no hay garantía de portabilidad a otros entornos.
- Ausencia de datos técnicos: no se publican número de parámetros, esquema de cuantización, requisitos de memoria ni latencias, lo que dificulta la planificación de capacidad en producción.
- Etiqueta `onnx` presente en los tags pero el formato declarado es MXQv7; no se documenta exportación ONNX oficial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso comunitario que permita validar su comportamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/coatnext_nano_rw_224_sw_in1k
- Upstream timm en Hugging Face: https://huggingface.co/timm/coatnext_nano_rw_224.sw_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/coatnext_nano_rw_224_sw_in1k
