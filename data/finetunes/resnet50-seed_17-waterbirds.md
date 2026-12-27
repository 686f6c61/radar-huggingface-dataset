# finetunes/resnet50-seed_17-waterbirds

## Resumen

`resnet50-seed_17-waterbirds` es un ajuste fino completo de la CNN ResNet-50 de 50 capas publicada por Microsoft (`microsoft/resnet-50`), especializado en clasificacion binaria de imagenes del conjunto Waterbirds (aves terrestres frente a aves acuaticas). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros, variando unicamente la semilla de ajuste, con el objetivo de estudiar multiplicidad predictiva (discrepancias entre modelos equivalentes entrenados con distinta inicializacion).

El modelo tiene 23.565.250 parametros en pesos safetensors, acepta entradas de imagen de 224 px y produce una cabeza de clasificacion nueva de dos clases. El repositorio incluye, ademas de los pesos, los logits (`eval_logits.npy`) y las embeddings de la penultima capa (`eval_embeddings.npy`, float16) para cada ejemplo del split de test, lo que lo convierte en un artefacto de investigacion reproducible mas que en un clasificador de proposito general.

Es relevante ahora para desarrolladores e investigadores interesados en robustez ante correlaciones espurias: Waterbirds esta construido precisamente para medir el rendimiento en el peor grupo, y este modelo reporta 0,771 de worst-group accuracy frente a 0,9291 de accuracy global, una brecha que expone la dependencia del fondo como atajo. La licencia Apache 2.0 y el pipeline estandar de `transformers` facilitan su reproduccion y auditoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN residual de 50 capas) con cabeza de clasificacion lineal de 2 clases |
| Parametros totales | 23.565.250 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224x224 px, resize 256 + center crop en evaluacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | no disponible (tarea de clasificacion de imagenes, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El backbone es ResNet-50, una red convolucional residual con bloques bottleneck y conexiones de salto, preentrenada en ImageNet y cargada desde `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19`. El ajuste es full fine-tune: se actualizan todos los parametros y se sustituye la cabeza original por una capa lineal nueva de 2 clases. La entrada se procesa a 224 px; durante entrenamiento se aplica RandomResizedCrop con escala [0,5, 1,0] y volteo horizontal, y en evaluacion resize a 256 px con center crop.

Los datos provienen de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), entrenando con el split `train` y evaluando con `test`. Se entrenaron 10 epocas con batch 32, optimizador AdamW con learning rate 3e-4, weight decay 0,05 (sin aplicar a sesgos ni capas de normalizacion), warmup del 10 % seguido de decaimiento coseno, gradient clipping de 1,0 y autocast en bf16. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo duro 1,6 minutos en una NVIDIA GeForce RTX 5070 Ti.

La reproducibilidad se documenta de forma exhaustiva: semilla de ajuste 17 (inicializacion de cabeza, aumentos, dropout y orden de datos), commit del repositorio `a7a435d982a734732e9a7c268fb509f26012785d`, versiones exactas de `torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, `numpy` 2.5.5 y `scikit-learn` 1.10.0, con algoritmos deterministas activados. La igualdad bit a bit solo esta garantizada en la misma GPU y stack de software. El codigo, config y `uv.lock` estan en el directorio `training/` del repositorio.

## Capacidades

- Clasificacion binaria de imagenes: distingue aves terrestres (landbird) de aves acuaticas (waterbird).
- Inferencia directa con el pipeline `image-classification` de `transformers`.
- Proporciona logits por ejemplo y embeddings de la capa lineal final para el split de test, utiles para analisis de calibracion, multiplicidad predictiva y aprendizaje de representaciones.
- No dispone de soporte de tool calling ni function calling (no es un modelo generativo).
- No soporta agentes ni razonamiento multi-paso encadenado; es un clasificador feed-forward de un solo paso.
- No tiene capacidades multilingues: no procesa texto.
- Despliegue compatible con endpoints y con inferencia en CPU o GPU mediante bibliotecas estandar de PyTorch.

## Casos de uso

- Investigacion de multiplicidad predictiva: comparar este modelo con las otras 19 semillas de la serie usando los `eval_logits.npy` publicados, para cuantificar en que ejemplos del test distintos modelos equivalentes discrepan y con que margen.
- Analisis de sesgo por fondo (shortcut learning): la brecha entre accuracy global (0,9291) y worst-group accuracy (0,7710), junto a las precisiones por grupo, sirve para auditar en laboratorio como la CNN asocia "ave acuatica" con fondo de agua.
- Extraccion de embeddings para prototipado: las embeddings float16 de la penultima capa permiten entrenar clasificadores lineales rapido, hacer retrieval por similitud o visualizar clusters de imagenes sin inferencia adicional.
- Baseline reproducible en pipelines de evaluacion de robustez: al estar anclado a commit y versiones de librerias, funciona como punto de referencia fijo contra el que medir metodos de debiasing o group DRO.
- Docencia y experimentacion didactica: el entrenamiento completo dura 1,6 minutos en una GPU consumer, por lo que encaja en practicas de fine-tuning y en ejercicios sobre reproducibilidad de resultados.
- Clasificacion auxiliar de imagenes de fauna en repositorios academicos ya etiquetados con la taxonomia Waterbirds (terrestre frente a acuatica), siempre que no se requiera generalizar a otras especies o dominios.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por el Hub), evaluados sobre el split `test` de `grodino/waterbirds`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9291 |
| Macro F1 | 0,8995 |
| Worst-group accuracy | 0,7710 |
| Accuracy landbird/land | 0,9969 |
| Accuracy landbird/water | 0,8931 |
| Accuracy waterbird/land | 0,7710 |
| Accuracy waterbird/water | 0,9751 |

No se han publicado resultados adicionales (por ejemplo MMLU o HumanEval, irrelevantes para un clasificador de imagen) en la informacion disponible, ni comparaciones oficiales frente a otros modelos de la serie de 20 semillas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 100 MB para los 23,5 millones de parametros, mas el overhead de activaciones y runtime de PyTorch. En bf16 o fp16 el consumo de pesos baja a unos 50 MB.
- GPU recomendadas: cualquier GPU moderna; el propio entrenamiento se ejecuto en una NVIDIA GeForce RTX 5070 Ti (1,6 minutos para 10 epocas). Una RTX 4090 o un A100 son sobredimensionados para inferencia.
- Cabe sin problema en GPU consumer: incluso modelos de gama baja y portatiles con 4 GB de VRAM lo ejecutan holgadamente.
- Despliegue: pipeline `image-classification` de `transformers`, PyTorch directo, TorchScript/ONNX exportado por el usuario, o inferencia en CPU con el mismo codigo. No se documentan artefactos GGUF ni soporte concreto con vLLM u Ollama, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano de la red se espera un coste bajo, pero no hay cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Accuracy en Waterbirds (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet50-seed_17-waterbirds` | 23,5 M | Clasificacion binaria Waterbirds | 0,9291 (worst-group 0,7710) | Apache 2.0 | Hugging Face |
| `microsoft/resnet-50` | 25,5 M (sin contar cabeza) | Clasificacion ImageNet, 1000 clases | no disponible (no entrenado en Waterbirds) | Apache 2.0 | Hugging Face |
| Resto de semillas de la serie (0 a 19) | 23,5 M cada una | Clasificacion binaria Waterbirds | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Otros ajustes de ResNet-50 en Waterbirds | no disponible | Clasificacion binaria Waterbirds | no disponible | no disponible | no disponible |

No se dispone de resultados publicados de otros modelos de la misma tarea o tamano en la informacion suministrada; la comparacion se limita a lo anterior.

## Limitaciones y advertencias

- Sesgo por fondo aprendido: la precision del grupo waterbird/land cae a 0,7710 frente al 0,9969 de landbird/land, lo que indica que el modelo tiende a clasificar como acuaticas las imagenes con fondo de agua. Es un clasificador de laboratorio, no un detector robusto de especies.
- Dominio muy restringido: solo dos clases y un unico dataset; no generaliza a la identificacion de especies ni a imagenes fuera de la distribucion de Waterbirds.
- Riesgo de alucinacion de etiqueta: al ser una clasificacion de dos clases, siempre devuelve una de las dos etiquetas con independencia de que la imagen contenga o no un ave.
- Sin seleccion de checkpoint: se publica el estado tras la ultima epoca, de modo que no hay garantia de que sea la mejor iteracion dentro del ciclo de entrenamiento.
- Reproducibilidad limitada al hardware y stack declarados: la igualdad bit a bit solo se garantiza en la misma GPU (RTX 5070 Ti) y versiones de librerias; otras configuraciones pueden dar resultados ligeramente distintos.
- Uso comercial permitido por licencia Apache 2.0, pero el modelo base `microsoft/resnet-50` y el dataset `grodino/waterbirds` tienen sus propios terminos y condiciones de cita que deben revisarse antes de un despliegue productivo.
- Sin metricas de latencia, calibracion ni cobertura fuera del split de test; no se ha verificado de forma independiente ningun resultado del `model-index`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_17-waterbirds
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Codigo y config de entrenamiento: directorio `training/` dentro del repositorio del modelo
