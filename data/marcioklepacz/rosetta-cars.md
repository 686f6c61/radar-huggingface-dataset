# marcioklepacz/rosetta-cars

## Resumen

Rosetta Cars es un modelo de clasificación de vehículos desarrollado por el usuario marcioklepacz (vinculado al proyecto comparacar en GitHub). Su función es mapear atributos de vehículos procedentes de feeds del sector automovilístico brasileño a clases del catálogo KBB en su instantánea de diciembre de 2026. Cada predicción devuelve un identificador de clase que puede resolverse a un vehículo, una versión (trim) y los identificadores de versión de catálogo por año de modelo.

Técnicamente no es un modelo de lenguaje: combina un vectorizador TF-IDF (a nivel de carácter y de palabra) con un perceptrón multicapa implementado en PyTorch. El artefacto se distribuye como un checkpoint de pesos (`checkpoint.pt`) más un vectorizador serializado con Joblib (`vectorizer.joblib`) y un catálogo de clases en formato JSONL. El repositorio ocupa 0,4 GB y las descargas y likes registrados son cero en el momento de la consulta.

Su relevancia es acotada y muy específica: resuelve el problema de normalización de nomenclatura entre feeds de anuncios y un catálogo canónico, una tarea habitual en agregadores de vehículos y marketplaces. La evaluación publicada (94,70% de top-1) se realizó sobre una partición de validación sintética, por lo que el rendimiento en listados reales no está establecido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (carácter y palabra) + perceptrón multicapa (MLP) en PyTorch |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada vectorizada, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (datos de entrada en portugués brasileño por el origen de los feeds) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint.pt` (PyTorch), `vectorizer.joblib` (Joblib), `kbb_classes.jsonl` (catálogo) |

## Arquitectura y entrenamiento

El modelo sigue un pipeline clásico de dos etapas. Primero, un vectorizador TF-IDF extrae características a nivel de carácter y de palabra a partir de la representación JSON de cada vehículo (marca, modelo, año de modelo y atributos asociados). Después, un MLP implementado en PyTorch (clase `TfidfMLP`, con al menos seis capas según la referencia `net.5.weight` del ejemplo de carga) proyecta ese vector disperso hacia el espacio de clases del catálogo KBB.

El entrenamiento se realizó sobre ejemplos sintéticos de feeds, según indica la model card. No se especifican el número de muestras, la composición del dataset, ni si hubo ajuste fino adicional. El catálogo incluye una clase `AMBIGUOUS` para entradas que no permiten identificar de forma fiable una única clase de vehículo, lo que actúa como mecanismo de abstención. El código fuente y la configuración de entrenamiento están en el repositorio de GitHub del proyecto.

## Capacidades

- Clasificación de vehículos: asigna un `class_id` del catálogo KBB a partir de atributos de entrada en formato JSON.
- Resolución a identificadores: el `class_id` se resuelve a vehículo, trim y versión de catálogo por año de modelo.
- Ranking de candidatos: devuelve las top-k clases con sus puntuaciones de probabilidad (softmax).
- Abstención controlada: clase `AMBIGUOUS` para entradas ambiguas o no reconocibles.
- Extracción de características textuales mediante TF-IDF de carácter y de palabra, robusta a variaciones de escritura en los nombres.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes. No es un modelo de lenguaje.

## Casos de uso

- Normalización de feeds de anuncios: ingestar listados de portales brasileños y mapear marca, modelo y año a la clase canónica del catálogo KBB antes de publicarlos en un agregador.
- Deduplicación de inventario: dos anuncios con nomenclaturas distintas del mismo vehículo se resuelven al mismo `class_id`, lo que permite agrupar y detectar duplicados.
- Enriquecimiento de catálogo: completar campos faltantes (trim, versión de catálogo) en registros existentes a partir de los atributos disponibles.
- Control de calidad de datos: usar la clase `AMBIGUOUS` y las puntuaciones top-k como señal para derivar registros dudosos a revisión manual.
- Integración en pipelines ETL: al ser un checkpoint pequeño con dependencias estándar (PyTorch, scikit-learn, Joblib), se puede ejecutar en CPU dentro de un job batch de normalización.
- Validación cruzada de fuentes: comparar la clasificación de un feed externo contra el catálogo interno para detectar discrepancias de nomenclatura o de año de modelo.
- Prototipado rápido: el playground interactivo en Hugging Face Spaces permite probar el mapeo de un vehículo concreto antes de integrarlo en producción.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| Top-1 accuracy | 94,70% | Partición de validación aleatoria de ejemplos sintéticos de feed |

No se han publicado resultados de benchmarks adicionales en la información disponible. La propia model card advierte de que el rendimiento en listados reales y en formatos de feed no vistos no está establecido.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,4 GB y el checkpoint es un MLP sobre vectores TF-IDF, por lo que la inferencia cabe holgadamente en CPU.
- GPU recomendadas: no necesarias; cualquier GPU con soporte PyTorch sirve, pero no aporta ventaja significativa frente a CPU para este tamaño.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: script Python con PyTorch + scikit-learn + Joblib; servicio HTTP envolviendo el pipeline; no aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponibles. Al ser un MLP pequeño sobre vectores dispersos, se espera latencia de milisegundos por petición en CPU, pero no hay medición publicada.
- Versiones requeridas: Python 3.12, PyTorch 2.15.0, scikit-learn 1.9.1, Joblib 1.6.0.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un artefacto de clasificación específico de dominio (vehículos brasileños contra catálogo KBB) sin alternativas públicas identificadas en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rosetta Cars | no disponible | no aplica | 94,70% top-1 (validación sintética) | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El 94,70% de top-1 se midió sobre ejemplos sintéticos; el rendimiento en listados reales y en formatos de feed no vistos no está establecido.
- Dependencia fuerte del catálogo y del vectorizador: usar un `kbb_classes.jsonl` o un `vectorizer.joblib` distintos invalida la correspondencia de los `class_id` y de las características.
- Riesgo de seguridad: la carga del vectorizador con Joblib ejecuta código serializado; solo debe cargarse desde una fuente de confianza, como advierte la propia model card.
- Cobertura limitada al mercado brasileño y a la instantánea de catálogo de diciembre de 2026; queda obsoleta si el catálogo KBB cambia.
- Licencia no declarada: no hay autorización explícita para uso comercial, lo que supone un riesgo legal para producción.
- Idiomas no declarados formalmente; el modelo está pensado para entradas en portugués brasileño, sin garantías en otros idiomas.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Sesgos desconocidos: no hay información sobre la distribución del dataset sintético ni sobre posibles sesgos por marca, modelo o región.
- Sin métricas de calibración publicadas: las puntuaciones softmax top-k no deben interpretarse como probabilidades calibradas sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marcioklepacz/rosetta-cars
- Playground interactivo: https://huggingface.co/spaces/marcioklepacz/rosetta-cars-playground
- Repositorio del proyecto: https://github.com/comparacar/rosetta-cars
