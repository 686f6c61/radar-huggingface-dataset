# lahaina/GICE

## Resumen

GICE (Generalized Image Contrast Enhancement with Diffusion Priors) es un modelo de mejora de imagen guiado por difusion desarrollado por Ruodai Cui, Shuaizheng Liu, Rongyuan Wu y Lei Zhang, de la Hong Kong Polytechnic University y el OPPO Research Institute. Resuelve la mejora de fotografias con poca luz, sobreexpuestas o a contraluz en un unico paso de denoising, ajustando la exposicion sin perder detalle en escenas con ruido, desenfoque o compresion JPEG.

El modelo se basa en SD-Turbo como backbone de difusion y anade una red de descomposicion que separa la componente dependiente de la exposicion (E) de la estructura de la escena (C = I - E), dos codificadores con pesos espaciales aprendidos que adaptan el condicionamiento en cada capa del U-Net y un decodificador VAE con conexiones de salto para recuperar detalle fino. La inferencia requiere una sola imagen, sin metadatos de exposicion ni pares de entrada, y el repositorio ocupa 3,8 GB con pesos en formato PyTorch (`GICE.pkl`, formato `gice-adaptive-full-v2`).

La relevancia actual radica en que ofrece una alternativa de un solo paso a metodos de mejora iterativos como Reti-Diff, Ex-Slot, RAVE o UNICE, reduciendo el coste computacional de la inferencia manteniendo resultados competitivos en escenas dificiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de descomposicion + U-Net de difusion (backbone SD-Turbo) + VAE con skip connections |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (imagen-a-imagen) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`GICE.pkl`, formato `gice-adaptive-full-v2`) |

## Arquitectura y entrenamiento

GICE emplea un pipeline de difusion de un solo paso construido sobre SD-Turbo. La primera etapa es una red de descomposicion que predice una componente dependiente de la exposicion E a partir de la imagen de entrada I; el residuo C = I - E conserva la estructura de la escena. A continuacion, dos codificadores extraen caracteristicas de E y C, y unos pesos espaciales aprendidos controlan la contribucion de cada una en cada capa del U-Net. Finalmente, SD-Turbo refina la representacion latente en un unico paso de denoising y el decodificador VAE, con conexiones de salto, recupera el detalle fino. El checkpoint completo incluye el backbone y no requiere descargar SD-Turbo por separado para inferencia.

El entrenamiento se realiza sobre secuencias multi-exposicion alineadas (por ejemplo, el dataset FiveK con niveles de exposicion de -3 a +3) junto con imagenes pseudo-ground-truth. El cargador muestrea dos exposiciones y aplica transformaciones espaciales sincronizadas. El script de entrenamiento (`src/train_pix2pix_turbo.py`) soporta entrenamiento multi-GPU con `accelerate`, precision mixta `bf16`, `gradient_checkpointing` y planificacion coseno del learning rate. No se especifica en la informacion disponible el numero total de tokens o imagenes de entrenamiento, ni si se empleo RLHF o DPO (no aplica en un modelo de difusion de imagen).

## Capacidades

- Mejora de imagenes con poca luz, sobreexposicion y contraluz en un unico paso de denoising.
- Ajuste de exposicion preservando detalle en escenas con ruido, desenfoque o compresion JPEG.
- Inferencia con una sola imagen por prediccion, sin metadatos de exposicion ni pares de entrada.
- Preservacion de dimensiones originales de la imagen (padding interno a multiplos de 8 y recorte posterior) o redimensionado opcional a resolucion fija (por ejemplo, 512 x 512).
- No incluye tool calling, function calling, capacidades de agentes ni razonamiento multi-paso (es un modelo de imagen-a-imagen).
- No dispone de capacidades multilingues ni de generacion de texto.

## Casos de uso

- Restauracion de fotografias de movil en condiciones de baja luminosidad: el modelo corrige la exposicion en un solo paso, lo que permite integrarlo en pipelines de camara de smartphone (como el contexto de OPPO Research Institute) con latencia reducida.
- Mejora de retratos a contraluz: como se muestra en la figura del repositorio, ajusta simultaneamente zonas sobreexpuestas del fondo y zonas en sombra del rostro sin necesidad de mascaras ni ground-truth.
- Procesado por lotes de archivos fotograficos historicos o de archivo: la interfaz por directorio (`--input_dir` / `--output_dir`) permite procesar colecciones completas conservando los nombres de archivo originales.
- Preprocesado para pipelines de vision por computador: mejora imagenes de baja calidad antes de pasarlas a modelos de deteccion, segmentacion o reconocimiento, reduciendo el ruido y normalizando la exposicion.
- Restauracion de imagenes comprimidas en JPEG: el modelo esta disenado explicitamente para preservar detalle en escenas afectadas por compresion, util en catalogos de comercio electronico o plataformas de contenido.
- Investigacion en mejora de imagen con priors de difusion: el codigo fuente (`src/`) y el script de entrenamiento permiten reproducir y extender el metodo sobre nuevos datasets multi-exposicion.
- Prototipado en entornos con VRAM limitada: la opcion `--size 512` reduce el uso de memoria para pruebas rapidas en GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (PSNR, SSIM, LPIPS) en la informacion disponible. La model card incluye una comparativa visual cualitativa frente a Reti-Diff, Ex-Slot, RAVE y UNICE en una escena de retrato a contraluz, entrenados todos bajo las mismas condiciones, pero sin ground-truth de referencia ni metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 3,8 GB y el checkpoint completo incluye el backbone SD-Turbo, por lo que se recomienda una GPU con al menos 8-12 GB de VRAM para resoluciones nativas, y menos con `--size 512`.
- GPU recomendadas: no se especifican modelos concretos; la model card indica una GPU compatible con CUDA y Python 3.11.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas (por ejemplo, RTX 3060/4060 en adelante), aunque no se confirma en la documentacion.
- Opciones de despliegue: script de inferencia PyTorch (`src/inference.py`) con checkpoint `GICE.pkl`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de imagen).
- Latencia y throughput estimados: no disponibles; el modelo realiza un unico paso de denoising, lo que reduce el coste frente a metodos iterativos.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos de inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| GICE | Difusion (SD-Turbo) + descomposicion | 1 | MIT | Hugging Face (`lahaina/GICE`) |
| Reti-Diff | Difusion basada en Retinex | no disponible | no disponible | comparado en la model card |
| Ex-Slot | Difusion con slots de exposicion | no disponible | no disponible | comparado en la model card |
| RAVE | Difusion para mejora de imagen | no disponible | no disponible | comparado en la model card |
| UNICE | Difusion unificada de mejora | no disponible | no disponible | comparado en la model card |

Los cuatro metodos de comparacion fueron reentrenados bajo las mismas condiciones que GICE segun la model card; no se dispone de sus parametros, contexto ni metricas numericas en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado metricas cuantitativas de rendimiento (PSNR, SSIM, LPIPS) en la informacion disponible; la evaluacion es unicamente cualitativa.
- El repositorio no incluye los datasets multi-exposicion crudos ni el pipeline completo de generacion de pseudo-ground-truth, lo que dificulta la reproduccion exacta del entrenamiento.
- Los checkpoints antiguos solo-LoRA o basados en Retinex no son compatibles con el codigo de inferencia actual, que espera el formato `gice-adaptive-full-v2`.
- El modelo esta orientado exclusivamente a imagen-a-imagen; no soporta texto, codigo, tool calling ni agentes.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion visual (artefactos generados) ni comportamiento en escenas fuera de la distribucion de entrenamiento.
- La licencia MIT permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento subyacentes.
- Para produccion, conviene validar el modelo en el dominio concreto de aplicacion, ya que la ausencia de benchmarks publicados impide garantizar el rendimiento en escenas no representadas en la comparativa visual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lahaina/GICE
- Paper en arXiv: https://arxiv.org/abs/2612.37444
- Paper (PDF): https://huggingface.co/lahaina/GICE/blob/main/paper.pdf
- Pesos del modelo: https://huggingface.co/lahaina/GICE/blob/main/GICE.pkl
- Codigo fuente PyTorch: https://huggingface.co/lahaina/GICE/tree/main/src
- Repositorio GitHub: https://github.com/PolyU-VCLab/GICE
- Backbone SD-Turbo: https://huggingface.co/stabilityai/sd-turbo
- Licencia MIT: https://huggingface.co/lahaina/GICE/blob/main/LICENSE
