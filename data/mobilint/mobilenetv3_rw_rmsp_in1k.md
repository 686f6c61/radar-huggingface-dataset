# mobilint/mobilenetv3_rw_rmsp_in1k

## Resumen

`mobilenetv3_rw_rmsp_in1k` es una conversión del modelo de clasificación de imágenes MobileNetV3 (variante "RW", *ReLU6/width-multiplier reducido*) preentrenado en ImageNet-1k y distribuido originalmente por el proyecto `timm` (PyTorch Image Models). La publicación en Hugging Face la realiza el usuario `mobilint` como artefacto empaquetado para su toolchain propietario, con el formato MXQv7 y soporte declarado para sus aceleradores "aries-rb".

El modelo resuelve el problema de clasificación de imágenes en 1.000 clases de ImageNet con un coste computacional muy bajo, lo que lo hace adecuado para inferencia en el borde (edge) o en dispositivos embebidos. Frente al checkpoint original de `timm`, esta ficha aporta un artefacto precompilado y verificado con un protocolo reproducible: precisión top-1 de 0,74322 sobre las 50.000 imágenes de validación de ImageNet, con una retención del 98,30 % respecto al modelo de referencia.

Es relevante ahora porque demuestra el patrón de publicación de modelos compactos en formatos de despliegue específicos de hardware, con trazabilidad de licencias (Apache-2.0) y métricas de evaluación verificables mediante hashes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (familia de redes convolucionales ligeras; variante `rw` de `timm`) |
| Parametros totales | no disponible (el repo ocupa 6.937.367 bytes en formato MXQv7) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imagen) |
| Tipos de cuantizacion | no disponible explícitamente; el artefacto se distribuye en formato MXQv7 con modos `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto empaquetado); el checkpoint original de `timm` está en PyTorch/safetensors |

## Arquitectura y entrenamiento

MobileNetV3 es una red neuronal convolucional diseñada para eficiencia computacional, con bloques que combinan convoluciones separables en profundidad, *squeeze-and-excitation* y activaciones hard-swish. La variante `rw` de `timm` corresponde a la configuración de MobileNetV3-Large con ajustes de ancho y profundidad reducidos respecto a la versión estándar, pensada para maximizar la relación precisión/coste.

El entrenamiento se realizó sobre ImageNet-1k según la model card del autor original. No se documentan en la información disponible el número de épocas, el esquema de aumento de datos, ni si hubo fases de destilación o ajuste fino posteriores. El artefacto publicado por `mobilint` no es un reentrenamiento, sino una conversión y compilación del checkpoint de `timm` para su toolchain: la evaluación reportada (top-1 = 0,74322 sobre 50.000 muestras) corresponde a la release check 1.5.1, ejecutada con el toolchain `2ce0bc8a4676` y el run `20261205T111608Z-b1a5953d`.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia de baja latencia orientada a dispositivos con acelerador "aries-rb".
- Ejecución en cuatro modos declarados: `single`, `multi`, `global4` y `global8` (modos de compilación/esquema de inferencia del toolchain de `mobilint`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es un clasificador de imagen puro.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos embebidos: el modelo cabe en 6,9 MB en formato MXQv7 y puede ejecutarse en aceleradores de bajo consumo para etiquetar fotogramas o imágenes de sensores en tiempo real.
- Filtrado previo en pipelines de visión: usar la salida top-1 como etapa de descarte rápido antes de invocar modelos más pesados (detección, segmentación o VLM) solo en las imágenes relevantes.
- Moderación de contenido basada en categorías ImageNet: clasificar imágenes subidas por usuarios en categorías amplias (animales, vehículos, objetos) para enrutar revisiones humanas.
- Indexación y etiquetado automático de archivos multimedia: generar etiquetas de clase para bibliotecas de imágenes en sistemas de gestión documental o DAM.
- Control de calidad en líneas de producción: clasificar piezas o productos en categorías predefinidas cuando las clases de interés coinciden con las de ImageNet o tras un ajuste fino.
- Prototipado de aplicaciones de visión en el borde: validar pipelines de adquisición y preprocesado con un modelo de referencia ligero antes de invertir en modelos mayores.
- Benchmark de hardware: usar la métrica top-1 verificable (0,74322) como referencia reproducible para comparar el rendimiento de aceleradores "aries-rb" en distintos modos de compilación.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,74322 | ImageNet val | 50.000 |
| Retencion top-1 | 98,2965 % | ImageNet val | 50.000 |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto MXQv7 ocupa 6.937.367 bytes (aproximadamente 6,6 MiB), por lo que la huella de memoria es muy reducida.
- GPU recomendadas: el modelo está orientado a aceleradores "aries-rb" de `mobilint`; no se especifican GPU convencionales compatibles.
- GPU de consumo: no disponible; por tamaño cabría en cualquier GPU moderna, pero el formato MXQv7 requiere el toolchain de `mobilint` para su ejecución.
- Opciones de despliegue: toolchain de `mobilint` con modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilenetv3_rw_rmsp_in1k (esta ficha) | no disponible | no aplica | 0,74322 | Apache-2.0 | Hugging Face (formato MXQv7) |
| MobileNetV3-Large (timm, checkpoint original) | no disponible en la informacion | no aplica | no disponible | Apache-2.0 | Hugging Face / GitHub timm |
| EfficientNet-B0 | no disponible en la informacion | no aplica | no disponible | Apache-2.0 | Hugging Face / timm |
| ResNet-50 | no disponible en la informacion | no aplica | no disponible | Apache-2.0 | Hugging Face / timm |

No se dispone de métricas de los modelos comparables en la información proporcionada; la comparación se limita a la categoría (clasificadores ligeros de ImageNet-1k) y a la licencia.

## Limitaciones y advertencias

- El artefacto está en formato MXQv7 y depende del toolchain de `mobilint`; no es directamente cargable con PyTorch, ONNX Runtime ni otras librerías estándar sin conversión.
- La licencia Apache-2.0 cubre el código de `timm` y el checkpoint según la model card, pero no se registraron términos específicos del dataset ImageNet-1k en el onboarding; conviene revisar las condiciones de uso de ImageNet para usos comerciales.
- El modelo clasifica únicamente en las 1.000 clases de ImageNet-1k; cualquier uso fuera de ese dominio requiere ajuste fino.
- Riesgo de sesgo heredado del dataset ImageNet-1k (desequilibrios de clase y sesgos de representación).
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en imágenes fuera de distribución; no hay mecanismo de abstención documentado.
- No se documentan métricas de calibración, robustez ante perturbaciones ni comportamiento en dominios distintos de ImageNet.
- El número de descargas y "likes" es 0 en el momento de la consulta, lo que indica una publicación reciente y sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/mobilenetv3_rw_rmsp_in1k
- Checkpoint original en timm: https://huggingface.co/timm/mobilenetv3_rw.rmsp_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mobilenetv3_rw_rmsp_in1k
