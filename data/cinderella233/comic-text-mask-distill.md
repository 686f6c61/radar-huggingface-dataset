# cinderella233/comic-text-mask-distill

## Resumen

Comic Text Mask Distill es un modelo de segmentación de imagen especializado en la detección de glifos (trazos de texto) en viñetas de manga y webtoon. Lo desarrolla el usuario independiente cinderella233 como derivado destilado del modelo muscgab/manga-text-mask-birefnet (variante glyph), que a su vez se apoya en la arquitectura UNet con backbone ResNet18 de Comic Text Mask. El modelo resuelve un problema concreto del pipeline de traducción y rotulación de cómics: generar máscaras a nivel de trazo para borrar y reinsertar texto, en lugar de regiones de texto rellenas.

La relevancia del modelo está en su relación rendimiento/tamaño: el modelo profesor ocupa 376 MB y tarda unos 200 ms por recorte, mientras que este estudiante cuantizado a int8 ocupa 14,5 MB y procesa un recorte de 256×256 en aproximadamente 13 ms en CPU de escritorio. Conserva la salida a nivel de trazo del profesor, algo que el Comic Text Mask original (MIT) no ofrece, ya que solo produce regiones sólidas.

La versión actual es la v6 (diciembre de 2026), que añade una mezcla de entrenamiento específica de onomatopeyas (11.504 recortes) y mejora las métricas de efectos de sonido sin degradar el texto normal. El modelo se distribuye en formato ONNX con cuantización estática QDQ int8, pensado para despliegue en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet con backbone ResNet18 (arquitectura de Comic Text Mask), destilada del profesor manga-text-mask-birefnet |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 256×256 píxeles) |
| Tipos de cuantizacion | int8 estática QDQ (pesos QInt8 por canal, activaciones QUInt8); se distribuye también el state-dict FP32 para recuantizar |
| Idiomas soportados | japonés, chino, coreano, inglés (según la model card) |
| Licencia | DINOv3 License (license_name: dinov3-license, license: other) |
| Formato de pesos | ONNX (int8, 14,5 MB) y safetensors (FP32, state-dict para segmentation_models_pytorch) |

## Arquitectura y entrenamiento

El modelo es un estudiante destilado con arquitectura UNet y backbone ResNet18, la misma que emplea Comic Text Mask (TareHimself/comic-text-mask, MIT). La entrada es una imagen RGB uint8 de [1, 3, 256, 256] en formato CHW; la salida es una máscara de probabilidad float32 de [1, 1, 256, 256]. El preprocesado es letterbox: se mantiene la relación de aspecto, se redimensiona para que el lado largo quepa en 256 y se rellena el resto con negro (valor 0). La normalización (/255 con media y desviación estándar de ImageNet) y la sigmoid final están integradas en el grafo, de modo que se alimenta directamente con píxeles uint8 sin procesar.

El entrenamiento es una destilación del profesor muscgab/manga-text-mask-birefnet (variante glyph), con métricas calculadas contra las máscaras del profesor a la resolución original del recorte. La versión v6 incorpora 11.504 recortes de onomatopeyas a la mezcla de entrenamiento, además del texto normal. Los datos de entrenamiento proceden de manga japonés, chino y coreano, más una pequeña cantidad de webtoon en inglés. No se especifican en la información disponible el número total de tokens ni la composición exacta del dataset, ni si hubo RLHF o DPO (no aplica habitualmente en segmentación).

## Capacidades

- Segmentación a nivel de trazo (glifo) de bloques de texto en manga y webtoon, apta para borrado y rotulación posterior.
- Detección específica de onomatopeyas y efectos de sonido, reforzada en la v6 con una mezcla de entrenamiento dedicada.
- Salida de máscara de probabilidad con umbral recomendado de 0,5.
- Procesamiento de recortes de resolución variable mediante letterbox a 256×256.
- Inferencia en CPU con ONNX Runtime, sin necesidad de GPU.
- No realiza OCR: la salida es una máscara de borrado, no texto reconocido.
- Soporte multilingüe limitado a los sistemas de escritura japonesa, china, coreana e inglesa.
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Traducción y rotulación de manga: el modelo genera máscaras de trazo que permiten borrar el texto original de los bocadillos e insertar la traducción con tipos de letra limpios, gracias a su salida a nivel de glifo en lugar de regiones sólidas.
- Limpieza automática de páginas para escaneo y archivo: se aplica la máscara para eliminar texto y onomatopeyas de digitalizaciones, preservando el dibujo subyacente, con la ventaja de su bajo coste computacional (unos 13 ms por recorte en CPU).
- Preprocesado en pipelines de OCR de cómics: la máscara aísla las regiones de texto antes de pasarlas a un motor OCR, reduciendo falsos positivos sobre tramas y fondos.
- Procesamiento por lotes en servidores sin GPU: al ser un ONNX int8 de 14,5 MB, se puede desplegar en contenedores ligeros y ejecutar en CPU con ONNX Runtime, ideal para volúmenes altos de páginas.
- Herramientas de edición para aficionados y escaneos: integración en aplicaciones de escritorio de rotulación que necesiten detección de texto rápida y local, sin depender de servicios en la nube.
- Detección de efectos de sonido para catalogación: la v6 mejora la cobertura de onomatopeyas (recall 0,927), útil para indexar o separar SFX del texto dialogado en archivos de cómics.
- Filtrado previo en datasets de visión: generación de máscaras para enmascarar texto en la construcción de datasets de manga, evitando que el texto contamine tareas de generación o clasificación.

## Benchmarks y rendimiento

Los resultados se calculan contra las máscaras del profesor en dos conjuntos reservados: 605 recortes de onomatopeyas (120 muestreados para las métricas) y 291 recortes de texto normal.

| Modelo | SFX IoU ↑ | SFX recall ↑ | SFX over-erase ↓ | Texto normal IoU ↑ |
|---|---:|---:|---:|---:|
| Comic Text Mask (pesos originales) | 0,394 | — | — | — |
| distilled v5 (release anterior) | 0,774 | 0,869 | 0,148 | 0,898 |
| distilled v6 (esta release) | 0,844 | 0,927 | 0,113 | 0,899 |

- INT8 frente a FP32: IoU@0,5 = 0,979, diferencia media absoluta = 0,0005, sin máscaras vacías.
- Latencia en CPU de escritorio, 4 hilos, 256²: mediana de 12,9 ms por recorte.
- La v6 mejora frente a la v5 en +0,070 de SFX IoU, +0,058 de SFX recall y −0,035 de over-erase, manteniendo el texto normal (0,898 → 0,899).

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para inferencia en CPU con ONNX Runtime.
- GPU recomendadas: no aplica; puede ejecutarse en cualquier CPU moderna. En GPU sería posible con los execution providers de ONNX Runtime, pero no se documentan requisitos.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el peso del modelo es de 14,5 MB.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), con posibilidad de recuantización a partir del state-dict FP32 en safetensors para fine-tuning con segmentation_models_pytorch.
- Latencia: mediana de 12,9 ms por recorte de 256² en CPU de escritorio con 4 hilos. El throughput no se documenta de forma explícita, pero a esa latencia se pueden procesar decenas de recortes por segundo en un solo hilo de CPU.

## Comparativa con modelos similares

| Modelo | Tamaño | Salida | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Comic Text Mask Distill (este) | 14,5 MB (int8) | Máscara de trazo (glifo) | 256×256 | DINOv3 License | Hugging Face, ONNX |
| muscgab/manga-text-mask-birefnet (profesor) | 376 MB | Máscara de trazo | no disponible | no disponible | Hugging Face |
| Comic Text Mask (TareHimself) | ~14,5 MB (según la model card) | Regiones de texto rellenas | 256×256 | MIT | Hugging Face |

El estudiante iguala el tamaño del Comic Text Mask original pero ofrece salida a nivel de trazo, con una latencia similar (~13 ms frente a ~200 ms del profesor). La comparación de rendimiento frente al profesor se limita a las métricas de IoU y recall publicadas; no se dispone de datos de otros modelos de segmentación de texto en cómics en la información proporcionada.

## Limitaciones y advertencias

- Relaciones de aspecto extremas fallan: bloques más anchos que ~10:1 (por ejemplo, líneas de párrafos de posdata, recortes de 700×42) caen a ~0,42 de IoU con entrada de 256; conviene dividir esos bloques o saltarlos en lugar de borrarlos.
- Recortes muy pequeños (menos de 16 px en el lado corto) no se entrenaron; entre 16 y 32 px funciona pero es menos fiable.
- Entrenado con manga japonés, chino y coreano más una pequeña cantidad de webtoon en inglés; otros sistemas de escritura y páginas con tramas densas o color son menos fiables.
- La salida es una máscara de trazo para borrado y rotulación, no OCR.
- Es un derivado no oficial: no está afiliado ni respaldado por los autores del modelo profesor, Meta ni los autores de Comic Text Mask.
- Licencia DINOv3: debe acompañar a la redistribución; conviene revisar las condiciones de uso comercial antes de integrarlo en productos.
- Riesgo de sobreborrado (over-erase de 0,113 en onomatopeyas): puede eliminar píxeles que no pertenecen al texto, lo que afecta al dibujo si se aplica la máscara de forma agresiva.
- No se documentan sesgos específicos más allá de la cobertura limitada de sistemas de escritura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cinderella233/comic-text-mask-distill
- Modelo profesor: https://huggingface.co/muscgab/manga-text-mask-birefnet
- Licencia del profesor: https://huggingface.co/muscgab/manga-text-mask-birefnet/blob/main/LICENSE.md
- Arquitectura base (Comic Text Mask): https://huggingface.co/TareHimself/comic-text-mask
- README en chino: https://huggingface.co/cinderella233/comic-text-mask-distill/blob/main/README.zh-CN.md
- Notificaciones de terceros: https://huggingface.co/cinderella233/comic-text-mask-distill/blob/main/THIRD_PARTY_NOTICES.md
