# Map-Action/plaintes-fr-classifieur-v2

## Resumen

El clasificador de quejas medioambientales en francés de Map Action (v2) es un modelo de clasificación de texto derivado de `intfloat/multilingual-e5-base` mediante ajuste fino supervisado. Su función es mapear una queja corta redactada en francés (por ejemplo, "Le caniveau est bouché devant l'école") a la taxonomía de incidencias de la plataforma Map Action, que distingue 8 familias y 32 tipos de incidente. El repositorio contiene dos cabezales independientes: `modele-famille/` (8 clases) y `modele-type/` (32 clases).

El modelo resuelve un problema de triaje automático en un contexto de participación ciudadana y gestión medioambiental, presumiblemente orientado a Malí y a poblaciones francófonas. La relevancia actual reside en que sustituye a enfoques clásicos de TF-IDF con regresión logística, con una mejora sustancial en macro F1 (de 51,8 % a 77,2 % en familias y de 35,1 % a 65,7 % en tipos) sobre un conjunto de test de 512 textos con formulaciones no vistas en entrenamiento.

Arquitectónicamente no introduce innovaciones: es un encoder transformer de tipo E5-base (modelo multilingüe de ~278 millones de parámetros, 12 capas, dimensión oculta 768) con una cabeza de clasificación superpuesta. El contexto efectivo está limitado a 512 tokens, coherente con la naturaleza de las quejas cortas. La licencia MIT y el reducido tamaño de los pesos (2,2 GB en el repo, incluyendo ambos cabezales) facilitan su despliegue en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (E5-base) con cabeza de clasificación lineal |
| Parametros totales | ~278 millones (heredados de intfloat/multilingual-e5-base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de E5-base) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; no se documentan cuantizaciones) |
| Idiomas soportados | fr (francés); el modelo base es multilingüe, pero el ajuste fino es solo en francés |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Clases | 8 familias / 32 tipos |
| Tamano del repo | 2,2 GB |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-base`, un encoder transformer de 12 capas y 768 dimensiones de embedding entrenado con objetivos de recuperación contrastiva. Sobre él se añade una cabeza de clasificación y se ajusta de forma supervisada con 8 épocas, batch de 32 y learning rate 4e-5 con warm-up lineal y decaimiento. El dataset de entrenamiento es `Map-Action/plaintes-environnement-fr`, versión 2, con 3.328 textos de entrenamiento (frente a 2.048 en la v1).

Los datos son sintéticos: las quejas se redactaron para cada tipo de incidente y se expandieron con aperturas, lugares y consecuencias. El conjunto de test contiene 512 textos con formulaciones que nunca aparecen en entrenamiento, lo que mide generalización a paráfrasis. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa, algo esperable en un modelo discriminativo. La innovación principal es metodológica: el paso de TF-IDF a embeddings E5 ajustados y la ampliación del dataset, que explican la mejora de rendimiento entre versiones.

## Capacidades

- Clasificación de texto en francés en dos granularidades: 8 familias de incidencia y 32 tipos específicos.
- Etiquetado de quejas medioambientales cortas con vocabulario ciudadano (agua, residuos, calidad del aire, riesgos naturales, degradación del suelo, minería, biodiversidad y molestias).
- Requiere prefijar la entrada con `query: `, convención de los modelos E5.
- No genera texto, no razona de forma multi-paso, no soporta tool calling ni function calling.
- No soporta agentes ni planificación.
- Capacidad multilingüe limitada: aunque el modelo base es multilingüe, el ajuste fino solo se ha validado en francés.
- No dispone de visión, audio ni modo de pensamiento.

## Casos de uso

- Triaje de quejas ciudadanas: integrar el cabezal de familias en un formulario web o aplicación móvil para enrutar automáticamente cada queja al departamento responsable (agua, residuos, aire, etc.) sin intervención humana.
- Priorización operativa: usar el cabezal de tipos para asignar severidad y cola de trabajo a brigadas de inspección, clasificando lotes de cientos de quejas diarias en milisegundos por GPU.
- Análisis de tendencias territoriales: agregar las predicciones por región y periodo para detectar brotes de incidencias (por ejemplo, aumento de quejas por vertidos mineros) y alimentar paneles de gestión.
- Enriquecimiento de bases de datos históricas: reclasificar quejas archivadas sin etiqueta o con etiquetas inconsistentes para construir series temporales comparables.
- Filtrado previo en pipelines de traducción: en el flujo completo descrito por el autor, la entrada llega traducida del bambara; el clasificador puede usarse como primer filtro para descartar textos no relacionados antes de la traducción o para marcar casos de baja confianza.
- Prototipado rápido de taxonomías: al ser un modelo pequeño y con licencia MIT, sirve como línea base para experimentar con nuevas categorías o con datos reales antes de invertir en un modelo mayor.
- Moderación y deduplicación: detectar quejas duplicadas o spam comparando la clase predicha y la similitud de embeddings E5, reutilizando el mismo encoder.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 512 textos de test con formulaciones no vistas en entrenamiento:

| Version | Familias: macro F1 | Familias: accuracy | Tipos: macro F1 | Tipos: accuracy |
|---|---|---|---|---|
| TF-IDF + regresión logística | 51,8 % | 54,3 % | 35,1 % | 36,9 % |
| Embeddings E5 congelados + regresión logística | 62,6 % | 65,4 % | 53,9 % | 56,3 % |
| E5 ajustado, dataset v1 (2.048 textos) | 67,8 % | 69,0 % | 52,7 % | 55,3 % |
| E5 ajustado, dataset v2 (3.328 textos) | 77,2 % | 77,7 % | 65,7 % | 68,4 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, algo esperable en un modelo de clasificación de dominio específico.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,1 GB en fp16 para un solo cabezal; ~2,2 GB si se cargan ambos cabezales simultáneamente.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este modelo y solo se justifican por volumen de peticiones.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, TorchServe, ONNX Runtime, o exportación a formato GGUF/llama.cpp no aplicable por ser encoder de clasificación. vLLM y TGI no están orientados a clasificación de texto.
- Latencia y throughput estimados: no disponible en la información proporcionada; por el tamaño del modelo, se espera del orden de milisegundos por texto en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Map-Action/plaintes-fr-classifieur-v2 | ~278 M | 512 | Clasificación de quejas medioambientales en francés (8/32 clases) | MIT | Hugging Face |
| intfloat/multilingual-e5-base | ~278 M | 512 | Embeddings multilingües; clasificación vía cabeza externa | MIT | Hugging Face |
| TF-IDF + regresión logística (línea base del autor) | no aplica | no aplica | Clasificación de quejas en francés | no disponible | No publicado como modelo |
| Modelos de clasificación franceses genéricos (p. ej., CamemBERT) | ~110 M | 512 | Clasificación de texto general en francés | MIT | Hugging Face |

No se dispone de comparaciones directas con otros clasificadores de quejas medioambientales; la comparativa se limita a alternativas genéricas y a la línea base del propio autor.

## Limitaciones y advertencias

- Los datos de entrenamiento son sintéticos: las quejas se generaron por tipo de incidente y se expandieron artificialmente, lo que puede no reflejar la distribución real de lenguaje ciudadano.
- Solapamiento deliberado entre familias (por ejemplo, "malos olores" aparece en calidad del aire y en molestias), lo que limita el techo de macro F1.
- En el pipeline completo, la entrada proviene de una traducción automática desde bambara, que introduce errores adicionales no contemplados en el entrenamiento.
- Solo se ha validado en francés; el uso en otros idiomas no está respaldado por evaluación.
- Riesgo de alucinación de clase: al ser un clasificador, siempre asigna una etiqueta, incluso ante entradas fuera de dominio; conviene aplicar umbrales de confianza.
- No se documentan sesgos demográficos ni geográficos, pero al ser datos sintéticos es probable que el modelo no capture variación dialectal o regional.
- Licencia MIT: permite uso comercial sin restricciones, pero no hay garantías de exactitud en dominios distintos al de entrenamiento.
- El repositorio incluye dos modelos en subcarpetas; es necesario cargar explícitamente `modele-famille/` o `modele-type/` según la tarea.
- No se documentan versiones cuantizadas ni soporte para despliegue en entornos sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Map-Action/plaintes-fr-classifieur-v2
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Dataset de entrenamiento: `Map-Action/plaintes-environnement-fr` (referenciado en la model card, sin URL directa en la información disponible)
- Plataforma Map Action: https://www.map-action.com
- Taxonomía completa: `taxonomie.json` dentro del repositorio del modelo
- Paper, blog o demo adicionales: no disponible en la información proporcionada
