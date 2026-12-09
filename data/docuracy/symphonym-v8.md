# docuracy/symphonym-v8

## Resumen

Symphonym v8 es un modelo de embeddings fonéticos orientado a la coincidencia de topónimos (nombres de lugar) entre distintos sistemas de escritura. Lo desarrolla docuracy y se publica bajo licencia CC-BY-4.0. Su función es proyectar nombres de lugares escritos en 36 sistemas de escritura distintos (latino, cirílico, árabe, han, hebreo, georgiano, etc.) a un espacio vectorial común de 128 dimensiones basado en similitud fonética, de modo que "London", "Лондон", "伦敦" y "لندن" queden próximos entre sí sin necesidad de conversión fonética en tiempo de ejecución ni identificación previa del idioma.

El modelo no es un generador de texto: es un extractor de características (pipeline `feature-extraction`) pensado como componente de recuperación de candidatos dentro de pipelines de reconciliación de entidades geográficas. Con unos 8,4 millones de parámetros, es un modelo compacto que puede ejecutarse en CPU sin dificultad. La versión v8 es un reentrenamiento desde cero respecto a v7, con vocabulario, cobertura de escrituras y linaje IPA distintos, por lo que los pesos y vocabularios de ambas versiones no son intercambiables.

Su relevancia actual reside en un nicho concreto pero técnicamente exigente: la vinculación de registros históricos y la búsqueda multilingüe en gaceteros y bases de datos geográficas, donde las variantes ortográficas y los cambios de escritura complican la coincidencia por cadenas de texto. El modelo incorpora además una innovación poco habitual, un embedding de longitud de secuencia que condiciona la representación de cada carácter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiLSTM con self-attention y attention pooling (student de destilación teacher-student), salida de 128 dimensiones con normalización L2 |
| Parametros totales | 8.408.817 (~8,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings de secuencia; sin ventana de contexto generativa) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; exportación ONNX disponible) |
| Idiomas soportados | multilingüe; códigos de idioma: ar, zh, ru, ja, ko, he, fa, hi, el, ka, am, hy, ur, bn, ta, te, th (2.438 códigos de idioma en vocabulario) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo se entrena mediante destilación de conocimiento teacher-student. El teacher (PhoneticEncoder) solo se usa en entrenamiento: recibe transcripciones IPA generadas con Epitran (más 102 extensiones), Phonikud y CharsiuG2P, y las representa con PanPhon192, un vector de 192 dimensiones construido a partir de rasgos articulatorios de 24 dimensiones con pooling posicional de 8 bins. Su arquitectura es BiLSTM, self-attention, attention pooling y proyección a 128 dimensiones.

El student (UniversalEncoder) es el modelo desplegado y opera directamente sobre caracteres Unicode en bruto, sin conversión fonética en tiempo de ejecución. Su entrada combina embeddings de carácter, script ID, language ID y length bucket; el vocabulario cubre 114.845 caracteres, 37 identificadores de escritura (36 escrituras nombradas más un catch-all `OTHER`) y 2.438 códigos de idioma. El embedding de length bucket (16 buckets de 8 dimensiones) condiciona la representación de cada carácter según la longitud de la secuencia, lo que reduce falsos positivos entre topónimos cortos y cadenas compuestas largas.

El currículo de entrenamiento tiene tres fases: (1) teacher con triplet margin loss sobre rasgos PanPhon192, 50 épocas, val_loss 0,0056; (2) destilación student-teacher con combinación α·MSE + (1−α)·coseno, α=0,5, 50 épocas, coseno student-teacher de 0,942; (3) ajuste fino con negativos difíciles (triplet, margen 0,3), 30 épocas, val_loss 0,02122. Los datos de entrenamiento provienen de GeoNames, Wikidata y Getty TGN. El autor advierte explícitamente de que no debe seleccionarse un checkpoint por pérdida de validación: de cuatro candidatos v8, el de mejor val_loss en las tres fases fue el peor en todas las métricas posteriores.

## Capacidades

- Generación de embeddings fonéticos de 128 dimensiones para nombres de lugar en 36 sistemas de escritura.
- Coincidencia cross-script directa sin identificación de idioma ni transliteración en tiempo de ejecución.
- Similitud entre pares de nombres y embeddings por lotes (batch_embed).
- Recuperación de candidatos fonéticos para búsqueda de topónimos.
- Vinculación de registros históricos con variantes ortográficas preestandarizadas.
- Enlace de entidades nombradas multilingües en pipelines NLP.
- Soporte de 2.438 códigos de idioma y 114.845 caracteres en vocabulario.
- Exportación ONNX para despliegue ligero.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un extractor de características.

## Casos de uso

- Reconciliación de gaceteros geográficos: dado un topónimo introducido en cualquier escritura, recuperar candidatos del gazetteer mediante similitud fonética y filtrarlos después por proximidad geográfica. Es el uso principal declarado y encaja con la naturaleza de recuperación de candidatos del modelo.
- Búsqueda fonética multilingüe: un usuario escribe "Лондон" y el sistema recupera "London" del índice sin necesidad de un diccionario de transliteración, gracias a las 36 escrituras cubiertas.
- Vinculación de registros históricos: emparejar variantes ortográficas preestandarizadas de fuentes de archivo con entradas normalizadas, usando la similitud de nombre como primera etapa de filtrado.
- Enlace de entidades nombradas en NLP: integrar el modelo como componente de entity linking multilingüe para resolver menciones de lugares en corpus en árabe, chino, ruso, hebreo o georgiano.
- Humanidades digitales: reconciliar referencias a lugares entre fuentes de archivo en distintas escrituras y épocas, con revisión humana posterior.
- Indexación y deduplicación de catálogos geográficos: generar embeddings de 128 dimensiones para todos los topónimos de una base de datos y detectar duplicados cross-script mediante búsqueda vectorial aproximada.
- Normalización de direcciones y datos de clientes: recuperar la ciudad canónica a partir de entradas en escrituras mixtas en sistemas CRM o logísticos, siempre con validación geográfica adicional.

## Benchmarks y rendimiento

Evaluación independiente en el benchmark histórico hebreo-árabe MEHDIE (Sagi et al., 2025), con 137 consultas en cinco conjuntos de prueba, media no ponderada según la convención del benchmark. Los datos no estaban en el entrenamiento.

| Metodo | R@1 | R@5 | R@10 | MRR |
|---|---|---|---|---|
| PanPhon192 (ablación) | 41,1% | 48,2% | 52,3% | 45,0% |
| Levenshtein + AnyAscii | 81,5% | 97,6% | 99,4% | 88,5% |
| Jaro-Winkler + AnyAscii | 78,5% | 96,3% | 97,8% | 86,3% |
| Symphonym v7 | 85,2% | 97,0% | 97,6% | 90,8% |
| Symphonym v8 | 89,3% | 97,0% | 98,2% | 92,8% |

Symphonym v8 mejora a v7 en R@1 (+4,1 puntos) y MRR (+2,0), mientras que R@5 se mantiene y R@10 sube 0,6 puntos: la mejora se concentra en el ranking del primer resultado, no en la cobertura. Levenshtein + AnyAscii sigue superando al modelo en R@10 (99,4% frente a 98,2%). El autor advierte de que el benchmark es pequeño: +4,1 puntos en R@1 equivale a unas cinco o seis consultas que cambian de posición, aunque la comparación es pareada. Se menciona además una validación de pares cross-script con 11.723 pares y 179 combinaciones de escrituras, cuyos resultados no se detallan en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para los ~8,3 M de parámetros; puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (incluso integradas) es suficiente. A100 o H100 solo tendrían sentido para indexación masiva por lotes.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: inferencia nativa con el script `inference.py` del repositorio, exportación ONNX para runtimes ligeros y descarga vía `huggingface_hub.snapshot_download`. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Symphonym v8 | ~8,3 M | no aplica (embeddings) | Embeddings fonéticos cross-script, 36 escrituras | CC-BY-4.0 | Hugging Face, ONNX |
| Symphonym v7 | no disponible | no aplica | Embeddings fonéticos cross-script (versión anterior) | no disponible | Hugging Face |
| Levenshtein + AnyAscii | no aplica (baseline de cadenas) | no aplica | Distancia de edición sobre transliteración | no aplica | Implementación propia |
| PanPhon192 | no aplica (representación) | no aplica | Rasgos articulatorios IPA | no disponible | Uso como teacher |

La comparación relevante es frente a baselines de coincidencia de cadenas: Levenshtein + AnyAscii obtiene mejor R@10 en MEHDIE, mientras que Symphonym v8 lidera en R@1 y MRR, lo que lo hace más adecuado cuando el primer resultado es el que importa.

## Limitaciones y advertencias

- La puntuación de similitud mide únicamente el nombre: no incorpora ningún término geográfico y no distingue dos lugares homónimos (Newcastle en Australia puntúa igual que el de Inglaterra). Cualquier aceptación automática necesita una segunda señal no basada en el nombre.
- El modelo opera por similitud fonética, no semántica ni ortográfica; no es adecuado para tareas de similitud de significado.
- El benchmark de evaluación es pequeño (137 consultas), por lo que las diferencias de pocos puntos deben interpretarse con cautela.
- Levenshtein + AnyAscii supera al modelo en R@10, por lo que en escenarios donde prima la cobertura a 10 resultados un baseline de cadenas puede ser preferible.
- No debe seleccionarse un checkpoint por pérdida de validación: el autor documenta que el mejor val_loss fue el peor candidato en métricas posteriores.
- Los pesos y vocabularios de v8 no son intercambiables con v7; migrar requiere reindexar los embeddings.
- Riesgo de falsos positivos fonéticos entre topónimos distintos pero fonéticamente próximos; el filtrado geográfico posterior es imprescindible.
- Licencia CC-BY-4.0: permite uso comercial con atribución; deben respetarse las condiciones de atribución y las de las fuentes de datos subyacentes (GeoNames, Wikidata, Getty TGN).
- No disponible información sobre sesgos específicos por escritura o idioma más allá de las métricas globales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/docuracy/symphonym-v8
- Versión anterior v7: https://huggingface.co/docuracy/symphonym-v7
- DOI en Zenodo: https://doi.org/10.5281/zenodo.22767194
- Paper referenciado (arXiv): 2601.06932
- Benchmark MEHDIE (Sagi et al., 2025): no disponible enlace directo en la información proporcionada
- Repositorio de datos GeoNames: https://www.geonames.org
- Repositorio de datos Wikidata: https://www.wikidata.org
- Repositorio de datos Getty TGN: https://www.getty.edu/research/tools/vocabularies/tgn/
