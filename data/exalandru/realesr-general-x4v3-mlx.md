# exalandru/RealESR-general-x4v3-MLX

## Resumen

RealESR-general-x4v3-MLX es una conversion a formato MLX del checkpoint `realesr-general-x4v3.pth` del modelo Real-ESRGAN, un sistema de superresolucion ciega (blind super-resolution) desarrollado por Xintao Wang y colaboradores. El modelo original se publico en ICCVW 2021 y esta pensado para escalar imagenes y fotogramas de video reales por un factor de 4x, corrigiendo degradaciones complejas (ruido, desenfoque, compresion JPEG) sin conocer de antemano el tipo de degradacion. Esta version concreta la mantiene el usuario exalandru y no es un lanzamiento oficial de los autores originales.

La relevancia de esta ficha es acotada: se trata de una reempaquetado tecnico de un modelo pequeno (1,2 millones de parametros) para que funcione sobre Apple Silicon mediante la libreria MLX. No hay reentrenamiento, ajuste fino ni fusion de pesos; unicamente se ha convertido el state dict de PyTorch (float32) a safetensors en float16, se han transpuesto las convoluciones al layout de MLX y se ha generado un manifiesto de integridad. El repositorio pesa apenas 2,4 MB y esta pensado para ser consumido por las aplicaciones de la suite Quantum (concretamente Quantum Video Upscaler).

Arquitectonicamente es una SRVGGNetCompact con 32 convoluciones, 64 canales de caracteristicas y activacion PReLU. No es un transformer ni un modelo de lenguaje: no procesa texto, no tiene ventana de contexto y no soporta tool calling. Su unico cometido es la transformacion imagen-a-imagen (image-to-image) con factor de escala 4. Esta ficha debe leerse, por tanto, con las limitaciones propias de un modelo de vision compacto y no como la de un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SRVGGNetCompact (32 convoluciones, 64 features, PReLU) |
| Parametros totales | 1,2 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en float16 sin cuantizar |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | BSD 3-Clause (Copyright (c) 2021 Xintao Wang) |
| Formato de pesos | safetensors (float16, layout MLX `[out, kH, kW, in]`, 101 tensores) |
| Factor de escala | 4x |
| Tamano del repositorio | 2,4 MB (modelo) / 0,0 GB reportado por el Hub |
| Memoria unificada recomendada | 4 GB (pico medido ~1,4 GB para salida 1024x1024) |
| Libreria | mlx |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

El modelo es una SRVGGNetCompact, una variante compacta de las redes VGG-style empleadas en superresolucion. Consta de 32 capas convolucionales con 64 canales de caracteristicas y activaciones PReLU, sumando 1,2 millones de parametros. Esta disenada para ser extremadamente ligera en comparacion con arquitecturas tipo ESRGAN basadas en GAN con discriminador, lo que permite inferencia rapida incluso en hardware modesto. El checkpoint `realesr-general-x4v3` esta entrenado con datos sinteticos de degradacion (pure synthetic data), siguiendo el planteamiento del paper Real-ESRGAN, para generalizar a imagenes del mundo real sin conocer el tipo de degradacion de entrada.

No se dispone de informacion sobre el numero de tokens (no aplica, es vision), la composicion exacta del dataset de entrenamiento ni si se empleo RLHF o DPO (tecnicas no aplicables a este tipo de modelo). La innovacion tecnica del trabajo original es el entrenamiento con un pipeline de degradacion de alto orden que simula ruido, desenfoque y artefactos de compresion de forma realista. La conversion a MLX realizada en este repositorio es determinista: ordena tensores por nombre, mantiene los nombres originales, castea de float32 a float16 y transpone las convoluciones 4D de `[out, in, kH, kW]` (PyTorch) a `[out, kH, kW, in]` (MLX). No hay reentrenamiento, fine-tuning ni merging.

## Capacidades

- Superresolucion de imagenes con factor de escala 4x sobre entradas de hasta 256x256 (segun la validacion publicada) y potencialmente mayores.
- Restauracion de imagenes reales con degradaciones complejas (ruido, desenfoque, compresion) gracias al entrenamiento con datos sinteticos de degradacion.
- Procesamiento de fotogramas de video (el modelo se usa en la etapa "Hone" de Quantum Video Upscaler, combinado con el gemelo de denoising `realesr-general-wdn-x4v3`).
- Inferencia sobre Apple Silicon mediante MLX, con pesos en float16 y layout nativo de la libreria.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision multimodal, audio ni otras capacidades generativas mas alla de la superresolucion.

## Casos de uso

- Restauracion de fotografia antigua o de baja resolucion: el modelo puede escalar 4x una imagen de 256x256 a 1024x1024 corrigiendo ruido y artefactos de compresion, lo que resulta adecuado para digitalizar archivos familiares o material de archivo.
- Mejora de fotogramas de video en pipelines de postproduccion: integrado en Quantum Video Upscaler, se aplica fotograma a fotograma para aumentar la resolucion de material grabado a baja calidad antes de la edicion final.
- Preprocesado para modelos de vision downstream: al aumentar la resolucion y reducir artefactos, mejora la entrada de detectores o clasificadores que rinden peor con imagenes degradadas.
- Restauracion de capturas de pantalla o imagenes comprimidas: util para recuperar legibilidad en material con compresion JPEG agresiva, aunque el modelo no esta especializado en texto.
- Prototipado rapido en Mac: al ejecutarse sobre MLX con solo 1,4 GB de pico de memoria, permite experimentar con superresolucion en un portatil Apple Silicon sin GPU dedicada.
- Upscaling por lotes en aplicaciones de escritorio: el tamano reducido (2,4 MB) y la baja huella de memoria lo hacen adecuado para integrarse en apps de la suite Quantum que procesan imagenes localmente.
- Generacion de assets para juegos o web a partir de texturas de baja resolucion, siempre que el contenido no requiera detalle textual fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta una validacion cualitativa: un recorte de 256x256 se escalo a 1024x1024, la salida era finita y distinta de un redimensionado bicubico. No se publica ninguna evaluacion de calidad (PSNR, SSIM, LPIPS) ni comparacion numerica con otros modelos.

## Requisitos de hardware

- Memoria unificada recomendada: 4 GB; pico medido de aproximadamente 1,4 GB para una salida de 1024x1024.
- GPU recomendadas: cualquier chip Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX. No se ha validado en GPUs NVIDIA o AMD en este repositorio, ya que los pesos estan en layout MLX.
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon; el modelo es de 2,4 MB y la inferencia cabe holgadamente en memoria unificada.
- Opciones de despliegue: libreria MLX y las aplicaciones de la suite Quantum (Quantum Video Upscaler). Para PyTorch debe usarse el checkpoint original `realesr-general-x4v3.pth` de las releases de Real-ESRGAN, no estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RealESR-general-x4v3-MLX (este) | 1,2 M | 4x | SRVGGNetCompact, MLX float16 | BSD 3-Clause | Hugging Face (exalandru) |
| Real-ESRGAN x4plus | no disponible en la informacion | 4x | RRDBNet (GAN) | BSD 3-Clause | GitHub xinntao/Real-ESRGAN |
| RealESR-general-wdn-x4v3 | no disponible en la informacion | 4x | SRVGGNetCompact con denoising | BSD 3-Clause | GitHub xinntao/Real-ESRGAN |
| SwinIR | no disponible en la informacion | 2x/4x/8x | Transformer (Swin) | Apache 2.0 (segun repo original) | GitHub JingyunLiang/SwinIR |

La comparativa se limita a lo que consta en la informacion disponible; no se dispone de datos de rendimiento numerico para establecer diferencias cuantitativas entre estas alternativas.

## Limitaciones y advertencias

- No es un lanzamiento oficial de los autores de Real-ESRGAN; es una conversion de terceros (exalandru) y debe tratarse como tal.
- Los pesos estan en layout MLX y float16; no son directamente utilizables en PyTorch. Para PyTorch debe recurrirse al checkpoint original.
- La validacion publicada es minima (un unico recorte de 256x256) y no incluye metricas de calidad; no hay garantia documentada de fidelidad perceptual en dominios distintos.
- El modelo esta entrenado con datos sinteticos de degradacion; puede producir artefactos o alucinaciones visuales en imagenes muy alejadas de la distribucion de entrenamiento (texto fino, rostros, patrones regulares).
- No procesa texto ni lenguaje: no debe evaluarse con criterios de LLM (contexto, tool calling, multilingue).
- Licencia BSD 3-Clause: permite uso comercial con atribucion y sin endosar al autor original; debe conservarse el aviso de copyright de Xintao Wang y el archivo NOTICE.
- El repositorio reporta 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- No se dispone de informacion sobre sesgos, ya que el modelo no opera sobre texto ni decisiones; el riesgo principal es la amplificacion de artefactos visuales presentes en la entrada.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/RealESR-general-x4v3-MLX
- Repositorio original Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Release del checkpoint original v0.2.5.0: https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.5.0
- Asset original `realesr-general-x4v3.pth`: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth
- Paper Real-ESRGAN (ICCVW 2021): https://arxiv.org/abs/2107.10833
- Libreria MLX: https://github.com/ml-explore/mlx
