# Alex-rohega/Temi-anomaly-detection

## Resumen

Temi-anomaly-detection es un conjunto de checkpoints de PyTorch entrenados para la deteccion no supervisada de anomalias visuales en superficies de suelo de interior (baldosas) capturadas por un robot movil Temi equipado con una tableta Samsung Galaxy Tab A9+. No es un modelo de lenguaje: es un sistema de vision por computador compuesto por dos arquitecturas de autoencoder, un autoencoder convolucional (Conv-AE) y un f-AnoGAN, publicados por el desarrollador Alex-rohega junto con su dataset y el codigo de reproducibilidad.

El modelo resuelve un problema clasico de inspeccion automatica: detectar manchas, grietas, objetos o irregularidades en el suelo sin disponer de ejemplos etiquetados de anomalia durante el entrenamiento. El pipeline fragmenta cada fotograma RGB de 1920x1080 en 60 parches solapados de 256x256 y clasifica cada uno como normal o anomalo, agregando despues la decision a nivel de imagen.

Es relevante para desarrolladores de robotica de servicio e inspeccion industrial porque ofrece una linea base reproducible (semilla fija 42) con metricas detalladas sobre un conjunto de test retenido de 624 imagenes y con latencias medidas en una GPU de consumo (RTX 3060). La licencia CC-BY-4.0 permite uso comercial con atribucion. El repositorio pesa aproximadamente 0,2 GB y no incluye pesos en formato GGUF ni cuantizaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conv-AE (autoencoder convolucional, 5 capas conv + 5 de upsampling) y f-AnoGAN (WGAN-GP con encoder izif) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de 256x256 por parche, 60 parches por fotograma de 1920x1080) |
| Tipos de cuantizacion | no disponible (checkpoints .pt en precision de entrenamiento) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (.pt): `conv_ae/seed_42/best_conv_ae.pt` y `f_anogan/seed_42/best_f_anogan.pt` |

## Arquitectura y entrenamiento

El primer checkpoint es un autoencoder convolucional con cinco capas de convolucion en el encoder y cinco capas de upsampling en el decoder, con una dimension latente de 256. Se entrena de forma no supervisada solo con imagenes normales, minimizando una combinacion de perdida SSIM y L1 sobre la reconstruccion; la puntuacion de anomalia deriva del error de reconstruccion por parche. El mejor checkpoint corresponde a la epoca 35 y el umbral de validacion a nivel de imagen es tau_img* = 0,2310.

El segundo checkpoint es un f-AnoGAN que combina un WGAN-GP (entrenado 100 epocas) con un encoder rapido de tipo izif (25 epocas adicionales) y una dimension latente de 128. La deteccion se hace en el espacio latente: el encoder proyecta la imagen a z y el generador la reconstruye, midiendo la discrepancia. El umbral de validacion es tau_img* = 0,4590 para el criterio p99 y tau_izif* = 0,4120 para el criterio izif. Ambos modelos se entrenaron con semilla fija 42 para garantizar reproducibilidad, y el autor publica el codigo de definicion de modelos y evaluacion en GitHub.

## Capacidades

- Deteccion no supervisada de anomalias de superficie en imagenes RGB: clasifica parches de 256x256 como normales o anomalos sin necesidad de ejemplos etiquetados de defecto.
- Clasificacion a nivel de imagen agregando 60 parches solapados por fotograma de 1920x1080.
- Localizacion implicita de la anomalia mediante mapas de error de reconstruccion por parche.
- Dos modos de inferencia: reconstruccion (Conv-AE) y espacio latente (f-AnoGAN con encoder izif).
- Capacidad de operar sobre flujo de camara de un robot Temi con tableta Android, pensado para inspeccion en movimiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni texto: es exclusivamente un modelo de vision.
- No dispone de modo thinking, vision multimodal general, audio ni capacidades multilingues.

## Casos de uso

- Inspeccion de suelos en robotica de servicio: el robot Temi recorre pasillos y el modelo clasifica cada fotograma en busca de manchas, residuos o baldosas danadas, usando el Conv-AE por su AUROC de 0,9934 y su latencia de 44 ms por fotograma en RTX 3060.
- Control de calidad en limpieza automatizada: integrado en el bucle de navegacion, permite marcar zonas que requieren repaso sin etiquetar manualmente cada tipo de suciedad, gracias al entrenamiento solo con imagenes normales.
- Deteccion de defectos en superficies industriales: la misma arquitectura de autoencoder convolucional se puede reentrenar con imagenes de baldosas, paneles o laminas para inspeccion de fabricacion, reutilizando el codigo de `models.py`.
- Monitorizacion de estado de instalaciones: despliegue sobre flujos de camara fija para detectar aparicion de objetos extranos o deterioro progresivo, con el umbral de validacion tau_img* ya calibrado.
- Generacion de alertas en tiempo real: con 22,72 fps en RTX 3060, el Conv-AE puede procesar video en directo y disparar alertas cuando la puntuacion de anomalia supera el umbral p99.
- Investigacion en deteccion de anomalias: linea base reproducible (semilla 42, dataset publico, metricas AUROC/AUPRC/F1) para comparar nuevas tecnicas de autoencoder o GAN contra estos checkpoints.
- Prototipado rapido en robotica educativa: el repositorio de 0,2 GB y la dependencia solo de PyTorch permiten ejecutar el modelo en un portatil con GPU de consumo para validar pipelines de inspeccion antes de desplegar.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test retenido (N = 624; 149 normales, 475 anomalas), segun la model card:

| Modelo | AUROC imagen | AUPRC imagen | F1 imagen | Precision | Recall | Especificidad | Latencia GPU (60 parches, RTX 3060) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Conv-AE (p99) | 0,9934 | 0,9976 | 0,9874 | 0,9833 | 0,9916 | 0,9463 | 44,01 ms (22,72 fps) |
| f-AnoGAN (p99) | 0,9780 | 0,9935 | 0,9487 | 0,9631 | 0,9347 | 0,8859 | 46,13 ms (21,68 fps) |
| f-AnoGAN (izif) | 0,9014 | 0,9613 | 0,9244 | 0,9353 | 0,9137 | 0,7987 | no disponible |

No se han publicado comparaciones con otros modelos de deteccion de anomalias en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamano del repositorio (0,2 GB) y la naturaleza de los autoencoders, es previsible que quepa en GPUs de consumo con 4-8 GB, aunque el dato no esta confirmado.
- GPU recomendadas: RTX 3060 (medida por el autor, 44-46 ms por fotograma de 60 parches). GPUs superiores como RTX 4090, A100 o H100 reducirian la latencia, pero no hay mediciones publicadas.
- Cabe en GPU de consumo: si, segun la medicion del autor en RTX 3060; no se especifican requisitos minimos.
- Opciones de despliegue: PyTorch nativo (los checkpoints son .pt); no se mencionan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama, que ademas no aplican a este tipo de modelo.
- Latencia y throughput: 44,01 ms (22,72 fps) para Conv-AE y 46,13 ms (21,68 fps) para f-AnoGAN, procesando 60 parches por fotograma en RTX 3060.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de deteccion de anomalias (por ejemplo, PatchCore, PaDiM o variantes de autoencoder), ni datos de parametros de esos sistemas que permitan una tabla rigurosa.

## Limitaciones y advertencias

- Entrenado exclusivamente con suelos de baldosas de interior capturados por un Temi con tableta Galaxy Tab A9+; el rendimiento puede degradarse con otras camaras, iluminacion o tipos de superficie.
- El conjunto de test es pequeno (624 imagenes, 475 anomalas) y de un unico dominio, por lo que las metricas altas no garantizan generalizacion.
- Riesgo de falsos positivos por cambios de iluminacion, sombras o reflexiones en superficies brillantes, no cuantificado en la model card.
- Los umbrales (tau_img* = 0,2310 para Conv-AE; 0,4590 y 0,4120 para f-AnoGAN) estan calibrados sobre el conjunto de validacion del autor y deben reajustarse en cada despliegue.
- No se documentan sesgos demograficos ni de otro tipo porque el modelo no procesa personas ni texto, pero si puede heredar sesgos del dataset de captura.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; no hay clausulas de uso responsable adicionales documentadas.
- No se publican parametros totales, requisitos minimos de VRAM ni formatos alternativos de pesos, lo que complica la planificacion de despliegue en produccion.
- El autor no ha publicado resultados de benchmarks frente a alternativas, por lo que la comparacion con el estado del arte queda pendiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alex-rohega/Temi-anomaly-detection
- Dataset: https://huggingface.co/datasets/Alex-rohega/Temi-anomaly-detection
- Codigo y artefactos de reproducibilidad: https://github.com/alex-rohega/temi_anomaly_detection
