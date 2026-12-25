# HarshAsrani/atlas-d028

## Resumen

Atlas D-028 name encoder es un conjunto de tres checkpoints (`enc_f0`, `enc_f1` y `enc_f2`) desarrollados por HarshAsrani/Atlas y publicados en Hugging Face como modelo de investigación especializado en *name matching* (cotejo de nombres). Deriva del modelo `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, un encoder multilingüe de la familia MiniLM, y aplica un ajuste fino supervisado sobre tríos con negativos duros, sobremuestreo de ataques débiles y perturbaciones apiladas.

El modelo no es un generador de texto: es un encoder de representaciones que se emplea dentro de un pipeline de detección y coincidencia de nombres (por ejemplo, frente a listas de sanciones o cribado *screening*). Atlas distribuye los pesos derivados bajo licencia Apache-2.0 y publica los hashes SHA-256 de cada checkpoint para trazabilidad.

Su relevancia es metodológica y acotada al nicho de *screening* de nombres: los tres seeds se publican sin seleccionar el mejor por test, lo cual reduce el sesgo de selección pero también limita que se pueda asumir una métrica de producción. En el panel de prueba derivado de OFAC con etiquetas corregidas de alta confianza, la media de los tres seeds alcanzó 68,4 % de *recall* de ataques al 1 % de FPR del panel (SD 1,1 pp) y 93,5 % de *recall* limpio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM, base: `paraphrase-multilingual-MiniLM-L12-v2`) |
| Parametros totales | No disponible (el checkpoint base MiniLM-L12 no se especifica en la información; el repo ocupa 0,7 GB con tres subdirectorios) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto generativo; `max_length` de entrenamiento = 48 tokens |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión original del repo) |
| Idiomas soportados | Multilingüe (hereda el multilingüismo de `paraphrase-multilingual-MiniLM-L12-v2`; no se detalla la lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (subdirectorios `enc_f0`, `enc_f1`, `enc_f2`; no es un modelo raíz ni un paquete completo de Sentence Transformers) |

## Arquitectura y entrenamiento

El modelo parte de `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, un encoder transformer multilingüe de 12 capas alineado con la familia MiniLM. Atención destacable: los checkpoints no se cargan como Sentence Transformer estándar; cada subdirectorio (`enc_f0`, `enc_f1`, `enc_f2`) debe cargarse con `atlas.encoder.load` desde el proyecto de Atlas, que aplica el *mean pooling*, la normalización L2 y el cálculo de la puntuación.

El entrenamiento consistió en un ajuste fino con tríos de *hard negatives*, sobremuestreo de ataques débiles y perturbaciones apiladas. Hiperparámetros reportados: 2 épocas, batch size 32, learning rate 2e-5, longitud máxima 48. Los tres checkpoints corresponden a tres semillas independientes entrenadas de la misma receta, sin seleccionar el mejor *seed* por test. La pipeline completa de cribado (que no está en el repo) calcula *mean pooling* y normalización, fusiona el coseno con una puntuación de *token-set* con peso 0,25 y busca sobre nombres primarios y alias fuertes; el checkpoint por sí solo no constituye la pantalla completa.

## Capacidades

- Codificación de cadenas de texto en embeddings normalizados (mediante `atlas.encoder.load` con mean pooling y normalización L2).
- Coincidencia aproximada de nombres con sensibilidad a perturbaciones y ataques (sobremuestreo de ataques débiles).
- Fusión de coseno de embeddings con una puntuación de intersección de tokens ponderada a 0,25, dentro del pipeline de cribado de Atlas.
- Búsqueda sobre nombres primarios y alias fuertes.
- Multilingüe heredado del modelo base (paraphrase-multilingual-MiniLM-L12-v2).
- No es un generador de texto, ni soporta tool calling, ni razonamiento multi-paso, ni visión, ni audio.
- Uso principal: *name matching* / detección de coincidencias en tareas de *screening*.

## Casos de uso

- Cribado de listas de sanciones (OFAC y similares) en entornos de *compliance*: el modelo genera embeddings de nombres y el pipeline de Atlas puntúa la coincidencia frente a alias y variantes ortográficas; el diseño de sobremuestreo de ataques débiles apunta a mejorar la detección de perturbaciones.
- Enriquecimiento y deduplicación de registros de clientes o proveedores (KYC): comparar nombres con embedding multilingüe más `token-set` para fusionar entidades con escrituras ligeramente distintas.
- Detección de intentos de evasión (typos, transliteraciones, reordenamientos): las perturbaciones apiladas y los negativos duros sirven para distinguir ataques sintéticos de nombres genuinos.
- Entidades multidireccionales en catálogos internacionales: el encoder multilingüe permite cotejar nombres en distintos idiomas o alfabetos aproximados.
- Generación de candidatos para revisión humana: el modelo ofrece *ranking* de coincidencias dentro de un umbral de panel; los revisores confirman los pares dudosos.
- Evaluación interna de sistemas de identidad y detección de regresiones: publicar tres seeds sin selección ayuda a medir variabilidad (SD 1,1 pp en el panel OFAC) al cambiar la receta.
- Investigación en *text similarity* y *entity resolution*: reutilizar el pipeline de fusión coseno + token-set como línea base frente a embeddings genéricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible más allá del panel interno descrito por el autor. Los datos reportados en la model card son los siguientes:

| Metrica | Valor |
|---|---|
| Recall de ataques @ 1% FPR (panel OFAC corregido de alta confianza) | 68,4 % (media de 3 seeds, SD 1,1 pp) |
| Recall limpio | 93,5 % (media de 3 seeds) |
| Tamano del panel | 2.951 negativos (etiquetas pertenecientes a auditoría modelo-asistida aceptadas por el propietario; ataques generados) |

Advertencia del autor: estas cifras no representan precisión de identidad en vivo ni un umbral de producción.

## Requisitos de hardware

- No disponible: el autor no publica requisitos de VRAM ni latencias para Atlas D-028.
- El checkpoint base (MiniLM-L12) es de tamaño pequeño habitual de encoders; el repo ocupa 0,7 GB con los tres subdirectorios, por lo que en teoría cabe en GPU de consumo (por ejemplo RTX 3060/4060 en adelante) en precisión original. Esto no está confirmado por el autor.
- Opciones de despliegue: el autor indica usar `atlas.encoder.load` desde el proyecto Atlas; no se menciona soporte nativo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- No es recomendable tratarlo como Sentence Transformer estándar: la carga directa con `sentence-transformers` no está soportada (los checkpoints son subdirectorios y no un paquete completo).

## Comparativa con modelos similares

| Modelo | Uso | Contexto / max length | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas D-028 (`HarshAsrani/atlas-d028`) | Encoder multilingüe para name matching (3 seeds) | Entrenamiento a max_length 48 | safetensors en subdirectorios; carga vía `atlas.encoder.load` | Apache-2.0 | Hugging Face (0 descargas) |
| `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` | Embeddings de frases multilingües genéricas | Modelo base; no es un cotejador de nombres | paquete Sentence Transformers | Apache-2.0 | Hugging Face |
| Encoders de similitud de texto genéricos (p. ej. familia multilingüe MiniLM / LaBSE) | Búsqueda semántica general | No orientados a ataques/alias | Sentence Transformers / safetensors | Apache-2.0 en varios | Hugging Face |

La comparativa es limitada: el modelo base es la alternativa directa más comparable; no hay datos de benchmarks públicos para establecer la mejora neta frente a él en el mismo panel.

## Limitaciones y advertencias

- Diseñado como encoder de investigación, no como verificador de identidad ni sistema de cumplimiento; el autor lo advierte expresamente.
- Las métricas del panel (68,4 % recall de ataques @ 1 % FPR) usan etiquetas modelo-asistidas aceptadas por el propietario y ataques sintéticos; no representan rendimiento en producción.
- Longitud máxima de entrenamiento 48 tokens: los nombres más largos deberán manejarse con truncado o preprocesado externo.
- Los tres seeds se publican sin selección por test; la variabilidad (SD 1,1 pp en el panel) debe tenerse en cuenta al fijar umbrales.
- El checkpoint no incluye la pipeline completa de cribado (mean pooling, normalización L2, fusión coseno + token-set a 0,25, búsqueda de alias); sin el proyecto Atlas la funcionalidad es incompleta.
- El proyecto fuente y los informes congelados deben liberarse antes de que los usuarios puedan reproducir la pipeline completa (así lo indica la model card).
- Licencia Apache-2.0: uso comercial permitido bajo las condiciones de la licencia; el peso upstream `paraphrase-multilingual-MiniLM-L12-v2` también es Apache-2.0 (se incluye aviso upstream).
- Riesgo de sesgo heredado del modelo base multilingüe; no se documentan evaluaciones por idioma ni por origen étnico de los nombres.
- Riesgo de alucinación no aplicable (no es generativo), pero sí de falsos positivos/negativos en coincidencias; el propio panel evidencia que los ataques no se detectan en aproximadamente un tercio de los casos al 1 % FPR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HarshAsrani/atlas-d028
- Modelo base upstream: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- White paper del proyecto Atlas: https://github.com/HarshAsrani/Atlas/blob/main/WHITE_PAPER.md
- Repositorio Atlas: https://github.com/HarshAsrani/Atlas
