# berkimren/breast-cancer-nuclei-phase-contrast-yolo26s-seg-640-v1

## Resumen
`breast-cancer-nuclei-phase-contrast-yolo26s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, entrenado por el usuario berkimren para detectar y segmentar núcleos de células de cáncer de mama en imágenes de microscopía de contraste de fase. El modelo parte de pesos preentrenados en COCO y se ajusta a 640 píxeles durante hasta 100 épocas sobre un conjunto de datos de una sola clase (`nucleus`).

Se trata de un baseline experimental, no de un detector listo para producción. El propio autor advierte que las métricas son bajas: mAP@50 de caja del 13,8 % y mAP@50-95 del 4,2 %. Su interés radica en que documenta de forma transparente el proceso de entrenamiento, el dataset empleado (108 imágenes de las líneas celulares MDA-MB-231 y HCC38, con 1.206 núcleos anotados) y las limitaciones del enfoque, lo que resulta útil como punto de partida reproducible para quienes desarrollan segmentación celular en microscopía de contraste de fase.

El modelo se distribuye en formato de pesos de Ultralytics (`best.pt`) y se carga mediante la librería `ultralytics`. No es un modelo de lenguaje: no tiene parámetros de texto, contexto ni capacidades multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics, deteccion y segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (Ultralytics PyTorch) |
| Resolucion de entrada | 640 px |
| Clases | 1 (`nucleus`) |
| Libreria | `ultralytics` |
| Tamano del repositorio | 0,0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura YOLO26S-SEG de Ultralytics, una red de segmentación de instancias en una sola etapa que predice máscaras y cajas delimitadoras por objeto. Se inicializó desde pesos preentrenados en COCO y se entrenó durante hasta 100 épocas en una única GPU, con imágenes redimensionadas a 640 píxeles, en la plataforma EVREN.

El conjunto de entrenamiento procede del dataset `berkimren/breast-cancer-nuclei-phase-contrast-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.25129361), compuesto por 108 imágenes de contraste de fase de células MDA-MB-231 y HCC38: 96 parches de 160x160 px y 12 fotogramas completos de 1408x1040 px, con 1.206 núcleos en total. Las máscaras se propusieron con Cellpose-SAM sobre el canal de fluorescencia y se revisaron manualmente en micro-SAM; la entrada del modelo es únicamente el canal de contraste de fase. Las imágenes de 16 bits se normalizaron a PNG de 8 bits (percentiles 1-99,8) y las máscaras de instancia se convirtieron a polígonos. La partición se hizo por campo de visión (24 / 24 / 60) e incluye 32 parches vacíos. No se incluyeron las etiquetas automáticas sin revisar del dataset original.

## Capacidades
- Segmentación de instancias de núcleos celulares en imágenes de microscopía de contraste de fase.
- Detección de cajas delimitadoras asociadas a cada instancia segmentada.
- Clase única (`nucleus`), sin distinción entre tipos celulares ni estados.
- Inferencia sobre imágenes individuales a 640 px mediante `model.predict`.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo de pensamiento ni procesamiento de audio o vídeo nativo.

## Casos de uso
- Conteo exploratorio de núcleos en cultivos celulares: el modelo puede servir como primer filtro para localizar núcleos en imágenes de contraste de fase, aunque la baja precisión (19,2 %) exige revisión manual posterior.
- Prototipado de pipelines de análisis de imagen biomédica: útil como referencia reproducible para comparar arquitecturas YOLO-SEG frente a Cellpose o micro-SAM en segmentación de núcleos.
- Generación de máscaras candidatas para anotación asistida: las detecciones pueden precargarse en herramientas de anotación y corregirse manualmente, reduciendo el tiempo inicial de etiquetado.
- Investigación sobre dominio de contraste de fase: permite estudiar la brecha de rendimiento entre entrenar con entrada de fase (este modelo) frente a fluorescencia (donde se generaron las máscaras).
- Detección de parches vacíos: al incluir 32 parches sin núcleos en el entrenamiento, el modelo puede emplearse para descartar regiones sin células en cribados preliminares.
- Benchmark de referencia interna: sirve como línea base documentada para medir mejoras al aumentar datos, épocas o resolución en el mismo dataset.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 13,8 % | 13,4 % |
| mAP@50-95 | 4,2 % | 3,7 % |
| Precision | 19,2 % | 21,9 % |
| Recall | 24,0 % | 20,8 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| nucleus | 13,9 % | 18,6 % | 25,0 % |

El model-index declara `box mAP@50 = 0.13756` y `box mAP@50-95 = 0.04181`. No se han publicado resultados de benchmarks frente a otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del modelo (variante S de YOLO26-SEG a 640 px), es previsible que quepa en GPU de consumo, pero no se confirma con datos.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una única GPU en la plataforma EVREN, sin especificar modelo.
- Cabe en GPU de consumo: no confirmado explícitamente; el formato `.pt` de Ultralytics y la resolución de 640 px sugieren viabilidad en tarjetas de gama media, pero no hay medición publicada.
- Opciones de despliegue: librería `ultralytics` (PyTorch). No se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Resolucion | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| breast-cancer-nuclei-phase-contrast-yolo26s-seg-640-v1 | YOLO26S-SEG | 1 (nucleus) | 640 px | 13,8 % (caja) | AGPL-3.0 | Hugging Face |
| Cellpose-SAM | Segmentacion celular generalista | Multiples | Variable | no disponible | no disponible | Repositorio publico |
| micro-SAM | Segmentacion asistida por prompts | Multiples | Variable | no disponible | no disponible | Repositorio publico |

Cellpose-SAM y micro-SAM se citan en la model card como herramientas empleadas para generar y revisar las máscaras del dataset, no como modelos comparados en benchmarks. No hay datos comparativos de rendimiento publicados en la información disponible.

## Limitaciones y advertencias
- Rendimiento muy bajo: mAP@50 de caja del 13,8 % y precisión del 19,2 %; el autor lo describe explícitamente como baseline y no como detector terminado.
- Sesgo de dominio: entrenado solo con dos líneas celulares (MDA-MB-231 y HCC38) y con imágenes normalizadas a 8 bits; no hay garantía de generalización a otras líneas, modalidades o rangos de intensidad.
- Entrada exclusivamente de contraste de fase: no acepta imágenes de fluorescencia, aunque las máscaras de referencia se derivaron de ese canal.
- Riesgo de falsos positivos y falsos negativos elevado por la baja precisión y recall; no apto para uso clínico ni diagnóstico sin validación adicional.
- Restricción de licencia: los pesos son AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics.
- Obligación de atribución: los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de validación independiente.
- No se especifican parámetros totales, cuantizaciones ni requisitos de hardware, lo que dificulta planificar el despliegue.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/berkimren/breast-cancer-nuclei-phase-contrast-yolo26s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/breast-cancer-nuclei-phase-contrast-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.25129361
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/faz-kontrast-mikroskobunda-meme-kanseri-hucre-yolo26s-seg
