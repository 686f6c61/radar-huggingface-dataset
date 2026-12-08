# LouisM2001/filtr

## Resumen

FILTR (Feature Inference from Latent Topological Representations) es un conjunto de checkpoints entrenados para extraer características topologicas de nubes de puntos 3D utilizando modelos preentrenados. Lo desarrollan Louis Martinez y Maks Ovsjanikov, y se presento como articulo oral en CVPR 2026. El modelo resuelve el problema de calcular descriptores topologicos persistentes (diagramas de persistencia, distancias de Wasserstein y bottleneck) directamente a partir de representaciones latentes de encoders 3D congelados, evitando el coste computacional de la homologia persistente clasica sobre mallas o nubes de puntos densas.

Tecnicamente, FILTR no es un modelo de lenguaje: es un cabezal de prediccion tipo DETR de 6 capas con 250 queries que se acopla a backbones de nubes de puntos preentrenados (Point-BERT, Point-MAE, PointGPT, PCP-MAE y point2vec). Se entrena desde cero sobre el split oficial de filtraciones alpha del dataset DONUT (23.579 formas de entrenamiento, 250 epocas, batch 64, AdamW con lr=1e-4) y se evalua sobre 5.938 formas de test.

Su relevancia actual radica en que demuestra que los modelos 3D preentrenados ya codifican informacion topologica explotable: FILTR alcanza errores de Wasserstein-1 en L2 del orden de 1,5 x 10^-1 sobre diagramas de persistencia, con latencias de unos 22 ms por batch de 64 en una NVIDIA L40S. El repositorio ocupa 0,3 GB e incluye pesos limpios de aproximadamente 27 MB por checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder tipo DETR (6 capas, 250 queries) sobre encoder 3D congelado |
| Parametros totales | no disponible (pesos por checkpoint ~27 MB, predominantemente el decoder) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de nubes de puntos, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en FP32 PyTorch) |
| Idiomas soportados | no aplica (modelo multimodal 3D, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pth` (state_dict con clave `model`, `epoch` y `config`) |
| Backbones soportados | Point-BERT, Point-MAE, PointGPT, PCP-MAE, point2vec |
| Numero de checkpoints | 10 (variantes `_L` y `_C` por backbone) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

FILTR emplea un encoder 3D preentrenado y congelado (Point-BERT, Point-MAE, PointGPT, PCP-MAE o point2vec) del que extrae caracteristicas latentes. Sobre esas caracteristicas opera un decoder transformer de 6 capas con 250 queries, inspirado en DETR, que predice directamente los puntos de un diagrama de persistencia (pares nacimiento-muerte) junto con una cabeza de existencia. El modelo se entrena desde cero sobre el split de filtraciones alpha de DONUT, con 23.579 formas de entrenamiento, 250 epocas, batch size 64, optimizador AdamW y learning rate 1e-4, usando el codebase `filtr` v2 en PyTorch puro.

Existen dos variantes por backbone: la variante `_L` utiliza solo las caracteristicas del ultimo bloque transformer del encoder, mientras que la variante `_C` combina (suma) las caracteristicas de los 12 bloques. La evaluacion se realiza sobre 5.938 formas del split de test con umbral de existencia 0,5. La innovacion principal es la extraccion de descriptores topologicos (diagramas de persistencia y sus distancias W1, W2 y bottleneck) directamente desde el espacio latente del encoder, sin necesidad de computar homologia persistente sobre la geometria original, lo que reduce drasticamente el coste.

## Capacidades

- Prediccion de diagramas de persistencia a partir de nubes de puntos 3D.
- Extraccion de caracteristicas topologicas (componentes conexas, ciclos, cavidades) via homologia persistente implicita.
- Calculo de distancias de Wasserstein-1 en L2 (W1,L2), Wasserstein-2 (W2) y bottleneck (dB) frente a diagramas de referencia.
- Clasificacion de existencia de caracteristicas topologicas mediante umbral configurable (PIE, persistence existence indicator).
- Compatibilidad con cinco backbones 3D preentrenados distintos, permitiendo elegir el compromiso precision/latencia.
- Inferencia por lotes con latencia de ~22 ms por batch de 64 en NVIDIA L40S.
- No soporta tool calling, agentes, generacion de texto, vision 2D ni capacidades multilingues.

## Casos de uso

- Analisis topologico de mallas y escaneos 3D en pipelines de vision por computador: FILTR sustituye el calculo de homologia persistente sobre la geometria por una inferencia de ~22 ms por batch de 64, adecuado para procesar grandes colecciones de formas.
- Preprocesamiento para tareas de aprendizaje 3D: los diagramas predichos pueden usarse como descriptores adicionales en clasificacion o segmentacion de formas, aprovechando que el encoder ya esta preentrenado.
- Deteccion de defectos estructurales en fabricacion aditiva: comparando el diagrama de persistencia predicho de una pieza escaneada con el de la referencia CAD se identifican cavidades o ciclos anomalos.
- Analisis de datos cientificos en biologia estructural o materiales: extraccion rapida de firmas topologicas de nubes de puntos de proteinas o microestructuras para busqueda y agrupamiento.
- Benchmarking de encoders 3D: la matriz de 10 checkpoints permite evaluar que backbone (Point-BERT, PointGPT, PCP-MAE, etc.) preserva mejor la informacion topologica, util en investigacion de representaciones.
- Sistemas de recuperacion de formas 3D: los diagramas de persistencia predichos sirven como firma topologica compacta para indexar y comparar modelos en bases de datos.
- Docencia e investigacion en topologia computacional: el modelo ofrece un ejemplo reproducible (codigo `uv`, pesos MIT) de estimacion diferencial de caracteristicas topologicas.

## Benchmarks y rendimiento

Resultados sobre el split de test completo de DONUT (5.938 formas, umbral de existencia 0,5, NVIDIA L40S). Distancias escaladas: W1,L2 y W2 en x10^-2, dB en x10^-3.

| Checkpoint | Backbone | Features | W1,L2 | W2 | dB | PIE | Latencia (bs=64) |
|---|---|---|---:|---:|---:|---:|---:|
| filtr_pbert_L | Point-BERT | Last | 15,27 | 2,396 | 11,626 | 0,1940 | 23,5 ms |
| filtr_pcpmae_L | PCP-MAE | Last | 15,71 | 2,370 | 11,356 | 0,3113 | 22,3 ms |
| filtr_p2vec_C | point2vec | Combined | 15,87 | 2,438 | 11,531 | 0,2679 | 22,3 ms |
| filtr_p2vec_L | point2vec | Last | 16,13 | 2,422 | 11,448 | 0,2793 | 22,2 ms |
| filtr_pgpt_C | PointGPT | Combined | 16,21 | 2,473 | 11,837 | 0,2986 | 21,7 ms |
| filtr_pmae_L | Point-MAE | Last | 16,96 | 2,491 | 11,870 | 0,2498 | 22,5 ms |
| filtr_pgpt_L | PointGPT | Last | 17,51 | 2,550 | 11,827 | 0,3229 | 22,0 ms |
| filtr_pbert_C | Point-BERT | Combined | 17,76 | 2,547 | 11,717 | 0,3975 | 21,7 ms |
| filtr_pmae_C | Point-MAE | Combined | 18,69 | 2,589 | 11,669 | 0,4207 | 22,5 ms |
| filtr_pcpmae_C | PCP-MAE | Combined | 19,77 | 2,725 | 11,801 | 0,6023 | 21,7 ms |

El mejor resultado global en W1,L2 lo obtiene `filtr_pbert_L` (15,27), mientras que `filtr_pcpmae_L` logra el mejor W2 (2,370) y dB (11,356). En PIE destaca `filtr_pbert_L` (0,1940). Las latencias son muy homogeneas, entre 21,7 y 23,5 ms por batch de 64. Los checkpoints baseline end-to-end (DGCNN, PointNet, PointNet++, RepSurf) estaban en entrenamiento en el momento de publicacion y no se incluyen en la tabla.

## Requisitos de hardware

- VRAM: no disponible de forma explicita; los pesos por checkpoint rondan 27 MB, por lo que la inferencia cabe holgadamente en cualquier GPU moderna (estimacion orientativa inferior a 2 GB incluyendo backbone y activaciones para batch 64).
- GPU recomendadas: NVIDIA L40S es la referencia usada en la evaluacion oficial; cualquier GPU con al menos 8 GB (RTX 3060, RTX 4060, RTX 4090, A100, H100) es suficiente para inferencia.
- Cabe en GPU de consumo: si, el modelo es muy ligero (repo de 0,3 GB, pesos de 27 MB por checkpoint).
- Despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplica a este tipo de modelo). El despliegue oficial es via el repositorio `filtr` v2 con `uv sync --frozen` y `eval.py`, o cargando el `state_dict` directamente con PyTorch y OmegaConf/Hydra.
- Latencia y throughput: ~22 ms por batch de 64 en NVIDIA L40S, lo que equivale a aproximadamente 2.900 formas por segundo en ese hardware.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros metodos de extraccion topologica diferencial en la informacion proporcionada. La model card unicamente menciona como baselines end-to-end pendientes a DGCNN, PointNet, PointNet++ y RepSurf, sin resultados numericos.

| Modelo | Tipo | Parametros | Contexto | W1,L2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FILTR (filtr_pbert_L) | Decoder DETR sobre encoder 3D | ~27 MB pesos | no aplica | 15,27 x10^-2 | MIT | Hugging Face + GitHub |
| DGCNN (baseline e2e) | Red de nubes de puntos | no disponible | no aplica | no disponible | no disponible | pendiente de publicacion |
| PointNet / PointNet++ (baseline e2e) | Red de nubes de puntos | no disponible | no aplica | no disponible | no disponible | pendiente de publicacion |
| RepSurf (baseline e2e) | Red de nubes de puntos | no disponible | no aplica | no disponible | no disponible | pendiente de publicacion |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en nubes de puntos 3D y topologia; no es un modelo de lenguaje ni procesa texto o imagenes 2D.
- Los resultados estan medidos sobre el dataset DONUT con su split oficial de filtraciones alpha; el rendimiento en otros dominios (escaneos reales, mallas con ruido, densidades distintas) no esta documentado.
- El umbral de existencia 0,5 usado en la evaluacion condiciona la metrica PIE; otros umbrales pueden alterar el comportamiento en produccion.
- La variante `_C` combina 12 bloques y en general empeora las metricas frente a `_L`, por lo que la eleccion de checkpoint debe validarse en el caso de uso concreto.
- Riesgo de alucinacion topologica: el decoder puede predecir caracteristicas de persistencia inexistentes o con tiempos de nacimiento/muerte imprecisos, especialmente en formas fuera de distribucion.
- Sesgos: el dataset DONUT puede no representar equilibradamente todas las categorias de formas; no se documentan analisis de sesgo.
- Licencia MIT permite uso comercial, pero se recomienda citar el paper (Martinez & Ovsjanikov, CVPR 2026) y verificar la licencia de los backbones preentrenados subyacentes (Point-BERT, Point-MAE, PointGPT, PCP-MAE, point2vec), que pueden tener terminos propios.
- Los checkpoints baseline end-to-end no estaban disponibles al publicarse la model card, lo que limita la comparacion directa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de terceros limitado y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/LouisM2001/filtr
- Dataset DONUT: https://huggingface.co/datasets/LouisM2001/donut
- Codigo: https://github.com/lmartinez2001/filtr
- Paper (arXiv): https://arxiv.org/abs/2604.22334
- Project page: https://filtr-topology.github.io/
