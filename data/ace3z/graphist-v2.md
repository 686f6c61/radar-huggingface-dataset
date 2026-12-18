# Ace3Z/graphist-v2

## Resumen

GrapHist++ es un modelo de grafos neuronales (GNN) para histopatología digital, desarrollado por Ace3Z como extensión del trabajo original GrapHist (arXiv:2603.00143). El modelo representa cada tile de imagen de 224×224 píxeles como un grafo disperso de células y pre-entrena un codificador ACM-GIN mediante reconstrucción de características enmascaradas (aprendizaje autosupervisado). Frente a la versión original, GrapHist++ incorpora dos cambios: cada arista incluye 74 descriptores adicionales de la caja orientada entre células (75 dimensiones en total junto a la distancia entre centroides) y añade un término VICReg de varianza/covarianza a la función de pérdida para mitigar el colapso de la representación.

El codificador tiene 7,98 M de parámetros (9,29 M con la proyección que usa `embed()`) dentro de un checkpoint de pre-entrenamiento de 10,53 M. El modelo se publica bajo licencia MIT y su repositorio en Hugging Face ocupa aproximadamente 1,05 TB, incluyendo grafos celulares, embeddings precalculados, etiquetas y artefactos de estudios auxiliares. Es relevante ahora porque demuestra mejoras sustanciales en clasificación de regiones con MIL y en supervivencia sobre TCGA-BRCA, con un coste computacional muy bajo en inferencia (0,093 ms por patch en H200).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GNN (ACM-GIN / ACM-GINEConv, 5 capas, dimensión oculta 512) |
| Parametros totales | 7,98 M (codificador); 9,29 M con proyección `embed()`; checkpoint de pre-entrenamiento de 10,53 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de grafos; no procesa secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`graphist_v2.pt`, 127 MB, md5 81a2e6b91cefff0bbbc13c6fd318ee78) |

## Arquitectura y entrenamiento

GrapHist++ usa un codificador ACM-GINEConv (variante de Graph Isomorphism Network con aristas con características) apilado en 5 capas con 512 unidades ocultas, activación PReLU, normalización por capas (`encoder_norm = "layer"`) y concatenación de representaciones ocultas (`concat_hidden = True`). Cada grafo tiene nodos con vectores de 96 dimensiones (características por célula), `edge_index` de forma (2, e) y `edge_attr` de forma (e, 75). La columna 0 de `edge_attr` es la distancia entre centroides en µm y se utiliza como peso de mensaje, no como característica; las 74 dimensiones restantes describen la caja orientada entre células y su relación con ellas. El pre-entrenamiento sigue el esquema de auto-codificadores enmascarados de grafos: tasa de máscara 0,5, tasa de reemplazo 0,1, pérdida SCE con `alpha_l = 3`, sin dropout de aristas.

La innovación principal es doble: por un lado, la incorporación de características de arista ricas (75 dimensiones) que enriquecen el paso de mensajes; por otro, la adición de un término VICReg (peso varianza 0,05, peso covarianza 0,002, gamma 1,0) durante el entrenamiento para evitar el colapso representacional. El autor advierte que la comparación con GrapHist original no es una ablación controlada de las características de arista, ya que el baseline también difiere en la proyección de entrada de nodos, el ponderado por distancia, la normalización entre capas, la estandarización de la entrada y la receta de entrenamiento. Sin VICReg, el entrenamiento completo colapsó (`pca_1` de 0,50 al final, dimensión efectiva 5,4-6,2 de 512 en dominio y por debajo de 2 en cohortes de transferencia); con VICReg, la última traza registrada (época 90) muestra `pca_1` de 0,17 y dimensión efectiva de 11,9.

## Capacidades

- Representación de tiles histopatológicos como grafos de células con características de nodo (96 dims) y de arista (75 dims).
- Codificación de grafos a embeddings de patch, célula y diapositiva (slide-level) mediante agregación MIL.
- Clasificación de regiones con Multiple Instance Learning (MIL) en cohortes de histopatología (BRACS, BreakHis, BACH).
- Identificación de tipos celulares (PanNuke, NuCLS).
- Análisis de supervivencia (Cox PH) sobre datos clínicos de TCGA-BRCA.
- Transferencia a cohortes no vistas durante el pre-entrenamiento.
- Inferencia muy rápida: 0,093 ms por patch con batch 48 en H200 y 0,327 GB de memoria pico.
- No soporta tool calling, agentes, generación de texto, visión directa ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Clasificación de regiones tumorales en patología digital: el modelo procesa grafos celulares de tiles de 224×224 y produce embeddings que, agregados mediante MIL, permiten clasificar regiones en cohortes como BRACS (macro-F1 de 69,00) o BreakHis (95,53), con transferencia a cohortes no vistas.
- Identificación de tipos celulares en imágenes de PanNuke: el codificador genera embeddings por célula que alimentan cabezas de clasificación, alcanzando 63,25 de macro-F1 en PanNuke 20× pan-cancer.
- Análisis de supervivencia en cáncer de mama: los embeddings de diapositiva se usan como covariables en un modelo de Cox PH, obteniendo un C-index de 0,793 en TCGA-BRCA, superior a GrapHist (0,76), MAE (0,72) y DINOv2 (0,63).
- Investigación en representación de grafos celulares: el repositorio incluye grafos, embeddings precalculados y baselines (DINOv2, MAE, GrapHist v1) para reproducir experimentos de homofilia, AdapterGNN y tiempos de preprocesamiento.
- Pipeline de preprocesamiento histopatológico a gran escala: dado el bajo coste de inferencia (0,093 ms por patch, 0,327 GB de pico), el codificador puede integrarse en flujos que procesan miles de tiles por diapositiva sin cuello de botella de GPU.
- Estudio de transferencia entre cohortes: los grafos de TCGA-BRCA, BACH, BRACS, BreakHis y SPIDER-breast permiten evaluar la generalización del codificador a dominios de tinción y escáner distintos.
- Desarrollo de cabezas MIL personalizadas: los embeddings de diapositiva y de célula precalculados permiten entrenar cabezas de clasificación o regresión sin re-ejecutar el codificador.

## Benchmarks y rendimiento

Clasificación de regiones con MIL, transferencia a cohortes no vistas (macro-F1 %, mejor de tres cabezas MIL):

| Modelo | BRACS | BreakHis | BACH |
|---|---:|---:|---:|
| GrapHist | 60,30 | 89,37 | 69,16 |
| GrapHist++ | 69,00 | 95,53 | 68,98 |

En BACH ambos modelos están a la par (la diferencia de 0,18 puntos está por debajo de una desviación estándar).

Supervivencia en TCGA-BRCA (Cox PH, C-index): GrapHist++ 0,793 frente a 0,76 de GrapHist, 0,72 de MAE y 0,63 de DINOv2. Todos los C-index son in-sample y la comparación con valores publicados no es emparejada.

Identificación de tipos celulares (macro-F1 %, GrapHist++ frente a GrapHist):

| Conjunto | GrapHist++ | GrapHist |
|---|---:|---:|
| PanNuke 20× breast | 58,57 | 55,26 |
| PanNuke 20× pan-cancer | 63,25 | 58,78 |
| PanNuke 40× breast | 58,38 | 56,43 |
| PanNuke 40× pan-cancer | 63,35 | 59,47 |
| NuCLS 7 clases | 27,09 | 26,57 |
| NuCLS 4 clases | 45,74 | 46,24 |

## Requisitos de hardware

- VRAM estimada para inferencia: 0,327 GB de pico en H200 con batch 48 sobre BACH; el checkpoint pesa 127 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: H200 (medición publicada); cualquier GPU con al menos 1 GB de VRAM es suficiente para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 1 GB de VRAM (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: PyTorch con PyTorch Geometric (`torch`, `torch-geometric`, `huggingface_hub`, `pandas`, `numpy`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un GNN).
- Latencia y throughput: 0,093 ms por patch en H200 con batch 48 (BACH); no se publican cifras para otras GPU.
- Nota de descarga: el repositorio ocupa ~1,05 TB, por lo que debe descargarse archivo por archivo; `snapshot_download` con `allow_patterns` puede omitir archivos LFS en versiones antiguas de `huggingface-hub` (1.7.1).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | BRACS (macro-F1) | BreakHis (macro-F1) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| GrapHist++ | GNN (ACM-GIN) | 7,98 M (codificador) | Grafos de células (96 dims nodo, 75 dims arista) | 69,00 | 95,53 | MIT | Hugging Face (Ace3Z/graphist-v2) |
| GrapHist | GNN (ACM-GIN) | no disponible | Grafos de células (sin características de arista) | 60,30 | 89,37 | no disponible | Hugging Face (ogutsevda/graphist) |
| DINOv2 | ViT autosupervisado | no disponible | Imágenes de tile | no disponible (C-index 0,63 en TCGA-BRCA) | no disponible | no disponible | Pública |
| MAE | ViT autosupervisado | no disponible | Imágenes de tile | no disponible (C-index 0,72 en TCGA-BRCA) | no disponible | no disponible | Pública |

## Limitaciones y advertencias

- La comparación con GrapHist original no es una ablación controlada: el baseline difiere en proyección de entrada, ponderado por distancia, normalización, estandarización y receta de entrenamiento, por lo que las mejoras miden la extensión en conjunto.
- En BACH el rendimiento es equivalente a GrapHist (diferencia de 0,18 puntos, por debajo de una desviación estándar).
- En NuCLS 4 clases GrapHist++ es ligeramente inferior a GrapHist (45,74 frente a 46,24).
- Todos los C-index de supervivencia son in-sample y la comparación con valores publicados no es emparejada.
- Sin el término VICReg el pre-entrenamiento colapsa (dimensión efectiva de 5,4-6,2 de 512 en dominio y por debajo de 2 en transferencia); VICReg es solo de entrenamiento.
- El modelo no es un modelo de lenguaje: no tiene capacidades de generación de texto, tool calling, agentes ni multilingüismo.
- El repositorio ocupa ~1,05 TB; la descarga completa no es práctica y debe hacerse archivo por archivo.
- Los grafos deben pasar por las tres transformaciones de entrada con las que se entrenó y evaluó el modelo; de lo contrario los resultados no son válidos.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos generativos, pero no se documentan análisis de sesgo demográfico ni de dominios de tinción/escáner.
- Licencia MIT: permite uso comercial sin restricciones documentadas, pero el autor no ofrece garantías sobre uso clínico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ace3Z/graphist-v2
- Paper original: https://arxiv.org/abs/2603.00143v1
- Código del paper original: https://github.com/ogutsevda/graphist
- Modelo original GrapHist: https://huggingface.co/ogutsevda/graphist
- Código de GrapHist++: https://github.com/Ace3Z/GrapHist-V2
- Manual de datos: `DATA.md` dentro del repositorio de Hugging Face
