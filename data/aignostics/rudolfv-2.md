# Aignostics/RudolfV-2

## Resumen

RudolfV-2 es un modelo fundacional de visión por transformer (ViT) especializado en histopatología computacional, desarrollado por Aignostics. Su propósito es extraer representaciones (embeddings) densas y de alta calidad de imágenes de tejidos teñidos con hematoxilina-eosina (H&E) y otras tinciones, que luego sirven como base para tareas downstream como clasificación de subtipos tumorales, detección de metástasis, segmentación de regiones de interés o predicción de biomarcadores moleculares. No es un modelo generativo: es un extractor de características auto-supervisado.

El modelo cuenta con aproximadamente 1.134 millones de parámetros (1,13 B), lo que lo sitúa en la gama de ViT grandes tipo ViT-L, y se distribuye en formato safetensors para su uso con la librería transformers mediante código personalizado. El repositorio ocupa 4,5 GB y el acceso está restringido: es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia es de tipo "other", lo que obliga a revisar los términos específicos antes de cualquier uso comercial.

Su relevancia actual radica en que la patología digital está migrando hacia flujos de trabajo basados en modelos fundacionales: en lugar de entrenar una CNN desde cero para cada tarea, se reutilizan embeddings preentrenados sobre millones de parches histológicos y se entrena una cabeza ligera encima. RudolfV-2 se posiciona como una alternativa europea (Aignostics es una empresa alemana) a modelos como UNI, Virchow o Prov-GigaPath, con la ventaja de un tamaño manejable que cabe en GPUs de consumo para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) auto-supervisado, según tags del repositorio (detalle de capas y dimensión no disponible) |
| Parametros totales | 1.133.789.200 (~1,13 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; el equivalente sería el número de parches por imagen, no especificado) |
| Tipos de cuantizacion | No disponible en la información proporcionada; al ser safetensors, admite cuantización a FP16/BF16/INT8 vía herramientas estándar |
| Idiomas soportados | No aplica (modelo de visión); no disponible |
| Licencia | other (términos específicos en la model card; acceso restringido) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

RudolfV-2 es un Vision Transformer entrenado de forma auto-supervisada sobre imágenes de patología digital. Los tags del repositorio confirman la familia (vision-transformer, self-supervised, foundation-model) y el dominio (pathology, histopathology, computational-pathology). El número de parámetros (1,13 B) es consistente con un ViT de escala grande, aunque la información proporcionada no detalla el número de capas, la dimensión de los embeddings, el tamaño de parche ni la resolución de entrada nativa.

Tampoco se especifican en la información disponible el volumen de tokens de entrenamiento, la composición exacta del corpus de imágenes (número de portaobjetos, órganos cubiertos, tinciones incluidas) ni si se aplicaron etapas de ajuste supervisado o destilación tras el preentrenamiento auto-supervisado. La innovación principal, por el posicionamiento del modelo, es el preentrenamiento a gran escala sobre parches histológicos para producir representaciones transferibles a múltiples tareas downstream sin reentrenamiento completo.

## Capacidades

- Extracción de características (embeddings) de imágenes de tejido histopatológico, principalmente tinciones H&E.
- Pipeline declarado en Hugging Face: image-feature-extraction.
- Representaciones reutilizables para clasificación, regresión y segmentación mediante cabezas ligeras entrenadas encima.
- Aprendizaje auto-supervisado que permite aprovechar datos no anotados, abundantes en patología.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No es un modelo generativo: no produce texto, código ni respuestas conversacionales.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión general (natural) o audio: no disponible / no aplica.
- Capacidades multilingües: no aplica.

## Casos de uso

- Clasificación de subtipos tumorales: se extraen embeddings de parches o portaobjetos completos y se entrena un clasificador lineal o MLP sobre ellos; el coste de anotación se reduce drásticamente frente a entrenar una CNN desde cero.
- Detección de metástasis en ganglios linfáticos: los embeddings del modelo alimentan un detector binario que prioriza portaobjetos sospechosos para revisión del patólogo, actuando como triaje en el flujo de diagnóstico.
- Predicción de biomarcadores moleculares a partir de morfología (por ejemplo, estado de receptores o mutaciones): útil cuando la secuenciación es costosa o lenta y se busca una señal morfológica previa.
- Búsqueda por similitud de casos (retrieval): indexar embeddings de un archivo histórico de portaobjetos permite recuperar casos morfológicamente parecidos para apoyo a la decisión o docencia.
- Control de calidad de tinciones y escaneos: detectar parches con artefactos, desenfoque o tinción deficiente comparando la distribución de embeddings con la de un conjunto de referencia limpio.
- Segmentación de regiones de interés (tumor, estroma, necrosis): usar los mapas de características del ViT como entrada a decodificadores de segmentación para delimitar áreas relevantes en el portaobjetos.
- Investigación traslacional: generar representaciones homogéneas de cohortes heterogéneas para análisis de supervivencia o asociación genotipo-fenotipo sin reentrenar el backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 2,3-3 GB solo para pesos, más activaciones; en la práctica, 6-10 GB según el tamaño de lote y la resolución de los parches.
- En FP32: aproximadamente 4,5 GB solo para pesos.
- GPU recomendadas para producción: A100, H100, L40S o A10G para procesar portaobjetos completos por lotes.
- GPU de consumo: cabe en RTX 4090 (24 GB), RTX 4080/4070 Ti (16 GB) e incluso en GPUs de 8 GB con lotes pequeños y FP16.
- Opciones de despliegue: transformers con código personalizado (custom_code), exportación a ONNX/TorchScript para servir con Triton o similar; vLLM y llama.cpp no aplican por ser un modelo de visión.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del número de parches por portaobjetos (típicamente miles) y del tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RudolfV-2 (Aignostics) | ~1,13 B | Histopatología | Parches de imagen (resolución no disponible) | other | Gated en Hugging Face |
| UNI (Mahmood Lab) | ~307 M (ViT-L) | Histopatología | Parches 224 px | Licencia no comercial | Gated en Hugging Face |
| Virchow (Paige) | ~632 M (ViT-H) | Histopatología | Parches 224 px | Licencia específica | Gated en Hugging Face |
| Prov-GigaPath | ~1,1 B (ViT gigapixel) | Histopatología | Portaobjetos completos | Licencia específica | Gated en Hugging Face |

Datos de parámetros de los competidores tomados de sus respectivas model cards públicas; el rendimiento comparativo no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy específico: no debe usarse con imágenes naturales, fotografías ni documentos; su rendimiento fuera de histopatología será deficiente.
- No es un dispositivo médico: no se ha validado en la información disponible para diagnóstico clínico; cualquier uso en entorno sanitario requiere validación regulatoria independiente.
- Sesgos potenciales derivados del corpus de entrenamiento (órganos, tinciones, escáneres y poblaciones sobrerrepresentadas), no documentados en la información disponible.
- Riesgo de que los embeddings no generalicen a laboratorios con protocolos de tinción o escáneres distintos a los del entrenamiento; conviene validar la distribución antes de desplegar.
- Licencia "other" con acceso restringido: es imprescindible leer los términos en Hugging Face antes de cualquier uso comercial o redistribución.
- El repositorio usa custom_code, por lo que requiere confiar en el código remoto del autor al cargarlo con transformers (trust_remote_code).
- No hay información pública en la fuente sobre límites de resolución, número máximo de parches o estrategias de agregación a nivel de portaobjetos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aignostics/RudolfV-2
- Página del autor (Aignostics): https://www.aignostics.com
- Repositorio de la librería transformers: https://github.com/huggingface/transformers
