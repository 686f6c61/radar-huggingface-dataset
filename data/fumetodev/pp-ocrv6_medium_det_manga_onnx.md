# fumetodev/PP-OCRv6_medium_det_manga_ONNX

## Resumen

PP-OCRv6_medium_det_manga_ONNX es un detector de texto especializado en manga japonés, publicado por el usuario fumetodev como un ajuste fino (finetune) de PaddlePaddle/PP-OCRv6_medium_det. El modelo resuelve un problema concreto: la separación de líneas de texto muy próximas en diálogo vertical, donde una caja de detección ligeramente demasiado ancha captura caracteres de la columna contigua. Según el autor, el ajuste eleva al 99,5 % la proporción de líneas cuya caja cubre casi toda una línea con ajuste estrecho y mínima captura de texto vecino, frente al 97,6 % del detector original tras ajuste de umbral.

Se distribuye como modelo ONNX (opset 17) con un tamaño de repositorio de 0,1 GB, pensado para integrarse en pipelines de OCR de manga en producción. El modelo toma una imagen BGR normalizada y devuelve un mapa de probabilidad de texto; la extracción de cajas se configura mediante el archivo config.json incluido. Está licenciado bajo Apache 2.0, lo que permite uso comercial.

Con 0 descargas y 0 likes en el momento de la consulta y una fecha de creación y actualización del mismo día, se trata de un artefacto recién publicado y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (detector de texto basado en PP-OCRv6_medium_det, exportado a ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión para detección de texto, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (formato ONNX, opset 17) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17); configuración adicional en config.json |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna (tipo de backbone, número de parámetros o diseño de la cabeza de detección) más allá de que hereda la del modelo base PaddlePaddle/PP-OCRv6_medium_det. El artefacto publicado es un ajuste fino de ese detector, exportado a ONNX en opset 17, orientado específicamente al manga japonés y, en particular, al diálogo vertical.

El autor indica que el ajuste se centró en separar líneas de texto muy próximas y que la evaluación se realizó con una comprobación propia: porcentaje de líneas cuya caja cubre casi toda una línea mientras se ajusta con estrechez y captura muy poco texto vecino. El resultado reportado es del 99,5 %, frente al 97,6 % del detector original tras ajuste de umbral. No se especifican el número de imágenes de entrenamiento, la composición del dataset, el proceso de anotación ni el uso de técnicas de optimización adicionales.

## Capacidades

- Detección de cajas de texto en imágenes de manga japonés mediante mapa de probabilidad de texto.
- Separación de líneas verticales muy próximas, reduciendo columnas fusionadas respecto al detector base.
- Entrada de imagen BGR normalizada; salida de mapa de probabilidad de texto procesable para extracción de cajas.
- Extracción de cajas configurable mediante config.json (preprocesamiento y umbrales).
- Integración con un reconocedor complementario del mismo autor (PP-OCRv6_small_rec_manga_ONNX) para leer el texto dentro de cada caja.
- No soporta tool calling, agentes, generación de texto ni capacidades multimodales más allá de la detección de texto.
- El filtrado de onomatopeyas (efectos de sonido) se indica como un paso separado, no incluido en este modelo.

## Casos de uso

- Digitalización de páginas de manga en vertical: el modelo detecta y separa las líneas de diálogo vertical, evitando que las cajas capturen caracteres de la columna vecina, lo que facilita el recorte posterior para OCR.
- Pipelines de traducción automática de manga: como primer paso de un flujo detección → reconocimiento → traducción, el modelo genera cajas limpias que el reconocedor PP-OCRv6_small_rec_manga_ONNX puede leer sin mezclar columnas.
- Escaneado y archivado de colecciones: procesado por lotes de páginas escaneadas para extraer regiones de texto con coordenadas fiables antes de almacenarlas o indexarlas.
- Extracción de texto para búsqueda en catálogos digitales: obtener cajas de diálogo por página permite enlazar el texto reconocido con su ubicación en la imagen, útil en visores de lectura.
- Limpieza de imágenes para reedición: las cajas detectadas permiten localizar y eliminar o reemplazar texto en páginas de manga para ediciones localizadas.
- Integración en herramientas de lectura asistida: aplicaciones que resaltan o amplían las líneas de diálogo detectadas sobre la página original.
- Validación de calidad en pipelines de digitalización: la baja tasa de columnas fusionadas indicada por el autor (99,5 % de líneas con caja ajustada frente al 97,6 % del base) sirve como criterio para filtrar páginas problemáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo reportado por el autor es la tasa de líneas cuya caja cubre casi toda una línea con ajuste estrecho y mínima captura de texto vecino: 99,5 % en este modelo frente al 97,6 % del detector original tras ajuste de umbral. El autor señala además que el error de carácter global (CER) se mantuvo aproximadamente igual.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repositorio ocupa 0,1 GB, por lo que el modelo es muy ligero y previsiblemente cabe en cualquier GPU de consumo, aunque no se da cifra concreta de memoria.
- GPU recomendadas: no disponibles; no se especifica hardware de referencia.
- Compatibilidad con GPU de consumo: probable por el tamaño del artefacto (0,1 GB) y el formato ONNX, aunque no se confirma con datos del autor.
- Opciones de despliegue: inferencia con ONNX Runtime; el autor exporta a ONNX (opset 17) e indica que la extracción de cajas se configura con config.json. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de texto.
- Latencia y throughput: no disponibles.
- Emparejamiento recomendado: junto con fumetodev/PP-OCRv6_small_rec_manga_ONNX para el reconocimiento del texto dentro de las cajas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-OCRv6_medium_det_manga_ONNX (este modelo) | No disponible | No aplica | 99,5 % de líneas con caja ajustada según comprobación propia del autor | Apache 2.0 | ONNX opset 17 |
| PaddlePaddle/PP-OCRv6_medium_det (modelo base) | No disponible | No aplica | 97,6 % de líneas con caja ajustada tras ajuste de umbral, según el autor | No disponible en la información | No disponible en la información |
| fumetodev/PP-OCRv6_small_rec_manga_ONNX | No disponible | No aplica | No disponible | No disponible en la información | ONNX; es reconocedor, no detector, y complementa a este modelo |
| Otros detectores de texto comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de parámetros, licencia o rendimiento del modelo base más allá de la tasa comparativa citada, ni de otros detectores de texto para comparar con rigor.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para manga japonés y diálogo vertical; su rendimiento en texto horizontal, otros idiomas o documentos no se ha documentado.
- El autor reconoce que el error de carácter global (CER) se mantiene aproximadamente igual que en el detector base; la mejora se centra en la separación de columnas, no en la precisión de reconocimiento.
- El filtrado de onomatopeyas y efectos de sonido no está incluido y debe hacerse como paso separado.
- No se documentan sesgos, riesgos de alucinación (no aplica a un detector) ni límites de número de cajas detectadas.
- Licencia Apache 2.0: permite uso comercial, pero deben revisarse las condiciones del modelo base PaddlePaddle/PP-OCRv6_medium_det, cuya licencia no consta en la información disponible.
- Modelo recién publicado (0 descargas, 0 likes en la fecha de consulta), sin validación externa ni evaluación independiente; la única métrica procede del propio autor y de una comprobación diseñada por él.
- No se proporcionan instrucciones completas de preprocesamiento fuera de config.json ni ejemplos de código en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fumetodev/PP-OCRv6_medium_det_manga_ONNX
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det
- Reconocedor complementario del mismo autor: https://huggingface.co/fumetodev/PP-OCRv6_small_rec_manga_ONNX
- Configuración de preprocesamiento y extracción de cajas: config.json dentro del repositorio del modelo
