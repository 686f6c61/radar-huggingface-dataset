# dronefreak/dehamer-dense-haze

## Resumen

Dehamer es un modelo de restauracion de imagenes para deshazing (eliminacion de neblina) desarrollado originalmente por Guo et al. y publicado en CVPR 2022 bajo el titulo "Image Dehazing Transformer with Transmission-Aware 3D Position Embedding". Este repositorio concreto, `dronefreak/dehamer-dense-haze`, es un espejo no oficial de los pesos oficiales del autor original (Li-Chongyi), con los pesos sin modificar mas un `model.safetensors` listo para cargar con `strict=True`, un `config.json` con procedencia y una evaluacion independiente.

El modelo resuelve la tarea de single image dehazing: dada una imagen con neblina, reconstruye la escena limpia. Su relevancia radica en que combina una rama CNN tipo U-Net con una rama Swin Transformer que incorpora un embedding posicional 3D consciente de la transmision (transmission-aware), derivado del dark channel prior, lo que le permite modelar la densidad de la neblina de forma explicita. Este checkpoint esta entrenado especificamente sobre el dataset Dense-Haze (NTIRE 2019), caracterizado por neblina real y muy densa generada con maquina de niebla.

La arquitectura es un hibrido CNN-Transformer con 132,45 millones de parametros (132.516.044 segun el archivo safetensors), formato image-to-image y licencia MIT. No es un modelo de lenguaje ni tiene ventana de contexto en el sentido textual: opera sobre imagenes con resolucion arbitraria (multiplo de 16 tras padding) y no soporta instrucciones en lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dehamer: CNN U-Net (basada en Noise2Noise U-Net) con rama Swin Transformer y feature modulation module |
| Parametros totales | 132.516.044 (132,45 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada de resolucion arbitraria, lados multiplos de 16) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pt; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT (heredada del repositorio oficial) |
| Formato de pesos | safetensors (`model.safetensors`, 638 tensores) y PyTorch `.pt` original (`PSNR1662_SSIM05602.pt`, state dict de DataParallel) |
| Tarea | single image dehazing (image-to-image) |
| Dataset de entrenamiento | Dense-Haze (NTIRE 2019), imagenes 1-50 |
| Resolucion de test | 1600 x 1200 (imagenes 51-55) |
| Tamano del repo | 1,1 GB |

## Arquitectura y entrenamiento

Dehamer combina una rama CNN y una rama Transformer en paralelo. La imagen con neblina pasa por un encoder CNN (cuyas capas siguen el U-Net de Noise2Noise) y, simultaneamente, por un Swin Transformer cuyos tokens incorporan un embedding posicional 3D consciente de la transmision: ademas de la posicion 2D, cada token recibe una coordenada tipo profundidad derivada del dark channel prior, que correlaciona con la densidad de neblina. En el feature modulation module, las caracteristicas del Transformer a tres escalas predicen una escala y un desplazamiento para las caracteristicas del encoder CNN tras normalizacion por instancia; el decoder CNN usa esas caracteristicas moduladas a traves de sus skip connections para reconstruir la imagen sin neblina. El loader y el codigo de metricas provienen de GridDehazeNet.

El checkpoint esta entrenado sobre las imagenes 1-50 del dataset Dense-Haze (NTIRE 2019), compuesto por pares reales de imagen con neblina y limpia capturados con maquina de niebla. No se documenta en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF/DPO (no aplicables a esta tarea). La innovacion tecnica destacable es el embedding posicional 3D transmission-aware, que introduce informacion fisica de la neblina en la atencion del Transformer.

## Capacidades

- Restauracion de imagenes con neblina densa: elimina neblina y recupera color y contraste en escenas degradadas.
- Procesamiento image-to-image a resolucion arbitraria: la entrada se rellena (padding reflectivo) hasta multiplos de 16 en ambos lados.
- Manejo de neblina real (no sintetica): entrenado sobre pares capturados con maquina de niebla del dataset Dense-Haze.
- Inferencia en CPU: con 132 M de parametros funciona sin GPU (aproximadamente 1 segundo para una imagen SOTS y 10 segundos para 1600 x 1200 en una CPU de escritorio, segun la model card).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Restauracion de imagenes de vigilancia en exteriores: aplicar el modelo a fotogramas capturados por camaras de trafico o seguridad en condiciones de niebla densa para mejorar la visibilidad antes de pasarlos a un detector de objetos o a un operador humano.
- Preprocesado para pipelines de vision por computador: usar la salida deshazeada como entrada a modelos de deteccion, segmentacion o reconocimiento facial que degradan su precision con neblina; el modelo actua como etapa de limpieza previa.
- Postprocesado de imagenes de drones y vehiculos autonomos: mejorar fotogramas aereos o de camaras a bordo en escenarios de niebla real, aprovechando que el checkpoint esta entrenado con neblina densa de maquina, mas proxima a condiciones adversas reales.
- Restauracion fotografica de archivo: recuperar imagenes antiguas o de campo capturadas con niebla para su publicacion o analisis, con la ventaja de que el modelo corre en CPU y no requiere infraestructura GPU.
- Investigacion en restauracion de imagenes: servir como baseline reproducible para comparar metodos de dehazing, ya que el espejo incluye evaluacion independiente que reproduce exactamente las metricas oficiales (PSNR 16,62 dB, SSIM 0,5602).
- Integracion en herramientas de edicion por lotes: procesar carpetas de imagenes con un script Python que cargue el safetensors con `strict=True` y aplique padding reflectivo, sin dependencia de GPU ni de servicios en la nube.
- Docencia y divulgacion: demostrar arquitecturas hibridas CNN-Transformer con embeddings fisicos en cursos de vision por computador, usando el par de pesos original y el safetensors como material didactico.

## Benchmarks y rendimiento

Evaluacion sobre Dense-Haze, imagenes 51-55 (5 pares, 1600 x 1200), con el codigo oficial de evaluacion:

| Metrica | Reportado (nombre del checkpoint oficial) | Medido en este espejo |
|---|---|---|
| PSNR (dB) | 16,62 | 16,62 |
| SSIM | 0,5602 | 0,5602 |

Los numeros medidos coinciden con los publicados. El protocolo recorta cada imagen (entrada y ground truth) desde la esquina superior izquierda a un multiplo de 16, normaliza la entrada con la media y desviacion del autor, calcula PSNR como `10 * log10(1 / MSE)` sobre la salida sin recortar y SSIM con scikit-image (ventana uniforme 7 x 7, rango de datos 1, sobre RGB). No se han publicado en la informacion disponible resultados comparativos con otros modelos de dehazing en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 132,45 M de parametros; en fp32 ocupa aproximadamente 530 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna es suficiente (RTX 3060, RTX 4090, A100, H100); el modelo no requiere hardware de gama alta.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales e incluso en iGPU con suficiente memoria compartida.
- Ejecucion en CPU: documentada por el autor, aproximadamente 1 segundo para una imagen SOTS y 10 segundos para 1600 x 1200 en una CPU de escritorio.
- Opciones de despliegue: el codigo oficial vive en el repositorio de GitHub (requiere `timm`); se carga con `safetensors.torch.load_file` o con `torch.load` para el `.pt` original. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no se publican cifras de throughput por lote; solo la latencia en CPU mencionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dehamer (este checkpoint) | 132,45 M | Dehazing (Dense-Haze) | Imagen de resolucion arbitraria (multiplo de 16) | MIT | Pesos en HF (espejo) y repo oficial |
| Dehamer (otros checkpoints oficiales) | 132,45 M | Dehazing (otros datasets, p. ej. RESIDE/SOTS) | Igual | MIT | Repo oficial Li-Chongyi/Dehamer |
| GridDehazeNet | no disponible en la informacion | Dehazing | Imagen | no disponible | Repo oficial (citado como origen del loader) |
| Otros metodos de dehazing (p. ej. FFA-Net, AECR-Net) | no disponible en la informacion | Dehazing | Imagen | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de parametros, contexto o rendimiento de los modelos alternativos para una comparacion cuantitativa completa.

## Limitaciones y advertencias

- Generalizacion limitada: Dense-Haze contiene solo 55 pares de imagenes de una unica configuracion de maquina de niebla; se espera un rendimiento pobre con otros tipos de neblina (sintetica, nocturna, con humo o con diferentes espectros).
- Sobreajuste al dominio: el checkpoint esta entrenado especificamente para neblina densa; puede producir artefactos o sobrecorreccion en imagenes con poca o ninguna neblina.
- Metricas modestas en terminos absolutos: PSNR de 16,62 dB y SSIM de 0,5602 sobre Dense-Haze reflejan la dificultad del dataset, pero indican que la reconstruccion no es perfecta y puede presentar color shifts o perdida de detalle fino.
- Sin capacidades linguisticas ni de agente: no admite prompts, tool calling ni razonamiento multi-paso; cualquier uso debe ser como componente de un pipeline de vision.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; aun asi, conviene verificar la licencia del repositorio oficial y de los datos de entrenamiento (Dense-Haze) para usos derivados.
- Formato de entrada rigido: los lados de la imagen deben ser multiplos de 16 (o aplicar padding reflectivo como en el ejemplo de uso); el script oficial recorta en lugar de rellenar, lo que descarta informacion de los bordes.
- Espejo no oficial: aunque los pesos son bit-exactos respecto al original y la evaluacion reproduce las metricas, el mantenimiento y posibles actualizaciones dependen del autor del espejo (`dronefreak`), no del autor original.
- Sin datos de sesgos: no se documentan sesgos conocidos ni evaluaciones de robustez mas alla del conjunto de test de Dense-Haze.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/dehamer-dense-haze
- Repositorio oficial de codigo: https://github.com/Li-Chongyi/Dehamer
- Paper (CVPR 2022): https://openaccess.thecvf.com/content/CVPR2022/papers/Guo_Image_Dehazing_Transformer_With_Transmission-Aware_3D_Position_Embedding_CVPR_2022_paper.pdf
- Dataset en el Hub: https://huggingface.co/datasets/dronefreak/NTIRE-Haze
- Demo (video): https://huggingface.co/dronefreak/dehamer-dense-haze/resolve/main/assets/demo_banner.mp4
- Ejemplos (imagen): https://huggingface.co/dronefreak/dehamer-dense-haze/resolve/main/assets/examples.jpg
