# dronefreak/dehamer-reside-its

## Resumen

Dehamer es un modelo de restauracion de imagenes especializado en eliminacion de niebla (dehazing) de una sola imagen. Lo desarrollan Li-Chongyi y colaboradores, y se presento en el paper "Image Dehazing Transformer with Transmission-Aware 3D Position Embedding" (CVPR 2022). Esta ficha concreta corresponde a un espejo no oficial (`dronefreak/dehamer-reside-its`) que replica los pesos originales entrenados sobre el conjunto RESIDE-ITS, con una copia en `safetensors`, un `config.json` y una evaluacion independiente.

El modelo resuelve el problema de recuperar una imagen limpia a partir de una entrada con niebla, combinando una rama convolucional tipo U-Net con una rama Swin Transformer. La innovacion principal es el embedding de posicion 3D con conciencia de transmision: cada token recibe, ademas de sus coordenadas 2D, una coordenada tipo profundidad derivada del prior de canal oscuro, que aproxima la densidad de niebla. Con 132,45 millones de parametros, es un modelo compacto que puede ejecutarse incluso en CPU.

Es relevante ahora porque los pesos originales solo estaban disponibles como checkpoint `.pt` con prefijo `DataParallel` y tensores sobrantes; este espejo ofrece una version limpia que carga con `strict=True`, reproduce exactamente las metricas publicadas (36,63 dB PSNR y 0,9881 SSIM en SOTS indoor) y facilita su integracion en pipelines modernos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dehamer: U-Net convolucional con rama Swin Transformer y embedding de posicion 3D con conciencia de transmision |
| Parametros totales | 132.516.044 (132,45 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision image-to-image) |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch `.pt` (`PSNR3663_ssim09881.pt`) |

## Arquitectura y entrenamiento

Dehamer combina dos ramas en paralelo. La imagen con niebla pasa por un encoder convolucional (cuyas capas siguen el U-Net de Noise2Noise) y, simultaneamente, por un Swin Transformer cuyos tokens incorporan un embedding de posicion 3D con conciencia de transmision: ademas de la posicion 2D, cada token recibe una coordenada tipo profundidad derivada del prior de canal oscuro, que estima la densidad de niebla. En el modulo de modulacion de caracteristicas, las caracteristicas del Transformer a tres escalas predicen una escala y un desplazamiento para las caracteristicas del encoder convolucional normalizadas por instancia; el decoder convolucional las usa a traves de sus conexiones skip para reconstruir la imagen sin niebla.

El checkpoint de este repositorio se entreno sobre ITS (RESIDE-Standard): 13.990 pares con y sin niebla procedentes de 1.399 escenas de interior. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset mas alla de ITS, ni si hubo RLHF o DPO (no aplica en un modelo de vision). El cargador y el codigo de metricas provienen de GridDehazeNet. El espejo incluye los 638 tensores que el modelo usa, sin el prefijo `module.`, y omite 101 tensores de dos modulos (`swin_2`, `swin_3`) que el modelo nunca construye.

## Capacidades

- Restauracion de imagenes con niebla (dehazing) de una sola imagen, con salida en color RGB.
- Reconstruccion de detalle y color en escenas de interior con niebla sintetica (dominio ITS).
- Procesamiento image-to-image a resolucion variable, con lados multiplos de 16 (el codigo oficial recorta; el ejemplo del espejo rellena con padding reflectante).
- Inferencia en CPU y GPU, con un coste aproximado de un segundo por imagen SOTS en CPU de escritorio y unos diez segundos para una imagen de 1600 x 1200.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales mas alla del dehazing.

## Casos de uso

- Preprocesado para vision por computador en exteriores: eliminar la niebla antes de pasar la imagen a un detector o segmentador, de modo que los modelos aguas abajo reciban entradas mas nitidas; es adecuado por su bajo coste (132 M de parametros) y su salida fiel al color.
- Vigilancia y trafico con camaras IP: limpiar fotogramas con niebla o calima para mejorar la legibilidad de matriculas y peatones en sistemas de monitorizacion, ejecutando el modelo en CPU junto a la captura.
- Drones y robotica aerea: restaurar imagenes de camara a bordo en condiciones de baja visibilidad, aprovechando que el modelo cabe en hardware embebido y no requiere GPU dedicada.
- Fotografia y postproduccion: recuperar imagenes de paisaje tomadas con niebla densa como paso previo a ajustes de color, ya que el modelo reconstruye contraste y saturacion de forma global.
- Datasets y aumento de datos: generar pares sinteticos limpios a partir de imagenes con niebla para entrenar otros modelos de restauracion o deteccion, usando el checkpoint como referencia de calidad (36,63 dB PSNR en SOTS indoor).
- Investigacion en restauracion de imagenes: servir de linea base reproducible para comparar nuevas tecnicas de dehazing, dado que el espejo incluye evaluacion independiente y pesos que cargan con `strict=True`.
- Sistemas de vision para vehiculos autonomos en entornos con calima: preprocesar la entrada de camaras antes de la percepcion, con la advertencia de que el entrenamiento es sobre datos sinteticos y puede no transferir bien a fotografias reales.

## Benchmarks y rendimiento

Resultados en SOTS indoor (500 pares), medidos con el codigo oficial de evaluacion:

| Metrica | Reportado (nombre del checkpoint oficial) | Medido en este espejo |
|---|---|---|
| PSNR (dB) | 36,63 | 36,63 |
| SSIM | 0,9881 | 0,9881 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos de dehazing (por ejemplo, en SOTS outdoor u otros conjuntos).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32 para una imagen de tamano moderado; el modelo tiene 132,45 M de parametros (unos 530 MB en fp32).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en RTX 3060, RTX 4090, A100 o H100, aunque no necesita gamas altas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo con el codigo oficial (`Dehamer/src`, requiere `timm`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: alrededor de un segundo por imagen SOTS en CPU de escritorio y unos diez segundos para una imagen de 1600 x 1200 en CPU; en GPU la latencia seria notablemente menor, aunque no se proporcionan cifras concretas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables (por ejemplo, otras variantes de Dehamer entrenadas en OTS, GridDehazeNet o MSBDN) que permitan una comparacion cuantitativa fiable. La model card menciona otros espejos de Dehamer del mismo autor, pero no incluye sus cifras en el extracto disponible.

| Modelo | Parametros | Contexto | PSNR SOTS indoor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dehamer (este espejo, RESIDE-ITS) | 132,45 M | no aplica | 36,63 dB | MIT | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre datos sinteticos (ITS): los modelos entrenados con datos sinteticos pueden no transferir bien a fotografias reales con niebla natural, segun advierte la propia model card.
- Dominio limitado a interiores: ITS contiene escenas de interior; el rendimiento en exteriores (OTS) no esta documentado en este espejo.
- Riesgo de artefactos y alucinacion visual: como todo modelo generativo de restauracion, puede inventar texturas o alterar colores en regiones muy degradadas.
- Requisito de dimensiones: los lados de la imagen deben ser multiplos de 16; el codigo oficial recorta y el ejemplo del espejo rellena con padding reflectante, lo que puede introducir diferencias en los bordes.
- Normalizacion especifica: requiere los valores medios y desviaciones del autor ([0,64, 0,60, 0,58] y [0,14, 0,15, 0,152]); usarlos mal degrada la salida.
- Licencia MIT: permite uso comercial, pero el espejo es no oficial y no cuenta con el respaldo de los autores originales; conviene citar el paper y el repositorio oficial.
- Sin soporte de texto ni multimodalidad: no debe emplearse para tareas de lenguaje, agentes o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/dehamer-reside-its
- Dataset RESIDE-ITS en el Hub: https://huggingface.co/datasets/dronefreak/RESIDE-ITS
- Paper (CVPR 2022): https://openaccess.thecvf.com/content/CVPR2022/papers/Guo_Image_Dehazing_Transformer_With_Transmission-Aware_3D_Position_Embedding_CVPR_2022_paper.pdf
- Codigo oficial: https://github.com/Li-Chongyi/Dehamer
- Dataset SOTS usado en la evaluacion: https://huggingface.co/datasets/desonglll/reside-SOTS
