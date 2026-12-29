# baleenme/image-clustering-sift

## Resumen

`baleenme/image-clustering-sift` no es un modelo neuronal sino un artefacto de Hugging Face publicado en 2026 que implementa un clasificador determinista de imágenes casi duplicadas y un agrupador (*clustering*) de colecciones pequeñas. El autor, `baleenme`, lo plantea como una utilidad autocontenida escrita en Python que se apoya en OpenCV, Pillow y NumPy: no contiene tensores entrenables ni requiere descarga de pesos, GPU, servicio externo, clave API, OCR o acceso a red/metadatos de publicación.

El problema que resuelve es decidir si dos imágenes fijas muestran «el mismo contenido completo», distinguiendo además relaciones direccionales (una imagen contenida en otra, coincidencia parcial o ninguna coincidencia) y agrupando a partir de esas decisiones. La validación se apoya en un *holdout* de 50.000 pares del dataset `baleenme/image-clustering-benchmark`, pero las métricas publicadas corresponden a una implementación de referencia en Go, no a este port en Python.

Es relevante ahora sobre todo como pieza de bajo coste para pipelines de deduplicación previa a modelos de visión/OCR: al ejecutarse en CPU y ser completamente determinista, evita gastar presupuesto de inferencia en detección de duplicados triviales y reduce la superficie de dependencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No neuronal: pipeline determinista OpenCV (SIFT + filtrado por ratio + homografia con RANSAC + verificacion geometrica y de cobertura) |
| Parametros totales | 0 (no hay tensores entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no aplica (sin pesos) |
| Idiomas soportados | `en` (etiqueta del repositorio); el metodo no procesa texto |
| Licencia | no disponible |
| Formato de pesos | no aplica; código Python + `requirements.txt` descargable con `snapshot_download` |
| Entorno de ejecucion | Python 3.11 o superior; probado con OpenCV 4.13.0, Pillow 13.0.0, NumPy 2.6.0 |
| Hardware necesario | CPU (sin GPU) |

## Arquitectura y entrenamiento

El «modelo» ejecuta cuatro etapas fijas. Primero aplica la orientación EXIF, normaliza el tamaño, aplana transparencia sobre blanco y extrae descriptores SIFT en escala de grises. Después filtra vecinos más cercanos recíprocos con un ratio de 0,75, estima una homografía con RANSAC y exige al menos 32 *inliers* y un 60 % de ratio de *inliers*. La tercera etapa comprueba cobertura bidireccional de fotograma, bandas alineadas y cambios locales, ajustando escala y desplazamiento horizontal/vertical independientes para detectar márgenes, recortes leves, marcas de agua y controles simples. Finalmente conecta coincidencias completas y solo adjunta un contenido «contenedor» verificado a un original cuando sus miembros coinciden sobre ese original y no hay contenido sin explicar en conflicto; los adjuntos no pueden encadenarse a través de una segunda adición.

No existe entrenamiento supervisado ni ajuste por RLHF/DPO: el comportamiento emerge de reglas y umbrales fijos. La evidencia de validación proviene de un dataset etiquetado por revisión (3.895 juicios de Opus y 46.105 juicios retenidos de Haiku), con foco en pares difíciles y discrepancias entre los algoritmos de referencia. Las relaciones emitidas son `full`, `left_in_right`, `right_in_left`, `partial` y `none`, y solo `full` y las direccionales con variante `padding` o `footer` verificada cuentan como duplicado directo; un `footer` puede ocupar hasta el 15 % de la altura de la imagen contenedora. El resultado son decisiones discretas, no probabilidades.

## Capacidades

- Detección de duplicados exactos y casi duplicados entre dos imágenes fijas.
- Relaciones direccionales: detección de una imagen contenida dentro de otra (`left_in_right`, `right_in_left`).
- Distinción entre coincidencia parcial (`partial`) y ausencia de evidencia suficiente (`none`).
- Verificación geométrica con SIFT + homografía y RANSAC (mínimo 32 *inliers*, 60 % de ratio).
- Detección de variantes de margen (*padding*) y de pie de imagen (*footer*) hasta 15 % de la altura.
- Agrupación (*clustering*) de colecciones pequeñas mediante grafo de coincidencias completas, con reglas de adición de contenedores.
- API programática: `extract`, `compare` y `cluster`, más CLI que imprime JSON con relaciones por par, decisiones directas y clústeres finales.
- Funcionamiento offline y determinista en CPU, sin OCR ni metadatos.
- Procesamiento de formatos habituales gestionados por Pillow/OpenCV (PNG, JPG en los ejemplos de la model card).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de texto o audio.

## Casos de uso

- Deduplicación previa a indexación multimodal: pasar un shortlist de pares candidatos a `compare` para filtrar copias antes de enviar imágenes a un modelo de visión o a un pipeline OCR, ahorrando coste de inferencia.
- Moderación de contenido reutilizado: agrupar avisos o publicaciones que reutilizan la misma imagen con recortes leves o pies de texto añadidos (hasta 15 % de altura) para consolidar casos.
- Detección de reutilización de fotos de producto en catálogos: usar `full` y las direccionales `padding`/`footer` para marcar fichas duplicadas antes de consolidar inventario.
- Clasificación de material de archivo digitalizado: agrupar escaneos con orientaciones EXIF distintas y tamaños normalizados, ya que el pipeline corrige orientación y escala antes de comparar.
- Construcción de conjuntos de entrenamiento libres de fugas (*leakage*): comprobar pares antes de dividir en train/validation que no compartan contenido completo.
- Verificación de integridad de evidencias visuales en auditoría interna: distinguir `partial` de `full` para no marcar como duplicado una imagen que solo comparte un fragmento de escena.
- Curación de galerías pequeñas (decenas de imágenes): usar la CLI para generar clústeres y revisar manualmente las relaciones dudosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión/recall propios de este port en la informacion disponible. La model card indica que la precisión, el recall y el F1 del *holdout* de 50.000 pares se calcularon con la implementación de referencia en Go y no miden este port en Python.

| Comprobacion | Resultado | Contexto |
|---|---|---|
| Compatibilidad de decisiones directas (Python vs. binario Go) | 500/500 pares | Comprobación de compatibilidad, no de precisión |
| Compatibilidad de relación direccional y variante | 499/500 pares | Única discrepancia en `t04782`: referencia `partial`, Python `right_in_left` sin adición verificada; ambos rechazan el par |
| Cobertura de la muestra | 262 pares con asignación de clúster distinta + 238 muestreo sin reemplazo (semilla 52) | 500 pares en total |
| Etiquetado del benchmark | 3.895 juicios Opus + 46.105 juicios Haiku retenidos | Revisión centrada en pares difíciles |

## Requisitos de hardware

- VRAM estimada: 0 GB (inferencia en CPU; no hay pesos que cargar en GPU).
- GPU: no necesaria; el pipeline corre en CPU con OpenCV.
- Cabe en cualquier equipo con Python 3.11+ y suficiente RAM para decodificar las imágenes en memoria.
- Opciones de despliegue: uso directo como librería Python (`image_cluster.extract/compare/cluster`), CLI `python image_cluster.py`, o descarga con `huggingface_hub.snapshot_download`. No hay integraciones documentadas con vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponible. La model card advierte que las imágenes densas y de alto detalle pueden resultar costosas de emparejar; el CLI compara todos los pares no ordenados, óptimo para conjuntos pequeños.
- Para colecciones mayores: se recomienda facilitar un shortlist de pares candidatos y reutilizar las características extraídas (`extract` una vez por imagen).

## Comparativa con modelos similares

| Aspecto | baleenme/image-clustering-sift | pHash / dHash (perceptual hashing) | Modelos visuales de embeddings (p. ej. CLIP/SigLIP) |
|---|---|---|---|
| Tipo | Reglas OpenCV (SIFT + RANSAC) | Hash perceptual determinista | Red neuronal con embeddings |
| Parametros | 0 | 0 | Cientos de millones a miles de millones |
| Hardware | CPU | CPU | GPU recomendada |
| Robustez a recortes y márgenes | Alta (márgenes, pies, cobertura) | Baja | Media-alta (semántica) |
| Robustez a cambios locales pequeños | Media (exige 32 inliers y 60 %) | Muy baja | Media-alta |
| Salida | Decisión discreta + relación direccional | Distancia de Hamming | Similitud coseno |
| Licencia | no disponible | según implementación | según modelo |
| Comparativa numérica contra alternativas | no disponible | no disponible | no disponible |

No se ha encontrado comparativa cuantitativa entre este artefacto y alternativas en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está indicada en la información disponible: no se puede asumir uso comercial sin confirmarlo con el autor.
- No tiene comprensión semántica del texto contenido en la imagen; no lee captions ni marcas.
- Casos difíciles documentados: dibujos con poca textura, plantillas repetidas, ediciones pequeñas de texto en pies, recortes intensos y superposiciones.
- El decodificado de imagen, la interpolación y la versión/build de OpenCV pueden alterar casos limítrofes.
- Imágenes densas y con mucho detalle aumentan el coste de emparejamiento; hay que acotar tamaño de entrada y concurrencia en servicios públicos.
- El CLI compara todos los pares no ordenados: no es escalable a colecciones grandes sin un shortlist previo.
- Las métricas publicadas del benchmark pertenecen a la implementación en Go; la compatibilidad de este port solo se ha comprobado sobre 500 pares.
- Las etiquetas del benchmark combinan juicios de modelos (Opus y Haiku) y pueden arrastrar sesgo absoluto por errores compartidos y efectos de selección.
- El modelo no decide equivalencia entre publicaciones ni identifica imágenes «hub» reutilizadas con frecuencia.
- La robustez frente a variantes de pie se limita al 15 % de la altura contenedora.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/baleenme/image-clustering-sift
- Dataset de benchmark: https://huggingface.co/datasets/baleenme/image-clustering-benchmark
- Paper, blog, demo o repositorio adicionales: no disponible en la información proporcionada.
