# imsobluu/plate-glyph-classifier

## Resumen

Plate Glyph Classifier es un modelo experimental de clasificación de imágenes publicado por el usuario imsobluu en Hugging Face. Se trata de una red neuronal convolucional (CNN) en escala de grises diseñada para clasificar un carácter individual de matrícula ya presegmentado, es decir, no realiza detección ni segmentación, sino que recibe un recorte de 36x24 píxeles y devuelve un identificador de clase de entre 47 posibles. El modelo se distribuye en formato ONNX y está pensado para ejecutarse en CPU mediante ONNX Runtime con un único hilo intra-operación y otro inter-operación.

El artefacto es extremadamente compacto: el export por defecto en fp32 ocupa 185.949 bytes (unos 182 KB), lo que lo hace viable para entornos con recursos muy limitados o para despliegues embebidos. El autor lo etiqueta explícitamente como "experimental" y candidato para evaluación offline, y advierte de que la precisión en producción y la latencia de extremo a extremo no están verificadas.

La relevancia de este modelo es acotada: no compite con modelos de lenguaje ni con sistemas OCR generales, sino que cubre una pieza muy concreta de un pipeline de lectura de matrículas (ALPR), donde la segmentación y el ensamblado de secuencia se abordan como etapas separadas. Su interés reside en su tamaño mínimo, su licencia permisiva Apache 2.0 y su formato ONNX portable, más que en un rendimiento validado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red neuronal convolucional) en escala de grises; detalles de capas no disponibles |
| Parametros totales | no disponible (pesos fp32 de 185.949 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | export fp32 por defecto; el autor menciona un selector `--variant` para elegir export, pero solo documenta fp32 |
| Idiomas soportados | no disponible (clasificación de glifos, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (artefacto `models/plate-glyph-classifier-fp32.onnx`) |

## Arquitectura y entrenamiento

La arquitectura es una CNN para clasificación de imágenes en escala de grises. La entrada es un tensor Float32 en formato NCHW con forma `['dynamic', 1, 36, 24]`, es decir, canal único, 36 píxeles de alto y 24 de ancho, con dimensión de lote dinámica. El modelo espera píxeles ya orientados correctamente: la rotación EXIF queda a cargo del llamador. La salida es un identificador de clase del profesor (teacher class ID) entre 47 clases posibles. No se detalla el número de capas, canales ni función de activación.

El entrenamiento utilizó 4.309 recortes etiquetados por un modelo profesor (teacher-labeled), que cubren 42 de las 47 clases. Los datos de entrenamiento y el estado del optimizador no se incluyen en el repositorio; solo se distribuyen un resumen de entrenamiento y los artefactos de inferencia. No se especifica si hubo aumento de datos, balanceo de clases ni técnicas de regularización. La evaluación reportada es de 996 aciertos sobre 1.007 glifos retenidos (held-out), lo que equivale aproximadamente a un 98,9 % de exactitud sobre ese conjunto, aunque el autor no ofrece métricas por clase ni matrices de confusión.

## Capacidades

- Clasificación de un único carácter de matrícula previamente segmentado en una de 47 clases.
- Entrada de imagen en escala de grises de 36x24 píxeles en Float32 NCHW.
- Ejecución en CPU mediante ONNX Runtime con configuración de un hilo intra-operación y uno inter-operación.
- Portabilidad a cualquier runtime compatible con ONNX (no solo ONNX Runtime).
- No realiza detección de matrícula, segmentación de caracteres ni ensamblado de secuencia; esas etapas son externas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá de la clasificación de glifos.

## Casos de uso

- Lectura de matrículas en pipelines ALPR: el modelo se usaría como etapa de clasificación tras un detector y un segmentador de caracteres externos, recibiendo cada recorte de 36x24 y devolviendo la clase del glifo para ensamblar después la secuencia completa.
- Procesamiento en dispositivos con recursos limitados: con un artefacto de 182 KB y ejecución en CPU mediante ONNX Runtime, encaja en sistemas embebidos o gateways de borde donde no cabe un OCR completo.
- Evaluación offline de calidad de segmentación: al clasificar glifos presegmentados, permite medir de forma aislada el error atribuible a la etapa de segmentación frente al del clasificador.
- Prototipado rápido de sistemas de control de acceso: para pruebas de concepto en aparcamientos o accesos donde se necesita una pieza de clasificación ligera y con licencia permisiva.
- Integración en aplicaciones de escritorio o móviles con ONNX Runtime: al ser un modelo ONNX pequeño, puede embeberse en aplicaciones nativas sin dependencias pesadas de deep learning.
- Filtrado y triaje de imágenes en lotes: para preclasificar recortes de matrículas en conjuntos grandes antes de pasarlos a un sistema OCR más costoso, reduciendo el volumen de datos a procesar.
- Docencia y experimentación: como ejemplo mínimo de CNN de clasificación en ONNX para prácticas de despliegue de modelos de visión.

## Benchmarks y rendimiento

El autor reporta únicamente una métrica de exactitud sobre glifos retenidos: 996/1.007 (aproximadamente 98,9 %). No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otros clasificadores de glifos.

| Metrica | Resultado | Conjunto |
|---|---|---|
| Exactitud (aciertos/total) | 996/1.007 (aprox. 98,9 %) | Glifos held-out |
| Cobertura de clases en entrenamiento | 42 de 47 clases | 4.309 recortes etiquetados por profesor |

No se dispone de métricas por clase, matriz de confusión, precisión/recall ni latencia medida.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la práctica; el modelo está pensado para CPU y su artefacto fp32 ocupa 185.949 bytes, por lo que la huella de memoria es mínima (del orden de kilobytes, más el overhead del runtime).
- GPU recomendadas: no se especifican; el autor documenta ejecución en CPU con ONNX Runtime. Cualquier GPU compatible con ONNX Runtime podría ejecutarlo, pero no hay datos de rendimiento.
- ¿Cabe en GPU de consumo? Sí, con enorme holgura, dado el tamaño del modelo; no se requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime (documentado por el autor), y en general cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; el autor indica que la latencia de extremo a extremo no está verificada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, existirían clasificadores de glifos integrados en frameworks ALPR (por ejemplo, componentes de OCR de código abierto), pero no se aportan datos de parámetros, contexto ni rendimiento que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Plate Glyph Classifier | no disponible (182 KB fp32) | no aplica | 996/1.007 en held-out | Apache 2.0 | Hugging Face + GitHub |
| Alternativas ALPR de código abierto | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo marcado como experimental por el autor; la precisión en producción y la latencia de extremo a extremo no están verificadas de forma independiente.
- Solo cubre 42 de las 47 clases en el entrenamiento, por lo que 5 clases no tienen ejemplos de entrenamiento y su comportamiento es incierto.
- Entrenado con etiquetas generadas por un modelo profesor (teacher-labeled), lo que puede propagar los sesgos y errores del profesor.
- No realiza segmentación ni ensamblado de secuencia; un uso incorrecto del pipeline (por ejemplo, alimentar recortes mal segmentados) degradará los resultados.
- Requiere que el llamador gestione la rotación EXIF y entregue píxeles ya orientados; de lo contrario, la clasificación será errónea.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en glifos ambiguos u ocluidos.
- Los datos de entrenamiento y el estado del optimizador no se distribuyen, lo que limita la reproducibilidad y la auditoría.
- Licencia Apache 2.0 permite uso comercial, pero el autor recomienda usar etiquetas independientes antes de tomar decisiones automatizadas.
- No hay información sobre sesgos demográficos o geográficos; al tratarse de glifos de matrícula, el formato de matrícula de cada país condiciona la aplicabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/imsobluu/plate-glyph-classifier
- Repositorio GitHub: https://github.com/imsobluu/plate-glyph-classifier
- Licencia Apache 2.0: https://huggingface.co/imsobluu/plate-glyph-classifier/blob/main/LICENSE
