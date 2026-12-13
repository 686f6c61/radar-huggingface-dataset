# Addax-Data-Science/WUSA-SDZWA-v1

## Resumen

WUSA-SDZWA-v1 (Western USA v1) es un clasificador de imágenes de fauna salvaje desarrollado por San Diego Zoo Wildlife Alliance (SDZWA) y redistribuido por Addax Data Science para su integración en la plataforma AddaxAI. Se trata de un EfficientNet V2 Medium entrenado con la librería animl-py por Kyra Swanson en 2026, diseñado para clasificar especies y grupos taxonómicos en imágenes de cámaras trampa (camera traps) de la región oeste de Estados Unidos. Cubre 51 especies y grupos, y amplía el ámbito del modelo predecesor Southwest USA v3 a toda la región occidental del país.

El modelo resuelve el problema clásico de los proyectos de monitorización ecológica: el volumen ingente de imágenes capturadas por cámaras trampa hace inviable la revisión manual. Con 555.668 imágenes de entrenamiento, mayoritariamente procedentes de conjuntos de datos LILA, y una precisión global del 94,9% sobre un conjunto de evaluación de 46.238 imágenes, el modelo permite automatizar el filtrado y etiquetado de capturas para su posterior análisis científico.

La relevancia actual del modelo radica en su especialización regional y en su empaquetado listo para producción: incluye el checkpoint completo, el orden de clases verificado, un script de inferencia con el preprocesado exacto (redimensionado a 299x299, sin normalización) y una taxonomía resuelta contra el backbone de GBIF. Es, por tanto, una pieza de infraestructura para pipelines de conservación más que un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet V2 Medium (clasificador de imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye checkpoint PyTorch en precisión original) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas de clase en inglés) |
| Licencia | other (sin licencia publicada por el desarrollador; redistribución autorizada solo para AddaxAI) |
| Formato de pesos | PyTorch (`.pt`, state dict más estadísticas de entrenamiento) |

Datos adicionales: resolución de entrada 299x299, sin normalización y con buffer de recorte de 0 píxeles. Tamaño del repositorio: 0,2 GB. Número de clases: 51 especies y grupos.

## Arquitectura y entrenamiento

El modelo es un EfficientNet V2 Medium, una red convolucional de la familia EfficientNet V2 que emplea bloques Fused-MBConv y MBConv con escalado compuesto de profundidad, anchura y resolución. Se trata de un clasificador de imagen estándar, no de un transformer multimodal ni de un modelo generativo: recibe una imagen RGB redimensionada a 299x299 píxeles y emite una distribución de probabilidad sobre 51 clases.

El entrenamiento se realizó con animl-py, la librería de SDZWA para clasificación de imágenes de cámaras trampa, sobre 555.668 imágenes, en su mayoría procedentes de conjuntos de datos LILA. El autor no documenta en la información disponible el número de épocas, la composición exacta del dataset, el uso de aumentos de datos ni si hubo ajuste fino adicional tras la inicialización. La evaluación reportada se realizó sobre 46.238 imágenes, con una precisión global del 94,9%. Addax Data Science verificó de forma independiente el orden de clases sobre 81 recortes etiquetados de ENA24, obteniendo un 85% de top-1 con confusiones plausibles, y renombró la etiqueta `bird_other` a `bird`.

## Capacidades

- Clasificación de imágenes de cámaras trampa en 51 clases de especies y grupos taxonómicos del oeste de Estados Unidos.
- Etiquetado de nivel de especie y de grupo (por ejemplo, categorías agregadas como `bird`), útil cuando la identificación fina no es posible.
- Preprocesado de inferencia reproducible: redimensionado a 299x299, sin normalización y sin recorte adicional, replicando el comportamiento de animl-py.
- Taxonomía integrada: `taxonomy.csv` proporciona los rangos taxonómicos de cada clase resueltos contra el backbone de GBIF, lo que facilita la agregación de resultados por género, familia u orden.
- Integración directa con AddaxAI mediante el script `inference.py` incluido.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multilingües; es exclusivamente un clasificador visual.

## Casos de uso

- Monitorización de biodiversidad con cámaras trampa: el modelo procesa lotes de imágenes y asigna una etiqueta de especie o grupo a cada captura, reduciendo la revisión manual a los casos de baja confianza. Su especialización en el oeste de Estados Unidos lo hace adecuado para estudios regionales.
- Inventarios faunísticos en proyectos de conservación: al incluir taxonomía resuelta contra GBIF, los resultados pueden agregarse por familia u orden para informes de diversidad sin postprocesado taxonómico adicional.
- Filtrado previo en pipelines de investigación: se puede usar como primera etapa para descartar imágenes sin fauna o agrupar por especie antes de un análisis más costoso (por ejemplo, identificación individual o estimación de densidad).
- Detección de especies de interés en programas de seguimiento: con un 94,9% de precisión global, es viable como clasificador de primera línea para alertar sobre la presencia de especies concretas en zonas monitorizadas.
- Integración en AddaxAI: el paquete incluye el checkpoint, el orden de clases verificado y el script de inferencia, por lo que puede desplegarse directamente en la plataforma sin trabajo de ingeniería adicional.
- Procesamiento de archivos históricos de imágenes: al cubrir toda la región occidental (ampliación de Southwest USA v3), permite reclasificar de forma homogénea conjuntos de imágenes recogidos en distintas subregiones.
- Validación cruzada de anotaciones humanas: el modelo puede señalar discrepancias entre la etiqueta manual y la predicción para revisión, aprovechando la verificación independiente del orden de clases ya realizada sobre ENA24.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto de evaluación |
|---|---|---|
| Precisión global (overall accuracy) | 94,9% | 46.238 imágenes (conjunto del autor) |
| Top-1 accuracy | 85% | 81 recortes etiquetados de ENA24 (verificación de Addax) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible. No se dispone de métricas por clase, matriz de confusión completa ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB, por lo que el checkpoint es ligero y cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; una RTX 3060, RTX 4090 o una GPU de datacenter (A100, H100) funcionarán sin problema, aunque para un EfficientNet V2 Medium el cuello de botella será el preprocesado de imágenes y el I/O, no el cómputo.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: el paquete está pensado para AddaxAI e incluye `inference.py` basado en PyTorch y animl-py. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Región | Precisión reportada | Licencia |
|---|---|---|---|---|---|
| WUSA-SDZWA-v1 | EfficientNet V2 Medium | 51 | Oeste de EE. UU. | 94,9% global | other (sin licencia publicada) |
| Southwest USA v3 (SDZWA) | EfficientNet V2 Medium | no disponible | Suroeste de EE. UU. | no disponible | no disponible |
| Otros modelos de animl-py / LILA | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con Southwest USA v3, del que este modelo es una ampliación regional. No se dispone de datos de rendimiento de alternativas comparables para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia restrictiva: el desarrollador (San Diego Zoo Wildlife Alliance) no ha publicado una licencia para los pesos. Addax Data Science los redistribuye únicamente con permiso del desarrollador y para uso en AddaxAI. Cualquier otro uso requiere contactar con el desarrollador; no hay autorización clara para uso comercial.
- Ámbito geográfico y taxonómico limitado: el modelo está entrenado para el oeste de Estados Unidos y 51 clases. Su uso fuera de esa región o con especies no cubiertas producirá predicciones poco fiables.
- Riesgo de confusión entre especies visualmente similares: la verificación independiente sobre ENA24 mostró un 85% de top-1, con errores descritos como confusiones plausibles; en producción conviene aplicar umbrales de confianza y revisión humana.
- Dependencia del preprocesado exacto: el modelo espera redimensionado a 299x299 sin normalización y sin buffer de recorte. Desviarse de este pipeline degradará el rendimiento.
- Orden de clases no alfabético: las etiquetas deben mapearse según `classes.csv` (orden de la matriz de confusión del autor), no según una lista alfabética; un mapeo incorrecto invalida las predicciones.
- Sesgos de dataset: el entrenamiento se basa mayoritariamente en conjuntos LILA, lo que puede introducir sesgos hacia las condiciones de captura, hábitats y especies sobrerrepresentadas en esos datos.
- Sin datos publicados sobre calibración, métricas por clase ni comportamiento con imágenes de baja calidad (nocturnas, mal enfocadas, oclusiones).
- No es un modelo generativo: no admite prompts, tool calling ni razonamiento; no debe evaluarse con los criterios habituales de los LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Addax-Data-Science/WUSA-SDZWA-v1
- AddaxAI: https://addaxdatascience.com/addaxai/
- Addax Data Science: https://addaxdatascience.com/
- Conservation Tech Lab (SDZWA): https://github.com/conservationtechlab
- Repositorio animl-py (referenciado en la model card): no disponible en la información proporcionada
- Conjuntos de datos LILA: no disponible enlace directo en la información proporcionada
- Backbone taxonómico GBIF: no disponible enlace directo en la información proporcionada
