# hf-intelligence-index/near-dup-detector-r907d7614

## Resumen

`near-dup-detector-r907d7614` es un detector de duplicados casi idénticos (near-duplicate) para listados de productos de hogar y cocina en un marketplace, publicado en Hugging Face bajo el identificador `hf-intelligence-index/near-dup-detector-r907d7614`. No es un modelo de lenguaje generativo, sino una canalización de decisión binaria: recibe un par de anuncios (`a` y `b`) y decide si describen el mismo producto.

El sistema funciona en dos fases: en primer lugar extrae y canoniza atributos concretos del dominio (marca, código de modelo, color, tamaño/volumen, número de unidades del pack, material, tipo de producto, tipo de tapa, aislamiento térmico, recubrimiento de la sartén y aptitud para lavavajillas) y, a continuación, alimenta esos atributos a un árbol de decisión potenciado con gradiente (gradient-boosted decision tree) entrenado sobre pares verificados.

Es relevante porque la inferencia se ejecuta sin red, sin GPU y sin claves de API, con únicamente Python 3.12, `numpy` y `scikit-learn`, lo que permite desplegarlo como filtro determinista en procesos de deduplicación de catálogo o como paso previo a modelos más costosos. El tamaño del repositorio es de 0,0 GB y el autor no publica licencia, idiomas ni información de arquitectura de un modelo de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline determinista de extracción y canonización de atributos seguido de un árbol de decisión potenciado con gradiente (gradient-boosted decision tree) de `scikit-learn` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de secuencia con ventana de contexto; procesa pares de listados) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio ocupa 0,0 GB); la interfaz es un script `python predict.py --input <dir> --output <file>` que lee `pairs.jsonl` y escribe `{"id","duplicate"}` por línea |

## Arquitectura y entrenamiento

La propuesta es una arquitectura híbrida de extracción de características estructuradas y clasificador tabular. En la primera etapa se aíslan atributos explícitos del listado —marca, código de modelo, color, tamaño o volumen, número de unidades, material, tipo de producto, tipo de tapa, aislamiento y recubrimiento de la sartén entre otros, además de la aptitud para lavavajillas— y se llevan a una forma canónica para permitir comparaciones entre descripciones con formulaciones distintas. En la segunda etapa, esos atributos comparados alimentan un árbol de decisión potenciado con gradiente entrenado sobre pares verificados.

La ficha pública no detalla el número de tokens ni de pares de entrenamiento, la composición del dataset, el número de árboles, la profundidad o la tasa de aprendizaje del clasificador, ni si se aplicaron técnicas de refuerzo como RLHF o DPO, que no tienen sentido en este tipo de modelo tabular. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal, porque la inferencia no se apoya en un transformer ni en un LLM. Las dependencias declaradas son Python 3.12 con `numpy` y `scikit-learn`, incluidas en `grader_packages.txt`.

## Capacidades

- Detección de duplicados casi idénticos entre dos listados de productos de hogar y cocina, con salida binaria por par (`duplicate` verdadero o falso).
- Extracción y canonización de atributos de producto: marca, código de modelo, color, tamaño o volumen, número de unidades del pack, material, tipo de producto, tipo de tapa, aislamiento térmico, recubrimiento de sartén y compatibilidad con lavavajillas.
- Procesamiento por lotes de pares mediante el formato `pairs.jsonl`, con campos de entrada `id`, `a` y `b` y salida `id` y `duplicate` por línea.
- Ejecución completamente local: sin red, sin GPU y sin claves de API.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica; el sistema resuelve una clasificación puntual por par.
- Capacidades multilingües: no disponibles según la información proporcionada; el ámbito declarado son listados de marketplace de hogar y cocina, sin especificar idiomas.
- Modo de razonamiento (thinking mode), visión o audio: no disponible.

## Casos de uso

- Deduplicación de catálogo en un marketplace: se ejecuta `predict.py` sobre pares candidatos generados por una búsqueda léxica o por embeddings y se marcan como duplicados los pares con salida positiva, reduciendo el coste de revisión manual antes de consolidar fichas de producto.
- Control de calidad de altas de vendedores: cuando un vendedor sube un listado nuevo, se compara contra los listados existentes de la misma categoría para evitar productos repetidos con descripciones y marcas reformuladas.
- Consolidación de variantes: al comparar listados que difieren en color, tamaño o número de unidades, la comparación atributo a atributo permite distinguir variantes legítimas de duplicados reales.
- Limpieza de datasets de entrenamiento: para equipos que construyen corpus de productos, el detector sirve como filtro determinista que elimina pares casi idénticos antes de entrenar o evaluar modelos de lenguaje o sistemas de recomendación.
- Agrupación de ofertas de un mismo producto en comparadores de precios: los listados agrupados por producto permiten mostrar un historial de precios coherente y evitar ofertas dispersas del mismo artículo.
- Auditoría de accesibilidad y consistencia de fichas: al extraer atributos canónicos como aptitud para lavavajillas o recubrimiento de sartén, se pueden señalar fichas con atributos conflictivos entre anuncios que deberían ser el mismo producto.
- Integración en pipelines de CI/CD de datos: al no requerir GPU ni red, el script puede ejecutarse como paso de validación en un flujo batch de limpieza de catálogo sin cambios en la infraestructura de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el autor declara explícitamente que no se necesita GPU.
- GPU recomendadas: ninguna; el sistema se ejecuta en CPU.
- Cabe en GPU de consumo: sí, en el sentido de que no necesita GPU alguna; puede ejecutarse en CPU de un portátil o de un servidor modesto.
- Opciones de despliegue: ejecución directa con Python 3.12 (`python predict.py --input <dir> --output <file>`) con `numpy` y `scikit-learn`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; dependen del número de pares y del rendimiento de la CPU y de la etapa de extracción de atributos.

## Comparativa con modelos similares

| Criterio | near-dup-detector-r907d7614 | Deteccion de duplicados por string matching / fuzzy hashing | Deduplicacion semantica con embeddings y busqueda vectorial | Modelos LLM para comparacion de listados |
|---|---|---|---|---|
| Enfoque | Atributos canonicos + arbol potenciado con gradiente | Similitud lexica o de n-gramas | Similitud vectorial con umbral | Razonamiento en lenguaje natural sobre ambos textos |
| Parametros | no disponible | no aplica | depende del modelo de embeddings | del orden de miles de millones en modelos habituales |
| Contexto | no disponible | no aplica | no aplica | no disponible en la informacion proporcionada |
| Coste de inferencia | CPU, sin red, sin GPU | CPU, minimo | CPU o GPU segun el modelo de embeddings | GPU recomendada |
| Licencia | no disponible | variable segun libreria | variable segun modelo | variable segun modelo |
| Disponibilidad | Repositorio de Hugging Face con 0 descargas y 0 me gusta | Bibliotecas estandar | Amplia en el ecosistema | Amplia en el ecosistema |

No se dispone de datos de rendimiento publicados que permitan comparar los resultados del detector con esas alternativas.

## Limitaciones y advertencias

- El modelo está acotado a la categoría hogar y cocina; no hay evidencia de que generalice a otras categorías de marketplace.
- La decisión se basa en una lista cerrada de atributos (marca, modelo, color, tamaño, material, tipo de producto, tipo de tapa, aislamiento, recubrimiento, lavavajillas); atributos relevantes fuera de esa lista no se consideran explícitamente.
- La licencia no está publicada en la información disponible, por lo que antes de un uso comercial o de redistribución debe aclararse con el autor.
- Los idiomas soportados no están documentados, lo que impide confirmar el comportamiento con descripciones en castellano u otros idiomas.
- Riesgo de falsos positivos y falsos negativos implícito en todo clasificador binario; no se han publicado tasas de precisión, recall ni validación cruzada.
- El repositorio no contiene información sobre el conjunto de entrenamiento ni sobre el proceso de verificación de los pares etiquetados, lo que limita la auditoría del sesgo.
- Al no usar red ni APIs, el sistema no puede consultar fuentes externas para desambiguar atributos; toda la información debe estar presente en los textos `a` y `b` del par.
- El repositorio ocupa 0,0 GB y no se detalla qué artefactos incluye, de modo que conviene verificar los ficheros reales antes de su despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hf-intelligence-index/near-dup-detector-r907d7614
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios de código ni demos.
