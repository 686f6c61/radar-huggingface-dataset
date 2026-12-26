# artha-agastya/indonesian-batik-classifier-mobilenetv4

## Resumen
`indonesian-batik-classifier-mobilenetv4` es un clasificador de imágenes basado en CNN pura, con la arquitectura `mobilenetv4_conv_medium.e500_r256_in1k` de timm sobre la que se ha hecho fine-tuning a resolución de 256x256. Lo ha desarrollado I Made Artha Agastya (artha-agastya) con el objetivo de ofrecer una línea base reproducible de clasificación automática de motivos de batik indonesio. El modelo tiene 38 clases tras normalizar etiquetas y está pensado para aplicaciones de reconocimiento visual de texturas y geometrías en entornos con recursos limitados (archivos móviles, catálogos de campo, gateways empotrados).

Su relevancia práctica radica en que sirve como referencia reproducible para evaluaciones de herencia cultural, prototipado de archivos y comparaciones cross-dataset, y porque la arquitectura MobileNetV4 conv-medium está diseñada para despliegue en edge. En el split de test (256 imágenes) declara una accuracy de 70,07% y un Macro F1 de 58,46%, con un mejor Macro F1 de validación de 65,21%. El repositorio tiene actualmente 0 descargas y 1 like, y el tamaño del repo es 0,0 GB (probablemente enlaza pesos vía `hf_hub_download` desde el script, no cargados directamente).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MobileNetV4 conv-medium (CNN pura, base `timm/mobilenetv4_conv_medium.e500_r256_in1k`, fine-tuned a 256x256) |
| Parámetros totales | no disponible (depende del checkpoint de MobileNetV4; la tag no detalla el conteo exacto) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 256x256 px) |
| Tipos de cuantización | no disponible (la model card menciona servicios de compresión INT8/ONNX como oferta externa, no como versión publicada) |
| Idiomas soportados | id, en (lenguas de documentación; la tarea es clasificación de imágenes) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (`model.pt`), más `config.json` e `id2label` para inferencia con timm |

## Arquitectura y entrenamiento
El modelo es una CNN pura basada en `mobilenetv4_conv_medium.e500_r256_in1k` de timm, ajustada mediante fine-tuning a resolución de 256x256. MobileNetV4 conv-medium es una arquitectura convolucional diseñada para clasificación de imágenes en entornos de cómputo reducido, con énfasis en mantener fidelidad geométrica y de textura, adecuada para patrones repetitivos como los motivos de batik.

El entrenamiento se realizó sobre el dataset `muhammadsalmanalfaridzi/Batik-Indonesia`: 2.599 entradas escaneadas, 2 archivos ilegibles registrados en `skipped_images.json` y 2.496 imágenes retenidas tras deduplicación por SHA-256. La partición es estratificada 80/10/10 (train = 1.987, val = 235, test = 274) sobre 38 clases tras normalización de etiquetas. El dominio son imágenes RGB de textiles batik capturadas bajo condiciones variables de iluminación y encuadre. No se documentan en la información proporcionada el número de épocas, la composición detallada del dataset ni si hubo RLHF/DPO (no aplica en clasificación de imágenes).

## Capacidades
- Clasificación de imágenes (image-classification) de motivos de batik indonesio en 38 clases.
- Inferencia sobre imágenes RGB a resolución 256x256 con normalización estándar ImageNet (media 0,485/0,456/0,406; desviación 0,229/0,224/0,225).
- Salida probabilística por clase con softmax, permitiendo top-k.
- Integración directa con timm (`timm.create_model`) y PyTorch (`torch.load`).
- Uso en prototipado de archivos patrimoniales y referencias de evaluación cross-dataset.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso: es un clasificador visual, no un modelo multimodal de lenguaje.
- Documentación y etiquetas disponibles en indonesio (id) e inglés (en).

## Casos de uso
- Catalogación de archivos textiles patrimoniales: dada una imagen de tela, el modelo devuelve la clase de motivo de batik con scores de confianza, permitiendo etiquetar automáticamente colecciones fotográficas de museos o archivos culturales.
- Aplicación móvil de campo para identificación asistida: con tan solo 256x256 de entrada y arquitectura MobileNetV4 conv-medium, puede integrarse en móviles o gateways con recursos limitados para asistir a guías o investigadores en la identificación de patrones in situ.
- Línea base de evaluación cross-dataset: el modelo está diseñado explícitamente como baseline reproducible para evaluar cómo generaliza la clasificación de batik entre conjuntos de datos externos y detectar sesgos del corpus fuente.
- Filtrado y organización de corpus de imágenes: para pipelines de ingesta que deben separar o clasificar imágenes de batik por motivo antes de curar datasets o entrenar modelos posteriores.
- Prototipado de investigación en reconocimiento de textura y geometría: sirve de referencia para experimentos de reconocimiento visual orientado a preservación de patrones repetitivos.
- Sistemas de recomendación o búsqueda de catálogo: dado que produce probabilidades por clase, puede alimentar un motor que recomiende productos o referencias a partir de un motivo identificado.
- Educación y demos culturales: exposición interactiva que asocie una imagen de tela con su motivo y ficha informativa, usando la salida top-3.

## Benchmarks y rendimiento

| Conjunto / métrica | Valor | Verificado |
|---|---|---|
| Test Accuracy (Batik-Indonesia, split deduplicado 80/10/10) | 0,7007 (70,07%) | No (declarado por el autor) |
| Test Macro F1 (mismo split) | 0,5846 (58,46%) | No (declarado por el autor) |
| Best Validation Macro F1 | 0,6521 (65,21%) | No (declarado por el autor) |

Evaluado a resolución de entrada 256x256 sobre el split de test de 274 imágenes. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card. Por la arquitectura MobileNetV4 conv-medium y 38 clases, se espera que la huella sea reducida (del orden de cientos de MB de pesos en FP32), pero no hay cifras oficiales.
- GPU recomendadas: no especificadas. Por tamaño y diseño edge-running, es adecuado para GPUs consumer y gateways; también es viable en CPU.
- Cabe en GPU consumer: previsiblemente sí (MobileNetV4 conv-medium es una arquitectura diseñada para edge y dispositivos móviles), aunque no se publican requisitos oficiales.
- Opciones de despliegue: PyTorch/timm directamente (según el quickstart de la model card con `hf_hub_download`, `torch.load` y `timm.create_model`). Para despliegue optimizado, la model card oferta servicios externos de cuantización INT8/ONNX, pero no se publican artefactos ONNX/quantized en el repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Accuracy (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indonesian-batik-classifier-mobilenetv4 | MobileNetV4 conv-medium (CNN) | 38 | 70,07% (Test Accuracy) | apache-2.0 | Hugging Face (artha-agastya) |
| timm/mobilenetv4_conv_medium.e500_r256_in1k | MobileNetV4 conv-medium (base, ImageNet) | 1000 (ImageNet) | no aplica directamente (no clasifica batik) | apache-2.0 | timm / Hugging Face |
| Otras alternativas de clasificación de batik | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: el modelo base `mobilenetv4_conv_medium.e500_r256_in1k` está entrenado en ImageNet y no ofrece clases de batik; se incluye como referencia de la arquitectura. No se han encontrado en la información proporcionada otros clasificadores de batik directamente comparables.

## Limitaciones y advertencias
- Entrenado sobre una única fuente pública (Batik-Indonesia) con desequilibrio de cola larga entre las 38 clases, lo que se refleja en la brecha entre accuracy (70,07%) y Macro F1 (58,46%): las clases minoritarias tienen peor desempeño.
- La model card recomienda evaluación cross-dataset y verificación de licencias de las imágenes de origen antes de uso en producción o comercial.
- Se recomienda validar la licencia de las imágenes del dataset fuente; el modelo se publica con apache-2.0 pero el corpus de entrenamiento procede de un dataset de terceros.
- Sesgos conocidos: no se documentan explícitamente, pero el dominio limitado (imágenes RGB con condiciones de iluminación y encuadre variables de un solo corpus) puede degradar el rendimiento ante cambios de dominio.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de clasificación errónea con scores sobreconfiados en clases poco representadas.
- No hay versión cuantizada publicada (INT8/ONNX): la model card menciona ese servicio como oferta comercial externa, no como artefacto disponible en el repo.
- Es un clasificador cerrado de 38 clases: no puede reconocer motivos fuera de su vocabulario ni dar explicaciones textuales.
- No dispone de métricas de latencia, throughput ni requisitos de hardware oficiales; cualquier planificación de despliegue debe medirse empíricamente.

## Enlaces
- Hugging Face: https://huggingface.co/artha-agastya/indonesian-batik-classifier-mobilenetv4
- Dataset fuente: https://huggingface.co/datasets/muhammadsalmanalfaridzi/Batik-Indonesia
- Modelo base: https://huggingface.co/timm/mobilenetv4_conv_medium.e500_r256_in1k
- Contacto/autores y servicios: artha.agastya@gmail.com (SleepyNeuron Labs)
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios ni demos.
