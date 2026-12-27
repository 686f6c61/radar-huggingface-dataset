# finetunes/resnet18_scratch-seed_9-waterbirds

## Resumen

`resnet18_scratch-seed_9-waterbirds` es una red convolucional ResNet-18 de 11,19 millones de parametros entrenada desde cero (inicializacion aleatoria, sin pesos preentrenados) sobre el conjunto `grodino/waterbirds`, una tarea de clasificacion binaria de imagenes (aves terrestres frente a aves acuaticas). El modelo lo publica el usuario `finetunes` dentro de una serie reproducible de 20 ejecuciones (semillas 0 a 19) que comparten arquitectura, datos e hiperparametros y difieren unicamente en la semilla de entrenamiento, con el objetivo de estudiar multiplicidad predictiva.

La relevancia de esta ficha no esta en el rendimiento bruto, sino en su valor metodologico: Waterbirds es un benchmark de correlaciones espurias (el fondo, tierra o agua, correlaciona con la clase), y esta ejecucion concreta muestra el comportamiento tipico de un modelo entrenado sin tecnicas de robustez. Su exactitud global del 67,59 % oculta una exactitud en el peor grupo del 15,11 %, lo que la convierte en una referencia util para investigar sesgo de correlacion, variabilidad entre semillas y evaluacion por grupos.

El modelo usa la configuracion de `microsoft/resnet-18` como esqueleto, entrada de 128 px y salida de 2 clases. El repositorio incluye, ademas de los pesos en safetensors, los logits (`eval_logits.npy`) y las embeddings de la ultima capa lineal (`eval_embeddings.npy`) para cada ejemplo del split de test, lo que facilita analisis posteriores de calibracion, ensembles y desacuerdo entre semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con bloques residuales, configuracion de `microsoft/resnet-18`) |
| Parametros totales | 11.187.138 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagen; entrada de 128x128 px) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de vision, sin capacidades de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`); artefactos adicionales `eval_logits.npy` y `eval_embeddings.npy` (float16) |

Otros datos relevantes: tarea `image-classification`, 2 clases, 0 descargas y 0 likes en el momento de la consulta, tamano del repositorio 0,0 GB segun los metadatos del Hub, creado y actualizado el 2026-12-27.

## Arquitectura y entrenamiento

Se emplea la arquitectura ResNet-18 definida en `microsoft/resnet-18` en el commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`, pero solo se toma la configuracion: los pesos se inicializan de forma aleatoria y se entrenan desde cero sobre `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), split `train` para entrenamiento y `test` para evaluacion. La entrada es de 128 px; el preprocesado de entrenamiento aplica `RandomResizedCrop` con escala [0,35, 1,0] y volteo horizontal, y el de evaluacion redimensiona a 146 px y aplica recorte central.

El entrenamiento se realizo durante 40 epocas con tamano de lote 64, optimizador AdamW con tasa de aprendizaje 0,001 y decaimiento de peso 0,05 (sin aplicar a sesgos ni capas de normalizacion), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. No se aplico seleccion de modelo: se publica el modelo resultante de la ultima epoca. El tiempo de entrenamiento fue de 1,8 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801, Python 3.13.18, PyTorch 2.16.0, `transformers` 5.27.1, `accelerate` 1.16.0, `datasets` 5.2.0). Se activaron algoritmos deterministas; la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software. La semilla de entrenamiento (inicializacion, aumentos de datos, dropout y orden de datos) es 9, y el commit del repositorio es `a7a435d982a734732e9a7c268fb509f26012785d`. No se documenta uso de RLHF, DPO ni tecnicas de aprendizaje robusto, ni se especifica el numero de imagenes ni el numero de tokens de entrenamiento.

## Capacidades

- Clasificacion binaria de imagenes: distingue aves terrestres (`landbird`) de aves acuaticas (`waterbird`) en imagenes de 128 px.
- Extraccion de caracteristicas: la salida de la ultima capa lineal esta disponible como embeddings de 512 dimensiones aproximadamente (archivo `eval_embeddings.npy` en float16) para el split de test, utilizable como extractor congelado.
- Inferencia con la libreria `transformers` mediante `pipeline("image-classification")`.
- Reproducibilidad experimental: mismo stack, misma GPU y misma semilla permiten regenerar el modelo; es una de 20 ejecuciones equivalentes que solo difieren en la semilla.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues, vision generativa, audio ni modo de pensamiento (etiquetas think): el modelo es exclusivamente un clasificador de imagenes.

## Casos de uso

- Analisis de multiplicidad predictiva: combinando este modelo con las otras 19 ejecuciones de la serie (semillas 0 a 19) se puede medir el desacuerdo entre modelos identicos en arquitectura y datos, usando `eval_logits.npy` para comparar predicciones ejemplo a ejemplo y cuantificar que fraccion del test set recibe etiquetas distintas segun la semilla.
- Investigacion sobre correlaciones espurias: el modelo sirve como caso base no robusto (peor grupo en 15,11 %) frente al cual comparar tecnicas como Group DRO, reweighting o aumento de datos contrafactual en Waterbirds.
- Evaluacion por grupos en pipelines de vision: permite demonstrar metricas de peor grupo en lugar de exactitud media, con exactitudes por subgrupo documentadas (landbird/land 97,61 %, landbird/water 48,34 %, waterbird/land 15,11 %, waterbird/water 82,24 %).
- Docencia y formacion: es un ejemplo compacto (11,19 M de parametros, 1,8 min de entrenamiento) para ilustrar sobreajuste a atributos de fondo, calibracion de logits y el impacto del sesgo de seleccion de datos.
- Extraccion de embeddings para clasificacion con modelos lineales: `eval_embeddings.npy` permite entrenar cabezas lineales o realizar clustering y busqueda por similitud sobre las representaciones de la penultima capa sin volver a pasar las imagenes por la red.
- Benchmark interno de infraestructura: al ser un entrenamiento determinista de menos de dos minutos en una GPU de consumo, funciona como prueba de humo reproducible para validar versiones de PyTorch, CUDA y cuDNN en un entorno de investigacion.
- Clasificacion rapida en CPU o GPU de gama baja: con 11,19 M de parametros y entrada de 128 px, es viable para prototipos de inferencia en tiempo real sobre imagenes de aves cuando no se requiere robustez a cambios de fondo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (split `test` de `grodino/waterbirds`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,6759 |
| Macro F1 | 0,5888 |
| Worst-group accuracy | 0,1511 |
| Accuracy, landbird/land | 0,9761 |
| Accuracy, landbird/water | 0,4834 |
| Accuracy, waterbird/land | 0,1511 |
| Accuracy, waterbird/water | 0,8224 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 11,19 M de parametros en float32 (unos 45 MB de pesos) el modelo cabe holgadamente; en bf16 o float16 el uso de pesos es de unos 22 MB, y el pico real vendra determinado por el tamano de lote y las activaciones intermedias de la ResNet-18.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti; para inferencia no se requiere hardware de datacenter y cualquier GPU con CUDA (por ejemplo, RTX 3060 en adelante) es suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer, y tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` (`pipeline("image-classification")`), y el formato safetensors puede exportarse a ONNX u otros runtimes; no se documentan variantes GGUF ni despliegue con vLLM u Ollama (orientados a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles; el unico dato de tiempo del autor es el entrenamiento completo en 1,8 minutos sobre una RTX 5070 Ti (40 epocas, lote 64).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Accuracy en Waterbirds (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_9-waterbirds` | 11,19 M | 128 px | 0,6759 (worst-group 0,1511) | Apache 2.0 | Hugging Face, sin descargas |
| `microsoft/resnet-18` | 11,69 M (entrenado en ImageNet-1k, 1000 clases) | 224 px | No disponible para Waterbirds | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie (`seed` 0 a 19) | 11,19 M | 128 px | No disponible (solo se publica la semilla 9) | Apache 2.0 | Hugging Face |

Nota: los 11.187.138 parametros declarados corresponden a la configuracion de dos clases (cabeza clasificadora de 2 salidas) frente a las 1000 clases del modelo base de ImageNet; no se han encontrado en la informacion disponible otros modelos comparables entrenados desde cero sobre Waterbirds.

## Limitaciones y advertencias

- Sesgo de correlacion espuria: el peor grupo (`waterbird/land`) obtiene un 15,11 % de exactitud y el grupo `landbird/water` un 48,34 %, muy por debajo de la exactitud global del 67,59 %; el modelo se apoya fuertemente en el fondo (tierra o agua) en lugar de en el sujeto. No es apto para uso real en produccion sin mitigacion del sesgo.
- Rendimiento bajo: en una tarea binaria, un 67,59 % de exactitud y un macro F1 de 0,5888 estan muy lejos de lo esperado en clasificacion de aves; el modelo esta pensado para investigacion, no para despliegue.
- Riesgo de alucinacion: no aplica en sentido generativo, pero las logits no estan calibradas ni verificadas por terceros (`verified: false`); las confianzas deben tratarse con cautela.
- Limitaciones de dominio: entrada fija de 128 px, dos clases exclusivamente (landbird/waterbird) y dependencia del dominio de Waterbirds; el comportamiento fuera de ese dominio no esta documentado.
- Idiomas: no aplica, es un modelo solo de vision; los metadatos no declaran idiomas.
- Reproducibilidad limitada: la igualdad bit a bit solo se espera con la misma GPU (RTX 5070 Ti) y el mismo stack de software documentado; en otro hardware los resultados pueden variar ligeramente.
- Sin seleccion de modelo: se publica el estado de la ultima epoca sin checkpoints intermedios ni early stopping, por lo que no hay garantia de que sea la mejor configuracion de la ejecucion.
- Licencia: Apache 2.0 permite uso comercial, pero las limitaciones de rendimiento y sesgo hacen desaconsejable el uso productivo directo.
- Cero adopcion publicada (0 descargas, 0 likes) y fecha de creacion reciente, por lo que no existe validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_9-waterbirds
- Arquitectura base: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Codigo de entrenamiento: directorio `training/` dentro del repositorio del modelo (no se proporciona URL independiente)
