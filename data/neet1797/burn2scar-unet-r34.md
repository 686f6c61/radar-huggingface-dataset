# neet1797/burn2scar-unet-r34

## Resumen

burn2scar-unet-r34 es un modelo de segmentación semántica de imágenes Sentinel-2 desarrollado por neet1797 (P. K. Thind y colaboradores) para la detección y clasificación de cicatrices de incendio forestal. Se trata de una U-Net con encoder ResNet-34, implementada con la librería segmentation-models-pytorch, que recibe una imagen Sentinel-2 Level-1C posterior al fuego y asigna a cada píxel una de seis clases: suelo claro, quemado reciente (hasta 90 días antes de la imagen), quemado antiguo (de 90 a 365 días), nube, sombra de nube y agua. El modelo forma parte de los baselines del data paper del conjunto de datos burn2scar (versión 5.0) y su propósito es demostrar que las etiquetas del dataset son aprendibles.

El modelo tiene 24.487.462 parámetros y un tamaño de repositorio de 0,2 GB. Trabaja sobre las 13 bandas de Sentinel-2 Level-1C en una rejilla de 10 m, con reflectancia en el techo de la atmósfera multiplicada por 10.000, y procesa imágenes en ventanas de 256x256 píxeles. Está entrenado con 16.183 teselas de entrenamiento y 5.243 de validación, con un split espacial que separa incendios solapados en bloques de 0,5 grados.

Es relevante ahora porque ofrece un punto de partida reproducible y de licencia permisiva (Apache 2.0) para tareas de monitorización de áreas quemadas con observación de la Tierra, en un contexto de creciente interés por la evaluación de daños por incendios mediante teledetección. No está optimizado para ser el mejor modelo posible, sino para servir de referencia metodológica dentro del ecosistema burn2scar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet-34 (segmentation-models-pytorch) |
| Parametros totales | 24.487.462 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; ventanas de 256x256 píxeles) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una U-Net completa con encoder ResNet-34 preentrenado en ImageNet (pesos de torchvision, licencia BSD-3-Clause) y adaptado para aceptar 13 bandas de entrada en su primera capa. La entrada son las bandas B01, B02, B03, B04, B05, B06, B07, B08, B8A, B09, B10, B11 y B12 de Sentinel-2 Level-1C, en reflectancia en el techo de la atmósfera multiplicada por 10.000, escalada dividiendo entre 10.000, recortada al rango 0-1,5 y normalizada por banda con media y desviación típica calculadas sobre 1.000 teselas de entrenamiento (valores en config.json). La salida son las máscaras de burn2scar con valores 0 (claro), 2 (quemado reciente), 3 (quemado antiguo), 4 (nube), 5 (sombra de nube), 6 (agua) y 255 (sin datos); el modelo nunca predice la clase 7 (quemado más antiguo), excluida del entrenamiento.

El entrenamiento usó el conjunto burn2scar con máscaras de la versión 4.0 (sin cambios en la 5.0), con 16.183 teselas de entrenamiento y 5.243 de validación, y un split espacial que mantiene separados los incendios solapados en bloques de 0,5 grados. Se aplicaron recortes aleatorios de 192x192, volteos y rotaciones de 90 grados. El optimizador fue AdamW con learning rate 3e-4, weight decay 1e-4, batch 32, un epoch de warm-up y decaimiento coseno, con un máximo de 60 epochs y parada temprana tras 15 sin mejora. La función de pérdida combina entropía cruzada ponderada por la inversa de la raíz cuadrada de la frecuencia de clase más Dice. El epoch seleccionado es el mejor por F1 de validación de quemado reciente y antiguo combinados; en esta ejecución se completaron 60 epochs con el mejor resultado en el epoch 55.

## Capacidades

- Segmentación semántica por píxel de imágenes Sentinel-2 Level-1C en seis clases (claro, quemado reciente, quemado antiguo, nube, sombra de nube, agua).
- Detección de cicatrices de incendio recientes (hasta 90 días) y antiguas (de 90 a 365 días), con distinción de edad entre ambas.
- Enmascaramiento de nubes, sombras de nube y agua, útil para filtrar observaciones no válidas.
- Procesamiento de imágenes de cualquier tamaño mediante ventanas deslizantes de 256x256 píxeles.
- Manejo de píxeles sin datos (todas las bandas a 0) con etiqueta 255.
- Entrada multibanda de 13 canales con normalización por banda predefinida.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la segmentación de imágenes satelitales.

## Casos de uso

- Monitorización de áreas quemadas a escala regional: el modelo clasifica píxeles de imágenes Sentinel-2 posteriores al fuego, permitiendo generar mapas de cicatrices de incendio con seis clases y distinguir entre quemado reciente y antiguo, lo que facilita el seguimiento temporal de la recuperación.
- Evaluación rápida de daños tras un incendio: dada una tesela Sentinel-2 Level-1C, el script predict.py produce una máscara GeoTIFF con las clases de burn2scar, adecuada para informes preliminares de superficie afectada antes de análisis más detallados.
- Filtrado de nubes y agua en pipelines de teledetección: al predecir las clases nube, sombra y agua, el modelo puede usarse como etapa de enmascaramiento previa a otros análisis sobre las mismas imágenes.
- Baseline para investigación en segmentación de cicatrices de incendio: al ser uno de los baselines del data paper burn2scar, sirve como referencia reproducible para comparar nuevos métodos de segmentación con las métricas publicadas (F1 de quemado reciente, IoU medio de seis clases, etc.).
- Generación de datasets derivados: las máscaras predichas sobre grandes colecciones de teselas Sentinel-2 pueden emplearse para preetiquetar o aumentar conjuntos de datos de entrenamiento en regiones no cubiertas por burn2scar.
- Docencia y prototipado en observación de la Tierra: su licencia Apache 2.0, su tamaño reducido (0,2 GB) y su integración con segmentation-models-pytorch lo hacen adecuado para cursos y pruebas de concepto sobre segmentación semántica con imágenes multiespectrales.
- Análisis de incendios en el Mediterráneo: entrenado con incendios de Italia, España, Francia (sur de 46° N) y Grecia de 2020 a agosto de 2026, es directamente aplicable a esas regiones, con la advertencia de que el rendimiento cae en países no vistos.

## Benchmarks y rendimiento

Resultados en el conjunto de test del split espacial de burn2scar (5.420 teselas), en porcentaje. Este modelo es la semilla 2, la mediana de 5 semillas por F1 de quemado reciente.

| Medida | Este modelo | 5 semillas, media ± desv. |
|---|---|---|
| F1 quemado reciente | 81,66 | 81,23 ± 0,85 |
| Precisión quemado reciente | 74,87 | 75,44 ± 1,94 |
| Recall quemado reciente | 89,80 | 88,07 ± 2,28 |
| IoU quemado reciente | 69,00 | 68,40 ± 1,20 |
| F1 quemado total (reciente y antiguo) | 75,52 | 75,43 ± 0,84 |
| Exactitud reciente vs antiguo | 96,45 | 96,04 ± 0,46 |
| IoU medio, seis clases | 70,59 | 70,29 ± 1,43 |

IoU por clase de este modelo (cada clase frente a todas las demás):

| Clase | IoU |
|---|---|
| claro | 89,15 |
| quemado reciente | 68,86 |
| quemado antiguo | 47,41 |
| nube | 70,62 |
| sombra | 64,39 |
| agua | 83,15 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 24,5 millones de parámetros y pesos en safetensors, el modelo ocupa del orden de 100 MB en memoria, más el espacio para las activaciones de ventanas de 256x256 (estimación orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; tarjetas consumer como RTX 3060, RTX 4060 o superiores funcionan sin problema. Para procesar grandes volúmenes de teselas conviene una A100, H100 o L4 por throughput.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con 4 GB o más de VRAM.
- Opciones de despliegue: inferencia directa con PyTorch y segmentation-models-pytorch mediante el script predict.py incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada. Como referencia interna, el propio autor publica las métricas de 5 semillas del mismo modelo (media ± desviación típica), que sirven de comparación entre ejecuciones pero no frente a arquitecturas alternativas.

| Modelo | Parámetros | Contexto | F1 quemado reciente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| burn2scar-unet-r34 (este) | 24,5 M | ventanas 256x256 px | 81,66 | Apache 2.0 | Hugging Face |
| Alternativas de segmentación de cicatrices de incendio | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado solo con incendios de cuatro países mediterráneos (Italia, España, Francia al sur de 46° N y Grecia) de 2020 a agosto de 2026, con incendios de 5 a 2.000 ha. En países no vistos, el F1 de quemado reciente cae entre 5 y 8 puntos según los tests del dataset (excluir España, Francia o Italia del entrenamiento).
- Las etiquetas siguen los perímetros de EFFIS, por lo que heredan sus omisiones y errores de contorno.
- La clase quemado antiguo se asigna por la fecha del incendio y a menudo ya no es visible en la imagen, lo que explica su IoU bajo (47,41).
- Los incendios pequeños y los bordes de las cicatrices son más difíciles de segmentar, como en cualquier método.
- Solo admite imágenes Sentinel-2 Level-1C; las imágenes Level-2A (corregidas atmosféricamente) tienen valores distintos y no son las usadas en el entrenamiento.
- El modelo nunca predice la clase 7 (quemado más antiguo), excluida del entrenamiento.
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos en la segmentación; la precisión de quemado reciente es del 74,87 %, lo que implica una tasa no despreciable de falsos positivos.
- Licencia Apache 2.0 para los pesos, pero los datos de entrenamiento (burn2scar) son CC BY 4.0 y contienen datos Copernicus modificados y clases adaptadas de EFFIS (© Unión Europea, CC BY 4.0), por lo que conviene respetar la atribución en usos derivados.
- No es un modelo optimizado para máximo rendimiento, sino un baseline metodológico del data paper; para producción conviene evaluar fine-tuning en la región de interés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neet1797/burn2scar-unet-r34
- Dataset burn2scar en Hugging Face: https://huggingface.co/datasets/neet1797/burn2scar
- Data paper burn2scar v5.0 en Zenodo: https://doi.org/10.5281/zenodo.24397115
- Código de creación del dataset y entrenamiento: https://github.com/paramkaur10/burn2scar_dataset_creation
