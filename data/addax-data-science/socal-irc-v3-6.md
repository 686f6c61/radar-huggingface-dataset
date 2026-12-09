# Addax-Data-Science/SOCAL-IRC-v3-6

## Resumen

SOCAL-IRC-v3-6 es un modelo de clasificación de imágenes de fauna, no un modelo de lenguaje. Lo desarrolla Irvine Ranch Conservancy (IRC), una organización de conservación del condado de Orange (California), y Addax Data Science lo redistribuye en este repositorio para facilitar su integración en la plataforma AddaxAI. El modelo resuelve un problema acotado: clasificar imágenes de cámaras trampa en 18 clases de especies (o categorías de interés) para el seguimiento de biodiversidad en el sur de California.

Técnicamente es un clasificador de visión por computador basado en EfficientNetV2 Small a una resolución de entrada de 384x384, entrenado con el framework MEWC (Monitoring and Estimation of Wildlife with Cameras) y serializado en formato Keras. No es un transformer generativo: no produce texto, no admite instrucciones y no tiene ventana de contexto en el sentido de los LLM. Su valor está en la precisión sobre un dominio concreto: según el README del desarrollador, alcanza un 96,9% de exactitud global y un F1 macro de 0,966 sobre un conjunto de test reservado de 3.669 imágenes.

El repositorio tiene un tamaño de 0,1 GB, 44 descargas y ninguna interacción social, lo que refleja su naturaleza de artefacto de nicho para pipelines de ecología y monitorización de fauna. La licencia CC BY-NC 4.0 limita el uso comercial, algo crítico si se pretende desplegar en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2 Small (CNN), framework MEWC, Keras 3.3.3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imágenes, entrada 384x384 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación visual; nombres de clase en inglés, emitidos en minúsculas) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | Keras (`IRC.Species.Classification.Model.keras`), backend TensorFlow |
| Clases de salida | 18 |
| Resolución de entrada | 384x384 |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes basado en EfficientNetV2 Small, una CNN con bloques de convolución fusionada y atención ligera, entrenada con el framework MEWC del propio desarrollador. La entrada se fija a 384x384 píxeles y la cabeza de clasificación produce 18 salidas correspondientes a las clases de especies del proyecto. El artefacto se distribuye como fichero Keras nativo (Keras 3.3.3) con backend TensorFlow, y el repositorio incluye además `inference.py` con una implementación de `ModelInference` para AddaxAI.

No se dispone de información sobre el volumen de tokens o imágenes de entrenamiento, la composición exacta del dataset, el uso de aumentación de datos ni si hubo ajuste fino posterior. El único dato de evaluación publicado es el del conjunto de test reservado (3.669 imágenes, 96,9% de exactitud y F1 macro 0,966). Un detalle relevante para la integración: el fichero `class_list.yaml` conserva el orden de la tabla de entrenamiento de `mewc-train`, que no coincide con los índices de salida del modelo; las salidas siguen el orden alfabético de los nombres de clase (codificación de scikit-learn), y así lo interpretan `inference.py` y `mewc-predict`. Ignorar esto produce un mapeo de etiquetas incorrecto.

## Capacidades

- Clasificación de imágenes de cámaras trampa en 18 clases de especies o categorías definidas por el proyecto.
- Salida de etiquetas en minúsculas, alineadas con el orden alfabético de las clases.
- Integración con AddaxAI mediante `inference.py` (backend TensorFlow).
- Mapeo taxonómico de clases a GBIF a través de `taxonomy.csv`, para el árbol de filtros de AddaxAI.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni modo de pensamiento.
- No procesa audio ni vídeo de forma nativa (solo imágenes estáticas).

## Casos de uso

- Monitorización de biodiversidad con cámaras trampa: el modelo clasifica automáticamente las imágenes capturadas en campo en las 18 clases del proyecto, sustituyendo la revisión manual de miles de fotos y reduciendo el coste de los estudios de fauna.
- Procesamiento por lotes en pipelines de AddaxAI: al estar empaquetado con `inference.py` y `taxonomy.csv`, se puede encadenar en flujos existentes de AddaxAI para clasificar carpetas enteras de imágenes y agregar resultados por especie.
- Estudios de ocupación y abundancia relativa: las etiquetas por imagen permiten calcular índices de frecuencia de detección por especie y por periodo, útiles en informes de conservación.
- Investigación académica en ecología: sirve como línea base reproducible (pesos sin modificar, hash sha256 documentado) para comparar clasificadores de fauna en el sur de California.
- Filtrado previo en proyectos de ciencia ciudadana: descarta imágenes vacías o sin fauna de interés antes de la validación humana, acelerando la curación de datasets.
- Prototipado de sistemas de alerta temprana: combinado con un sistema de transmisión de cámaras, puede señalar detecciones de especies concretas para revisión prioritaria por parte de gestores de conservación.

## Benchmarks y rendimiento

Datos publicados por el desarrollador en el README, sobre un conjunto de test reservado de 3.669 imágenes:

| Metrica | Valor |
|---|---|
| Exactitud global | 96,9% |
| F1 macro | 0,966 |
| Numero de clases | 18 |
| Resolucion de entrada | 384x384 |

No se han publicado resultados comparativos con otros modelos de clasificación de fauna en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; EfficientNetV2 Small a 384x384 es un modelo ligero, probablemente inferior a 2 GB en FP32 para inferencia por lotes pequeños, pero no hay medición publicada.
- GPU recomendadas: cualquier GPU con soporte TensorFlow/CUDA; para lotes grandes se recomiendan A100 o H100, aunque el modelo no las requiere.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU para volúmenes moderados, aunque no hay cifras confirmadas.
- Opciones de despliegue: TensorFlow/Keras nativo, script `inference.py` de AddaxAI; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SOCAL-IRC-v3-6 | EfficientNetV2 Small (MEWC) | 18 | 384x384 | CC BY-NC 4.0 | Hugging Face (AddaxAI) |
| Megadetector | Detector de objetos (CNN) | Detección genérica de fauna | variable | Licencia abierta (ver repositorio) | GitHub |
| Modelos MEWC genéricos | EfficientNet / otras CNN | variable según entrenamiento | variable | variable | GitHub (zaandahl/mewc) |

La comparación directa con Megadetector no es equivalente: Megadetector detecta animales de forma genérica, mientras que este modelo clasifica especies concretas de un dominio geográfico limitado. No se dispone de benchmarks cruzados publicados.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial; cualquier despliegue en producción con fines lucrativos requiere autorización del titular.
- Dominio geográfico y taxonómico restringido: entrenado para el sur de California y 18 clases concretas; el rendimiento fuera de ese contexto no está validado.
- Riesgo de clasificación errónea en imágenes de baja calidad, nocturnas, con oclusión o con especies no representadas en el entrenamiento.
- El orden de las clases en `class_list.yaml` no coincide con los índices de salida; un mapeo incorrecto invalida los resultados silenciosamente.
- No hay información publicada sobre sesgos demográficos, de iluminación o de sesgo por hábitat.
- No es un modelo generativo: no admite prompts, instrucciones ni razonamiento; usarlo como tal producirá resultados sin sentido.
- El repositorio es una redistribución; la responsabilidad sobre la licencia y la atribución recae en el usuario, que debe revisar los términos originales del desarrollador.
- Sin métricas de calibración ni matrices de confusión publicadas, no se puede evaluar el rendimiento por clase individual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Addax-Data-Science/SOCAL-IRC-v3-6
- Repositorio del desarrollador: https://github.com/Monitoring-Research-IRC/irc-species-classification-model
- Framework MEWC: https://github.com/zaandahl/mewc
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- AddaxAI: https://addaxdatascience.com/addaxai/
- Addax Data Science: https://addaxdatascience.com/
