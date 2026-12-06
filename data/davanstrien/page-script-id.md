# davanstrien/page-script-id

## Resumen

Page script ID es un modelo de clasificación de imágenes desarrollado por davanstrien (Daniel van Strien) que identifica el sistema de escritura presente en una página de documento sin necesidad de ejecutar OCR. Dado un escaneo o renderizado de página, devuelve una probabilidad calibrada e independiente para cada uno de 21 sistemas de escritura, lo que permite clasificación multi-etiqueta (páginas con escritura mixta) y una categoría `unknown` cuando ninguna supera el umbral de confianza. Está pensado como herramienta de enrutamiento previo: decidir qué modelo OCR o pack de idioma aplicar a cada página, ordenar colecciones por escritura o detectar discrepancias entre el contenido y los metadatos.

El modelo se construye sobre MobileNetV4-conv-small, una CNN compacta de 2,52 millones de parámetros (10,1 MB en ONNX o pesos timm), mediante destilación de conocimiento desde un ensamble de tres profesores (convnext_small, hgnetv2_b4 y caformer_s36) entrenado con Hugging Face Jobs. Recibe una página en escala de grises reescalada a 640 × 640 y ofrece latencias de 33 ms en un hilo de CPU, 11 ms en cuatro hilos y 1.773 páginas por segundo en una GPU A10G en bf16 con batch 64.

Su relevancia práctica reside en el coste: al ser un clasificador de 2,5 M de parámetros, puede ejecutarse en CPU en pipelines de digitalización masiva antes de invocar modelos OCR mucho más caros, reduciendo el trabajo innecesario y mejorando la selección de modelos por idioma. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV4-conv-small (CNN) |
| Parametros totales | 2.545.013 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 640 × 640 px) |
| Tipos de cuantizacion | no disponible (pesos ONNX y safetensors; el modelo es ya muy pequeño) |
| Idiomas soportados | 21 sistemas de escritura: Arab, Armn, Beng, Cyrl, Deva, Ethi, Geor, Grek, Gujr, Hani, Hang, Hebr, Jpan, Knda, Khmr, Latn, Mlym, Mymr, Taml, Telu, Thai |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (timm) y ONNX (model.onnx con preprocesado y calibración integrados) |

## Arquitectura y entrenamiento

El modelo es una CNN MobileNetV4-conv-small con 21 salidas y activación sigmoide por etiqueta (clasificación multi-etiqueta, no softmax). Se entrenó mediante destilación de conocimiento desde un ensamble de tres familias de profesores: convnext_small, hgnetv2_b4 y caformer_s36. El pipeline de entrenamiento se ejecutó en Hugging Face Jobs. La temperatura de calibración (1,15), la normalización ImageNet y la sigmoide están integradas en el ONNX exportado, de modo que este devuelve directamente las 21 probabilidades calibradas.

El preprocesado es específico: la página se convierte a escala de grises, se reescala bilinealmente a 640 × 640 (aplastando la relación de aspecto) y se normaliza con valores float32 en rango 0..255 antes de la normalización ImageNet. Los umbrales por defecto (0,55 para una escritura y 0,7038 para `unknown`) se eligieron sobre páginas de validación de PDFs web con una cobertura del 95%. Para recortes de bloques de texto muy anchos (relación ~3,5:1) el autor recomienda rellenar el recorte sobre un cuadrado blanco antes de redimensionar, lo que eleva el top-1 en recortes reales de texto índico del ~30% al 86,7%.

## Capacidades

- Identificación del sistema de escritura de una página de documento sin ejecutar OCR.
- Clasificación multi-etiqueta: devuelve probabilidad independiente para cada una de 21 escrituras, permitiendo detectar páginas con escritura mixta.
- Detección de páginas fuera de distribución mediante la categoría `unknown` con umbral configurable.
- Cobertura de 21 sistemas de escritura, entre ellos latino, cirílico, griego, árabe, hebreo, devanagari, bengalí, tamil, telugu, kannada, malayalam, guyaratí, etíope, georgiano, armenio, Han, Hangul, japonés, jemer, birmano y tailandés.
- Funciona tanto sobre páginas renderizadas de PDF con capa de texto como sobre escaneos fotografiados.
- Despliegue ligero: inferencia en CPU de un solo hilo sin GPU.
- No soporta tool calling, agentes ni generación de texto; es exclusivamente un clasificador de imágenes.

## Casos de uso

- Enrutamiento OCR previo: clasificar cada página por escritura antes de invocar el motor OCR o pack de idioma adecuado, evitando ejecutar modelos OCR de escrituras que no aparecen en la página y reduciendo coste computacional en colecciones de millones de páginas.
- Ordenación de colecciones documentales: agrupar un corpus heterogéneo por sistema de escritura para su posterior procesamiento, catalogación o revisión humana por equipos especializados en cada idioma.
- Validación de metadatos: detectar páginas cuyo contenido no coincide con los metadatos declarados (por ejemplo, un documento catalogado como árabe que contiene texto latino), flag para revisión manual.
- Detección de escritura mixta: identificar páginas bilingües o con bloques en varias escrituras, útil en documentos oficiales multilingües o publicaciones científicas con resúmenes en varios idiomas.
- Filtrado de calidad en pipelines de digitalización: usar el umbral `unknown` para descartar o marcar páginas en blanco, con ruido extremo o con contenido no textual antes de etapas costosas.
- Procesamiento en el borde o en CPU: al ejecutarse en 33 ms por página en un solo hilo de CPU, es viable en servidores sin GPU o en entornos con restricciones de hardware para preclasificar grandes volúmenes.
- Selección de modelo OCR en producción: integrar la salida del clasificador en un orquestador que seleccione dinámicamente entre modelos OCR especializados por escritura (por ejemplo, distintos modelos para índico, árabe o Han).

## Benchmarks y rendimiento

Resultados publicados en la model card (top-1 sin umbral, benchmarks estrictamente fuera de entrenamiento):

| Benchmark | Etiqueta | n | Este modelo | Rango 2 semillas | Hermano page-script-id-hgnet |
|---|---|---:|---:|---:|---:|
| PDFs web (r2_test), capa de texto | text layer | 2.056 | 94,0% | 93,9–94,0% | 94,1% |
| PDFs web (r2_test), etiqueta de documento | doc language | 2.776 | 94,3% | 93,5–94,3% | 94,4% |
| Documentos gubernamentales (r3_test, 21 escrituras) | text layer / scan doc | 2.140 | 86,8% | 86,8–86,9% | 87,6% |
| r3_test capa de texto limpia | text layer = doc cfg | 995 | 96,3% | — | 97,3% |
| r3_test subconjunto de escaneos | scan doc label | 789 | 90,1% | 89,1–90,1% | 90,9% |
| MDPBench, digital | benchmark lang | 680 | no disponible en el extracto | — | — |

Rendimiento de inferencia según la model card: 33 ms en 1 hilo de CPU, 11 ms en 4 hilos, 1.773 páginas/s en A10G con bf16 y batch 64.

## Requisitos de hardware

- VRAM estimada: el modelo pesa 10,1 MB en ONNX o safetensors; la inferencia en GPU requiere menos de 1 GB de VRAM incluyendo buffers.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; el modelo está pensado para CPU. En GPU, una A10G alcanza 1.773 páginas/s.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y también en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (recomendado, con preprocesado integrado), timm + PyTorch, y exportación a otros runtimes ONNX compatibles.
- Latencia: 33 ms por página en 1 hilo de CPU y 11 ms en 4 hilos; throughput de 1.773 páginas/s en A10G bf16 batch 64.
- No requiere vLLM, llama.cpp ni TGI, al no ser un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| page-script-id (este) | 2,52 M | 640 × 640 gris | 94,0% PDFs web; 86,8% docs gubernamentales | Apache 2.0 | Hugging Face |
| page-script-id-hgnet | 3,99 M | no disponible en el extracto | 94,1% PDFs web; 87,6% docs gubernamentales | no disponible en el extracto | Hugging Face |
| Profesores del ensamble (convnext_small, hgnetv2_b4, caformer_s36) | no disponible | no disponible | no disponible | no disponible | Hugging Face / timm |

El hermano page-script-id-hgnet ofrece mayor precisión (entre 0,8 y 1,0 puntos en los benchmarks publicados) a cambio de más parámetros (3,99 M), mayor tamaño (16 MB) y mayor latencia (79 ms en 1 hilo, 36 ms en 4 hilos). No se dispone de datos de benchmarks de otros clasificadores de escritura comparables en la información proporcionada.

## Limitaciones y advertencias

- Los umbrales por defecto (0,55 para escritura, 0,7038 para `unknown`) se calibraron sobre PDFs web; en documentos gubernamentales rechaza ~8% de páginas y en documentos fotografiados ~28%. Es imprescindible ajustarlos sobre una muestra propia antes de un enrutamiento masivo.
- El recorte directo de bloques de texto anchos (relación ~3,5:1) degrada gravemente el rendimiento (~30% top-1); debe rellenarse sobre un cuadrado blanco antes del redimensionado.
- Riesgo de confusión entre escrituras relacionadas o con alfabetos compartidos (por ejemplo, latino y cirílico en contextos mixtos, o Han frente a japonés).
- No detecta el idioma, solo la escritura; una página en inglés y otra en español comparten la etiqueta `Latn`.
- No es un modelo OCR: no extrae texto ni reconoce caracteres.
- El modelo no cubre todas las escrituras del mundo; las no incluidas en las 21 etiquetas caerán previsiblemente en `unknown` o en una etiqueta incorrecta.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base timm/mobilenetv4_conv_small.e2400_r224_in1k.
- No se han publicado datos de sesgo demográfico ni de robustez ante degradaciones específicas (rotaciones, ruido, baja resolución) en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davanstrien/page-script-id
- Demo Space: https://huggingface.co/spaces/davanstrien/page-script-id-demo
- Modelo hermano de mayor precisión: https://huggingface.co/davanstrien/page-script-id-hgnet
- Dataset MDPBench: https://huggingface.co/datasets/Delores-Lin/MDPBench
- Documentación de Hugging Face Jobs: https://huggingface.co/docs/hub/jobs
- Repositorio timm (pytorch-image-models): https://github.com/huggingface/pytorch-image-models
- Modelo base en timm: https://huggingface.co/timm/mobilenetv4_conv_small.e2400_r224_in1k
