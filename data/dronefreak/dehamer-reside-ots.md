# dronefreak/dehamer-reside-ots

## Resumen

Dehamer es un modelo de eliminación de niebla en imágenes individuales (single image dehazing) desarrollado originalmente por Li-Chongyi y publicado en CVPR 2022. Este repositorio concreto es un espejo no oficial creado por el usuario dronefreak que redistribuye los pesos oficiales del checkpoint entrenado sobre el conjunto OTS de RESIDE-beta, sin modificar los valores, pero anadiendo un archivo `model.safetensors` limpio, un `config.json` con procedencia y una evaluación independiente reproducible.

El modelo combina una U-Net convolucional con una rama Swin Transformer cuyo mecanismo distintivo es un embedding posicional 3D consciente de la transmisión: cada token recibe, además de su coordenada 2D, una coordenada tipo profundidad derivada del dark channel prior que aproxima la densidad de niebla. Esa información se usa en el módulo de modulación de características para predecir escala y desplazamiento sobre las features del encoder CNN.

Con 132,45 millones de parámetros y un pipeline image-to-image, el modelo resulta relevante para quienes necesitan restaurar imágenes con niebla sintética similar a la de RESIDE-OTS en tareas de visión por computador, percepción autónoma o preprocesado fotográfico, y prefieren un checkpoint con licencia MIT y pesos verificables en formato safetensors. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dehamer: U-Net CNN con rama Swin Transformer y embedding posicional 3D consciente de la transmisión |
| Parametros totales | 132.516.044 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión original; no se documentan variantes GGUF, INT8 ni FP16 empaquetadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`PSNR3518_SSIM09860.pt`) |

## Arquitectura y entrenamiento

Dehamer es una arquitectura híbrida CNN-Transformer para restauración de imágenes. La imagen con niebla pasa por un encoder CNN y, en paralelo, por un Swin Transformer cuyos tokens incorporan un embedding posicional 3D derivado del dark channel prior, lo que aporta una coordenada de profundidad aproximada que sigue la densidad de la niebla. Las features del Transformer, a tres escalas, predicen un factor de escala y un desplazamiento para las features del encoder CNN tras normalización por instancia; el decoder CNN usa esas features moduladas mediante skip connections para reconstruir la imagen sin niebla. Las capas CNN siguen la U-Net de Noise2Noise y el cargador y el código de métricas provienen de GridDehazeNet.

El checkpoint de este repositorio se entrenó sobre OTS (RESIDE-beta outdoor training set), que consiste en fotografías exteriores con niebla sintética. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron etapas de RLHF, DPO u otras técnicas de alineación (no aplicables a un modelo de restauración de imagen). El autor del espejo documenta que el archivo original es un state dict de `DataParallel` (claves con prefijo `module.`) que además contiene 101 tensores de dos módulos que el modelo nunca construye (`swin_2`, `swin_3`); el loader oficial los omite con `strict=False`. El `model.safetensors` redistribuido contiene los 638 tensores realmente usados, sin prefijo, cargables con `strict=True`.

## Capacidades

- Eliminación de niebla en imágenes individuales (single image dehazing) sobre fotografías exteriores con niebla sintética similar a RESIDE-OTS.
- Restauración de imagen image-to-image con salida RGB a la misma resolución de entrada (previa adaptación a múltiplos de 16).
- Procesamiento por lotes de imágenes en GPU y también en CPU (aproximadamente un segundo por imagen SOTS y diez segundos para 1600 x 1200 en una CPU de escritorio, según la model card).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión general, audio ni otras modalidades distintas de la imagen.
- No es un modelo generativo de propósito general: su única tarea es la restauración de imágenes con niebla.

## Casos de uso

- Preprocesado para pipelines de visión artificial en conducción autónoma o vigilancia: aplicar el modelo a fotogramas con niebla antes de la detección de objetos o la segmentación, de modo que los módulos posteriores reciban imágenes con mayor contraste y menor velo atmosférico.
- Restauración fotográfica de imágenes aéreas o de dron capturadas en condiciones de bruma: el modelo puede limpiar tomas individuales antes de la ortorectificación o el mosaico, reduciendo el sesgo atmosférico en la fotogrametría.
- Limpieza de imágenes para datasets de entrenamiento: usar el checkpoint para generar pares sintéticos sin niebla a partir de imágenes con niebla y ampliar corpus de restauración o de detección.
- Monitorización medioambiental con cámaras fijas: restaurar fotogramas de cámaras exteriores con niebla persistente para mejorar la visibilidad en tareas de conteo de vehículos o análisis de escena.
- Herramienta de edición o previsualización en aplicaciones de fotografía: integrar el modelo como paso opcional de "quitar niebla" en un editor, con inferencia en CPU para equipos sin GPU dedicada.
- Evaluación y reproducción de investigación: servir como referencia reproducible para comparar nuevos métodos de dehazing contra el checkpoint oficial de Dehamer en SOTS outdoor, dado que el espejo documenta la metodología de medición y las diferencias con el resultado reportado.
- Despliegue en entornos con requisitos de licencia permisiva: al ser MIT, puede integrarse en productos comerciales de restauración de imagen sin obligaciones copyleft.

## Benchmarks y rendimiento

Resultados en SOTS outdoor (500 pares), según la model card del espejo:

| Metrica | Reportado (nombre del archivo oficial) | Medido para este espejo |
|---|---|---|
| PSNR (dB) | 35,18 | 34,94 |
| SSIM | 0,9860 | 0,9856 |

La diferencia de 0,24 dB en PSNR no está explicada por el autor del espejo; la SSIM coincide dentro de 0,0005. La evaluación se realizó con el script oficial `src/test_PSNR.py`, recortando entrada y ground truth desde la esquina superior izquierda a múltiplos de 16, normalizando con las medias y desviaciones del autor, calculando PSNR como `10 * log10(1 / MSE)` sobre la salida sin recortar y SSIM con scikit-image (ventana uniforme 7 x 7, rango de datos 1, sobre RGB). No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, en SOTS indoor, HSTS ni otros conjuntos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 132,45 M de parámetros y pesos en FP32, el modelo ocupa aproximadamente 530 MB en memoria, más activaciones según resolución de entrada.
- GPU recomendadas: no se especifican en la model card; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM libre debería poder ejecutar el modelo en FP32, incluidas RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna con suficiente VRAM para la resolución de imagen; el autor indica que también funciona en CPU.
- Opciones de despliegue: el código oficial vive en el repositorio `Li-Chongyi/Dehamer` y requiere `timm`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de imagen). El uso típico es PyTorch con `safetensors.torch.load_file`.
- Latencia y throughput estimados: aproximadamente un segundo por imagen SOTS en CPU de escritorio y diez segundos para 1600 x 1200 en la misma CPU, según la model card; no se aportan cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | PSNR en SOTS outdoor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dehamer (este espejo) | 132,45 M | Dehazing de imagen individual | 34,94 dB medido (35,18 dB reportado) | MIT | Hugging Face, pesos safetensors y PyTorch |
| Dehamer oficial (Li-Chongyi) | 132,45 M | Dehazing de imagen individual | 35,18 dB reportado en nombre de archivo | MIT | GitHub oficial, checkpoint `.pt` |
| Otros métodos de dehazing (GridDehazeNet, FFA-Net, etc.) | no disponible | Dehazing de imagen individual | no disponible en la información proporcionada | no disponible | no disponible |

No se dispone en la información proporcionada de datos verificables de benchmarks de alternativas como GridDehazeNet o FFA-Net sobre SOTS outdoor, por lo que la comparación numérica con esos modelos queda como no disponible.

## Limitaciones y advertencias

- El modelo está entrenado sobre niebla sintética de RESIDE-OTS; su comportamiento en niebla real, con distribuciones distintas o con artefactos de compresión, puede degradarse y no está cuantificado en la model card.
- Existe una discrepancia de 0,24 dB en PSNR entre el resultado reportado en el nombre del archivo oficial y la medición independiente de este espejo; el autor no ha identificado la causa, por lo que conviene tratar 34,94 dB como el valor reproducible con el script oficial.
- El archivo original contiene tensores de módulos no usados (`swin_2`, `swin_3`) y un prefijo `module.` que obliga a cargar con `strict=False`; el `model.safetensors` de este espejo evita ese problema, pero es un artefacto de terceros y no una release oficial.
- Las dimensiones de la imagen deben adaptarse a múltiplos de 16; el script oficial recorta y el ejemplo de la model card rellena con `reflect`, lo que puede introducir diferencias en los bordes.
- No se documentan sesgos demográficos ni geográficos del dataset de entrenamiento (RESIDE está compuesto por fotografías exteriores), pero al ser un modelo de restauración de imagen, los sesgos se manifestarían como un rendimiento desigual según el tipo de escena, iluminación o clima.
- Riesgo de alucinación: en un modelo de restauración de imagen, el equivalente es la generación de texturas o colores no presentes en la escena original al eliminar la niebla; no se cuantifica en la información disponible.
- Licencia MIT: permite uso comercial y modificación, pero el espejo no es oficial y el autor original no lo respalda explícitamente; para producción conviene contrastar con el repositorio oficial.
- No hay garantías de mantenimiento ni soporte por parte del autor del espejo (0 descargas y 0 likes en el momento de la consulta).

## Enlaces

- Repositorio del espejo en Hugging Face: https://huggingface.co/dronefreak/dehamer-reside-ots
- Repositorio oficial de código: https://github.com/Li-Chongyi/Dehamer
- Paper (CVPR 2022): https://openaccess.thecvf.com/content/CVPR2022/papers/Guo_Image_Dehazing_Transformer_With_Transmission-Aware_3D_Position_Embedding_CVPR_2022_paper.pdf
- Dataset RESIDE-SOTS usado en la evaluación: https://huggingface.co/datasets/desonglll/reside-SOTS
- Demo (vídeo) del espejo: https://huggingface.co/dronefreak/dehamer-reside-ots/resolve/main/assets/demo_banner.mp4
- Ejemplos renderizados: https://huggingface.co/dronefreak/dehamer-reside-ots/resolve/main/assets/examples.jpg
