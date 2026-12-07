# DaneshSelwal/Classification-Uncertainty-Quantification

## Resumen

Repositorio de artefactos de investigación publicado por DaneshSelwal que contiene los pesos entrenados y las salidas completas del proyecto Classification Uncertainty Quantification, orientado a la clasificación de cobertura terrestre (land cover) sobre imágenes de teledetección hiperespectral y multiespectral. No se trata de un modelo único, sino de una colección de modelos organizados por dataset, con tres backbones distintos (una CNN estilo AlexNet, GFNet y ViT-UNet) entrenados para clasificación pixel a pixel sobre parches de 9×9 píxeles.

El interés del repositorio reside en que combina los backbones con técnicas de cuantificación de incertidumbre: predicción conformal en varias variantes (split, RAPS, class-conditional, clustered, RC3P, SACP, Multi-CP), deep ensembles credales (CreDE, CREDIT) y un modelo de difusión (DAPM). El estudio principal se realiza sobre el dataset Hisar-3, y cada dataset sigue el mismo pipeline de 12 etapas con una partición espacial por bloques libre de fuga de información.

Es relevante para investigadores que necesiten reproducir o comparar métodos de incertidumbre en clasificación de imágenes remotas, no para despliegues operativos. El repositorio ocupa 11,9 GB e incluye pesos, informes Excel, logs de ejecución y notebooks ejecutados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres backbones: CNN estilo AlexNet, GFNet, ViT-UNet |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de parches 9×9 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en .keras / .h5 / .npy / .npz) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | .keras, .h5, .npy, .npz |

## Arquitectura y entrenamiento

Los modelos se entrenan para clasificación pixel a pixel de cobertura terrestre sobre parches de 9×9 píxeles. Se emplean tres backbones: una CNN de estilo AlexNet, GFNet (red con procesamiento en dominio de frecuencia) y ViT-UNet (transformer con estructura U-Net). GFNet y ViT-UNet requieren capas personalizadas que deben construirse con las funciones `build_gfnet` y `build_vit_unet_singlehead` del notebook de entrenamiento.

Sobre estos backbones se aplican métodos de cuantificación de incertidumbre: predicción conformal en siete variantes (split, RAPS, class-conditional, clustered, RC3P, SACP, Multi-CP), deep ensembles credales (CreDE, CREDIT) y un modelo de difusión (DAPM). Todos los datasets comparten un pipeline de 12 etapas y una partición espacial por bloques sin fuga. El entorno de ejecución es Python 3.13, TensorFlow 2.21.0, Keras 3.13.2 y NumPy 2.1.3 sobre Kaggle. No se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de cobertura terrestre pixel a pixel sobre imágenes hiperespectrales y multiespectrales.
- Cuantificación de incertidumbre mediante predicción conformal en múltiples variantes.
- Estimación de incertidumbre con deep ensembles credales (CreDE, CREDIT).
- Modelado generativo de incertidumbre mediante difusión (DAPM).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (modelo de visión).
- Capacidades especiales: partición espacial por bloques, informes de cobertura conformal, manifiestos SHA-256 de integridad.

## Casos de uso

- Reproducción de experimentos de incertidumbre: cargar los pesos con `hf_hub_download` y `tf.keras.models.load_model` para replicar los resultados de los notebooks ejecutados incluidos en el repositorio.
- Comparación de métodos conformales: evaluar las siete variantes (split, RAPS, class-conditional, clustered, RC3P, SACP, Multi-CP) sobre los mismos backbones y la misma partición espacial, aislando el efecto del método.
- Benchmarking de deep ensembles credales: usar CreDE y CREDIT como referencia frente a nuevas propuestas de cuantificación de incertidumbre en clasificación remota.
- Estudio de calibración bajo dependencia espacial: analizar el déficit de cobertura conformal reportado cuando se usa partición espacial por bloques en lugar de partición aleatoria.
- Docencia e investigación en teledetección: emplear los notebooks ejecutados con todas sus salidas como material didáctico sobre pipelines de 12 etapas y evaluación de incertidumbre.
- Auditoría de integridad de resultados: verificar los ficheros de resultados mediante los manifiestos SHA-256 (`MANIFEST.json`, `MODELS_MANIFEST.json`) para validar reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las tablas y figuras del repositorio de GitHub y a los informes Excel incluidos en Hugging Face, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; los entrenamientos se ejecutaron en Kaggle (entorno con GPU no especificada).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga nativa con TensorFlow/Keras (`tf.keras.models.load_model`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.
- Almacenamiento: el repositorio completo ocupa 11,9 GB.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (cuantificación de incertidumbre en clasificación de teledetección) con parámetros, contexto o licencia verificables.

## Limitaciones y advertencias

- Los modelos están entrenados sobre escenas individuales con partición espacial por bloques y no están pensados para cartografía operativa de otras áreas.
- Las garantías de cobertura conformal asumen píxeles de calibración y evaluación intercambiables; bajo la partición espacial algunas escenas muestran un déficit pequeño de cobertura, que se reporta pero no se corrige.
- No es un modelo de lenguaje: no procesa texto ni soporta tool calling, agentes o capacidades multilingües.
- Los pesos de versiones anteriores (v1, pre-corrección) están en repositorios por dataset bajo la etiqueta `v1-archive`; debe usarse este repositorio para la v2.0.
- GFNet y ViT-UNet requieren capas personalizadas; la carga directa puede fallar si no se reconstruyen con las funciones del notebook de entrenamiento.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero la finalidad declarada es investigación y benchmarking.

## Enlaces

- Hugging Face: https://huggingface.co/DaneshSelwal/Classification-Uncertainty-Quantification
- Repositorio GitHub: https://github.com/DaneshSelwal/Classification_Uncertainty_Quantification_Analysis
- Sitio web del proyecto: https://daneshselwal.github.io/Classification_Uncertainty_Quantification_Analysis/
- Citación (CITATION.cff): https://github.com/DaneshSelwal/Classification_Uncertainty_Quantification_Analysis/blob/main/CITATION.cff
