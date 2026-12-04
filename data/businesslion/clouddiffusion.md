# businesslion/clouddiffusion

## Resumen

CloudDiffusion es un modelo de difusion para completar escenas LiDAR en el dominio de la nube de puntos, presentado en la IEEE International Conference on Systems, Man, and Cybernetics (SMC) 2026. Lo desarrolla un equipo academico (Chidera Agbasiere, Mikhail Sannikov, Faith Ogunwoye, Erik Shaikhiev, Alex Kozinov, Ilya Mikhalchuk, Iana Zhura y Dzmitry Tsetserukou) y resuelve el problema de reconstruir escenas 3D completas a partir de escaneos LiDAR parciales, tipico en conduccion autonoma cuando la oclusion y la baja densidad dejan huecos en la nube de puntos.

El sistema tiene tres componentes independientes: un VAE gaussiano multi-token (7,1 M de parametros) que comprime la escena en 32 tokens latentes de 32 dimensiones, un pipeline de refinamiento de ground truth basado en ICP con anclas, y un teacher de difusion de un solo paso (encoder Sonata/PTv3 congelado de 108 M de parametros mas un denoiser de 8,9 M) que completa la escena en un unico paso x0 en espacio de coordenadas.

La relevancia principal del trabajo es empirica: demuestra que, a esta escala, la calidad de los datos de entrenamiento domina sobre el diseno arquitectonico. El refinamiento del ground truth reduce el Chamfer cuadratico de 0,396 m2 a 0,024 m2 (unas 16 veces) sin cambiar el modelo, y el teacher de un paso alcanza 209 ms/frame en una RTX 4090, entre 23 y 98 veces menos latencia que las lineas base de difusion iterativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Teacher de difusion de un solo paso: encoder congelado Sonata/Point Transformer V3 (108 M) mas denoiser de 8,9 M; VAE gaussiano multi-token con encoder PointNet, pooler de cross-attention de 32 queries y decoder transformer de 5 bloques |
| Parametros totales | Teacher: aproximadamente 117 M (108 M encoder congelado + 8,9 M denoiser); VAE: 7,1 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo 3D, no procesa texto) |
| Tipos de cuantizacion | No disponible; los checkpoints se distribuyen en precision completa (`.pth`) |
| Idiomas soportados | No disponible (modelo de nube de puntos, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`.pth`) |

## Arquitectura y entrenamiento

El teacher de difusion combina un encoder Sonata/PTv3 congelado (108 M de parametros, cargado desde la release upstream de Sonata) con un denoiser entrenado de 8,9 M de parametros. La inferencia realiza una prediccion x0 de un solo paso en espacio de coordenadas (no en el latente del VAE), partiendo de un scaffold con ruido en t = 200 de un schedule coseno de 1.000 pasos. Se entrena sobre las secuencias 00-07 y 09-10 de SemanticKITTI y se valida en la 08.

El VAE multi-token usa un encoder PointNet y un pooler de cross-attention de 32 queries que produce 32 tokens latentes gaussianos de 32 dimensiones (1.024 dimensiones en total); un decoder transformer con 5 bloques de cross-attention y 8.000 point queries aprendidas reconstruye la escena. Alcanza un Chamfer cuadratico de 0,120 ± 0,026 m2 en 50 frames de validacion de la secuencia 08, sin los fallos de global-pooling ni de colapso de codebook de autoencoders previos de nubes de puntos.

El pipeline de ground truth con ICP y anclas coloca escaneos vecinos por pose, los agrega en una ventana temporal deslizante, los alinea por ICP contra una referencia rodante y recorta; los desplazamientos ICP implausibles se rechazan en favor de la colocacion por pose. Reconstruir las referencias asi sobre 23.201 frames de entrenamiento reduce el Chamfer cuadratico del teacher de un paso en la secuencia 08 (4.071 frames, submuestreo de 20.000 puntos) de 0,396 ± 0,090 m2 (acumulacion estandar por pose, v1) a 0,024 ± 0,005 m2 (v2). El entrenamiento completo cabe en una RTX 4090 (24 GB) en unas 10 horas para 30 epocas.

## Capacidades

- Completado de escenas LiDAR 3D: reconstruye la geometria completa de una escena a partir de un escaneo parcial.
- Reconstruccion y compresion de nubes de puntos mediante el VAE multi-token (32 tokens de 32 dimensiones, 8.000 puntos de salida).
- Generacion de nubes de puntos en espacio de coordenadas con difusion de un solo paso (prediccion x0 en t = 200).
- Procesamiento de nubes de puntos a escala de escena de conduccion autonoma (submuestreo tipico de 20.000 puntos).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- Sin capacidades multilingues (no procesa texto).
- Sin modo thinking, vision 2D ni audio.

## Casos de uso

- Completado de escenas para percepcion en conduccion autonoma: el teacher reconstruye regiones ocluidas o de baja densidad de un escaneo LiDAR en un solo paso de 209 ms, adecuado para pipelines de percepcion con requisitos de tiempo real en vehiculo.
- Preprocesado de datasets LiDAR: el pipeline de ICP con anclas genera ground truth denso y consistente a partir de escaneos crudos, util para construir datasets de entrenamiento de mayor calidad para otros modelos de percepcion.
- Aumento de datos para deteccion 3D: las escenas completadas pueden servir como datos sinteticos realistas para entrenar detectores y segmentadores 3D cuando la anotacion manual es costosa.
- Compresion de nubes de puntos para transmision: el VAE reduce una escena a 32 tokens de 32 dimensiones (1.024 valores) con un Chamfer de 0,120 m2, aplicable a la transmision eficiente de mapas 3D entre vehiculo e infraestructura.
- Validacion de pipelines de SLAM y odometria: las referencias refinadas por ICP proporcionan un ground truth geometrico contra el que medir el error de sistemas de localizacion y mapeo.
- Investigacion en difusion sobre dominios no visuales: el modelo sirve como banco de pruebas reproducible (checkpoints, scripts y ground truth publicados) para estudiar difusion de un paso en espacio de coordenadas frente a difusion iterativa en latente.

## Benchmarks y rendimiento

| Metrica | CloudDiffusion | LiDiff | ScoreLiDAR |
|---|---|---|---|
| Chamfer cuadratico, teacher v2 GT (seq. 08) | 0,024 ± 0,005 m2 | No disponible | No disponible |
| Chamfer cuadratico, teacher v1 GT (seq. 08) | 0,396 ± 0,090 m2 | No disponible | No disponible |
| Chamfer cuadratico, VAE (50 frames seq. 08) | 0,120 ± 0,026 m2 | No aplica | No aplica |
| Latencia por frame (RTX 4090) | 209 ms | 20,6 s | 4,7 s |
| Parametros del teacher | 117 M (108 M congelados + 8,9 M entrenables) | No disponible | No disponible |

Nota: los valores v2 GT no son comparables en unidades con las lineas base publicadas evaluadas sobre el ground truth estandar de SemanticKITTI, porque las referencias refinadas son mas densas y compactas (ver Tabla III del paper).

## Requisitos de hardware

- VRAM estimada para inferencia: los checkpoints del teacher ocupan 542 MB y el VAE 85 MB; con el encoder Sonata/PTv3 de 108 M de parametros, la inferencia completa cabe holgadamente en 24 GB e incluso en GPUs de 8-12 GB.
- GPU recomendadas: RTX 4090 (medida de referencia del paper, 209 ms/frame); A100 y H100 validas por capacidad, sin datos de latencia publicados.
- Cabe en GPU de consumo: si, una RTX 4090 (24 GB) basta tanto para entrenamiento (unas 10 horas, 30 epocas) como para inferencia.
- Opciones de despliegue: PyTorch nativo cargando los state dicts con el constructor del teacher y `PointCloudVAE` del repositorio de codigo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este dominio).
- Latencia y throughput: 209 ms/frame en una RTX 4090 para el teacher de un paso; el VAE reporta 1,6 ms/frame.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Latencia (RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CloudDiffusion | 117 M teacher / 7,1 M VAE | Difusion de un paso en espacio de coordenadas | 209 ms/frame | MIT | Checkpoints y codigo publicos |
| LiDiff | No disponible | Difusion iterativa | 20,6 s/frame | No disponible | No disponible en la informacion |
| ScoreLiDAR | No disponible | Difusion iterativa | 4,7 s/frame | No disponible | No disponible en la informacion |

Los datos de LiDiff y ScoreLiDAR corresponden a la re-medicion realizada por los autores en la misma GPU; no se dispone de sus especificaciones completas ni de sus resultados de Chamfer en la informacion proporcionada.

## Limitaciones y advertencias

- Los numeros v2 GT no son directamente comparables con las lineas base publicadas sobre el ground truth estandar de SemanticKITTI, por la mayor densidad y compacidad de las referencias refinadas.
- El modelo esta entrenado exclusivamente con SemanticKITTI (secuencias 00-07 y 09-10); su generalizacion a otros sensores, ciudades o configuraciones LiDAR no esta documentada.
- El VAE requiere la normalizacion por muestra del entrenamiento (centrado en media y reescalado isotropico a [-1, 1]) y su inversion para reproducir el Chamfer de 0,120 m2; los defaults del constructor difieren y no cargan el checkpoint.
- Los checkpoints legacy (`teacher_v2gt_ft`, `student_v1gt`, `student_v2gt`) no se usan en el paper y no deben emplearse como referencia de resultados.
- Riesgo de alucinacion geometrica: como modelo generativo, puede producir geometria plausible pero inexistente en zonas sin evidencia en el escaneo de entrada.
- Sesgos derivados del dataset: las escenas de SemanticKITTI provienen de entornos de conduccion alemanes, con la distribucion de clases y geometrias que ello implica.
- Licencia MIT: permite uso comercial, pero el paper no documenta evaluacion en produccion ni garantias de robustez fuera del conjunto de validacion.
- Sin soporte documentado de cuantizacion ni de formatos de despliegue ligeros; la integracion requiere PyTorch y el codigo del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/businesslion/clouddiffusion
- arXiv (v3, version aceptada): https://arxiv.org/abs/2606.16048
- IEEE Xplore (doi:10.1109/SMC63593.2026.11788196): https://doi.org/10.1109/SMC63593.2026.11788196
- Codigo y pipeline de ground truth: https://github.com/A-C-Simon/sonata_ws
- Copia de desarrollo del codigo: https://github.com/msannikov03/sonata_ws
