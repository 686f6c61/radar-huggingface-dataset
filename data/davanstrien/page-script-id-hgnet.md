# davanstrien/page-script-id-hgnet

## Resumen

`davanstrien/page-script-id-hgnet` es un clasificador de imagen ligero especializado en identificar el sistema de escritura presente en una página completa de documento, sin necesidad de ejecutar OCR. Lo desarrolla davanstrien y se construye mediante destilación de conocimiento sobre el backbone `timm/hgnetv2_b0.ssld_stage2_ft_in1k`. Dado un escaneo o fotografía en escala de grises de 640 × 640 píxeles, devuelve una probabilidad calibrada e independiente para cada uno de 21 sistemas de escritura, además de una categoría `unknown` para páginas que no puede clasificar con confianza suficiente.

El modelo resuelve un paso previo habitual en pipelines de document AI: enrutar una página hacia el motor OCR o el modelo de lenguaje adecuado según el alfabeto que contiene. Es la variante de mayor precisión de una pareja de modelos: frente a su hermano `davanstrien/page-script-id` (MobileNetV4-Small, 2,52 M de parámetros), añade 3,2 puntos en documentos fotografiados y mejora en escaneos gubernamentales, a cambio de un coste de inferencia algo mayor.

Con 4.002.851 parámetros y un ONNX de 16 MB, está pensado para ejecutarse en CPU: aproximadamente 79 ms con un hilo y 28-36 ms con cuatro hilos, y 621 páginas por segundo en una GPU A10G en `bf16`. Su licencia Apache 2.0 y su formato multi-etiqueta lo hacen directamente desplegable en producción documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN HGNetV2-B0 (backbone `timm/hgnetv2_b0.ssld_stage2_ft_in1k`), cabeza de clasificación multi-etiqueta con 21 salidas |
| Parametros totales | 4.002.851 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 640 × 640) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX float32 y safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | 21 sistemas de escritura: árabe, armenio, bengalí, cirílico, devanagari, etíope, georgiano, griego, gujarati, han, hangul, hebreo, japonés, kannada, jemer, latino, malayalam, birmano, tamil, telugu y tailandés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (para timm) y ONNX (`model.onnx`, con normalización, temperatura y sigmoide integradas) |

## Arquitectura y entrenamiento

El modelo parte de un backbone convolucional HGNetV2-B0 preentrenado con destilación auto-supervisada (SSLD) sobre ImageNet, y se afina como clasificador multi-etiqueta de 21 sistemas de escritura. La entrada es una imagen en escala de grises reescalada bilinealmente a 640 × 640, normalizada con estadísticas de ImageNet y expandida a tres canales. La salida son logits por clase; en el ONNX se aplica internamente la temperatura de calibración (1,10) y una sigmoide, de modo que el modelo devuelve directamente probabilidades calibradas. En la versión timm hay que aplicar manualmente `sigmoid(logits / 1.10)`.

El entrenamiento se realizó mediante destilación de conocimiento, según indican las etiquetas del repositorio (`glam`, `knowledge-distillation`, `hf_jobs`), con dos semillas de ejecución documentadas (`s0` seleccionada por un `r2_val` de 92,6 % y `s1` para medir la dispersión). Los umbrales por defecto (0,55 para asignar un sistema de escritura y 0,7314 para declarar `unknown`) se calibraron sobre páginas de validación de PDF web retenidas, con una cobertura del 95 %. El autor advierte explícitamente que deben reajustarse sobre muestras de la colección propia.

## Capacidades

- Identificación multi-etiqueta de hasta 21 sistemas de escritura por página, con probabilidades independientes por clase (una página puede contener varias escrituras).
- Detección de página no reconocible mediante la etiqueta `unknown` con umbral calibrado.
- Funcionamiento sin OCR: clasifica directamente la imagen de la página, lo que permite enrutar antes de ejecutar motores pesados.
- Robustez ante rotaciones de 0°, 90°, 180° y 270° (precisión entre 91 % y 96 % en el conjunto digital de MDPBench).
- Cierto grado de tolerancia a documentos fotografiados, incluidos ángulos oblicuos y capturas a mano.
- Procesamiento de recortes de bloques de texto anchos mediante relleno cuadrado (opción `--pad`).
- Modo de búsqueda de escrituras mixtas con umbral rebajado a 0,50 (opción `--mixed`).
- No soporta tool calling, agentes ni generación de texto: es exclusivamente un clasificador de imagen.

## Casos de uso

- Enrutamiento OCR en pipelines documentales: clasificar cada página antes de invocar Tesseract, PaddleOCR o un modelo de visión específico por alfabeto, evitando ejecutar motores innecesarios y reduciendo coste por página.
- Digitalización de archivos multilingües: separar automáticamente páginas latinas, cirílicas, árabes o han dentro de una misma colección para asignar revisores o modelos de reconocimiento adecuados.
- Procesamiento masivo en CPU: con 28-36 ms por página en cuatro hilos, permite clasificar colecciones de cientos de miles de páginas en servidores sin GPU.
- Filtrado de calidad y detección de páginas atípicas: la etiqueta `unknown` sirve para apartar portadas, formularios o páginas en blanco antes del OCR.
- Indexación y catalogación de bibliotecas digitales: añadir metadatos de escritura a nivel de página para búsqueda y facetado en catálogos.
- Preprocesamiento para modelos de lenguaje multimodal: decidir qué páginas requieren un modelo con capacidad en escrituras no latinas y cuáles pueden resolverse con OCR ligero.
- Análisis de documentos fotografiados con móvil: clasificación previa en aplicaciones de escaneo, con la advertencia de que en este dominio el modelo rechaza alrededor del 29 % de las páginas.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre conjuntos estrictamente retenidos. La precisión top-1 es sin umbralizar.

| Benchmark | Etiqueta | n | `page-script-id` (MobileNetV4-S) | Este modelo | Rango 2 semillas |
|---|---|---:|---:|---:|---:|
| PDF web (`r2_test`), capa de texto | capa de texto | 2.056 | 94,0 % | 94,1 % | 94,0-94,1 % |
| PDF web (`r2_test`), etiqueta de documento | idioma del documento | 2.776 | 94,3 % | 94,4 % | 94,0-94,4 % |
| Documentos gubernamentales (`r3_test`, 21 escrituras) | capa de texto / escaneo | 2.140 | 86,8 % | 87,6 % | 87,4-87,6 % |
| `r3_test` capa de texto limpia | capa de texto = configuración del documento | 995 | 96,3 % | 97,3 % | no disponible |
| `r3_test` subconjunto de escaneos | etiqueta de escaneo | 789 | 90,1 % | 90,9 % | 89,7-90,9 % |
| MDPBench digital | idioma del benchmark | 680 | 95,6 % | 96,3 % | 96,2-96,3 % |
| MDPBench fotografiado | idioma del benchmark | 2.040 | 84,8 % | 88,0 % | 88,0-88,9 % |
| MDPBench fotografiado oblicuo / a mano | idioma del benchmark | 239 / 286 | 64,8 % / 76,9 % | 69,9 % / 81,5 % | 70-73 % / 82-83 % |
| Rotaciones digitales 0° / 90° / 180° / 270° | MDPBench digital | 200 | 96,0 / 90,5 / 91,5 / 91,0 % | 96,0 / 91,0 / 92,0 / 91,0 % | 95,5-96 / 91-94 % |

Rendimiento de inferencia declarado: unos 79 ms por página con un hilo de CPU y 28-36 ms con cuatro hilos; 621 páginas por segundo en una A10G en `bf16`; aproximadamente diez veces más rápido que ConvNeXt-Tiny en CPU. Precisión de rechazo del 91,3 % sobre PDF en sinhala reales retenidos de 2026. En documentos gubernamentales el modelo rechaza alrededor del 10 % de las páginas y en documentos fotografiados alrededor del 29 %, con un 97,6 % de acierto en páginas de una sola escritura que sí responde.

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; el ONNX de 16 MB y el safetensors de 4 M de parámetros caben en memoria de cualquier equipo.
- CPU: ejecución viable con un solo hilo (unos 79 ms por página); con cuatro hilos baja a 28-36 ms.
- GPU recomendadas: A10G para alto rendimiento (621 páginas por segundo en `bf16`); cualquier GPU consumer moderna sirve sobradamente, aunque el modelo está optimizado para CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (recomendado, con preprocesado y calibración integrados), timm con PyTorch, o exportación a otros runtimes ONNX.
- Latencia y throughput: ver sección de benchmarks; el cuello de botella en producción será la lectura y decodificación de imágenes, no el modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Precisión destacada | Latencia CPU (1 hilo) | Licencia |
|---|---:|---|---|---:|---|
| `page-script-id-hgnet` (este) | 4,00 M | Identificación de escritura por página (21 clases) | 88,0 % en fotografiados; 90,9 % en escaneos | ~79 ms | Apache 2.0 |
| `page-script-id` (MobileNetV4-S) | 2,52 M | Identificación de escritura por página (21 clases) | 84,8 % en fotografiados; 90,1 % en escaneos | ~33 ms | Apache 2.0 |
| ConvNeXt-Tiny (referencia del autor) | ~28 M | Clasificación de imagen genérica | no disponible para esta tarea | ~10 veces más lento | Apache 2.0 |

La comparación con clasificadores de escritura de terceros no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los umbrales por defecto están calibrados sobre PDF web; en documentos gubernamentales el rechazo ronda el 10 % y en fotografiados el 29 %. Es imprescindible reajustar `unknown_threshold` y `script_threshold` sobre una muestra propia.
- Precisión notablemente inferior en fotografías con ángulo oblicuo (69,9 %) y tomadas a mano (81,5 %) frente a documentos digitales (96,3 %).
- El modelo identifica escrituras, no idiomas ni contenidos: no sustituye a un OCR ni a un detector de idioma.
- No cubre todos los sistemas de escritura existentes; las escrituras fuera de las 21 clases deberían caer en `unknown`, pero no hay garantía de ello.
- Riesgo de falsos positivos en páginas con varias escrituras o con texto mínimo (logotipos, sellos, ruido).
- No se documentan sesgos por origen geográfico o tipo de documento más allá de los conjuntos de evaluación; la distribución de entrenamiento no se detalla.
- No se han publicado datos sobre cuantización, por lo que el despliegue en entornos con requisitos estrictos de tamaño debe validarse empíricamente.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar el aviso de licencia y citar el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davanstrien/page-script-id-hgnet
- Modelo hermano (MobileNetV4-Small): https://huggingface.co/davanstrien/page-script-id
- Demo interactiva: https://huggingface.co/spaces/davanstrien/page-script-id-demo
- Modelo base: https://huggingface.co/timm/hgnetv2_b0.ssld_stage2_ft_in1k
- Dataset MDPBench: https://huggingface.co/datasets/Delores-Lin/MDPBench
- Dataset OmniDocBench (parquet): https://huggingface.co/datasets/samiuc/OmniDocBench-parquet
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
