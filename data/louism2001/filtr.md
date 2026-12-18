# LouisM2001/filtr

## Resumen

FILTR (Extracting Topological Features from Pretrained 3D Models) es un conjunto de checkpoints publicados por Louis Martinez y Maks Ovsjanikov (CVPR 2026 Oral) que extrae caracteristicas topologicas —diagramas de persistencia— directamente de las representaciones internas de encoders 3D preentrenados. El modelo resuelve el problema de calcular invariantes topologicos (homologia persistente) de nubes de puntos sin recurrir a metodos geometricos clasicos costosos, usando en su lugar un decoder DETR de 6 capas con 250 queries entrenado sobre el dataset DONUT.

La relevancia radica en que combina backbones 3D congelados (Point-BERT, Point-MAE, PCP-MAE, PointGPT, point2vec) con un cabezal ligero (~27 MB por checkpoint) que predice diagramas de persistencia en dimensiones 0, 1 y 2, con latencias de ~22 ms por lote de 64 muestras en una NVIDIA L40S. El repositorio incluye ademas el dataset DONUT preprocesado y las caracteristicas float16 de los 12 bloques transformer de cada backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder DETR de 6 capas con 250 queries sobre caracteristicas de encoder 3D congelado (Point-BERT, Point-MAE, PCP-MAE, PointGPT, point2vec) |
| Parametros totales | No disponible (el checkpoint `model.pth` pesa ~27 MB; el backbone se carga por separado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision 3D sobre nubes de puntos, `n_points=1024`) |
| Tipos de cuantizacion | No disponible (pesos en `float16` para caracteristicas; `model.pth` en precision de entrenamiento) |
| Idiomas soportados | No aplica (modelo de vision 3D, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pth`), configuracion Hydra (`config.yaml`), metricas (`eval_val.json`) |

## Arquitectura y entrenamiento

FILTR toma las caracteristicas intermedias de un encoder 3D preentrenado en ShapeNet y congelado, y las procesa con un decoder tipo DETR de 6 capas y 250 queries para predecir diagramas de persistencia de filtracion alpha en dimensiones 0, 1 y 2. Existen dos variantes por backbone: sufijo `_L`, que usa solo las caracteristicas del ultimo bloque transformer, y sufijo `_C`, que combina (suma) las caracteristicas de los 12 bloques. El cabezal se entrena desde cero sobre el split oficial de DONUT alpha-filtration (`23,579` formas de entrenamiento, 250 epocas, batch size 64, AdamW con `lr=1e-4`) y se evalua sobre `5,938` formas de test.

El repositorio incluye mirrors sin modificar de los 6 backbones preentrenados en ShapeNet (`dvae.pth`, `Point-BERT.pth`, `pointmae_pretrain.pth`, `PCP-MAE-300.pth`, `pointgpt_pretrained.pth`, `point2vec_pretrained.pth`) y el dataset DONUT completo con nubes de puntos (`n_points=1024`, `seed=0`), diagramas alpha y caracteristicas float16 de los 12 bloques por backbone (~19 GB por backbone). No se menciona uso de RLHF/DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Prediccion de diagramas de persistencia (homologia persistente) en dimensiones 0, 1 y 2 a partir de nubes de puntos 3D.
- Extraccion de caracteristicas topologicas usando representaciones internas de encoders 3D preentrenados congelados.
- Evaluacion de existencia de caracteristicas topologicas con umbral configurable (`exist_threshold=0.5`).
- Soporte de dos estrategias de agregacion de caracteristicas: ultimo bloque (`_L`) y combinacion de los 12 bloques (`_C`).
- Inferencia por lotes con latencias reportadas de ~21,7 a 23,5 ms para batch size 64 en NVIDIA L40S.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues (es un modelo de vision 3D puro).
- No dispone de modo thinking ni capacidades de audio.

## Casos de uso

- Analisis topologico de nubes de puntos en investigacion: usar `filtr_pbert_L` o `filtr_pcpmae_L` para obtener diagramas de persistencia de formas 3D sin ejecutar algoritmos clasicos de homologia persistente, acelerando pipelines de analisis geometrico.
- Clasificacion y recuperacion de formas 3D: emplear los diagramas predichos como descriptor topologico invariante para tareas de shape retrieval o clasificacion en datasets como ShapeNet o ModelNet.
- Deteccion de agujeros y componentes conexos en escaneos 3D: los diagramas en dimension 0 y 1 permiten identificar componentes y ciclos en mallas o nubes de puntos de forma diferenciable y por lotes.
- Benchmarking de encoders 3D: usar FILTR como sonda para evaluar que backbone (Point-BERT, PointGPT, point2vec, etc.) conserva mejor la informacion topologica en sus representaciones internas.
- Investigacion en topologia computacional aplicada: reproducir los experimentos del paper CVPR 2026 con los manifests, diagramas alpha y caracteristicas float16 incluidos en el repositorio.
- Integracion en pipelines de vision 3D en produccion: con latencias de ~22 ms por lote de 64 en L40S, el cabezal puede ejecutarse junto a un encoder 3D congelado para anadir senales topologicas a tareas downstream.
- Generacion de datasets etiquetados topologicamente: predecir diagramas de persistencia sobre grandes colecciones de nubes de puntos para entrenar o validar otros modelos geometricos.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split de test de DONUT (`5,938` formas, umbral de existencia `0.5`, NVIDIA L40S):

| Checkpoint | Backbone | Features | W1,L2 (x1e-2) | W2 (x1e-2) | dB (x1e-3) | PIE | Latencia (bs=64) |
|---|---|---|---:|---:|---:|---:|---:|
| `filtr_pbert_L` | Point-BERT | Last | 15.27 | 2.396 | 11.626 | 0.1940 | 23.5 ms |
| `filtr_pcpmae_L` | PCP-MAE | Last | 15.71 | 2.370 | 11.356 | 0.3113 | 22.3 ms |
| `filtr_p2vec_C` | point2vec | Combined | 15.87 | 2.438 | 11.531 | 0.2679 | 22.3 ms |
| `filtr_p2vec_L` | point2vec | Last | 16.13 | 2.422 | 11.448 | 0.2793 | 22.2 ms |
| `filtr_pgpt_C` | PointGPT | Combined | 16.21 | 2.473 | 11.837 | 0.2986 | 21.7 ms |
| `filtr_pmae_L` | Point-MAE | Last | 16.96 | 2.491 | 11.870 | 0.2498 | 22.5 ms |
| `filtr_pgpt_L` | PointGPT | Last | 17.51 | 2.550 | 11.827 | 0.3229 | 22.0 ms |
| `filtr_pbert_C` | Point-BERT | Combined | 17.76 | 2.547 | 11.717 | 0.3975 | 21.7 ms |
| `filtr_pmae_C` | Point-MAE | Combined | 18.69 | 2.589 | 11.669 | 0.4207 | 22.5 ms |
| `filtr_pcpmae_C` | PCP-MAE | Combined | 19.77 | 2.725 | 11.801 | 0.6023 | 21.7 ms |

Los checkpoints baseline end-to-end (`DGCNN`, `PointNet`, `PointNet++`, `RepSurf`) estaban en entrenamiento en el momento de la publicacion y no se reportan resultados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint del cabezal pesa ~27 MB; el backbone 3D congelado y las caracteristicas float16 (~19 GB por backbone en disco) dominan el consumo.
- GPU recomendadas: NVIDIA L40S (usada en la evaluacion oficial). Por tamano del cabezal, es previsible que quepa en GPUs consumer como RTX 4090 o RTX 3090, aunque no se confirma en la informacion disponible.
- Cabe en GPU consumer: probablemente si, dado el tamano reducido del cabezal, pero no confirmado por el autor.
- Opciones de despliegue: el codigo oficial usa PyTorch + Hydra (`uv sync --frozen`, `eval.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLM, no aplicables aqui).
- Latencia y throughput: ~21,7 a 23,5 ms por lote de 64 muestras en NVIDIA L40S segun la tabla de checkpoints.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. Los baselines end-to-end (`DGCNN`, `PointNet`, `PointNet++`, `RepSurf`) se mencionan como pendientes de entrenamiento y sin resultados.

## Limitaciones y advertencias

- Es un modelo de vision 3D especializado en homologia persistente; no es un LLM y no sirve para tareas de lenguaje, codigo o agentes.
- Entrenado exclusivamente sobre el dataset DONUT (`23,579` formas de entrenamiento); el rendimiento fuera de esa distribucion (otras resoluciones, densidades o dominios) no esta documentado.
- Las nubes de puntos se submuestrean a `n_points=1024` con `seed=0`; el comportamiento con otras densidades no se reporta.
- Los backbones preentrenados en ShapeNet pueden tener terminos de uso de investigacion (se referencia `THIRD_PARTY_LICENSES.md` y los terminos research-use de ShapeNet), aunque el repositorio declara licencia MIT.
- El checkpoint `model.pth` se carga con `weights_only=False` en el ejemplo oficial, lo que implica confiar en el origen del fichero.
- No se reportan sesgos ni tasas de alucinacion (no aplica a un modelo de prediccion geometrica), pero la precision depende del backbone elegido y de la estrategia `_L` frente a `_C`.
- Los checkpoints baseline end-to-end no estaban disponibles en el momento de la publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/LouisM2001/filtr
- Dataset DONUT: https://huggingface.co/datasets/LouisM2001/donut
- Codigo: https://github.com/lmartinez2001/filtr
- Paper: https://arxiv.org/abs/2604.22334
- Project page: https://filtr-topology.github.io/
