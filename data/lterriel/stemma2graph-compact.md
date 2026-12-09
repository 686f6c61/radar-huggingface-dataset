# lterriel/stemma2graph-compact

## Resumen

stemma2graph-compact es un pipeline ligero de tres modelos ONNX desarrollado por el usuario lterriel para extraer y convertir automáticamente imágenes de *stemmata codicum* impresos (los diagramas de filiación de manuscritos que usa la crítica textual) en grafos dirigidos editables en formato DOT, siguiendo las convenciones del proyecto Open Stemmata. El sistema resuelve un problema muy concreto de las humanidades digitales: la transcripción manual de estos diagramas a formatos estructurados, que hasta ahora requería trabajo filológico especializado.

La arquitectura combina un detector de objetos YOLO26n, un reconocedor de texto CRNN con CTC y una red de relaciones basada en MobileNetV4 más un transformer, seguidos de un decodificador determinista. Todo el conjunto suma 6,5 millones de parámetros y 22 MB en FP32, diseñado para ejecutarse en el navegador sobre CPU mediante onnxruntime-web. Se publica como *research preview* (v0.2.0) y está entrenado exclusivamente con figuras sintéticas.

Su relevancia radica en la extrema ligereza y en el enfoque de despliegue cliente: no requiere GPU ni servidor, lo que lo hace accesible a filólogos e investigadores sin infraestructura de IA. No obstante, sus métricas de acierto son todavía bajas y el propio autor lo presenta como herramienta de borrador, no de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cadena de tres modelos: detector de objetos (YOLO26n), reconocedor de texto (CRNN con CTC) y red de relaciones (MobileNetV4-conv-small + transformer), más decodificador determinista |
| Parámetros totales | 6,5 M (los tres modelos en conjunto) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen) |
| Tipos de cuantización | no disponible (solo se publican pesos FP32) |
| Idiomas soportados | no disponible (reconoce siglas latinas y símbolos gráficos, no texto libre) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, opset 17, FP32 (22 MB en total) |

## Arquitectura y entrenamiento

El pipeline encadena tres etapas. Primero, `detector.onnx` (YOLO26n, inicializado desde pesos COCO de Ultralytics) localiza dos tipos de nodos: siglas escritas y uniones anónimas donde se cruzan líneas sin sigla, habituales en *stemmata* diagonales y dendrogramas. La imagen se redimensiona a 960 px en su lado largo con relleno gris hasta un múltiplo de 32. Después, `ocr_ctc.onnx` (CRNN con CTC, entrenado desde cero) lee cada sigla. Por último, `relnet.onnx` (MobileNetV4-conv-small inicializado desde ImageNet más un transformer) puntúa cada par de nodos para decidir si hay arista, si es continua o discontinua y su dirección. Un decodificador determinista descarta texto que no es nodo, conserva el mejor árbol y añade las contaminaciones.

El entrenamiento se realizó exclusivamente con figuras sintéticas del dataset `lterriel/stemma2graph-synthetic` v1.0.0. No se documentan el número de tokens ni la composición detallada del dataset en la información disponible, ni si hubo ajuste fino con RLHF o DPO (no aplica en este dominio). La innovación destacable es la orientación a inferencia en navegador sobre CPU con onnxruntime-web y la conversión determinista de la salida del modelo a DOT según Open Stemmata.

## Capacidades

- Detección de siglas y uniones anónimas en imágenes de *stemmata codicum* impresos.
- Reconocimiento óptico de caracteres sobre siglas (letras y símbolos filológicos).
- Inferencia de relaciones dirigidas entre nodos: aristas continuas y discontinuas, con orientación.
- Generación de un grafo intermedio en JSON y salida final en DOT (`.gv`) conforme a las convenciones Open Stemmata.
- Ejecución en navegador sobre CPU mediante onnxruntime-web, sin servidor ni GPU.
- No soporta *tool calling*, agentes ni razonamiento multi-paso; es un pipeline de visión especializado de una sola pasada.
- Capacidades multilingües: no aplica; no procesa texto libre, solo siglas.

## Casos de uso

- Digitalización de ediciones críticas: convertir los *stemmata* impresos de ediciones clásicas en grafos editables para bases de datos filológicas como Open Stemmata, partiendo de un borrador que el filólogo revisa.
- Investigación en crítica textual: generar rápidamente representaciones estructuradas de decenas de diagramas para análisis comparativo de tradiciones manuscritas.
- Docencia universitaria: mostrar a estudiantes cómo se formaliza un *stemma* en un grafo dirigido a partir de una imagen, con corrección manual posterior.
- Herramienta web ligera: integrar el pipeline en una aplicación de navegador (como el Space asociado) que no requiera backend ni coste de GPU.
- Enriquecimiento de corpus: procesar lotes de imágenes escaneadas de publicaciones antiguas para poblar repositorios de grafos con revisión humana.
- Prototipado de pipelines de visión: servir de referencia para cadenas ONNX de detección, OCR y relación ejecutables en cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que solo el 12 % de las figuras del conjunto de test se convierten sin error (23 % si se toleran siglas mal leídas), lo que constituye una medida de calidad del pipeline, no un benchmark comparativo estándar.

## Requisitos de hardware

- VRAM: no aplica; el pipeline está diseñado para CPU (22 MB de pesos FP32).
- GPU recomendadas: no necesarias; puede ejecutarse en cualquier CPU moderna de navegador.
- GPU de consumo: no requiere GPU; cabe en cualquier equipo con navegador compatible con onnxruntime-web.
- Opciones de despliegue: onnxruntime-web en navegador; también es posible usar onnxruntime en servidor o escritorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada modelos comparables de extracción de *stemmata* a grafo; el enfoque más cercano sería el de pipelines OCR genéricos combinados con postproceso manual, pero no hay datos de comparación publicados.

## Limitaciones y advertencias

- Estado de *research preview*: el autor recomienda usarlo solo para obtener un primer borrador y corregirlo después.
- Baja tasa de acierto: solo el 12 % de las figuras de test se convierten sin error (23 % tolerando siglas mal leídas).
- Entrenado únicamente con datos sintéticos, lo que puede provocar un rendimiento inferior en figuras reales con estilos tipográficos o de trazado no representados.
- Riesgo de errores en la lectura de siglas y en la inferencia de aristas, direcciones y tipos de línea.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en servicios en red requiere liberar el código derivado bajo la misma licencia.
- Idiomas y cobertura: no disponible; el alcance se limita a siglas y convenciones gráficas de la tradición textual occidental.
- No apto para producción sin revisión humana experta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lterriel/stemma2graph-compact
- Aplicación web (Space): https://huggingface.co/spaces/lterriel/stemma2graph
- Dataset sintético: https://huggingface.co/datasets/lterriel/stemma2graph-synthetic
- Guías Open Stemmata: https://openstemmata.github.io/guidelines.html
- Base de datos Open Stemmata: https://github.com/OpenStemmata/database
- onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
- Código (enlace pendiente según el autor): no disponible
