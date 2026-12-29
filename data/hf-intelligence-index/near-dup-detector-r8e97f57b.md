# hf-intelligence-index/near-dup-detector-r8e97f57b

## Resumen

Near-dup-detector-r8e97f57b es un clasificador binario publicado por el usuario hf-intelligence-index en Hugging Face que decide si dos anuncios de marketplace se refieren al mismo producto. No es un modelo neuronal: es un sistema híbrido de extracción de atributos por reglas más un combinador logístico entrenado sobre pares etiquetados, con inferencia en Python puro (solo biblioteca estándar).

El sistema resuelve el problema de la deduplicación de catálogos y listings en marketplaces, donde el mismo artículo aparece descrito con variantes ortográficas, formatos de unidades distintos, ruido de marketing y códigos de modelo con separadores inconsistentes. Su relevancia es práctica: procesa unos 6000 pares en aproximadamente 12 segundos en un solo núcleo de CPU, sin GPU ni dependencias externas.

La información disponible es muy limitada: la model card no publica licencia, idiomas, pipeline, número de parámetros ni resultados de benchmarks, y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema híbrido: parser de atributos por reglas (Damerau-Levenshtein para typos, normalización de unidades) + combinador logístico (`model.json`) entrenado con `train.py` |
| Parametros totales | no disponible (el combinador es un modelo logístico; el repositorio no declara recuento de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; procesa pares de anuncios de forma independiente) |
| Tipos de cuantizacion | no aplica (inferencia en Python puro, sin pesos cuantizados) |
| Idiomas soportados | no disponibles (las reglas de normalización Documentadas cubren variantes en inglés: `gray`/`grey`, `1 L`/`1000 ml`/`1 litre`, `pack of 6`/`6-pack`) |
| Licencia | no disponible |
| Formato de pesos | `model.json` (JSON plano, compatible con Python estándar) |

## Arquitectura y entrenamiento

El componente `nd.py` implementa un pipeline de tres fases. Primero, el parseo de atributos de cada anuncio es tolerante a orden de palabras, separadores, mayúsculas, variantes ortográficas, typos de un carácter (distancia Damerau-Levenshtein) y ruido de marketing (`best seller`, `free delivery`). Extrae marca, tipo de producto, color, tamaño normalizado a cm/ml/g, número de unidades en el pack, código de modelo normalizado (`QS-123` = `qs123`) y características específicas del tipo de producto (material, aislamiento, estanqueidad, cera, aptitud para lavavajillas, hoja, recubrimiento, tapa). Los tokens no reconocidos se conservan como residuos.

En segundo lugar, la comparación de pares clasifica cada atributo como igual, en conflicto (ambos lados especifican valores distintos) o ausente en uno de los lados. Los tokens residuales no emparejados y los números sin emparejar se tratan como conflictos, de modo que una variante desconocida presente solo en un lado hace que el par se marque como no duplicado. En tercer lugar, un combinador logístico entrenado con `train.py` sobre `train_pairs.jsonl` pondera las señales; la model card reporta validación cruzada de 5 folds con MCC ≈ 0,93. Los conflictos en tamaño, color, pack, código de modelo, marca, tipo o características dominan la decisión, mientras que un valor ausente en un lado es evidencia débil en contra. No se documenta el uso de RLHF, DPO ni datos de entrenamiento más allá de `train_pairs.jsonl`.

## Capacidades

- Clasificación binaria de pares de anuncios de marketplace como duplicado o no duplicado.
- Normalización de unidades: `1 L`, `1000 ml` y `1 litre` se resuelven como equivalentes; conteos de pack en formatos `pack of 6`, `6-pack`, `6x`, `6 pcs` y `set of 6`.
- Sinónimos y variantes léxicas documentados: `gray`/`grey`, `tea`/`kitchen`/`dish towel`, `fry pan`/`skillet`, `bare steel`/`uncoated`.
- Tolerancia a typos de un carácter mediante distancia Damerau-Levenshtein.
- Normalización de códigos de modelo con separadores (`QS-123` → `qs123`).
- Filtrado de ruido de marketing en las descripciones.
- Ejecución offline con la biblioteca estándar de Python; interfaz CLI (`python predict.py --input <dir> --output <file>`).
- Entrada en JSONL con un `{"id", "a", "b"}` por línea; salida JSONL con `{"id", "duplicate": true|false}` preservando IDs y orden; pares ausentes o inválidos se reportan como `false`.
- No dispone de generación de texto, razonamiento general, visión, tool calling ni agentes.

## Casos de uso

- Deduplicación de catálogos de marketplace: ingesta de feeds masivos de vendedores y marcado de pares sospechosos como duplicados antes de consolidar fichas de producto, con un coste de unos 2 ms por par en CPU.
- Detección de fraude por listados repetidos: identificar el mismo artículo relistado con descripciones alteradas (cambios de orden, sinónimos, ruido de marketing) para señalar prácticas abusivas.
- Consolidación de páginas de producto en comparadores de precios: agrupar ofertas del mismo artículo entre comercios distintos normalizando unidades, packs y códigos de modelo.
- Limpieza de inventarios B2B: reconciliar referencias internas con descripciones de proveedores tolerando códigos con separadores (`QS-123` frente a `QS 123`) y typos de un carácter.
- Validación previa en pipelines de publicación: integrar `predict.py` en el CI del catálogo para bloquear creación de listings duplicados antes de escribir en la base de datos.
- Auditoría de calidad de datos en investigación de e-commerce: etiquetar pares para construir conjuntos de entrenamiento y evaluar el propio combinador (MCC ≈ 0,93 en validación cruzada de 5 folds).
- Procesado por lotes en entornos sin GPU: la ejecución offline con biblioteca estándar permite desplegarlo en servidores modestos o contenedores sin dependencias de ML; 6000 pares en aproximadamente 12 segundos en un núcleo.

## Benchmarks y rendimiento

La model card solo reporta una métrica interna: MCC ≈ 0,93 en validación cruzada de 5 folds sobre `train_pairs.jsonl`.

| Metrica | Valor | Notas |
|---|---|---|
| MCC (CV 5 folds) | ≈ 0,93 | Sobre `train_pairs.jsonl`, reportado por la model card |
| Latencia | ≈ 2 ms por par | Un núcleo de CPU |
| Throughput | ≈ 3000 pares/segundo (un núcleo) | Inferido de la cifra de 6000 pares ≈ 12 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el sistema no es un modelo de lenguaje generativo.

## Requisitos de hardware

- No requiere GPU: la inferencia usa solo la biblioteca estándar de Python.
- CPU: un único núcleo suficiente; 6000 pares de anuncios no vistos en aproximadamente 12 segundos.
- Memoria RAM: no disponible; el sistema solo carga `model.json`, por lo que el consumo es mínimo, pero no se publica una cifra.
- Compatible con cualquier máquina donde corra Python, incluidos contenedores sin aceleración.
- Opciones de despliegue: CLI (`python predict.py --input <dir> --output <file>`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque el sistema no usa pesos LLM.
- Latencia: aproximadamente 2 ms por par en un núcleo.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la información disponible. Propuestas alternativas de deduplicación de productos suelen basarse en embeddings y recuperación vectorial, pero el material proporcionado no incluye datos de esos sistemas, por lo que la comparativa queda como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| near-dup-detector-r8e97f57b | no disponible | no aplica | MCC ≈ 0,93 (CV 5 folds), ≈ 2 ms/par | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si permite uso comercial; es un riesgo a resolver antes de desplegar en producción.
- El sistema está basado en reglas y valores extraídos; vocabulario no reconocido pasa a "residuo" y se trata como conflicto si solo aparece en un lado, lo que puede generar falsos negativos en categorías no cubiertas por el parser (las características documentadas se limitan a material, aislamiento, estanqueidad, cera, lavavajillas, hoja, recubrimiento y tapa).
- Solo se documentan variantes léxicas en inglés; el comportamiento con otros idiomas o transliteraciones no está especificado.
- No hay datos pubblicados sobre sesgos; al depender de descripciones de vendedores puede heredar sesgos de marca o vocabulario de catálogo.
- No hay información sobre el tamaño ni el equilibrio de `train_pairs.jsonl`, por lo que la generalización a categorías distintas de las de entrenamiento no está cuantificada; el MCC ≈ 0,93 corresponde a validación cruzada interna, no a un test externo.
- El sistema no realiza comprensión semántica profunda: decisiones basadas en atributos ausentes en un lado son evidencia débil y pueden producir clasificaciones erróneas en fichas escuetas.
- Dependencia de formato de entrada estricto (`pairs.jsonl`); los pares ausentes o inválidos se devuelven silenciosamente como `false`, lo que puede ocultar errores de alimentación de datos.
- No se publican ni pipeline ni tags de idioma en el repositorio, por lo que la reproducibilidad depende únicamente de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hf-intelligence-index/near-dup-detector-r8e97f57b
- No se han encontrado enlaces adicionales (paper, blog, repositorio o demo) en la información disponible.
