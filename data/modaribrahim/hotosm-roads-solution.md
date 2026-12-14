# ModarIbrahim/hotosm-roads-solution

## Resumen

`ModarIbrahim/hotosm-roads-solution` es un conjunto de cuatro modelos de segmentación de carreteras en imágenes de teledetección, publicados por el usuario ModarIbrahim como solución al reto Zindi HOTOSM African Highway Segmentation (puesto 2 en la tabla de clasificación privada). No es un modelo de lenguaje ni un modelo fundacional único: es un paquete de pesos PyTorch (state dicts) que deben cargarse con el código de inferencia del repositorio (`src/predict.py`).

La solución combina tres variantes de U-Net con encoder ConvNeXt (Large y Small) y un ajuste fino de SAM 2.1 con encoder Hiera-Large, combinados mediante un ensamblado ponderado (pesos de mezcla 4, 3, 1 y 1). El problema que resuelve es la extracción automática de la red viaria a partir de ortoimágenes, una tarea crítica para cartografía humanitaria y planificación en regiones con datos incompletos.

Su relevancia es acotada: se trata de un artefacto de competición con 0 descargas y 0 likes en el momento de la consulta, sin model card técnica detallada ni resultados de benchmarks publicados. Resulta útil como referencia reproducible de una arquitectura de ensamblado para segmentación de carreteras, no como modelo listo para producción sin revisión del código asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado de 4 modelos: 3 x U-Net con encoder ConvNeXt (Large/Small) + 1 x SAM 2.1 con encoder Hiera-Large y decoder |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, segmentación por píxel) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch state dict, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no aplica (entrada de imagen) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch state dict (`.pt`) |

## Arquitectura y entrenamiento

El paquete contiene cuatro checkpoints: `model1_convnext_large_ep5.pt` (U-Net con encoder ConvNeXt-Large, peso de mezcla 4), `model2_convnext_small_ep10.pt` (U-Net con encoder ConvNeXt-Small, peso 3), `model3_convnext_large_ep4.pt` (U-Net con encoder ConvNeXt-Large, peso 1) y `model4_sam2_finetune.pt` (SAM 2.1 con encoder Hiera-Large más decoder, peso 1). La predicción final es una combinación ponderada de las salidas de los cuatro modelos, lo que aporta diversidad de arquitectura y de resolución de encoder.

Los encoders preentrenados proceden de ConvNeXt (timm, preentrenado en ImageNet) y de SAM 2.1 (Meta, licencia Apache-2.0). El ajuste fino se realizó sobre los datos del reto Zindi HOTOSM African Highway Segmentation (CC BY-SA 4.0) y sobre SpaceNet-3 Roads (CC BY-SA 4.0, SpaceNet / AWS Open Data). No se especifican en la información disponible el número de épocas completas, el tamaño del dataset, la resolución de entrada, la función de pérdida ni si hubo aumentos de datos o técnicas de post-procesado (por ejemplo, esqueletización o umbralización adaptativa).

## Capacidades

- Segmentación binaria o multiclase de carreteras sobre imágenes de satélite o aérea (pipeline `image-segmentation`).
- Detección de trazados viarios en entornos con fondo complejo gracias a la combinación de un encoder convolucional moderno (ConvNeXt) y un encoder de segmentación de propósito general (SAM 2.1).
- Robustez por ensamblado: la mezcla ponderada de cuatro modelos reduce la varianza frente a un único checkpoint.
- Inferencia por píxel sobre recortes de imagen; no procesa texto ni mantiene estado conversacional.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se documentan modos especiales (thinking, visión multimodal con texto, audio) ni API de servidor.

## Casos de uso

- Cartografía humanitaria: generar capas de carreteras para zonas de África con datos de OpenStreetMap incompletos, usando los cuatro checkpoints en ensamblado para producir máscaras binarias que luego se vectorizan y se revisan manualmente antes de subirlas a OSM.
- Actualización de mapas tras eventos: comparar la máscara predicha sobre imágenes post-desastre con la red viaria previa para identificar tramos cortados o nuevos accesos, aprovechando que el modelo está entrenado sobre datos de SpaceNet-3 y del reto HOTOSM.
- Control de calidad de datasets: usar el ensamblado como detector de discrepancias entre la etiqueta existente y la predicción, priorizando recortes para revisión humana en proyectos de anotación.
- Planificación logística en zonas rurales: extraer la red de caminos a partir de ortoimágenes para estimar rutas de acceso en estudios de viabilidad, con la cautela de que la salida requiere post-procesado y validación.
- Investigación en segmentación: servir como línea base reproducible (código `src/predict.py` más pesos) para comparar arquitecturas U-Net/ConvNeXt frente a SAM 2.1 en tareas de extracción viaria.
- Análisis de cambio multitemporal: aplicar el modelo a imágenes de distintas fechas y calcular la diferencia de máscaras para cuantificar expansión o pérdida de red viaria, siempre que la resolución y la georreferenciación sean consistentes.
- Prototipado de pipelines de teledetección: integrar los state dicts en un flujo PyTorch existente para validar la ganancia del ensamblado frente a un único U-Net antes de invertir en entrenamiento propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la solución alcanzó el puesto 2 en la tabla de clasificación privada del reto Zindi HOTOSM African Highway Segmentation, sin métrica numérica asociada (por ejemplo, IoU o F1) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa, un U-Net con encoder ConvNeXt-Large en precisión FP32 suele requerir del orden de 2 a 4 GB de VRAM para recortes de 512x512, y SAM 2.1 Hiera-Large añade varios GB adicionales; estas cifras son estimaciones y no están confirmadas en la model card.
- GPU recomendadas: no disponibles. Por el tamaño de los encoders, cabría esperar buen rendimiento en GPU de gama alta (A100, H100, RTX 4090) y viabilidad en GPU de consumo con 8-12 GB si se reduce el tamaño de recorte.
- Cabe en GPU de consumo: probablemente sí en RTX 3060/4060 o superiores con recortes moderados, aunque no está verificado en la documentación.
- Opciones de despliegue: inferencia en PyTorch con el código del repositorio (`src/predict.py`). No se publican versiones ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a un modelo de segmentación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ModarIbrahim/hotosm-roads-solution | Ensamblado U-Net + SAM 2.1 para segmentación de carreteras | no disponible | no aplica | Puesto 2 en leaderboard privado Zindi (sin métrica publicada) | CC BY-SA 4.0 | Hugging Face, 0 descargas |
| SpaceNet-3 Roads baselines | Modelos de segmentación de carreteras publicados por SpaceNet | no disponible | no aplica | Métricas publicadas en el reto SpaceNet-3 | Varía según baseline (habitualmente permisiva) | Repositorios SpaceNet / AWS Open Data |
| SAM 2.1 (Meta) | Modelo fundacional de segmentación de imágenes y vídeo | no disponible en la información proporcionada | no aplica | Métricas publicadas por Meta en su model card | Apache-2.0 | Hugging Face / Meta |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas específicas de segmentación viaria; los modelos citados son referencias de la misma categoría pero no se han comparado numéricamente con este paquete en la información disponible.

## Limitaciones y advertencias

- Artefacto de competición: los pesos son state dicts que dependen del código del repositorio (`src/predict.py`); no hay pipeline estándar de `transformers` ni de `timm` listo para usar.
- Sin métricas publicadas: no se conocen IoU, F1 ni precisión/recall en el leaderboard ni en conjuntos externos, lo que impide evaluar su generalización.
- Dominio restringido: entrenado sobre datos del reto HOTOSM (África) y SpaceNet-3 Roads; el rendimiento fuera de esos dominios (otras resoluciones, sensores, condiciones atmosféricas) es incierto.
- Riesgo de sesgo geográfico y de sensor: la red viaria y las condiciones de imagen de las regiones de entrenamiento condicionan las predicciones.
- Licencia CC BY-SA 4.0: permite uso comercial pero obliga a atribución y a compartir obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- Dependencias de licencias de terceros: los encoders ConvNeXt (timm, ImageNet) y SAM 2.1 (Apache-2.0) imponen sus propias condiciones que deben respetarse al redistribuir.
- Sin versiones cuantizadas ni optimizadas: no hay pesos en ONNX, TensorRT o formatos de bajo consumo, lo que complica el despliegue en entornos de producción.
- Sin soporte de texto ni de instrucciones: no es un modelo de lenguaje y no debe emplearse en tareas de generación o razonamiento.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/ModarIbrahim/hotosm-roads-solution
- Reto Zindi HOTOSM African Highway Segmentation: no disponible en la información proporcionada
- SpaceNet-3 Roads (SpaceNet / AWS Open Data): no disponible en la información proporcionada
- ConvNeXt (timm): no disponible en la información proporcionada
- SAM 2.1 (Meta): no disponible en la información proporcionada
