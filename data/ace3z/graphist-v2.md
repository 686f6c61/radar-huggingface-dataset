# Ace3Z/graphist-v2

## Resumen

GrapHist++ es un modelo de aprendizaje autosupervisado sobre grafos diseñado para histopatología computacional. Lo desarrolla Ace3Z como extensión del GrapHist original (ogutsevda), y resuelve el problema de representar una imagen de tejido (whole-slide image) como un grafo disperso de células en lugar de como una rejilla de píxeles. Cada nodo corresponde a una célula con 96 características y cada arista incorpora un descriptor de 75 dimensiones del tejido intercelular, una innovación respecto a la versión previa.

La arquitectura es un codificador ACM-GINEConv (variante de Graph Isomorphism Network con features de arista) de 5 capas y 512 dimensiones ocultas, con 7,98 M de parámetros (9,29 M incluyendo la proyección de `embed()`), dentro de un checkpoint de preentrenamiento de 10,53 M. El preentrenamiento combina reconstrucción de características enmascaradas con un término VICReg de varianza y covarianza que evita el colapso de la representación.

Su relevancia actual radica en que mejora de forma sustancial al GrapHist original en transferencia a cohortes no vistas: 69,00 frente a 60,30 de macro-F1 en BRACS y 95,53 frente a 89,37 en BreakHis, además de un C-index de 0,793 en supervivencia sobre TCGA-BRCA. El repositorio ocupa aproximadamente 1,05 TB porque incluye grafos celulares, embeddings precalculados y líneas base, por lo que debe descargarse archivo a archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACM-GINEConv (GNN con features de arista), 5 capas, 512 dimensiones ocultas, `concat_hidden=True` |
| Parametros totales | 10,53 M (checkpoint de preentrenamiento); codificador 7,98 M; 9,29 M con proyeccion |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo sobre grafos; el numero de nodos por grafo es variable) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, `graphist_v2.pt`, 127 MB, md5 81a2e6b91cefff0bbbc13c6fd318ee78) |
| Features de nodo | 96 dimensiones por celula |
| Features de arista | 75 dimensiones (columna 0 = distancia de centroide en µm, usada como peso de mensaje y excluida de la proyeccion) |
| Salida de `embed()` | una fila de 512 dimensiones por nodo, incluido el nodo virtual sintetico |
| Librerias | PyTorch, PyTorch Geometric, huggingface_hub, pandas, numpy |

## Arquitectura y entrenamiento

El modelo codifica una laminilla como un grafo disperso de células. Cada nodo lleva un vector de 96 características y cada arista un descriptor de 75 dimensiones del tejido entre las dos células; la primera columna de ese descriptor es la distancia de centroide en micrómetros y se emplea como peso del paso de mensajes, no como feature de entrada a la proyección. El codificador es un ACM-GINEConv de 5 capas con 512 unidades ocultas, normalización por capas, activación PReLU y concatenación de representaciones entre capas (`concat_hidden=True`), un detalle crítico para que los pesos carguen correctamente.

El preentrenamiento sigue la receta de GrapHist: reconstrucción de características enmascaradas con `mask_rate=0.5`, `replace_rate=0.1`, `drop_edge_rate=0.0`, pérdida `sce` con `alpha_l=3`, y añade un término VICReg (peso de varianza 0,05, peso de covarianza 0,002, gamma 1,0) que solo se usa durante el entrenamiento. Sin ese término el codificador colapsa: en una ejecución de 100 épocas sin VICReg la primera componente PCA queda en torno a 0,5 y la dimensión efectiva en 2 de 512; con VICReg la misma ejecución termina en 0,17 y 11,9 respectivamente. El pipeline de inferencia exige tres transformaciones (`ToUndirected`, `NormalizeData` con `edge_attr_skip_cols=[0]`, `min_std=0.01`, `clip=10`, y `AddVirtualNode`); omitirlas no produce error, pero altera los embeddings.

## Capacidades

- Representación de grafos de células para clasificación de tejido a nivel de laminilla mediante multiple instance learning (MIL).
- Identificación de tipos celulares a partir de grafos de células (evaluada en PanNuke y NuCLS).
- Análisis de supervivencia a nivel de paciente con regresión de Cox (C-index 0,793 en TCGA-BRCA).
- Transferencia a cohortes no vistas sin reentrenamiento del codificador.
- Embeddings de nodo y de parche reutilizables como features para cabezas supervisadas posteriores.
- Inferencia rápida: 0,093 ms por parche con 0,327 GB de pico de memoria (BACH, batch de 48, GPU H200).
- No soporta tool calling, agentes, generación de texto, visión genérica ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Clasificación de subtipos tumorales en investigación: usar los embeddings de parche como entrada a una cabeza MIL para distinguir clases en BRACS o BACH, aprovechando la transferencia a cohortes no vistas sin reentrenar el codificador.
- Análisis de supervivencia en cohortes clínicas: extraer embeddings de TCGA-BRCA y ajustar un modelo de Cox PH, escenario en el que el modelo alcanza un C-index de 0,793 frente a 0,763 de GrapHist y 0,632 de DINOv2.
- Identificación de tipos celulares en imágenes de inmunohistoquímica: aplicar el codificador a grafos de PanNuke o NuCLS para etiquetar células individuales como entrada a pipelines de cuantificación celular.
- Preentrenamiento como extractor de features para histología: congelar el codificador y entrenar cabezas ligeras sobre sus embeddings, reduciendo el coste frente a entrenar desde cero.
- Investigación en representación de tejido: comparar embeddings de GrapHist++ con líneas base DINOv2, MAE y GrapHist v1 incluidas en el repositorio para estudiar qué captura cada método.
- Estudios de homofilia y preprocesamiento en grafos histológicos: reutilizar los artefactos de `studies/` para analizar cómo la estructura del grafo afecta a la calidad de la representación.
- Prototipado en patología digital: integrar el codificador en herramientas de exploración de laminillas que necesiten vectores de parche a bajo coste computacional (0,093 ms por parche en H200).

## Benchmarks y rendimiento

MIL a nivel de laminilla, transferencia a cohortes no vistas, macro-F1 en porcentaje (mejor de tres cabezas MIL):

| Modelo | BRACS | BreakHis | BACH |
|---|---:|---:|---:|
| GrapHist | 60,30 | 89,37 | 69,16 |
| GrapHist++ | 69,00 | 95,53 | 68,98 |

Supervivencia en TCGA-BRCA (Cox PH, C-index):

| Modelo | C-index |
|---|---:|
| GrapHist++ | 0,793 |
| GrapHist | 0,763 |
| MAE | 0,724 |
| DINOv2 | 0,632 |

Identificación de tipos celulares (macro-F1 en porcentaje):

| Conjunto | Macro-F1 |
|---|---:|
| PanNuke 20x breast | 58,57 |
| PanNuke 40x breast | 58,38 |
| NuCLS 7 clases | 27,09 |

Rendimiento de inferencia: 0,093 ms por parche, 0,327 GB de pico de memoria (BACH, batch de 48, NVIDIA H200).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint son 127 MB en punto flotante; el pico medido es de 0,327 GB con batch de 48 en BACH, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: H200 para el escenario medido; cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para inferencia en lotes pequeños.
- Cabe en GPU consumer: sí, incluidas RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: PyTorch más PyTorch Geometric directamente; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,093 ms por parche en H200; no se publican cifras para otras GPU.
- Almacenamiento: el repositorio completo ocupa unos 1,05 TB; conviene descargar solo los archivos necesarios con `hf_hub_download` (en huggingface-hub 1.7.1, `snapshot_download` omite silenciosamente los archivos LFS).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | BRACS (macro-F1) | BreakHis (macro-F1) | TCGA-BRCA (C-index) | Licencia |
|---|---|---:|---|---:|---:|---:|---|
| GrapHist++ | 7,98 M (codificador) | Grafo de celulas con features de arista | no aplica | 69,00 | 95,53 | 0,793 | MIT |
| GrapHist | no disponible | Grafo de celulas | no aplica | 60,30 | 89,37 | 0,763 | no disponible |
| DINOv2 | no disponible | Imagen (parche) | no aplica | no disponible | no disponible | 0,632 | no disponible |
| MAE | no disponible | Imagen (parche) | no aplica | no disponible | no disponible | 0,724 | no disponible |

Los datos de GrapHist, DINOv2 y MAE proceden de las comparaciones incluidas en la model card y en los artefactos del repositorio; no se dispone de sus recuentos de parámetros ni de sus resultados en BRACS y BreakHis en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni capacidades multilingües.
- El rendimiento en identificación de tipos celulares es bajo en NuCLS de 7 clases (27,09 de macro-F1), lo que limita su uso directo en tareas celulares finas.
- En BACH el modelo no mejora a GrapHist (68,98 frente a 69,16), por lo que la ventaja no es uniforme entre cohortes.
- Las transformaciones de entrada son obligatorias en la práctica: omitirlas no lanza error pero produce embeddings distintos a los de referencia.
- `embed()` devuelve una fila por nodo incluido el nodo virtual sintético; hay que descartar la última fila antes de agregar a nivel de parche, y un error aquí pasa desapercibido.
- Tres argumentos (`encoder_norm="layer"`, `concat_hidden=True`, `edge_distance_in_proj=False`) son críticos para que los pesos carguen con `strict=True`.
- El repositorio de 1,05 TB y el comportamiento de `snapshot_download` en huggingface-hub 1.7.1 pueden provocar descargas incompletas sin aviso.
- Licencia MIT: permite uso comercial, pero el modelo está entrenado con datos histopatológicos de cohorts públicas (TCGA-BRCA, BRACS, BreakHis, BACH, PanNuke, NuCLS, SPIDER-breast) cuyas condiciones de uso deben verificarse por separado.
- No se documentan sesgos demográficos ni de adquisición; cualquier uso clínico requeriría validación regulatoria independiente.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de sobreinterpretar embeddings fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ace3Z/graphist-v2
- Paper de GrapHist: https://arxiv.org/abs/2603.00143v1
- Modelo GrapHist original: https://huggingface.co/ogutsevda/graphist
- Código: https://github.com/Ace3Z/GrapHist-V2
- Referencia adicional citada en los tags: https://arxiv.org/abs/2105.04906
