# FishingROV/scallop-cascade-v1

## Resumen

FishingROV/scallop-cascade-v1 es un sistema en cascada de dos etapas para la deteccion y clasificacion de vieiras (Pecten maximus) en imagenes de fondo marino, desarrollado por el proyecto FishingROV. Combina un detector transformer D-FINE-X, ajustado para maxima exhaustividad (recall), con un clasificador SwinV2-B 384 que etiqueta cada recorte como king, queen, dead o not a scallop, actuando esta ultima clase como compuerta para rechazar falsos positivos. La puntuacion final surge de una politica fija de combinacion de scores, congelada el 17 de octubre de 2026 sobre datos de validacion de imagen fija unicamente.

El modelo resuelve un problema concreto de biologia marina y pesca: la identificacion automatica de especies de vieira en imagenes de video submarino de arrastre, un paso previo necesario para cualquier evaluacion de stock. Se distribuye en formato ONNX (opset 17) y safetensors, con codigo de inferencia en numpy y onnxruntime sin dependencia de PyTorch, lo que facilita su despliegue en entornos embebidos.

Es relevante ahora porque se trata de una publicacion de investigacion provisional (diciembre de 2026) que prioriza la reproducibilidad: incluye checksums, configuracion de entrenamiento, politica de operacion congelada y un kit de reproduccion. Sin embargo, sus pesos de detector tienen terminos de licencia poco claros por herencia del preentrenamiento en Objects365, lo que limita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada de dos etapas: detector D-FINE-X (transformer) + clasificador SwinV2-B 384 (Swin Transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors y ONNX; se sugiere conversion propia a RKNN para Rockchip) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Mixta: clasificador MIT; pesos del detector con terminos poco claros (license: other, license_name: mit-classifier-detector-terms-unclear) |
| Formato de pesos | safetensors, ONNX (opset 17), ONNX con batch dinamico para el clasificador |

## Arquitectura y entrenamiento

La primera etapa es un detector D-FINE-X afinado desde un checkpoint publico preentrenado en Objects365 y COCO, con cuatro clases: king, queen, dead y maybe scallop. Trabaja sobre paneles de 1280x1280 obtenidos al dividir cada fotograma de 1920x1080 en dos paneles solapados (x 0-1080 y x 840-1920), y fusiona las cajas a traves de la costura. La segunda etapa es un clasificador SwinV2-B con ventana 12to24 de 192 a 384 pixeles (configuracion timm `swinv2_base_window12to24_192to384`), que recibe un recorte cuadrado ajustado alrededor de cada caja, reescalado 1,15x y recortado al centro a 384x384, y asigna una de las cuatro clases finales.

Los pesos se entrenaron sobre el dataset abierto del estudio de vieiras de UHI Shetland y la Universidad de St Andrews (Harlow, Ovchinnikova y James, 2023 y 2025), compuesto por imagenes fijas de video de arrastre escoces en 1080p. No se especifica en la informacion disponible el numero de tokens ni la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo de vision). La innovacion destacable es el diseno en cascada con clase de rechazo explicita y la exportacion verificada a ONNX: en 50 fotogramas de validacion (100 paneles), el detector ONNX encontro las mismas 125 detecciones que PyTorch con score >= 0,2 (misma clase, IoU de caja >= 0,9, diferencia maxima de score 0,00001), y el clasificador ONNX coincidio en la clase top para los 500 recortes de prueba (diferencia maxima de probabilidad 0,000003).

## Capacidades

- Deteccion de objetos en imagenes submarinas: localiza candidatos a vieira con ajuste orientado a recall.
- Clasificacion de especie y estado: asigna king, queen, dead o not a scallop a cada recorte.
- Rechazo de falsos positivos mediante la clase not a scallop como compuerta.
- Combinacion de scores detector-clasificador segun una politica fija (`operating_point.json`).
- Procesamiento por paneles con fusion de cajas a traves de la costura entre paneles solapados.
- Inferencia sin PyTorch: numpy + onnxruntime, sin `torch.load` ni pickles.
- Exportacion ONNX con batch 1 y variante de batch dinamico para el clasificador.
- Conversion a RKNN para placas Rockchip mediante script propio (no incluida en el repo).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Revision asistida de imagenes de arrastre: el sistema propone cajas y etiquetas sobre cada fotograma de 1920x1080 y un revisor humano valida cada propuesta, reduciendo el trabajo manual de anotacion en estudios de vieira.
- Preetiquetado para nuevos datasets: dado que el detector esta ajustado a recall, sus propuestas sirven como punto de partida para anotadores que corrigen y completan etiquetas antes del entrenamiento de modelos propios.
- Monitorizacion de caladeros con recalibracion previa: sobre camaras y condiciones similares a las del entrenamiento (video de arrastre escoces en 1080p), puede generar recuentos preliminares por especie y estado que alimenten analisis exploratorios, siempre con validacion humana.
- Despliegue en embarcaciones con hardware embebido: la exportacion ONNX y la ruta de conversion a RKNN permiten ejecutar la cascada en placas Rockchip de bajo consumo para procesar imagen a bordo sin conexion.
- Verificacion y auditoria de resultados publicados: los pesos del detector se liberan para que terceros reproduzcan las detecciones sobre las imagenes publicas de test de Zenodo y comparen con los resultados del proyecto.
- Investigacion en vision submarina: la cascada sirve como linea base reproducible (config de entrenamiento, checksums, politica congelada) para comparar nuevas arquitecturas de deteccion y clasificacion en este dominio.
- Filtrado de imagenes en archivos historicos: el clasificador, con licencia MIT, puede reutilizarse de forma independiente para etiquetar recortes ya detectados en grandes archivos de video, descartando los que no son vieiras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente comprobaciones de exportacion (coincidencia ONNX frente a PyTorch en 50 fotogramas de validacion y 500 recortes de prueba), que no constituyen metricas de precision del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 1,6 GB, lo que da una cota superior del orden de magnitud de los pesos, pero no se detalla el reparto entre detector y clasificador.
- GPU recomendadas: no especificadas. El detector procesa entradas de 1x3x1280x1280 y el clasificador 1x3x384x384 en ONNX opset 17, batch 1 (o batch dinamico en el clasificador).
- GPU de consumo: no se confirma compatibilidad con GPU consumer; la model card orienta el despliegue tambien hacia placas Rockchip mediante conversion propia a RKNN.
- Opciones de despliegue: onnxruntime (via `example_infer.py` y `reproduce/cascade_core.py`), conversion a RKNN con `scripts/convert_onnx_to_rknn.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision).
- Latencia y throughput: no disponibles.
- Requisitos de software: numpy, Pillow y onnxruntime (`requirements.txt`); verificacion de integridad con `sha256sum -c SHA256SUMS.txt`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de deteccion o clasificacion de vieiras ni con detectores genericos de referencia.

## Limitaciones y advertencias

- Publicacion de investigacion provisional: no es un metodo de prospeccion validado ni una herramienta de evaluacion de stock.
- Entrenado solo con imagenes fijas de archivo de video de arrastre escoces en 1080p; se espera que necesite recalibracion y probablemente reentrenamiento con camaras, iluminacion, tipos de fondo o profundidades distintos.
- Los pesos del detector (`dfine_x_1280.*`) tienen terminos de licencia poco claros por herencia del preentrenamiento en Objects365 (y COCO); no deben usarse en productos, servicios comerciales ni en nada que se necesite conservar. Esta previsto un reentrenamiento completo para el verano de 2027 si el proyecto recibe financiacion.
- El clasificador (`swinv2b_384.*`) es MIT y no presenta ese problema de licencia.
- Toda salida debe tratarse como una propuesta para revision humana.
- Riesgo de falsos positivos y negativos no cuantificado en la informacion disponible; la politica de operacion se ajusto solo sobre validacion de imagen fija.
- `decoder.anchors` contiene valores `inf` de forma intencionada (posiciones de ancla no usadas por D-FINE); el resto de tensores y las salidas ONNX son finitos.
- Solo se distribuyen safetensors y ONNX; no hay ficheros pickle `.pt`/`.pth`, TorchScript ni `.rknn`, y el codigo de ejemplo nunca llama a `torch.load`.
- Los resultados publicados en fishingrov.com son resumidos y provisionales; la model card no anade nuevas afirmaciones de precision.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FishingROV/scallop-cascade-v1
- Resultados del proyecto: https://fishingrov.com
- Script de conversion ONNX a RKNN: https://github.com/DavidFixMitchell/FishingROV/blob/main/scripts/convert_onnx_to_rknn.py
- Dataset (2023): Harlow L, Ovchinnikova K, James M. Data for Scallop (Pecten maximus) Identification in Natural Marine Habitats: A NetHarn Model Approach. Zenodo. https://doi.org/10.5281/zenodo.10156830 (CC BY 4.0)
- Dataset (2025): Harlow L, Ovchinnikova K, James M. Neural network-based identification for scallop... (referencia truncada en la model card; enlace completo no disponible)
