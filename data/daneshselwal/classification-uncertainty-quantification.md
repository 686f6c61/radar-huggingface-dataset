# DaneshSelwal/Classification-Uncertainty-Quantification

## Resumen

Repositorio de modelos y resultados experimentales del proyecto Classification Uncertainty Quantification, orientado a clasificación de cobertura del suelo (land cover) pixel a pixel sobre imágenes de teledetección hiperespectrales y multiespectrales. Lo desarrolla Danesh Selwal y se publica bajo licencia Apache 2.0 en Hugging Face, con la librería Keras/TensorFlow como formato de pesos.

El repositorio agrupa tres backbones entrenados sobre parches de 9×9 píxeles —una CNN estilo AlexNet, GFNet y ViT-UNet— combinados con métodos de cuantificación de incertidumbre: predicción conformal (split, RAPS, class-conditional, clustered, RC3P, SACP, Multi-CP), deep ensembles credales (CreDE, CREDIT) y un modelo de difusión (DAPM). El estudio principal se realiza sobre el dataset Hisar-3, y cada dataset sigue un pipeline de 12 etapas con una única partición espacial por bloques libre de fuga de datos.

Su relevancia radica en que no es un modelo generativo de propósito general, sino un banco de referencia reproducible para evaluar calibración e incertidumbre en clasificación remota, con pesos, notebooks ejecutados, tablas, informes y manifiestos SHA-256 incluidos. El tamaño del repositorio es de 72,4 GB, lo que refleja que contiene artefactos de entrenamiento completos y no solo pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres backbones: CNN estilo AlexNet, GFNet y ViT-UNet (clasificación pixel a pixel sobre parches de 9×9) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de parches de 9×9 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (tarea de visión, sin componente lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Keras nativo (.keras), HDF5 (.h5), NumPy (.npy, .npz) |

## Arquitectura y entrenamiento

El repositorio entrena tres backbones distintos para clasificación de cobertura del suelo sobre parches de 9×9 píxeles: una CNN de estilo AlexNet como línea base, GFNet (arquitectura basada en transformadas de Fourier globales) y ViT-UNet (Vision Transformer con cabecera tipo U-Net). Sobre estos backbones se añaden cabeceras multi-head y estudiantes CREDIT, además de miembros de deep ensembles por backbone y artefactos del modelo de difusión DAPM (encoder, clasificador y difusión).

El entrenamiento sigue un pipeline común de 12 etapas aplicado a todos los datasets, con una única partición espacial por bloques para evitar fuga de información entre entrenamiento y evaluación. Los resultados se generan en una única ejecución por configuración, y el repositorio documenta explícitamente la variación entre ejecuciones (por ejemplo, en Pavia Centre la cobertura de CREDIT varía hasta 0,035). El entorno de ejecución es Python 3.13, TensorFlow 2.21.0, Keras 3.13.2 y NumPy 2.1.3 sobre Kaggle. No se detallan en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si se aplicó RLHF/DPO, algo esperable en un modelo discriminativo de visión.

## Capacidades

- Clasificación de cobertura del suelo pixel a pixel sobre imágenes hiperespectrales y multiespectrales.
- Cuantificación de incertidumbre mediante predicción conformal (split, RAPS, class-conditional, clustered, RC3P, SACP, Multi-CP).
- Deep ensembles credales (CreDE, CREDIT) para estimación de incertidumbre epistémica.
- Modelo de difusión (DAPM) como componente adicional del pipeline.
- Generación de informes reproducibles: tablas, figuras, notebooks ejecutados, logs de Kaggle y manifiestos SHA-256.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, capacidades de agente ni soporte multilingüe, al ser un modelo de visión especializado.

## Casos de uso

- Evaluación de métodos de incertidumbre en teledetección: el repositorio permite comparar predicción conformal, deep ensembles y difusión sobre los mismos datos y particiones, útil para investigar calibración en clasificación remota.
- Clasificación de escenas hiperespectrales de referencia: los modelos entrenados sobre Hisar-3, Indian Pines y Pavia permiten reproducir resultados publicados y servir de línea base en nuevos experimentos.
- Estudio de cobertura conformal bajo particiones espaciales: los notebooks y tablas documentan cuándo se alcanza el objetivo de cobertura 0,95 y cuándo no (Pavia University falla en las 15 combinaciones método-backbone), lo que sirve para analizar supuestos de intercambiabilidad.
- Benchmarking de backbones para parches pequeños: comparar CNN estilo AlexNet, GFNet y ViT-UNet en entradas de 9×9 píxeles ayuda a decidir arquitecturas para clasificación pixel a pixel.
- Reproducibilidad y auditoría de experimentos: los manifiestos SHA-256 de pesos y resultados permiten verificar integridad en revisiones o publicaciones.
- Formación y docencia: los notebooks ejecutados con salidas completas sirven como material práctico para enseñar cuantificación de incertidumbre en visión por computador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona métricas de cobertura conformal (por ejemplo, Hisar-3 alcanza el objetivo de 0,95 en 14 de 15 combinaciones método-backbone; Pavia University no lo alcanza en ninguna de las 15, con desviaciones de hasta 0,05), pero no se incluyen tablas numéricas de benchmarks estándar como MMLU, HumanEval o GSM8K, que además no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de modelos de clasificación sobre parches de 9×9 píxeles, la huella de inferencia es pequeña en comparación con modelos generativos, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible. El entrenamiento se realizó en Kaggle (TensorFlow 2.21.0, Keras 3.13.2), lo que sugiere GPUs de consumo o de gama media de Kaggle, sin especificar modelo.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de entrada (9×9) y las arquitecturas empleadas, aunque no se confirma en la información disponible.
- Opciones de despliegue: carga directa con `tf.keras.models.load_model` tras descargar los pesos con `huggingface_hub`. GFNet y ViT-UNet requieren construir capas personalizadas con `build_gfnet` y `build_vit_unet_singlehead` desde el notebook de entrenamiento. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificación de cobertura del suelo con cuantificación de incertidumbre) ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Los modelos están entrenados sobre escenas individuales con partición espacial por bloques y no están pensados para mapeo operativo de otras áreas.
- Las garantías de cobertura conformal asumen intercambiabilidad entre píxeles de calibración y evaluación; bajo la partición espacial esto solo se cumple de forma aproximada. Hisar-3 alcanza el objetivo 0,95 en 14 de 15 combinaciones, pero Pavia University falla en las 15 (hasta 0,05 por debajo), y esto se reporta sin corregir.
- Cada resultado proviene de una única ejecución de entrenamiento; la variación entre ejecuciones puede mover la cobertura de CREDIT hasta 0,035 (caso de Pavia Centre).
- Riesgo de sobreajuste a la escena de entrenamiento y baja generalización a otras zonas geográficas o sensores.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el uso operativo en producción no está respaldado por la documentación del autor.
- El repositorio pesa 72,4 GB, lo que implica requisitos de almacenamiento y descarga considerables si se quiere el conjunto completo de artefactos.
- No se documentan sesgos específicos ni riesgos de alucinación, al no ser un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/DaneshSelwal/Classification-Uncertainty-Quantification
- Repositorio GitHub: https://github.com/DaneshSelwal/Classification_Uncertainty_Quantification_Analysis
- Sitio web del proyecto: https://daneshselwal.github.io/Classification_Uncertainty_Quantification_Analysis/
- Variación entre ejecuciones: https://daneshselwal.github.io/Classification_Uncertainty_Quantification_Analysis/reproducibility/#run-to-run-variation
- Citación (CITATION.cff): https://github.com/DaneshSelwal/Classification_Uncertainty_Quantification_Analysis/blob/main/CITATION.cff
