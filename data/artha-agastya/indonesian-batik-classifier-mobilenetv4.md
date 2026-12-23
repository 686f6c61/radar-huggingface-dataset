# artha-agastya/indonesian-batik-classifier-mobilenetv4

## Resumen

`indonesian-batik-classifier-mobilenetv4` es un clasificador de imágenes de motivos de batik indonesio desarrollado por I Made Artha Agastya (artha-agastya). Se trata de un ajuste fino (*fine-tuning*) del backbone convolucional `mobilenetv4_conv_medium.e500_r256_in1k` de la librería `timm`, entrenado a una resolución de entrada de 256x256 píxeles sobre el conjunto de datos público `muhammadsalmanalfaridzi/Batik-Indonesia`, que cubre 38 clases de motivos tras normalizar las etiquetas.

El modelo está pensado como una línea base reproducible de clasificación visual de texturas y geometrías, orientada a prototipado de archivos patrimoniales, evaluación cruzada entre conjuntos de datos y despliegue en entornos de borde con recursos limitados (aplicaciones móviles, catálogos de campo y pasarelas con poca capacidad de cómputo). Al ser una CNN pura de tamaño medio, su huella de memoria y su coste de inferencia son reducidos en comparación con modelos basados en transformers de visión.

La relevancia actual reside en su carácter de referencia abierta y ligera para una tarea de nicho cultural, con licencia Apache 2.0 y artefactos de inferencia sencillos (checkpoint de PyTorch y mapa de etiquetas), lo que facilita su reproducción y su integración en pipelines de visión por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (MobileNetV4 Conv-Medium, `mobilenetv4_conv_medium.e500_r256_in1k`) |
| Parametros totales | no disponible (no se declara el recuento explícito en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de 256x256 píxeles) |
| Tipos de cuantizacion | no disponible (la model card menciona servicios externos de compresión INT8/ONNX, pero no se publican artefactos cuantizados) |
| Idiomas soportados | id, en (etiquetas de la model card; la tarea es de clasificación de imágenes, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | checkpoint de PyTorch (`model.pt`) y mapa de etiquetas (`label_map.json`); librería `timm` |

## Arquitectura y entrenamiento

El modelo emplea una red neuronal convolucional MobileNetV4 en su variante `conv_medium`, preentrenada en ImageNet-1k (`e500_r256_in1k`) y ajustada posteriormente para clasificación de 38 clases de motivos de batik a resolución de 256x256. La elección de una CNN pura, frente a arquitecturas con mecanismos de atención, responde a la necesidad de preservar información de textura y geometría con un coste computacional bajo y una huella de memoria apta para despliegue en borde.

El entrenamiento se realizó sobre el conjunto `muhammadsalmanalfaridzi/Batik-Indonesia`: se escanearon 2.599 entradas, se registraron 2 ficheros ilegibles en `skipped_images.json` y se retuvieron 2.496 imágenes tras deduplicación por SHA-256. La partición fue estratificada 80/10/10 (entrenamiento = 1.987, validación = 235, prueba = 274), reservando conjuntos externos para evaluación cruzada. La model card no detalla hiperparámetros de entrenamiento, número de épocas, composición exacta del dataset ni si se aplicaron técnicas de aumento de datos o regularización específicas.

## Capacidades

- Clasificación de imágenes de tejidos y motivos de batik indonesio en 38 clases.
- Inferencia sobre imágenes RGB a resolución de 256x256 píxeles.
- Predicción con probabilidades por clase y recuperación de las k mejores etiquetas (el ejemplo de la model card muestra top-3).
- Integración directa con `timm` y PyTorch, con carga de checkpoint y mapa de etiquetas desde Hugging Face Hub.
- Diseñado para despliegue en entornos de borde y recursos limitados.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión multimodal, tool calling ni capacidades de agentes.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Catalogación de archivos patrimoniales: el modelo permite etiquetar automáticamente fotografías de tejidos de batik en colecciones museísticas o digitalizaciones de archivo, reduciendo el trabajo manual de clasificación por motivos.
- Aplicaciones móviles de identificación cultural: al ser una CNN ligera, puede ejecutarse en dispositivos móviles para que un usuario fotografíe un tejido y obtenga el motivo probable junto con las tres mejores coincidencias.
- Catálogos de campo en zonas con conectividad limitada: el bajo coste de inferencia permite desplegarlo en pasarelas o dispositivos de borde para clasificar inventarios textiles sin conexión.
- Línea base para evaluación cruzada: sirve como referencia reproducible frente a la que comparar otros clasificadores de batik o modelos de visión más grandes en experimentos académicos.
- Filtrado y organización de conjuntos de datos: puede emplearse para preetiquetar grandes volúmenes de imágenes textiles antes de una revisión humana, acelerando la curación de datasets.
- Prototipado de sistemas de recomendación visual: integrado en un pipeline de búsqueda por similitud, permite agrupar consultas de usuarios por motivos afines en comercio electrónico de artesanía.
- Investigación en destilación y compresión para borde: su arquitectura convolucional media lo convierte en un punto de partida para experimentos de cuantización INT8/ONNX y despliegue en hardware restringido.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), evaluados sobre la partición de prueba retenida del conjunto Batik-Indonesia (deduplicado, partición 80/10/10) a 256x256:

| Metrica | Valor |
|---|---|
| Test Accuracy | 0,7007 (70,07 %) |
| Test Macro F1 | 0,5846 (58,46 %) |
| Best Validation Macro F1 | 0,6521 (65,21 %) |

No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, comparativas frente a otros modelos en el mismo conjunto).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de una CNN de tamaño medio a 256x256, el requisito es reducido y compatible con GPU de consumo y CPU.
- GPU recomendadas: no se especifican en la información proporcionada; por el tipo de arquitectura, es apta para GPU de gama media y para aceleradores de borde.
- Compatibilidad con GPU de consumo: sí, según el diseño orientado a borde descrito en la model card (no se detallan modelos concretos).
- Opciones de despliegue: PyTorch y `timm` (ejemplo oficial de inferencia); la model card menciona servicios externos de compresión a INT8/ONNX, pero no se publican artefactos listos para usar con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imágenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con otros clasificadores de batik en la información disponible. Como referencia estructural, el modelo se basa en `timm/mobilenetv4_conv_medium.e500_r256_in1k`; no se dispone de métricas de alternativas comparables para establecer una tabla de comparación rigurosa.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indonesian-batik-classifier-mobilenetv4 | no disponible | imagen 256x256 | Test Accuracy 70,07 %; Macro F1 58,46 % | apache-2.0 | Hugging Face (timm) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre una única fuente pública (`muhammadsalmanalfaridzi/Batik-Indonesia`) con desequilibrio de clases de cola larga en 38 motivos; el Macro F1 (58,46 %) es notablemente inferior a la accuracy (70,07 %), lo que indica rendimiento desigual entre clases.
- No se ha realizado evaluación cruzada entre conjuntos de datos; la model card recomienda hacerla antes de usar el modelo en producción.
- La model card recomienda verificar las licencias de las imágenes de origen antes de un uso comercial.
- Riesgo de alucinación/clasificación errónea en imágenes con iluminación, encuadre o condiciones distintas a las del conjunto de entrenamiento.
- No se publican artefactos cuantizados ni pesos en formatos alternativos (GGUF, ONNX), por lo que el despliegue en borde requiere conversión propia.
- El modelo está orientado a prototipado, benchmarking académico y evaluación de líneas base; no se declara como listo para producción sin validación adicional.
- No dispone de capacidades de texto, razonamiento ni multimodalidad; su uso queda restringido a clasificación de imágenes.

## Enlaces

- Hugging Face: https://huggingface.co/artha-agastya/indonesian-batik-classifier-mobilenetv4
- Conjunto de datos: https://huggingface.co/datasets/muhammadsalmanalfaridzi/Batik-Indonesia
- Modelo base: https://huggingface.co/timm/mobilenetv4_conv_medium.e500_r256_in1k
- Librería timm: https://github.com/huggingface/pytorch-image-models
- Contacto del autor (según la model card): artha.agastya@gmail.com
