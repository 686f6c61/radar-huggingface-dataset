# marcioklepacz/rosetta-cars

## Resumen

Rosetta Cars es un modelo de clasificación de vehículos desarrollado por el usuario de Hugging Face marcioklepacz. Su función es mapear atributos de vehículos procedentes de feeds del sector automovilístico brasileño a clases del catálogo KBB (Kelley Blue Book) en su instantánea de diciembre de 2026. Cada predicción devuelve un identificador de clase que puede resolverse a un vehículo, una versión (trim) y una versión de catálogo por año de modelo.

Técnicamente no es un modelo de lenguaje ni una red neuronal profunda de gran escala: se trata de un pipeline clásico de procesamiento de lenguaje natural compuesto por un vectorizador TF-IDF (caracteres y palabras) seguido de un perceptrón multicapa (MLP) implementado en PyTorch. El repositorio ocupa 0,4 GB e incluye el vectorizador serializado con Joblib, los pesos del checkpoint, el catálogo de clases en JSONL y el código del modelo.

Su relevancia es acotada pero práctica: resuelve un problema concreto de normalización de datos en el dominio automovilístico brasileño, donde los feeds de terceros usan nomenclaturas inconsistentes frente al catálogo oficial. La precisión reportada del 94,70% top-1 se ha medido únicamente sobre ejemplos sintéticos de validación, por lo que su generalización a listados reales no está establecida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TF-IDF (caracteres y palabras) + perceptrón multicapa (MLP) en PyTorch |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada tabular/JSON serializado) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entradas en portugués brasileño por el dominio, no declarado) |
| Licencia | no disponible |
| Formato de pesos | checkpoint.pt (PyTorch) + vectorizer.joblib (Joblib) + kbb_classes.jsonl (catálogo) |

## Arquitectura y entrenamiento

El modelo combina un vectorizador TF-IDF que extrae características a nivel de carácter y de palabra sobre la representación JSON de los atributos del vehículo (por ejemplo, marca, modelo y año), y un perceptrón multicapa entrenado en PyTorch que recibe el vector disperso convertido a denso y produce una distribución softmax sobre las clases del catálogo KBB. La salida se resuelve mediante `topk` para devolver las tres clases más probables con su puntuación.

El catálogo incluye una clase `AMBIGUOUS` para entradas que no permiten identificar de forma fiable una única clase de vehículo. El checkpoint final alcanzó un 94,70% de precisión top-1 sobre una partición de validación aleatoria de ejemplos sintéticos de feed. El autor indica explícitamente que el rendimiento sobre listados reales y formatos de feed no vistos no ha sido establecido. No se dispone de información sobre el número de ejemplos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste adicionales.

## Capacidades

- Clasificación de vehículos a partir de atributos estructurados (marca, modelo, año) serializados como JSON.
- Extracción de características textuales mediante TF-IDF de caracteres y palabras, lo que aporta robustez frente a variaciones ortográficas y de formato en los nombres de modelo.
- Predicción top-k (el ejemplo oficial usa top-3) con puntuaciones de confianza por clase.
- Resolución de identificadores de clase a vehículo, versión y versión de catálogo por año de modelo mediante el fichero `kbb_classes.jsonl`.
- Clase `AMBIGUOUS` para señalar entradas no resolubles de forma fiable.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es un clasificador supervisado de una sola pasada.

## Casos de uso

- Normalización de inventario en marketplaces de automoción: el modelo permite mapear las descripciones heterogéneas de vehículos que llegan de feeds de terceros a identificadores canónicos del catálogo KBB, facilitando la deduplicación y el cruce de stock entre fuentes.
- Enriquecimiento de catálogos: al recibir marca, modelo y año de un anuncio, devuelve la clase de catálogo correspondiente junto con la versión y el año de modelo, lo que permite completar fichas técnicas de forma automática.
- Detección de entradas problemáticas: la clase `AMBIGUOUS` actúa como mecanismo de abstención, útil para derivar a revisión manual los registros que no se pueden clasificar con fiabilidad en lugar de forzar una asignación errónea.
- Validación de calidad de feeds: comparar la clase predicha con la declarada por el proveedor del feed permite detectar discrepancias sistemáticas en la nomenclatura de marcas o modelos.
- Clasificación por lotes en pipelines de datos: al ser un pipeline TF-IDF + MLP ligero, puede ejecutarse en CPU sobre grandes volúmenes de registros sin necesidad de GPU, integrándose en procesos ETL nocturnos.
- Prototipado interactivo: el autor publica un playground en Streamlit que permite probar el modelo con entradas concretas antes de integrarlo en un sistema productivo.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto de evaluación |
|---|---|---|
| Precisión top-1 | 94,70% | Partición de validación aleatoria de ejemplos sintéticos de feed |

El autor advierte de que esta métrica mide el rendimiento sobre filas sintéticas reservadas y que no se ha establecido el comportamiento sobre listados reales ni sobre formatos de feed no vistos. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el pipeline TF-IDF + MLP es ligero y no requiere GPU; el ejemplo oficial carga el checkpoint con `map_location="cpu"`.
- VRAM estimada: no disponible; el modelo está pensado para ejecutarse en CPU y el tamaño del repositorio (0,4 GB) incluye vectorizador, checkpoint y catálogo.
- GPU recomendadas: no aplica; cualquier GPU sería innecesaria para este tipo de carga.
- Cabe en cualquier equipo consumer: sí, incluidos portátiles sin GPU dedicada.
- Opciones de despliegue: ejecución directa con Python 3.12, PyTorch 2.15.0, scikit-learn 1.9.1 y joblib 1.6.0; el autor publica además un playground en Streamlit. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se citan modelos comparables de clasificación de vehículos ni alternativas de la misma categoría.

## Limitaciones y advertencias

- La precisión del 94,70% se ha medido solo sobre ejemplos sintéticos de validación; el rendimiento en listados reales y formatos de feed no vistos no está establecido.
- El modelo está especializado en el catálogo KBB de diciembre de 2026 y en feeds del mercado brasileño; fuera de ese dominio o con catálogos posteriores su utilidad no está garantizada.
- La licencia no está declarada en la información disponible, por lo que no se puede confirmar la viabilidad de uso comercial sin consultar al autor.
- Los idiomas soportados no están declarados; por el dominio se espera portugués brasileño, pero no es una garantía explícita.
- El autor advierte de que el vectorizador Joblib debe cargarse únicamente desde una fuente de confianza, ya que la deserialización de ficheros Joblib puede ejecutar código arbitrario.
- Es necesario usar el catálogo y el vectorizador distribuidos junto con el checkpoint para que los identificadores de salida y las características mantengan su significado original.
- El modelo no genera texto ni razona: es un clasificador de una pasada y no debe emplearse para tareas fuera de la clasificación de vehículos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marcioklepacz/rosetta-cars
- Playground en Streamlit: https://huggingface.co/spaces/marcioklepacz/rosetta-cars-streamlit
- Repositorio del proyecto (código fuente y configuración de entrenamiento): https://github.com/comparacar/rosetta-cars
