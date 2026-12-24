# DaneshSelwal/Classification-Uncertainty-Quantification

## Resumen

Repositorio de modelos y resultados del proyecto Classification Uncertainty Quantification for Remote Sensing (version 2.0), publicado por DaneshSelwal. No es un modelo unico, sino una coleccion de pesos entrenados y salidas completas de ejecucion para clasificacion de cobertura del suelo a nivel de pixel sobre parches de 9x9, enfocada en cuantificar incertidumbre en imagenes hiperespectrales y multiespectrales.

Incluye tres backbones —CNN estilo AlexNet, GFNet y ViT-UNet— combinados con metodos de prediccion conforme (split, RAPS, class-conditional, clustered, RC3P, SACP, Multi-CP), ensembles profundos credales (CreDE, CREDIT) y un modelo de difusion (DAPM). El estudio principal se realiza sobre el dataset Hisar-3, con nueve datasets en total procesados mediante un pipeline de 12 etapas y una particion espacial por bloques libre de fuga de informacion.

Su relevancia actual radica en que empaqueta no solo los pesos, sino tambien los notebooks ejecutados, tablas, figuras, informes Excel y manifiestos SHA-256, lo que permite reproducir el estudio completo. Ademas, los metodos se han empaquetado en la libreria Python clauq.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres backbones: CNN estilo AlexNet, GFNet y ViT-UNet (clasificacion de imagenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: parches de 9x9 pixeles) |
| Tipos de cuantizacion | no disponible (pesos en .keras, .h5, .npy y .npz) |
| Idiomas soportados | no disponible (tarea visual, no linguistica) |
| Licencia | apache-2.0 |
| Formato de pesos | Keras (.keras, .h5), NumPy (.npy, .npz) |

## Arquitectura y entrenamiento

El repositorio agrupa tres arquitecturas de vision entrenadas para clasificacion pixel a pixel de cobertura del suelo sobre parches de 9x9 pixeles: una CNN estilo AlexNet como linea base, GFNet (red de filtrado global en frecuencia) y ViT-UNet hibrida con capas personalizadas. GFNet y ViT-UNet requieren construir las capas mediante las funciones `build_gfnet` y `build_vit_unet_singlehead` de los notebooks de entrenamiento.

Sobre estos backbones se aplican metodos de cuantificacion de incertidumbre: prediccion conforme (split, RAPS, class-conditional, clustered, RC3P, SACP, Multi-CP), ensembles profundos credales (CreDE, CREDIT), modelos multi-head y un modelo de difusion (DAPM con encoder, clasificador y artefactos de difusion). Todos los datasets comparten un pipeline de 12 etapas y una particion espacial por bloques sin fuga. El entorno de ejecucion fue Python 3.13, TensorFlow 2.21.0, Keras 3.13.2 y NumPy 2.1.3 en Kaggle. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni el uso de RLHF/DPO.

## Capacidades

- Clasificacion de imagenes pixel a pixel para cobertura del suelo en imagenes hiperespectrales y multiespectrales.
- Cuantificacion de incertidumbre mediante prediccion conforme, con garantias de cobertura objetivo (por ejemplo, 0.95).
- Ensemble profundo credal (CreDE, CREDIT) para estimacion de incertidumbre epistémica y aleatorica.
- Modelado generativo con difusion (DAPM) como componente de incertidumbre.
- Clasificacion con multiples cabezas (modelos MultiHead).
- No se reportan capacidades de generacion de texto, codigo, tool calling, agentes ni multilingues, al tratarse de un modelo visual.

## Casos de uso

- Clasificacion de imagenes hiperespectrales con cuantificacion de incertidumbre: usar los checkpoints GFNet o ViT-UNet junto con los metodos conformes incluidos para obtener predicciones con intervalos de cobertura controlada en escenas de teledeteccion.
- Investigacion en metodos conformes: comparar split, RAPS, class-conditional, RC3P, SACP y Multi-CP sobre los mismos backbones y particiones espaciales, aprovechando los notebooks ejecutados como referencia.
- Evaluacion de ensembles credales: usar CreDE y CREDIT para estudiar separacion entre incertidumbre aleatoria y epistémica en clasificacion remota.
- Reproduccion de benchmarks: los manifiestos SHA-256 (`MANIFEST.json`, `MODELS_MANIFEST.json`) y las tablas/figuras permiten verificar resultados de cada etapa del pipeline.
- Integracion en pipelines de investigacion: la libreria clauq carga los checkpoints y reproduce las etapas 04, 05 y 10 en nueve datasets.
- Deteccion de pixeles de alta incertidumbre: filtrar predicciones con cobertura conforme insuficiente para marcar areas que requieren revision manual en estudios de cambio de cobertura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que Hisar-3 alcanza la cobertura objetivo de 0.95 en 14 de 15 combinaciones metodo-backbone, y que Pavia University queda por debajo en las 15 combinaciones (hasta 0.05), pero no se incluyen cifras de MMLU, HumanEval ni equivalentes por tratarse de un modelo visual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del backbone y del tamano de los pesos; el repo completo ocupa 72.4 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: TensorFlow/Keras (carga mediante `tf.keras.models.load_model`), libreria clauq (`pip install "clauq[models]"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: los notebooks se ejecutaron en Kaggle; el entorno exacto se documenta (Python 3.13, TensorFlow 2.21.0, Keras 3.13.2, NumPy 2.1.3).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaneshSelwal/Classification-Uncertainty-Quantification | Clasificacion remota + UQ | no disponible | parches 9x9 | apache-2.0 | Hugging Face |
| DaneshSelwal/Classification-*-Models (v1-archive) | Version anterior | no disponible | no disponible | no disponible | Hugging Face, tag v1-archive |
| Modelos comparables de clasificacion hiperespectral | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada modelos comparables de la misma categoria con datos suficientes para una comparativa cuantitativa.

## Limitaciones y advertencias

- Los modelos estan entrenados sobre escenas individuales con particion espacial por bloques; no estan pensados para mapeo operativo de otras areas.
- Las garantias de cobertura conforme asumen pixeles de calibracion y evaluacion intercambiables; con particion espacial solo se cumplen de forma aproximada (Pavia University queda por debajo del 0.95 en las 15 combinaciones, hasta 0.05).
- Cada resultado proviene de una unica ejecucion de entrenamiento; repeticiones en Pavia Centre movieron la cobertura de CREDIT hasta 0.035.
- Los modelos de v1 (pre-correccion) estan en repositorios separados bajo el tag v1-archive; usar este repositorio para v2.0.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos; revisar las condiciones de redistribucion de pesos derivados.
- Riesgo de sobreajuste a las escenas de entrenamiento; no se documentan sesgos especificos ni idiomas (no aplica).
- El repo completo ocupa 72.4 GB; descargar solo los checkpoints necesarios mediante `hf_hub_download`.

## Enlaces

- Hugging Face: https://huggingface.co/DaneshSelwal/Classification-Uncertainty-Quantification
- Repositorio GitHub del proyecto: https://github.com/DaneshSelwal/Classification_Uncertainty_Quantification_Analysis
- Sitio web del proyecto: https://daneshselwal.github.io/Classification_Uncertainty_Quantification_Analysis/
- Libreria clauq: https://github.com/DaneshSelwal/clauq
- Documentacion de clauq: https://daneshselwal.github.io/clauq/
- Variacion entre ejecuciones: https://daneshselwal.github.io/Classification_Uncertainty_Quantification_Analysis/reproducibility/#run-to-run-variation
- Citacion: https://github.com/DaneshSelwal/Classification_Uncertainty_Quantification_Analysis/blob/main/CITATION.cff
