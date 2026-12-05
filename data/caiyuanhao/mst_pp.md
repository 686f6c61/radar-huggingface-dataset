# CaiYuanhao/MST_pp

## Resumen

MST++ (Multi-stage Spectral-wise Transformer) es un modelo de visión por computador especializado en la reconstrucción de imágenes hiperespectrales a partir de entradas RGB. Lo desarrollan Yuanhao Cai, Jing Lin, Zudi Lin, Haoqian Wang, Yulun Zhang, Hanspeter Pfister, Radu Timofte y Luc Van Gool, y se presentó en los talleres de CVPR 2022, donde ganó el primer puesto del reto NTIRE 2022 de reconstrucción espectral desde RGB. El problema que resuelve es la "superresolución espectral": recuperar decenas de bandas espectrales (por ejemplo, 31 canales entre 400 y 700 nm) a partir de solo tres canales de color, algo útil en teledetección, agricultura de precisión, análisis de materiales o imagen médica.

Arquitectura transformer con atención entre canales espectrales (spectral-wise attention), organizada en una estructura en U y en cascada de etapas que refinan progresivamente la reconstrucción. El repositorio aloja los pesos preentrenados de MST++ y de diez métodos de comparación de la toolbox oficial, en formato PyTorch (`.pth`), con un tamaño total de 0,9 GB. La licencia es Apache 2.0. No es un modelo de lenguaje: no genera texto ni soporta tool calling, sino que es un modelo de restauración de imagen que produce un cubo hiperespectral de salida.

Es relevante ahora porque los pesos y la demo online están publicados de forma abierta, lo que permite reproducir el estado del arte del reto NTIRE 2022 y comparar contra métodos como HDNet, Restormer, MPRNet o HINet con el mismo pipeline de inferencia. Además, MST++ fue primer finalista en el reto NTIRE 2024 de mejora de imagen en condiciones de baja luminosidad junto con Retinexformer.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multi-stage Spectral-wise Transformer (MST++), estructura en U con atención entre canales espectrales y cascada de etapas |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen RGB) |
| Tipos de cuantización | no disponible (pesos PyTorch en precisión de entrenamiento) |
| Idiomas soportados | en (la model card declara inglés; el modelo no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch), con `config.json` asociado |

## Arquitectura y entrenamiento

MST++ es un transformer diseñado específicamente para reconstrucción espectral. En lugar de aplicar autoatención sobre tokens espaciales, aplica atención a lo largo de la dimensión de canales espectrales, lo que captura las correlaciones entre bandas y reduce el coste computacional frente a la atención espacial. La red se organiza como una U-Net de transformadores espectrales de una sola etapa que extraen características a múltiples resoluciones; varias de estas etapas se concatenan en cascada para refinar iterativamente la imagen hiperespectral reconstruida. El repositorio incluye además los checkpoints de MST-L y de diez métodos de comparación (HDNet, Restormer, MPRNet, HINet, MIRNet, AWAN, HRNet, HSCNN+, EDSR) para reproducir los experimentos del paper.

No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a este tipo de modelo). El entrenamiento se realizó sobre los conjuntos de datos habituales del reto NTIRE 2022 de reconstrucción espectral (ARAD_1K y datos sintéticos asociados), según se desprende de los ejemplos visuales publicados. La innovación principal es la atención espectral y el esquema multi-etapa en cascada, que permiten reconstruir 31 bandas a partir de 3 canales RGB con un coste menor que los transformers de atención espacial completa.

## Capacidades

- Reconstrucción de imágenes hiperespectrales (RGB a HSI) con salida de múltiples bandas espectrales.
- Superresolución espectral: recuperación de información fuera del espectro visible capturado por cámaras RGB convencionales.
- Restauración de imagen en el dominio espectral (reducción de artefactos y mejora de fidelidad cromática).
- Inferencia por lotes sobre imágenes RGB de entrada mediante scripts de PyTorch.
- Comparación integrada con diez métodos de referencia del estado del arte en el mismo repositorio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras modalidades fuera de la reconstrucción espectral.
- Demo online disponible en Hugging Face Spaces para probar la conversión RGB a HSI.

## Casos de uso

- Teledetección y observación de la Tierra: reconstruir cubos hiperespectrales a partir de imágenes de satélite RGB para clasificación de cultivos, detección de estrés hídrico o análisis de suelos, aprovechando la capacidad del modelo de inferir bandas no capturadas por sensores de tres canales.
- Agricultura de precisión: estimar índices de vegetación (NDVI y similares) a partir de imágenes de drones RGB, usando las bandas reconstruidas en el infrarrojo cercano para monitorizar la salud del cultivo.
- Inspección industrial y control de calidad: detectar defectos o contaminantes en superficies que solo se manifiestan en bandas espectrales concretas, empleando el modelo como paso previo a un clasificador espectral.
- Análisis de materiales y reciclaje: separar plásticos o materiales por su firma espectral reconstruida a partir de cámaras RGB de bajo coste, reduciendo la dependencia de sensores hiperespectrales caros.
- Imagen médica y biológica: reconstruir información espectral en muestras histológicas o dermatológicas capturadas con cámaras convencionales, como apoyo a tareas de segmentación y diagnóstico asistido.
- Investigación y reproducción de benchmarks: usar los checkpoints de MST++ y de los diez métodos de comparación para reproducir los resultados del reto NTIRE 2022 y evaluar nuevas arquitecturas sobre el mismo pipeline de inferencia.
- Docencia y divulgación: la demo de Hugging Face Spaces permite ilustrar de forma interactiva la conversión de una imagen RGB en un cubo hiperespectral sin necesidad de infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño de la imagen de entrada y del número de bandas de salida.
- GPU recomendadas: los scripts oficiales requieren una GPU NVIDIA con CUDA y una instalación compatible de PyTorch; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el modelo es comparativamente pequeño frente a LLM, por lo que es plausible que quepa en GPUs de consumo, pero no se aporta cifra.
- Opciones de despliegue: scripts de inferencia en PyTorch del repositorio oficial, descarga de pesos mediante `huggingface_hub`, y demo alojada en Hugging Face Spaces.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| MST++ | Transformer multi-etapa con atención espectral | Reconstrucción RGB a HSI | Apache 2.0 | Pesos en este repo y código en GitHub |
| MST-L | Transformer con atención espectral (una etapa) | Reconstrucción RGB a HSI | Apache 2.0 | Checkpoint `mst.pth` en este repo |
| HDNet | Red híbrida (CNN + atención) | Reconstrucción RGB a HSI | Apache 2.0 | Checkpoint `hdnet.pth` en este repo |
| Restormer | Transformer para restauración de imagen | Reconstrucción RGB a HSI | Apache 2.0 | Checkpoint `restormer.pth` en este repo |

La comparación de parámetros, contexto y rendimiento numérico entre estos modelos no está disponible en la información proporcionada; los cuatro se distribuyen conjuntamente en este repositorio para su evaluación comparativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes; cualquier uso en ese sentido es inadecuado.
- Riesgo de alucinación espectral: las bandas reconstruidas son estimaciones inferidas, no medidas reales; pueden no ser fiables para aplicaciones científicas que exijan precisión radiométrica.
- Dependencia del dominio de entrenamiento: el rendimiento puede degradarse en escenas, iluminantes o sensores distintos de los usados en el reto NTIRE 2022.
- Limitación de idioma: la model card declara únicamente inglés, aunque el modelo no procesa texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento y de los métodos de comparación incluidos.
- Requisitos de entorno: la inferencia oficial exige GPU NVIDIA con CUDA y PyTorch compatible; no se documenta soporte para CPU ni para otros aceleradores.
- Sesgos: no se documentan sesgos específicos, pero al ser un modelo de visión entrenado en datasets acotados puede heredar los sesgos de composición de dichos datasets.
- Caveat de producción: no se han publicado métricas de latencia, throughput ni robustez fuera de distribución, por lo que se recomienda validación propia antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaiYuanhao/MST_pp
- Paper (arXiv): https://arxiv.org/abs/2204.07908
- Código en GitHub: https://github.com/caiyuanhao1998/MST-plus-plus
- Demo RGB a HSI: https://huggingface.co/spaces/CaiYuanhao/MST-plus-plus
- Demo de reconstrucción SCI: https://huggingface.co/spaces/CaiYuanhao/MST
- Reto NTIRE 2022: https://codalab.lisn.upsaclay.fr/competitions/721#learn_the_details
- Resultados NTIRE 2024: https://codalab.lisn.upsaclay.fr/competitions/17640#results
- Pesos de Retinexformer (NTIRE 2024): https://huggingface.co/CaiYuanhao/Retinexformer
- Artículo de interpretación en Zhihu: https://zhuanlan.zhihu.com/p/501101943
