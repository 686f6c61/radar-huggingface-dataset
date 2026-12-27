# finetunes/dinov2_s-seed_9-waterbirds

## Resumen
`dinov2_s-seed_9-waterbirds` es un modelo de clasificacion de imagenes basado en `facebook/dinov2-small` (ViT-small, 22.058.114 parametros) afinado completamente sobre el conjunto de datos Waterbirds de `grodino/waterbirds`, con dos clases. Lo publica el espacio de nombres `finetunes` y forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros que solo difieren en la semilla de afinado, disenadas para estudiar multiplicidad predictiva.

El modelo resuelve la tarea de clasificar imagenes como ave terrestre o ave acuatica y, dentro de su serie, sirve como referencia reproducible para analizar la variabilidad de predicciones entre semillas. Su relevancia actual es metodologica: no busca batir el estado del arte, sino ofrecer un punto de control reproducible con logits y embeddings del split de test publicados (`eval_logits.npy` y `eval_embeddings.npy`) para investigar robustez y sesgo de correlacion en Waterbirds.

Con licencia Apache-2.0, pesos en safetensors y 0,1 GB de repositorio, se integra directamente en la libreria `transformers` mediante un pipeline de clasificacion de imagenes.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | ViT-small (DINOv2, `dinov2_s`), vision transformer con cabeza de clasificacion lineal nueva |
| Parametros totales | 22.058.114 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 224 px) |
| Tipos de cuantizacion | no disponible (pesos safetensors en bf16/float; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de vision, sin entrada textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento
Backbone `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un vision transformer auto-supervisado por DINOv2, con afinado completo y una nueva cabeza de clasificacion lineal para dos clases. Entrada de 224 px; en entrenamiento se aplica `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal, y en evaluacion redimensionado a 256 px con recorte central.

El dataset es `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), entrenando sobre `train` y evaluando sobre `test`. Se entreno durante 10 epocas con lote 32, AdamW con lr 2e-05, weight decay 0.05 (sin aplicar a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno, clipping de gradiente 1.0 y autocast en bf16; el tiempo de entrenamiento fue de 1,5 minutos en una NVIDIA GeForce RTX 5070 Ti. No hubo seleccion de modelo: se publica el modelo tras la ultima epoca. No se documenta RLHF ni DPO (no aplica a un clasificador). La semilla de afinado utilizada es 9, que fija inicializacion de la cabeza, aumentacion, dropout y orden de datos. El codigo completo, la configuracion y el `uv.lock` estan en el directorio `training/` del repositorio.

## Capacidades
- Clasificacion de imagenes binaria (ave terrestre frente a ave acuatica) sobre la taxonomia de Waterbirds.
- Inferencia directa mediante `transformers.pipeline("image-classification")`, compatible con endpoints.
- Extraccion de representaciones: se publican los embeddings en float16 de la entrada de la capa lineal final para todo el split de test.
- Analisis de multiplicidad predictiva: junto con las otras 19 semillas de la serie, permite comparar predicciones entre ejecuciones identicas salvo en la semilla.
- Reproducibilidad bit a bit documentada bajo el mismo hardware y stack de software.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de texto o audio.

## Casos de uso
- Estudio de multiplicidad predictiva: usar este punto de control junto con los otros 19 de la serie para medir cuantas predicciones cambian entre semillas con el mismo entrenamiento, gracias a los logits precomputados de test.
- Evaluacion de robustez ante sesgo de correlacion: Waterbirds esta disenado para medir el sesgo entre especie y fondo; este modelo permite cuantificar la caida de precision en el peor grupo (0,7819 en waterbird/land).
- Referencia baseline en investigacion de clasificacion de aves: clasificador de dos clases con 0,9299 de exactitud en test, util como linea base de bajo coste (1,5 minutos de entrenamiento en una sola GPU).
- Validacion de pipelines de entrenamiento reproducibles: el repositorio incluye semilla, commit, versiones exactas de paquetes y `uv.lock`, lo que permite verificar que un pipeline reproduce los resultados bit a bit.
- Analisis de embeddings congelados: los embeddings float16 de la ultima capa lineal permiten entrenar sondas lineales o clasificadores alternativos sin volver a pasar las imagenes por el backbone.
- Docencia y pruebas de integracion: modelo pequeno (0,1 GB) que se carga rapido y sirve para validar extremo a extremo un pipeline de `transformers` con `safetensors` y `endpoints_compatible`.
- Auditoria de sesgos en vision: las precisiones por grupo (landbird/land 0,9973; landbird/water 0,8945; waterbird/land 0,7819; waterbird/water 0,9657) permiten ilustrar la brecha entre exactitud global y peor grupo en aplicaciones reales.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados) sobre el split `test` de `grodino/waterbirds`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9299 |
| Macro F1 | 0,9007 |
| Worst-group accuracy | 0,7819 |
| Accuracy, landbird/land | 0,9973 |
| Accuracy, landbird/water | 0,8945 |
| Accuracy, waterbird/land | 0,7819 |
| Accuracy, waterbird/water | 0,9657 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja; el repositorio de pesos ocupa 0,1 GB y el modelo tiene 22.058.114 parametros (en float32 serian aproximadamente 90 MB de pesos, mas activaciones para imagenes de 224 px).
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre es suficiente; el autor entreno en una NVIDIA GeForce RTX 5070 Ti, pero el modelo cabe sobradamente en GPUs consumer mas modestas (GTX 1060, RTX 2060, RTX 3050, RTX 4090, A100, H100).
- Cabe en GPU consumer y en CPU: si, es un ViT-small de 22 M de parametros.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, el hub de Hugging Face (etiqueta `endpoints_compatible`) y exportacion a otros runtimes (no documentada en la informacion disponible).
- Latencia y throughput estimados: no disponibles; el autor reporta un entrenamiento completo de 10 epocas en 1,5 minutos en una RTX 5070 Ti, lo que sugiere inferencia muy rapida, pero no hay medidas concretas publicadas.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_9-waterbirds` | 22.058.114 | Imagen 224 px | Accuracy 0,9299; macro F1 0,9007; worst-group 0,7819 | Apache-2.0 | Hugging Face |
| `facebook/dinov2-small` | 22 M aprox. (no disponible exacto) | Imagen 224 px | no disponible (es el backbone base sin cabeza de 2 clases) | Apache-2.0 | Hugging Face |
| Otras 19 semillas de la serie `finetunes/dinov2_s-seed_*-waterbirds` | 22.058.114 | Imagen 224 px | no disponible (mismo pipeline, distinta semilla) | Apache-2.0 | Hugging Face |

No hay mas modelos comparables documentados en la informacion disponible.

## Limitaciones y advertencias
- Riesgo de alucinacion y de predicciones erroneas en imagenes con fondos poco frecuentes: la peor precision por grupo (0,7819 en waterbird/land) muestra que el modelo falla mas cuando la correlacion entre especie y fondo se invierte, un sesgo conocido de Waterbirds.
- Uso limitado a dos clases (ave terrestre / ave acuatica) entrenadas sobre un dataset especifico; no es un clasificador de aves general ni una taxonomia amplia.
- Sin capacidades de texto, vision general ni razonamiento: no admite prompts, tool calling ni agentes.
- El modelo publicado es el estado tras la ultima epoca, sin seleccion por validacion; no se ha optimizado el rendimiento mas alla del entrenamiento fijo.
- Licencia Apache-2.0: permite uso comercial con atribucion y avisos, sin garantia; el dataset Waterbirds tiene sus propias condiciones de uso que deben revisarse.
- Reproduccion bit a bit limitada al mismo modelo de GPU y stack de software; ademas, `transformers` 5 sustituye la GELU por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` en esta ejecucion), cuyo gradiente en float32 difiere del de PyTorch hasta ~1e-6; con `USE_HUB_KERNELS=0` los resultados pueden variar ligeramente.
- No hay informacion sobre idiomas, cuantizacion ni benchmarks fuera de Waterbirds.
- Descargas y likes en el Hub: 0 en el momento de la consulta; el modelo es de nicho metodologico.

## Enlaces
- [Modelo en Hugging Face](https://huggingface.co/finetunes/dinov2_s-seed_9-waterbirds)
- [Modelo base facebook/dinov2-small](https://huggingface.co/facebook/dinov2-small)
- [Dataset grodino/waterbirds](https://huggingface.co/datasets/grodino/waterbirds)
- [Kernel kernels-community/activation](https://huggingface.co/kernels-community/activation)
