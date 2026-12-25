# naxa-developers/roof-material-segmentation

## Resumen

Roof material segmentation es un modelo de segmentacion de imagenes desarrollado por naxa-developers, orientado a la identificacion de materiales de cubierta (tejados) en imagenes aereas o de satelite. Se trata de un fine-tuning del backbone facebook/dinov3-vits16-pretrain-lvd1689m, un Vision Transformer de tamano pequeno (variante S, patch 16) preentrenado por Meta con el dataset LVD-1689M.

El modelo se distribuye en formato ONNX para inferencia y como checkpoint PyTorch para reentrenamiento. La model card advierte explicitamente de que se trata de una version preliminar (v0.1) y que los pesos no son definitivos, por lo que su uso en produccion no esta recomendado todavia.

Su relevancia actual es limitada: el repositorio no registra descargas ni interacciones, y no se publican metricas de evaluacion. Resulta interesante como ejemplo de fine-tuning ligero sobre DINOv3 para tareas geoespaciales, pero debe considerarse un trabajo en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv3 ViT-S/16) adaptado a segmentacion de imagenes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y PyTorch) |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | dinov3-license (licencia DINOv3, categorizada como "other") |
| Formato de pesos | ONNX (`roof-material-segmentation.onnx`) y PyTorch (`roof-material-segmentation.pt`) |

## Arquitectura y entrenamiento

El modelo parte de facebook/dinov3-vits16-pretrain-lvd1689m, un Vision Transformer de la familia DINOv3 con patch de 16x16 y preentrenado de forma auto-supervisada sobre el conjunto LVD-1689M. Sobre ese backbone se ha aplicado un fine-tuning para segmentacion de materiales de cubierta, con una cabeza de segmentacion cuya estructura concreta no se detalla en la model card.

No se especifican el numero de imagenes de entrenamiento, la composicion del dataset, el numero de clases de materiales ni si se emplearon tecnicas de aumento de datos o regularizacion. La model card indica unicamente que el entrenamiento sigue en curso y que los pesos publicados son preliminares. No se documenta ninguna innovacion tecnica adicional mas alla del uso del backbone DINOv3.

## Capacidades

- Segmentacion de imagenes orientada a materiales de cubierta en imagenes aereas o de satelite.
- Inferencia mediante ONNX Runtime, lo que facilita el despliegue en entornos sin PyTorch.
- Reentrenamiento y fine-tuning adicional a partir del checkpoint `.pt`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).
- No se documentan capacidades de vision general mas alla de la segmentacion para la que fue ajustado.

## Casos de uso

- Inventario de cubiertas a escala municipal: el modelo podria clasificar y segmentar materiales de tejado en ortofotos para estudios de rehabilitacion energetica o catastrales, siempre que se complete el entrenamiento y se validen las clases.
- Evaluacion de riesgo de incendio urbano: la identificacion de materiales (teja, chapa, fibrocemento) en imagenes aereas permite priorizar inspecciones en zonas con mayor carga combustible.
- Analisis de amianto en cubiertas: si el modelo incluye una clase de fibrocemento, podria apoyar campanas de deteccion temprana, aunque requeriria validacion experta por la sensibilidad del caso.
- Integracion en pipelines GIS: al exportarse en ONNX, puede incrustarse en flujos de procesamiento por lotes de ortofotos junto a bibliotecas como GDAL o rasterio para generar capas vectoriales de materiales.
- Monitorizacion de cambios en cubiertas: comparando segmentaciones entre vuelos de distintas fechas se podrian detectar reformas o sustituciones de material en edificios.
- Prototipado de investigacion en teledeteccion: como punto de partida para experimentos de fine-tuning sobre DINOv3 en tareas de segmentacion semantica de alta resolucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 0,4 GB, por lo que la inferencia en ONNX deberia caber holgadamente en GPUs consumer de 4-8 GB, aunque no se confirma.
- GPU recomendadas: no disponible. Por el tamano del backbone (ViT-S/16), es razonable esperar que funcione en RTX 3060, RTX 4060 o superiores, asi como en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer: previsiblemente si, aunque no hay datos oficiales.
- Opciones de despliegue: ONNX Runtime (formato principal distribuido), PyTorch para fine-tuning. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| roof-material-segmentation | no disponible (backbone ViT-S/16) | no aplica | sin benchmarks publicados | dinov3-license | Hugging Face, v0.1 preliminar |
| facebook/dinov3-vits16-pretrain-lvd1689m | no disponible en la informacion | no aplica | no disponible en la informacion | dinov3-license | Hugging Face (modelo base) |
| Otros segmentadores de cubiertas | no disponible | no aplica | no disponible | no disponible | no disponible |

La comparativa con alternativas especificas de segmentacion de materiales de cubierta no esta disponible en la informacion proporcionada. El unico punto de referencia claro es su modelo base, DINOv3 ViT-S/16, del que hereda arquitectura y licencia.

## Limitaciones y advertencias

- Version preliminar: la model card advierte de que el modelo sigue entrenandose y los pesos no son finales; no debe usarse en produccion.
- Sin metricas: no hay benchmarks, matriz de confusion ni evaluacion por clase, por lo que se desconoce su precision real.
- Sesgos desconocidos: no se documenta la distribucion geografica ni las condiciones de iluminacion del dataset de entrenamiento, lo que puede provocar sesgos en regiones o tipos de cubierta no representados.
- Riesgo de alucinacion visual: como todo segmentador, puede asignar clases erroneas en cubiertas ambiguas, parcialmente ocultas o con resolucion insuficiente.
- Restricciones de licencia: los pesos derivan de DINOv3 y estan sujetos a la DINOv3 License, que debe revisarse antes de cualquier uso comercial.
- Sin soporte textual ni multilingue: es un modelo exclusivamente visual; no aplica a tareas de lenguaje.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, sin evidencia de uso comunitario ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/naxa-developers/roof-material-segmentation
- Modelo base: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Licencia DINOv3: https://huggingface.co/naxa-developers/roof-material-segmentation/blob/main/LICENSE-DINOv3.md
