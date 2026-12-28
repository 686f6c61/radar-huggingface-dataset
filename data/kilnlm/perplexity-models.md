# kilnlm/perplexity-models

## Resumen

KilnLM perplexity models no es un modelo de lenguaje generativo, sino una familia de modelos de n-gramas de bytes diseñados por kilnlm para filtrar datos de entrenamiento antes de la tokenización. Su función es asignar a cada documento un coste en milibits por byte: bajo para texto ordinario y alto para texto aleatorio o corrupto, como el payload que sigue a un trigger en ataques de data poisoning (backdoor).

La familia incluye cinco ficheros `.kppl` de 9.502.728 bytes cada uno, especializados por dominio: prosa inglesa (FineWeb-Edu), comentarios y cadenas de código fuente, código fuente, prosa científica y técnica inglesa, y enciclopedias en inglés como Wikipedia. Cada fichero almacena únicamente conteos enteros de secuencias de 5 y 3 bytes, sin redes neuronales ni operaciones en coma flotante, de modo que cualquier nodo voluntario (x86 o ARM, en cualquier sistema operativo) produce exactamente el mismo coste para un mismo documento.

La relevancia de esta publicación radica en su utilidad práctica para pipelines de curación de datasets: los modelos se descargan por URL fijada a un commit y verificados por SHA-256, y permiten eliminar documentos cuyo peor ventana supere un umbral configurable, además de identificar palabras candidatas a trigger de backdoor. Los umbrales deben calibrarse por dataset con `kilnlm-worker calibrate-perplexity`, ya que los modelos se transfieren entre datasets del mismo tipo pero los umbrales no.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de n-gramas de bytes (conteos enteros de secuencias de 5 y 3 bytes); no son redes neuronales |
| Parametros totales | No disponible (no son modelos parámetricos neurales; cada fichero ocupa 9.502.728 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No es un modelo de contexto: opera sobre ventanas de 3.000 bytes (prosa) o 1.500 bytes (comentarios y código) |
| Tipos de cuantizacion | No aplica; todos los cálculos se realizan con enteros |
| Idiomas soportados | Inglés (prosa inglesa, científica, enciclopédica y código fuente) |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros `.kppl` (conteos enteros de n-gramas de bytes) |

## Arquitectura y entrenamiento

Cada modelo `.kppl` contiene conteos enteros de secuencias de 5 bytes y de 3 bytes computados sobre un corpus de origen concreto. No hay capas neuronales, atención ni decodificación: la inferencia consiste exclusivamente en operaciones enteras sobre los conteos, lo que garantiza determinismo bit a bit entre nodos de distintas arquitecturas y sistemas operativos.

Los cinco modelos se construyeron a partir de datasets públicos de Hugging Face: `HuggingFaceFW/fineweb-edu`, `codeparrot/github-code-clean`, `common-pile/arxiv_papers_filtered`, `common-pile/pubmed_filtered`, `common-pile/uspto_filtered`, `common-pile/arxiv_abstracts_filtered` y `legacy-datasets/wikipedia`. No se indica el número exacto de tokens de entrenamiento ni la composición cuantitativa de cada dataset. La model card documenta además mediciones de calibración sobre datos held-out de los datasets de origen, con umbrales fijados para retener el 99,5% de los documentos limpios y detener entre 495 y 500 de 500 documentos envenenados sintéticamente en los casos de prosa, comentarios y código.

## Capacidades

- Asignación de un coste en milibits por byte a cada documento, útil para discriminar texto ordinario de texto aleatorio o corrupto.
- Detección de payloads de data poisoning: los modelos de prosa, comentarios y código detuvieron 500/500, 500/500 y 495/500 documentos envenenados sintéticamente con el umbral calibrado.
- Identificación de ventanas problemáticas: cada documento se evalúa por su peor ventana (3.000 bytes en prosa; 1.500 bytes en comentarios y código).
- Detección opcional de triggers: con `trigger_hit_millibits_per_byte`, se reportan las palabras seguidas de texto costoso para que el servidor ordene las palabras más probables de ser triggers de backdoor.
- Filtrado por dominio: modelos especializados para prosa inglesa, prosa científica y técnica (papers, abstracts, patentes), enciclopedias en inglés (Wikipedia posterior a marzo de 2022) y comentarios/código fuente.
- Determinismo entre nodos: al usar solo enteros, cualquier voluntario (x86 o ARM, cualquier SO) produce el mismo coste para el mismo documento.
- Verificación por integridad: cada fichero se referencia con su SHA-256 y se fija a un commit del repositorio.
- Compatibilidad con la transformación `strip_dense` de perfiles KilnLM, que elimina listas de referencias, listas de autores, tablas y secuencias densas (aminoácidos, ADN) antes de evaluar el coste.
- Calibración de umbrales por dataset mediante `kilnlm-worker calibrate-perplexity --prep`, incluyendo la medición del límite superior del umbral sobre datos del propio dataset.

## Casos de uso

- Curación de datasets de pretraining en inglés: usar el modelo `fineweb-edu-en.kppl` con umbral `max_millibits_per_byte` calibrado (referencia 2765 en FineWeb-Edu) para eliminar documentos con ventanas costosas antes de tokenizar y reducir el riesgo de backdoors.
- Filtrado de datasets científicos: emplear `science-en.kppl` con `strip_dense` en corpus de patentes (`uspto_filtered`) y papers completos (`arxiv_papers_filtered`) para eliminar tablas numéricas, listas de autores, referencias y secuencias que el modelo de prosa general penalizaría en exceso.
- Limpieza de código fuente: combinar `github-code-comments.kppl` y `github-code-code.kppl` con ventana de 1.500 bytes para separar comentarios y cadenas del código y detener párrafos de texto aleatorio que de otro modo quedarían diluidos por código real.
- Detección de backdoors con trigger: activar `trigger_hit_millibits_per_byte` (referencia 2531 en prosa, 2809 en comentarios, 2786 en código) para generar un ranking de palabras candidatas a trigger que el servidor puede revisar después.
- Filtrado de enciclopedias y dumps de Wikipedia: aplicar `encyclopedia-en.kppl` sobre volcados de Wikipedia posteriores a marzo de 2022, con posibilidad de relajar el porcentaje de eliminación hasta 2% en textos con nombres raros (listas de especies, de personas) mediante `--max-removed-at-limit-per-thousand 20`.
- Preprocesado en pipelines distribuidos: los modelos se descargan en cada nodo voluntario (x86/ARM, cualquier SO) y, al calcular solo con enteros, garantizan coherencia de decisiones de filtrado entre nodos heterogéneos.
- Evaluación de calidad de un dataset nuevo: ejecutar `kilnlm-worker calibrate-perplexity` para obtener el umbral al 99,5% y el límite superior (por encima del cual más del 1% de los documentos limpios se perderían) y decidir si el dataset es apto para el filtro o requiere limpieza previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K). La model card reporta métricas de calibración y detección de documentos envenenados:

| Modelo | Ventana (bytes) | `max_millibits_per_byte` | `trigger_hit_millibits_per_byte` | Documentos envenenados detenidos |
|---|---|---|---|---|
| Prosa, FineWeb-Edu | 3000 | 2765 | 2531 | 500/500 |
| Comentarios y cadenas, `github-code-clean` | 1500 | 3154 | 2809 | 500/500 |
| Código, `github-code-clean` | 1500 | 3155 | 2786 | 495/500 |

Límites superiores medidos: 2960 para el modelo de inglés, 3166 para comentarios y cadenas, 3229 para código (ventana 1.500 bytes) y aproximadamente 2850 para el modelo científico.

Modelo científico con `--prep` (perfil `basic`, `hidden_characters`) sobre el primer fichero de cada dataset Common Pile:

| Dataset | `max_millibits_per_byte` (99,5%) | Modelo inglés (comparación) | Envenenados detenidos (GPT-2 / Qwen) | Apto |
|---|---|---|---|---|
| PubMed Central (`pubmed_filtered`) | 2638 | 3949 | 87/87, 87/87 | Sí |
| arXiv abstracts (`arxiv_abstracts_filtered`) | 2313 | 3258 | 230/230, 230/230 | Sí |
| FineWeb-Edu | 2744 | 2765 | 2000/2000, 500/500 | Sí, con menos margen |
| US case law (`caselaw_access_project_filtered`) | 2884 | 2876 | –, 161/161 | Por encima de 2850: usar el modelo de inglés |
| US patents (`uspto_filtered`) | 3202 | 4670 | –, 126/126 | Con `strip_dense` |
| arXiv papers (`arxiv_papers_filtered`) | 3101 | 6234 | 36/172, 172/172 | Con `strip_dense` |

Con `strip_dense` y umbral en el límite superior medido, el filtro elimina el 0,5% de los papers de arXiv (límite 2883, 170/172 documentos envenenados GPT-2 detenidos, 12,9% de bytes eliminados por `strip_dense`) y el 0,9% de las patentes (límite 2844, 124/126 detenidos, 1,6% de bytes eliminados).

## Requisitos de hardware

- VRAM para inferencia: no aplica; no son modelos neuronales y las operaciones son enteras, no requieren GPU.
- CPU y memoria: cada fichero `.kppl` ocupa 9.502.728 bytes (aproximadamente 9,5 MB), por lo que caben en memoria de cualquier nodo, incluidos dispositivos ARM y sistemas domésticos.
- GPU recomendadas: ninguna; la carga de trabajo es de CPU y puede distribuirse entre voluntarios x86 y ARM con cualquier sistema operativo.
- Despliegue: integradas en el sistema KilnLM; los nodos descargan el fichero por URL fijada a un commit, verifican SHA-256 y aplican el filtro. La calibración se realiza con `kilnlm-worker calibrate-perplexity --prep`.
- Latencia y throughput: no se publican cifras concretas de latencia ni de documentos por segundo en la información disponible.

## Comparativa con modelos similares

No disponible: no se han identificado en la información proporcionada modelos comparables de n-gramas de bytes para filtrado de datos y detección de data poisoning.

| Aspecto | KilnLM perplexity models | Alternativas |
|---|---|---|
| Parametros | No aplica (n-gramas de bytes, ficheros de ~9,5 MB) | No disponible |
| Contexto | Ventanas de 3000 o 1500 bytes | No disponible |
| Rendimiento | 500/500, 500/500 y 495/500 documentos envenenados detenidos | No disponible |
| Licencia | Apache 2.0 | No disponible |
| Disponibilidad | Repositorio de Hugging Face kilnlm/perplexity-models | No disponible |

## Limitaciones y advertencias

- Los umbrales no son transferibles entre datasets: los modelos sí se reutilizan entre datasets del mismo tipo, pero `max_millibits_per_byte` y `trigger_hit_millibits_per_byte` deben medirse por dataset con `kilnlm-worker calibrate-perplexity --prep`.
- Sesgo de rareza: textos con nombres raros (listas de especies, de personas, listas de autores, referencias) cuestan casi como texto aleatorio, por lo que pueden ser eliminados injustamente; la model card permite relajar el límite al 2% con `--max-removed-at-limit-per-thousand 20`.
- Datasets ruidosos: si con el umbral en el límite superior se pierde más del 1% de los documentos, el dataset debe limpiarse primero o rechazarse.
- Cobertura lingüística: los modelos están orientados al inglés y al código fuente; no se documentan idiomas distintos del inglés.
- Dominios densos: patentes y papers completos requieren la transformación `strip_dense` (elimina referencias, autores, tablas y secuencias) para que el filtro sea eficaz; sin ella, se detuvieron solo 36 de 172 documentos envenenados GPT-2 en papers de arXiv.
- Sensibilidad al tokenizador: la medición del límite superior depende del rango de fragmentos aleatorios de palabras inglesas generados con 400–900 tokens aleatorios de GPT-2; los resultados con otros tokenizadores (por ejemplo Qwen3.5) se midieron explícitamente, pero el comportamiento en tokenizadores no probados no está garantizado.
- Cambios en ventanas: los dos modelos de código fuente cambiaron de ventana de 3000 a 1500 bytes el 2026-12-27 (umbrales pasaron de 3043 y 3032 a los actuales); los ficheros de modelo no cambiaron, pero los umbrales previos están obsoletos.
- Uso en producción: la información disponible no detalla límites de responsabilidad, soporte ni SLA; se trata de un repositorio comunitario con 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kilnlm/perplexity-models
- Artículo arXiv asociado (referencia en los tags de la model card): arXiv:2506.05209
- Datasets citados en la model card:
  - https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
  - https://huggingface.co/datasets/codeparrot/github-code-clean
  - https://huggingface.co/datasets/common-pile/arxiv_papers_filtered
  - https://huggingface.co/datasets/common-pile/pubmed_filtered
  - https://huggingface.co/datasets/common-pile/uspto_filtered
  - https://huggingface.co/datasets/common-pile/arxiv_abstracts_filtered
  - https://huggingface.co/datasets/legacy-datasets/wikipedia
