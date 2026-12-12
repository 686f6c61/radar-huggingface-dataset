# dexsholex/unet-solar-pv

## Resumen

unet-solar-pv es un modelo de segmentación semántica binaria especializado en la detección de paneles solares fotovoltaicos en imágenes aéreas y de dron en color real (RGB). Lo desarrolla Oluwasola Oyinloye y se publica en Hugging Face dentro del ecosistema de fAIr, la plataforma de mapeo asistido por IA del Humanitarian OpenStreetMap Team (HOT). El modelo clasifica cada píxel de un recorte de 256 x 256 como panel o fondo, y los píxeles positivos se vectorizan posteriormente en polígonos para su uso en cartografía.

Técnicamente es una U-Net implementada con `segmentation_models_pytorch` 0.5.0 sobre un encoder ResNet-34 preentrenado en ImageNet, con 24,4 millones de parámetros. Se distribuye como un único fichero ONNX (opset 18) de 98 MB, lo que facilita su despliegue en entornos de inferencia ligeros sin dependencia de frameworks de deep learning completos.

Su relevancia actual radica en la combinación de licencia permisiva (Apache-2.0 para pesos y código), formato ONNX portable y un caso de uso muy concreto: el inventariado de instalaciones fotovoltaicas a partir de ortofotografías abiertas tipo OpenAerialMap. No es un modelo de propósito general, sino una herramienta de nicho para geoespacial y teledetección con requisitos de imagen muy específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet-34 (segmentation_models_pytorch 0.5.0) |
| Parametros totales | 24,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 256 x 256 píxeles) |
| Tipos de cuantizacion | no disponible (se distribuye en float32 ONNX) |
| Idiomas soportados | no aplica (modelo de imagen, sin capacidades de texto) |
| Licencia | Apache-2.0 (pesos y código); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | ONNX (opset 18), fichero `solar_pv_unet.onnx` de 98 MB |

## Arquitectura y entrenamiento

El modelo es una U-Net clásica de segmentación binaria con encoder ResNet-34 inicializado con pesos de ImageNet. La entrada es un tensor `[batch, 3, 256, 256]` en float32 con valores RGB divididos por 255; la normalización de ImageNet está incorporada en el propio grafo ONNX. La salida es un tensor `[batch, 1, 256, 256]` de logits por píxel; la probabilidad se obtiene aplicando sigmoide y el umbral por defecto es 0,5.

El entrenamiento utiliza el dataset multi-resolución de Jiang et al. (2021) de paneles fotovoltaicos en Jiangsu, China: 645 recortes de ortofotos UAV a 0,1 m (PV01) y 2.308 recortes de fotografía aérea a 0,3 m (PV03), de los cuales 236 son de tejado. Los recortes se remuestrearon o recortaron al rango de 0,15 a 0,32 m por píxel, que corresponde a los niveles de zoom 19 y 20 de OpenAerialMap, y se aumentaron con rotaciones, volteos y variaciones de brillo, color, neblina, desenfoque y calidad JPEG. La partición entre entrenamiento y validación es por bloques espaciales. La función de pérdida combina entropía cruzada binaria y Dice, con 40 épocas sobre una única GPU T4 y selección de la mejor época por IoU medio en tejados.

## Capacidades

- Segmentación semántica binaria píxel a píxel de paneles solares fotovoltaicos en imágenes RGB aéreas y de dron.
- Funciona con imágenes en color real a zoom 19 y 20 (aproximadamente 0,15 a 0,3 m por píxel), con mejor rendimiento a zoom 20.
- Salida de logits por píxel que permite ajustar el umbral de decisión según la aplicación (0,5 por defecto).
- Vectorización posterior de la máscara a polígonos para cartografía (flujo de trabajo de fAIr).
- Inferencia mediante ONNX Runtime, sin dependencia de PyTorch en producción.
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni audio; es exclusivamente un modelo de visión.

## Casos de uso

- Inventariado de instalaciones fotovoltaicas en tejados: el modelo permite detectar y delimitar paneles en ortofotos aéreas de zoom 20, generando polígonos que se pueden cargar en OpenStreetMap o en un SIG para censos de energía solar distribuida. Su IoU de 0,870 en tejados PV01 a zoom 20 lo hace adecuado para esta tarea en regiones con imagery similar al de entrenamiento.
- Mapeo humanitario y cartografía abierta: integrado en fAIr, permite a voluntarios de HOT preanotar paneles solares en imágenes de OpenAerialMap y reducir el trabajo manual de digitalización, aunque con revisión humana obligatoria por los falsos positivos en cubiertas metálicas.
- Planificación energética municipal: a partir de vuelos de dron a 0,15 m por píxel, el modelo puede estimar la superficie de paneles por cubierta y alimentar estudios de potencial solar a escala de barrio.
- Monitorización de parques solares en suelo: con IoU de 0,912 en paneles en suelo de PV03, es útil para verificar la extensión de instalaciones utility-scale en imágenes aéreas de resolución media.
- Control de calidad de instalaciones: comparación periódica de máscaras segmentadas sobre vuelos repetidos para detectar cambios en la superficie de paneles (ampliaciones, retiradas) en un área determinada.
- Preprocesado para pipelines de teledetección: al ser ONNX de 98 MB, se puede ejecutar como paso de segmentación en lote sobre mosaicos de imagery antes de un clasificador o de un motor de vectorización, sin GPU dedicada.
- Investigación en geoAI: modelo de referencia ligero y con licencia Apache-2.0 para experimentos de segmentación binaria en imágenes aéreas y para comparar con arquitecturas más recientes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre bloques espaciales reservados de la región de entrenamiento (umbral 0,5):

| Fuente | Zoom 19 IoU | Zoom 19 F1 | Zoom 20 IoU | Zoom 20 F1 |
|---|---|---|---|---|
| PV01 tejado | 0,797 | 0,887 | 0,870 | 0,930 |
| PV03 tejado | 0,841 | 0,913 | 0,747 | 0,855 |
| PV03 suelo | 0,912 | 0,954 | no disponible | no disponible |

Prueba zero-shot en Kaduna, Nigeria, sobre imagery de OpenAerialMap de 2025 (18 conjuntos de tejado, 287 m² de paneles):

| Zoom | IoU | Precision | Recall | Conjuntos encontrados | Falsos positivos |
|---|---|---|---|---|---|
| 19 | 0,179 | 0,599 | 0,204 | 7 de 18 | 5 |
| 20 | 0,307 | 0,787 | 0,335 | 10 de 18 | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo tiene 24,4 M de parámetros en float32 (unos 98 MB de pesos), por lo que cabe holgadamente en cualquier GPU consumer con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes se recomienda una T4, RTX 3060 o superior. El entrenamiento se hizo en una única T4.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, etc.), e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), TensorRT, OpenVINO; también se puede convertir a otros formatos si se necesita. No requiere vLLM, llama.cpp ni TGI, que son para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser una U-Net pequeña sobre entradas de 256 x 256, la latencia por recorte es del orden de milisegundos en GPU, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de segmentación de paneles solares en la información disponible. Como referencia cualitativa, existen otros modelos de segmentación de PV en Hugging Face y en la literatura (por ejemplo, variantes de DeepLab o Mask R-CNN entrenadas sobre el mismo dataset de Jiang et al.), pero no se dispone de datos verificables de parámetros, contexto ni rendimiento para establecer una comparación rigurosa.

| Modelo | Parámetros | Entrada | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| unet-solar-pv | 24,4 M | 256 x 256 RGB | Apache-2.0 | ONNX | IoU 0,87 (PV01 tejado, zoom 20) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado únicamente con imagery del este de China; la precisión cae en ciudades africanas, especialmente en conjuntos pequeños de tejado (en Kaduna, recall de 0,335 a zoom 20).
- Confunde cubiertas metálicas corrugadas o pintadas y tiendas de campaña con paneles solares; en Kaduna a zoom 19 generó 5 falsos positivos.
- Requiere imagen RGB en color real; imagery térmica o en falso color produce resultados sin sentido.
- Entrada fija de 256 x 256 píxeles; no admite otras resoluciones sin redimensionado, lo que puede degradar la precisión en escenas de mayor extensión.
- El umbral de 0,5 es el valor por defecto; en aplicaciones con requisitos de precisión distintos conviene calibrarlo.
- Licencia Apache-2.0 para pesos y código, permisiva para uso comercial; los datos de entrenamiento son CC-BY-4.0 y requieren atribución si se redistribuyen.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento, y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por terceros fuera de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dexsholex/unet-solar-pv
- Perfil del autor en GitHub: https://github.com/Dexsholex
- fAIr (HOT AI-assisted mapping): https://github.com/hotosm/fAIr-models
- Dataset Jiang et al. (2021), Earth System Science Data: https://doi.org/10.5194/essd-13-5389-2021
- Dataset en Zenodo: https://doi.org/10.5281/zenodo.5171712
- OpenAerialMap: https://openaerialmap.org
