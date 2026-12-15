# alphaedge-ai/mmBERT-base-fry-16384

## Resumen

mmBERT-base-fry-16384 es una version podada (*trimmed*) del encoder multilingue jhu-clsp/mmBERT-base, desarrollada por alphaedge-ai y optimizada especificamente para el frisio (codigo de idioma `fy`). El podado se ha realizado mediante reduccion del vocabulario: de los 256.000 tokens originales se conservan 16.384, lo que reduce el numero de parametros de 306.939.648 a 122.914.560 (un 59,96% menos) y el tamano del repositorio a unos 0,5 GB.

El modelo mantiene la arquitectura ModernBERT del original (encoder transformer con atencion de contexto largo) y esta pensado para tareas de extraccion de caracteristicas y *fill-mask* en frisio, con una huella de memoria mucho menor que el modelo base. Es relevante para escenarios de despliegue en entornos con recursos limitados donde solo se necesita procesar texto en frisio y no se requiere cobertura multilingue amplia.

Al eliminar del vocabulario los tokens poco frecuentes en frisio, el modelo puede degradarse en otros idiomas, por lo que su uso queda restringido practicamente al frisio. La licencia es MIT y los pesos se distribuyen en formato safetensors para la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), modelo base jhu-clsp/mmBERT-base |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo 16384 del nombre sugiere 16.384 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | frisio (fy) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, derivado de jhu-clsp/mmBERT-base, un encoder multilingue presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). La innovacion principal de esta variante no esta en la arquitectura sino en el proceso de *trimming*: se reduce el vocabulario del tokenizador de 256.000 a 16.384 tokens y se recortan las filas correspondientes de la matriz de embeddings, lo que explica la reduccion del 59,96% en parametros.

El proceso de seleccion de tokens se realizo con 200.000 textos del dataset lbourdois/fineweb-2-trimming, orientado a identificar los tokens mas relevantes para el frisio. No se dispone de informacion sobre el numero de tokens de entrenamiento adicional, la composicion del dataset de preentrenamiento original ni si hubo fases de ajuste fino o RLHF; la model card no detalla estos aspectos.

## Capacidades

- Extraccion de caracteristicas (*feature-extraction*) y representaciones contextuales de texto en frisio.
- Rellenado de mascaras (*fill-mask*): prediccion de tokens enmascarados en una frase.
- Procesamiento de texto en frisio con un vocabulario reducido y especifico del idioma.
- Compatible con la libreria transformers y con endpoints del Hub.
- No es un modelo generativo: no soporta generacion de texto libre, tool calling ni razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni modo de razonamiento (*thinking*).
- Soporte multilingue muy limitado: al haberse eliminado tokens de otros idiomas, el rendimiento fuera del frisio puede ser pobre.

## Casos de uso

- Clasificacion de texto en frisio: usar las representaciones del encoder como entrada para un clasificador entrenado encima (por ejemplo, analisis de sentimiento o deteccion de spam en contenido frisio), aprovechando su menor huella de memoria.
- Busqueda semantica en corpus frisios: generar embeddings de documentos y consultas para un motor de recuperacion, con un modelo de 123 millones de parametros que cabe en CPU o GPU modestas.
- Rellenado de huecos en textos frisios: tareas de *fill-mask* para correccion o sugerencia de palabras en editores y herramientas linguisticas.
- Etiquetado de secuencias (NER, POS): ajuste fino del encoder para reconocimiento de entidades o analisis morfologico en frisio, con un coste de entrenamiento reducido.
- Filtrado y deduplicacion de datos: calcular similitudes entre textos frisios para limpiar corpus de entrenamiento o detectar duplicados.
- Procesamiento en el borde (*edge*): despliegue en dispositivos con poca memoria gracias a los 0,5 GB del repositorio, para aplicaciones de analisis de texto frisio en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precision completa (fp32, ~123 M de parametros) y menos de 0,25 GB en fp16/bf16; el tamano del repositorio es de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y en CPU sin problemas.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), endpoints del Hub; no se mencionan soportes especificos de vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-fry-16384 | 122.914.560 | 16.384 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | no disponible | no disponible en la informacion | Hugging Face |
| mBERT (bert-base-multilingual-cased) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |

La comparativa directa con el modelo base muestra una reduccion del 59,96% en parametros y del 93,60% en vocabulario, a cambio de perder cobertura multilingue. No se dispone de datos de rendimiento comparado con otras alternativas.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para frisio; su rendimiento en otros idiomas puede degradarse notablemente al haberse eliminado tokens de otros idiomas del vocabulario.
- No es un modelo generativo: no debe usarse para tareas de generacion de texto, chat o agentes.
- Riesgo de alucinacion no aplica de forma directa por ser un encoder, pero las predicciones de *fill-mask* pueden ser imprecisas en contextos ambiguos.
- La longitud de contexto no esta confirmada en la model card; el sufijo 16384 sugiere 16.384 tokens, pero debe verificarse antes de usarlo en produccion con textos largos.
- Licencia MIT: permite uso comercial con atribucion, pero conviene revisar las obligaciones de la licencia del modelo base jhu-clsp/mmBERT-base, no detalladas en la informacion disponible.
- El modelo tiene muy pocas descargas (28) y ningun like, por lo que su validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-fry-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
