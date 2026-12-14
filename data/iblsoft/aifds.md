# iblsoft/AIFDS

## Resumen

AIFDS (AI Front Detection and Segmentation) es un modelo de segmentación de imágenes orientado a meteorología, desarrollado por IBL dentro de su producto Visual Weather 10. El modelo procesa campos atmosféricos procedentes de reanálisis o de modelos numéricos de predicción (NWP) para identificar y clasificar frentes atmosféricos: cálidos, fríos, estacionarios, ocluidos, líneas de convergencia y ejes de vaguada, cada uno con dos niveles de probabilidad (baja y alta).

Se distribuye exclusivamente en formato ONNX para ejecución con `onnxruntime`, lo que facilita su despliegue en entornos operativos de meteorología sin necesidad de un stack de deep learning completo. La arquitectura es una U-Net convolucional con operaciones de atención, inspirada parcialmente en ConvNeXt-V2 y SHViT, y entrenada con datos del reanálisis global ERA5 como entrada y análisis de frentes de NOAA y GeoSphere como objetivo.

Su relevancia radica en que automatiza una tarea tradicionalmente manual (el análisis frontal sinóptico) sobre salidas de modelos NWP, con una salida categórica de 13 clases que puede integrarse directamente en flujos de visualización y diagnóstico meteorológico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net convolucional con operaciones de atención; bloques inspirados en ConvNeXt-V2 y SHViT; bloque personalizado de convoluciones paralelas a distintos tamaños de kernel apiladas en depthwise convolution |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación sobre campos 2D) |
| Tipos de cuantización | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`model.onnx`) |
| Pipeline | image-segmentation |
| Librería | onnxruntime |
| Tamaño del repositorio | 0.0 GB (según metadatos de Hugging Face) |
| Descargas / likes | 0 descargas, 1 like |

## Arquitectura y entrenamiento

El modelo sigue un esquema U-Net (Ronneberger et al., 2015) con operaciones de atención añadidas. Parte de la estructura y de varios componentes esqueléticos están inspirados en ConvNeXt-V2 y SHViT. Un elemento diferencial es un bloque propio que emplea convoluciones paralelas con distintos tamaños de kernel apiladas en una depthwise convolution, con el objetivo explícito de hacer la red más ancha y menos profunda, minimizando así la huella de memoria. No se documentan el número de parámetros, la profundidad exacta ni las dimensiones de los canales.

El entrenamiento utiliza campos atmosféricos del reanálisis global ERA5 como entrada. Las etiquetas objetivo provienen de dos fuentes: el análisis frontal del NOAA Unified Surface Analysis Fronts y polilíneas de frentes del archivo de análisis superficial operativo de GeoSphere. No se indica el número de tokens, épocas, composición exacta del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables en un modelo de segmentación). La inferencia se ha probado sobre varios modelos NWP y, según la model card, rinde generalmente mejor a escalas más gruesas.

## Capacidades

- Segmentación semántica de campos atmosféricos en 13 clases discretas: sin frente, frente cálido (probabilidad baja y alta), frente frío (baja y alta), frente estacionario (baja y alta), frente ocluido (baja y alta), línea de convergencia (baja y alta) y eje de vaguada (baja y alta).
- Salida de un único campo escalar con valores discretos que codifican categoría y nivel de probabilidad.
- Generación opcional de visualizaciones PNG de depuración (requiere matplotlib y `AI_DEBUG_LEVEL>=2`).
- Volcado del campo de probabilidad por clase en formato `.npz` mediante `AI_FRONT_RAW_PATH`.
- Exportación de resultados como polilíneas en GeoJSON y en XML de features de Visual Weather.
- Integración con Visual Weather mediante el mapa de color `front_gradient.xml`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni capacidades de agente. No es un modelo multimodal ni multilingüe.

## Casos de uso

- Análisis frontal operativo automatizado: el modelo recibe campos de un modelo NWP y devuelve un mapa categórico de frentes, sustituyendo o asistiendo al trazado manual de frentes en boletines sinópticos. Es adecuado porque su salida ya está codificada en clases operativas estándar (cálido, frío, ocluido, estacionario).
- Integración en pipelines de Visual Weather: el modelo se coloca en `share/ai/FrontSegmentation/model.onnx` y su salida se decodifica en la proyección original, exportándose como XML de features o GeoJSON para superponerla sobre campos NWP.
- Diagnóstico meteorológico con campos de fondo: la salida puede superponerse sobre temperatura equipotencial, humedad relativa y viento en 850-700 hPa para interpretar la coherencia física de los frentes detectados.
- Generación de productos GeoJSON para sistemas de información geográfica: mediante `AI_FRONT_GEOJSON_PATH` se obtienen polilíneas de frentes que pueden consumirse en visores GIS o en sistemas de alerta.
- Evaluación comparativa de modelos NWP: al haberse probado la inferencia sobre varios modelos NWP, el modelo puede emplearse para comparar la representación frontal de distintas salidas numéricas a escalas gruesas.
- Investigación y reanálisis: al estar entrenado con ERA5, puede aplicarse sobre campos de reanálisis para estudiar climatología frontal o validar análisis históricos frente a NOAA y GeoSphere.
- Depuración y validación de configuraciones: con `AI_DEBUG_LEVEL` en 1 o 2 y `AI_FRONT_RAW_PATH` se obtienen tiempos por paso y campos de probabilidad por clase, útiles para ajustar umbrales y validar el despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo se distribuye en ONNX y el tamaño del repositorio figura como 0.0 GB en los metadatos, por lo que no se puede derivar una estimación fiable del consumo de memoria.
- GPU recomendadas: no disponible. Al ser un modelo convolucional U-Net de tamaño no documentado, la model card no especifica GPU objetivo.
- Cabe en GPU de consumo: no disponible; no se documenta.
- Opciones de despliegue: `onnxruntime` (requisito explícito), con soporte opcional de matplotlib para generar PNG de depuración. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponible. La model card menciona tiempos por paso en el nivel de depuración 1, pero no publica cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de segmentación frontal atmosférica ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- La distribución de clases esperada está dominada por frentes cálidos, fríos y ocluidos, con ejes de vaguada ocasionales; las clases menos representadas pueden tener peor rendimiento.
- No se debe interpolar el campo de salida; se recomienda usar "Decode in original projection" dentro de Visual Weather.
- El rendimiento depende de la escala: la model card indica que funciona generalmente mejor a escalas más gruesas.
- No se documentan sesgos específicos, pero al entrenarse con ERA5 y análisis de NOAA y GeoSphere, hereda las convenciones y posibles sesgos de esas fuentes.
- Riesgo de alucinación en el sentido de falsos positivos o negativos en la detección de frentes: no se publican métricas de precisión, recall ni IoU que permitan cuantificarlo.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y la licencia.
- El modelo está pensado para el ecosistema Visual Weather y espera rutas y ficheros de configuración concretos (`UNetFrontSegment.json`, `front_gradient.xml`), lo que añade dependencia operativa.
- No se documentan idiomas ni capacidades lingüísticas porque el modelo no procesa texto.
- El repositorio registra 0 descargas y 1 like, y el tamaño figura como 0.0 GB, lo que sugiere que los metadatos pueden estar incompletos o que el artefacto no está plenamente publicado; conviene verificar la integridad de `model.onnx` antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iblsoft/AIFDS
- U-Net (Ronneberger et al., 2015): https://doi.org/10.1007/978-3-319-24574-4_28
- ConvNeXt V2 (Woo et al., 2023): referencia citada en la model card, sin URL directa en la información disponible
- SHViT: referencia citada en la model card, sin URL directa en la información disponible
- ERA5 global reanalysis: fuente de datos de entrada citada, sin URL directa en la información disponible
- NOAA Unified Surface Analysis Fronts: fuente de etiquetas citada, sin URL directa en la información disponible
- GeoSphere operational surface analysis archive: fuente de etiquetas citada, sin URL directa en la información disponible
- Papers referenciados en los tags: arxiv:2301.00808 y arxiv:2401.16456 (sin título ni URL completa en la información disponible)
