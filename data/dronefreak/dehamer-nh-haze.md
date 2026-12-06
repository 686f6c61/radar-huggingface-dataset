# dronefreak/dehamer-nh-haze

## Resumen

Dehamer es un modelo de restauracion de imagenes especializado en eliminacion de niebla (dehazing) de una sola imagen. Lo desarrollan Li-Chongyi y colaboradores en el paper "Image Dehazing Transformer with Transmission-Aware 3D Position Embedding" presentado en CVPR 2022. El checkpoint alojado en `dronefreak/dehamer-nh-haze` es un espejo no oficial de los pesos oficiales, entrenado especificamente sobre el dataset NH-Haze (NTIRE 2020), que contiene pares reales de imagenes con y sin niebla capturadas con una maquina de niebla.

El modelo resuelve el problema de recuperar una imagen limpia a partir de una imagen con niebla densa, una tarea relevante en vision por computador para conduccion autonoma, vigilancia, teledeteccion y fotografia computacional. Combina una arquitectura CNN tipo U-Net con una rama Swin Transformer, sumando 132,45 millones de parametros en un checkpoint de aproximadamente 1,1 GB.

Este espejo anade un `model.safetensors` solo con pesos, un `config.json` con procedencia y evaluacion independiente, y ejemplos renderizados. La relevancia practica del checkpoint reside en que reproduce exactamente las metricas oficiales (PSNR 20,66 dB, SSIM 0,6844) sobre las cinco imagenes de test de NH-Haze, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dehamer: U-Net CNN con rama Swin Transformer y modulacion de caracteristicas |
| Parametros totales | 132.516.044 (132,45 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoint en precision original; soporta conversion a FP16/BF16 via PyTorch) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`PSNR2066_SSIM06844.pt`) |

## Arquitectura y entrenamiento

Dehamer combina un codificador CNN tipo U-Net (heredado de Noise2Noise) con una rama Swin Transformer que procesa la imagen en paralelo. La innovacion principal es el embedding posicional 3D consciente de la transmision: cada token del Transformer recibe, ademas de su coordenada 2D, una coordenada tipo profundidad derivada del dark channel prior, que estima la densidad de niebla en esa region. En el modulo de modulacion de caracteristicas, las caracteristicas del Transformer a tres escalas predicen un factor de escala y un desplazamiento para las caracteristicas del codificador CNN tras normalizacion por instancia; el decodificador CNN usa esas caracteristicas moduladas a traves de las conexiones skip para reconstruir la imagen sin niebla.

El entrenamiento se realizo sobre NH-Haze (NTIRE 2020), usando las imagenes 1-50 como conjunto de entrenamiento. NH-Haze contiene pares reales hazy/clean capturados con una maquina de niebla, por lo que el dominio es acotado: 55 pares en total, un solo montaje experimental. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de restauracion de imagen). El codigo de carga y las metricas provienen de GridDehazeNet.

## Capacidades

- Restauracion de imagenes con niebla (dehazing) de una sola imagen, devolviendo una imagen RGB limpia.
- Procesamiento de imagenes de alta resolucion (evaluado a 1600 x 1200) con recorte o padding a multiplos de 16.
- Inferencia en CPU viable (aproximadamente 1 segundo para una imagen SOTS y 10 segundos para 1600 x 1200 en CPU de escritorio).
- Ejecucion en GPU con el codigo oficial (requiere `timm`).
- Carga determinista con `strict=True` desde el `model.safetensors` del espejo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente image-to-image.

## Casos de uso

- Restauracion de imagenes de trafico y conduccion autonoma: el modelo elimina la niebla de fotogramas captados por camaras vehiculares, mejorando la visibilidad para modulos posteriores de deteccion de objetos y peatones. Es adecuado porque opera sobre imagenes individuales a resoluciones tipicas de camara (1600 x 1200) en tiempos compatibles con procesamiento por lotes.
- Vigilancia y videovigilancia: limpieza de fotogramas de camaras de seguridad en condiciones de niebla para facilitar la identificacion de matricula o rostro por parte de otros sistemas. La inferencia en CPU (aproximadamente 10 segundos por imagen a 1600 x 1200) permite desplegarlo en equipos sin GPU.
- Teledeteccion y drones: mejora de imagenes aereas captadas en condiciones de baja visibilidad atmosferica antes de tareas de segmentacion o cartografiado. El checkpoint esta entrenado sobre pares reales de niebla, lo que lo hace mas adecuado que modelos sinteticos para escenas reales.
- Fotografia computacional y postproceso: limpieza de fotografias con niebla para consumo final o para pipelines de edicion. El modelo devuelve la imagen restaurada a la resolucion original mediante padding reflectivo.
- Preprocesado en pipelines de vision industrial: eliminacion de niebla o vapor en imagenes de camaras industriales antes de inspeccion automatica, con integracion via PyTorch en el pipeline existente.
- Investigacion y reproduccion de resultados: uso del checkpoint como referencia para comparar metodos de dehazing sobre NH-Haze, gracias a que el espejo reproduce exactamente PSNR 20,66 y SSIM 0,6844 con el codigo oficial.

## Benchmarks y rendimiento

Resultados sobre NH-Haze imagenes 51-55 (5 pares, 1600 x 1200):

| Metrica | Reportado (nombre oficial del checkpoint) | Medido en este espejo |
|---|---|---|
| PSNR (dB) | 20,66 | 20,66 |
| SSIM | 0,6844 | 0,6844 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos de dehazing sobre el mismo conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 132,45 M de parametros en FP32 el checkpoint ocupa aproximadamente 530 MB, por lo que la VRAM necesaria es modesta (del orden de 1-2 GB incluyendo activaciones a resoluciones altas).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; A100, H100 o RTX 4090 funcionan sin problema pero estan sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.) e incluso en CPU.
- Opciones de despliegue: PyTorch con el codigo oficial de `Li-Chongyi/Dehamer` (requiere `timm`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vision).
- Latencia estimada: aproximadamente 1 segundo por imagen SOTS y 10 segundos por imagen de 1600 x 1200 en CPU de escritorio; no se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de benchmarks de modelos alternativos de dehazing sobre NH-Haze, por lo que la comparativa cuantitativa no esta disponible. Como referencias cualitativas de la misma categoria (dehazing de una sola imagen con arquitecturas basadas en Transformer o CNN) pueden citarse MSBDN, GridDehazeNet o FFA-Net, pero no se aportan datos comparativos verificables en esta ficha.

## Limitaciones y advertencias

- Generalizacion limitada: NH-Haze contiene solo 55 pares de imagenes de un unico montaje con maquina de niebla; se espera un rendimiento inferior sobre otros tipos de niebla (nocturna, industrial, atmosferica) no representados en el entrenamiento.
- Riesgo de artefactos y alucinacion visual: como todo modelo generativo de restauracion, puede introducir texturas o colores no presentes en la escena original, especialmente en regiones muy degradadas.
- Sin soporte de texto, codigo ni agentes: no es un modelo de lenguaje y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Requisito de dimensiones: las imagenes deben recortarse o rellenarse a multiplos de 16; el script oficial recorta y el ejemplo del espejo rellena con padding reflectivo.
- Licencia MIT: permite uso comercial, pero el espejo es no oficial y la responsabilidad sobre los pesos originales recae en el repositorio oficial `Li-Chongyi/Dehamer`.
- Entrenado sobre datos de un solo dominio: no se garantiza un comportamiento robusto fuera de escenas diurnas con niebla homogenea.
- El checkpoint original contiene tensores de modulos no usados (`swin_2`, `swin_3`) que el loader oficial descarta con `strict=False`; el `model.safetensors` del espejo elimina esa ambiguedad.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/dehamer-nh-haze
- Dataset NH-Haze (espejo): https://huggingface.co/datasets/dronefreak/NTIRE-Haze
- Repositorio oficial de codigo: https://github.com/Li-Chongyi/Dehamer
- Paper (CVPR 2022): https://openaccess.thecvf.com/content/CVPR2022/papers/Guo_Image_Dehazing_Transformer_With_Transmission-Aware_3D_Position_Embedding_CVPR_2022_paper.pdf
