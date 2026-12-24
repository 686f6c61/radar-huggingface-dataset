# Ace3Z/graphist-v2

## Resumen

GrapHist++ (publicado en el repositorio `Ace3Z/graphist-v2`) es un encoder de redes neuronales sobre grafos para histopatología computacional, desarrollado por el autor Ace3Z como extensión de GrapHist. El modelo representa cada tesela de 224×224 píxeles como un grafo disperso de células y pre-entrena un encoder ACM-GIN mediante reconstrucción de características enmascaradas, un esquema de aprendizaje autosupervisado.

La extensión introduce dos cambios respecto a GrapHist: cada arista incorpora 74 descriptores adicionales de una caja orientada entre las dos células conectadas (75 dimensiones en total contando la distancia entre centroides), y se añade un término VICReg de varianza y covarianza a la función de pérdida para mitigar el colapso de la representación. El encoder tiene 7,98 M de parámetros (9,29 M con la proyección que usa `embed()`) dentro de un checkpoint de pre-entrenamiento de 10,53 M, con 96 características por nodo y grafos construidos con PyTorch Geometric.

Es relevante porque publica resultados de transferencia a cohortes no vistas en clasificación MIL a nivel de región (BRACS, BreakHis, BACH) y en identificación de tipos celulares (PanNuke, NuCLS), además de artefactos de grafos, embeddings, etiquetas y estudios auxiliares. El repositorio completo ocupa aproximadamente 1,05 TB, por lo que debe descargarse fichero a fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACM-GIN con aristas extendidas (ACM-GINEConv), encoder/decoder de grafos con reconstrucción de características enmascaradas |
| Parametros totales | 7,98 M en el encoder; 9,29 M con la proyección de `embed()`; checkpoint de pre-entrenamiento de 10,53 M |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de grafos; cada grafo corresponde a una tesela de 224×224) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de representación de grafos, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`graphist_v2.pt`, 127 MB, md5 `81a2e6b91cefff0bbbc13c6fd318ee78`) |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Caracteristicas por nodo (`x`) | 96 |
| Caracteristicas por arista (`edge_attr`) | 75 (columna 0 = distancia entre centroides en µm, usada como peso de mensaje; 74 descriptores proyectados) |
| Capas ocultas | 5, con `num_hidden = 512` y `concat_hidden = True` |
| Normalizacion | `encoder_norm = "layer"`, `input_norm = "none"`, `batchnorm = False` |
| Activacion | PReLU |
| Librerias | PyTorch, PyTorch Geometric, huggingface_hub, pandas, numpy |
| Tamano del repo | 1049,9 GB |
| Pipeline | graph-ml |

## Arquitectura y entrenamiento

El modelo construye un grafo disperso por tesela, donde los nodos son células con vectores de 96 características y las aristas llevan 75 dimensiones: la distancia entre centroides en micrómetros más 74 descriptores de la caja orientada entre ambas células y de su relación con ellas. La columna 0 de `edge_attr` se emplea como peso de mensaje y se excluye de la proyección de características de arista (`edge_distance_in_proj = False`). El backbone es un ACM-GINEConv (`acm_gineconv`) de 5 capas con 512 unidades ocultas, concatenación de capas ocultas, normalización por capas y activación PReLU.

El pre-entrenamiento sigue la receta de GrapHist: reconstrucción de características enmascaradas con `mask_rate = 0.5`, `replace_rate = 0.1`, `drop_edge_rate = 0.0`, función de pérdida `sce` con `alpha_l = 3`. GrapHist++ añade un término VICReg de varianza (`vicreg_var_weight = 0.05`) y covarianza (`vicreg_cov_weight = 0.002`, `vicreg_gamma = 1.0`), que solo se usa durante el entrenamiento. Sin VICReg el pre-entrenamiento completo colapsó (`pca_1` de 0,50 y dimensión efectiva por debajo de 4 sobre 512 al final del entrenamiento); una segunda ejecución de 100 épocas con VICReg mitigó el colapso, con `pca_1` de 0,17 y dimensión efectiva de 11,9 en el último espectro registrado (época 90).

El autor advierte explícitamente de que la comparación con GrapHist original no es una ablación controlada de las características de arista: el baseline también difiere en la proyección de entrada de nodos, el ponderado por distancia, la normalización entre capas, la estandarización de entrada y la receta de entrenamiento, por lo que los márgenes miden la extensión en su conjunto.

## Capacidades

- Representación autosupervisada de grafos de células extraídos de teselas histopatológicas de 224×224.
- Generación de embeddings a nivel de tesela y de diapositiva (incluye embeddings precalculados de nivel de slide y de célula en el repositorio).
- Clasificación MIL (multiple instance learning) a nivel de región, con transferencia a cohortes no vistas.
- Identificación de tipos celulares sobre PanNuke y NuCLS.
- Análisis de supervivencia con regresión de Cox PH sobre TCGA-BRCA.
- Inferencia rápida: 0,093 ms por patch con 0,327 GB de memoria pico (BACH, batch de 48, GPU H200).
- Ingesta directa de grafos PyTorch Geometric con `x` de forma (n, 96), `edge_index` de forma (2, e) y `edge_attr` de forma (e, 75).
- No es un modelo de texto: no dispone de generación de lenguaje, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Clasificación de cáncer de mama en regiones de interés: usar los embeddings del encoder como entrada de una cabeza MIL para clasificar regiones en BRACS, donde el modelo alcanza 69,00 % de macro-F1 de test frente a 60,30 % de GrapHist.
- Identificación de tipos celulares en tejido teñido con H&E: alimentar grafos de células de PanNuke al encoder y entrenar un clasificador de nodos; obtiene 63,35 % de macro-F1 en PanNuke 40× pan-cancer, frente a 59,47 % de GrapHist.
- Análisis de supervivencia en cohortes clínicas: conectar el embedding de diapositiva a una regresión de Cox para estimar riesgo en TCGA-BRCA, con C-index de 0,793 en muestra y 0,604 en validación cruzada de 5 pliegues sobre pacientes retenidos.
- Transferencia a cohortes externas: emplear los grafos precalculados en `graphs/` (TCGA-BRCA, BACH, BRACS, BreakHis, SPIDER-breast) para evaluar de forma reproducible cabezas MIL sobre datos que el encoder no vio durante el pre-entrenamiento.
- Evaluación de pipelines de representación: el repositorio incluye embeddings de DINOv2, MAE y GrapHist v1 en `baselines/`, lo que permite comparar de forma pareada cualquier nueva cabeza sobre las mismas diapositivas y etiquetas.
- Estudio de métricas de grafo y preprocesado: los artefactos en `studies/` (homofilia, AdapterGNN, tiempos de preprocesado) permiten analizar el coste de construir los grafos de células y el efecto de la estructura del grafo en el rendimiento.
- Investigación en aprendizaje autosupervisado sobre grafos: reutilizar la receta (reconstrucción enmascarada más término VICReg) como punto de partida para otros dominios con grafos de objetos y características de arista.

## Benchmarks y rendimiento

Clasificación MIL a nivel de región, transferencia a cohortes no vistas (macro-F1 % de test, mejor de tres cabezas MIL):

| Modelo | BRACS | BreakHis | BACH |
|---|:--:|:--:|:--:|
| GrapHist | 60,30 | 89,37 | 69,16 |
| GrapHist++ | 69,00 | 95,53 | 68,98 |

En BACH la diferencia de 0,18 puntos está por debajo de cualquiera de las dos desviaciones estándar.

Supervivencia en TCGA-BRCA (Cox PH, C-index):

| Modelo | C-index en muestra | C-index en pacientes retenidos (5×5-fold CV) |
|---|:--:|:--:|
| GrapHist++ | 0,793 | 0,604 |
| GrapHist | 0,760 | 0,617 |
| MAE | 0,720 | 0,587 |
| DINOv2 | 0,630 | 0,560 |

La comparación en muestra no está emparejada y la ganancia no se confirma en pacientes retenidos (desviaciones estándar de 0,05 a 0,07 entre pliegues).

Identificación de tipos celulares (macro-F1 % de test, GrapHist++ frente a GrapHist):

| Conjunto | GrapHist++ | GrapHist |
|---|:--:|:--:|
| PanNuke 20× mama | 58,57 | 55,26 |
| PanNuke 20× pan-cancer | 63,25 | 58,78 |
| PanNuke 40× mama | 58,38 | 56,43 |
| PanNuke 40× pan-cancer | 63,35 | 59,47 |
| NuCLS 7 clases | 27,09 | 26,57 |
| NuCLS 4 clases | 45,74 | 46,24 |

Coste de inferencia del encoder: 0,093 ms por patch y 0,327 GB de memoria pico (BACH, batch de 48, H200).

## Requisitos de hardware

- El encoder pesa 127 MB en el checkpoint `graphist_v2.pt`; la inferencia medida usa 0,327 GB de memoria pico con batch de 48, por lo que cabe holgadamente en cualquier GPU de consumo con al menos 2 GB de VRAM.
- La medición publicada del coste de inferencia se hizo en una NVIDIA H200. No hay datos publicados sobre GPU de gama de consumo.
- No se proporcionan requisitos de VRAM para entrenamiento o pre-entrenamiento.
- Despliegue mediante PyTorch y PyTorch Geometric directamente; se cargan las clases desde `modeling/models` mediante la factoría `build_model`. No consta soporte de vLLM, llama.cpp, Ollama ni TGI: son herramientas para modelos de lenguaje y este modelo no lo es.
- Requisitos de paquetes: `torch`, `torch-geometric`, `huggingface_hub`, `pandas` y `numpy` (estos dos últimos solo para `modeling/graphist_utils.py`).
- La descarga del artefacto debe hacerse fichero a fichero: `snapshot_download(allow_patterns=...)` omite silenciosamente los ficheros LFS en `huggingface-hub` 1.7.1, la versión fijada por el repositorio de código, y devolvería únicamente el checkpoint.
- Parámetros críticos al instanciar el modelo: `concat_hidden = True`, `encoder_norm = "layer"` y `edge_distance_in_proj = False` (marcados como load-critical en la model card).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Licencia | BRACS | BreakHis | BACH | C-index en pacientes retenidos |
|---|---|---|:--:|:--:|:--:|:--:|:--:|
| GrapHist++ | GNN de grafos de células | 7,98 M (encoder) | MIT | 69,00 | 95,53 | 68,98 | 0,604 |
| GrapHist | GNN de grafos de células | No disponible en la información | No disponible en la información | 60,30 | 89,37 | 69,16 | 0,617 |
| DINOv2 | Transformer de visión, autosupervisado | No disponible en la información | No disponible en la información | No disponible | No disponible | No disponible | 0,560 |
| MAE | Transformer de visión con enmascaramiento | No disponible en la información | No disponible en la información | No disponible | No disponible | No disponible | 0,587 |
| AdapterGNN | Estudio comparativo incluido en `studies/` | No disponible en la información | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

Los valores de C-index en pacientes retenidos proceden de cinco repeticiones de validación cruzada de 5 pliegues; todos los modelos se evalúan sobre TCGA-BRCA. Las cifras de BRACS, BreakHis y BACH solo se publican para las dos variantes de GrapHist.

## Limitaciones y advertencias

- La comparación con GrapHist no es una ablación controlada del impacto de las características de arista: el baseline también cambia la proyección de entrada, el ponderado por distancia, la normalización entre capas, la estandarización de entrada y la receta de entrenamiento.
- El colapso de representación es un riesgo real: sin el término VICReg, el pre-entrenamiento completo colapsó (`pca_1` de 0,50, dimensión efectiva por debajo de 4 sobre 512). Con VICReg la mitigación es parcial (dimensión efectiva de 11,9).
- La ganancia en supervivencia no se confirma en pacientes retenidos: 0,604 frente a 0,617 de GrapHist, dentro de la variabilidad entre pliegues (desviaciones de 0,05 a 0,07).
- En BACH el comportamiento es equivalente al de GrapHist, con una diferencia por debajo de la desviación estándar.
- En NuCLS la ventaja desaparece y en la taxonomía de 4 clases GrapHist++ rinde ligeramente peor (45,74 frente a 46,24).
- El rendimiento fuera del dominio histopatológico no está evaluado; el modelo no se ha entrenado ni validado sobre texto u otras modalidades.
- No hay información sobre sesgos poblacionales, demográficos o de la fuente de las cohortes de entrenamiento, ni sobre idiomas soportados.
- Riesgo de alucinación no aplica en sentido lingüístico, pero los embeddings transferidos pueden producir clasificaciones o predicciones de supervivencia mal calibradas fuera de la distribución de las cohortes de pre-entrenamiento.
- Licencia MIT, permisiva para uso comercial y modificación; el autor no incluye cláusulas de uso clínico, de modo que cualquier aplicación médica requiere validación regulatoria independiente.
- El repositorio completo ocupa aproximadamente 1,05 TB; no debe clonarse entero, sino descargar ficheros por separado.
- Advertencia operativa de la model card: en `huggingface-hub` 1.7.1, `snapshot_download(allow_patterns=...)` omite ficheros LFS y no devuelve el checkpoint; hay que descargar fichero a fichero con `hf_hub_download`.
- Los parámetros de carga `concat_hidden`, `encoder_norm` y `edge_distance_in_proj` deben coincidir con los indicados o el checkpoint no cargará correctamente.
- El autor no publica resultados de benchmarks fuera de su propia model card; no hay verificación independiente de los números.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ace3Z/graphist-v2
- Paper original de GrapHist (arXiv:2603.00143v1): https://arxiv.org/abs/2603.00143v1
- Referencia citada en tags (arXiv:2105.04906): https://arxiv.org/abs/2105.04906
- Código de GrapHist++: https://github.com/Ace3Z/GrapHist-V2
- Código de GrapHist: https://github.com/ogutsevda/graphist
- Modelo GrapHist en Hugging Face: https://huggingface.co/ogutsevda/graphist
- Manual de datos del repositorio: `DATA.md` dentro del propio repositorio de Hugging Face
