# Fahilaly/ML-Aircraft-Identification

## Resumen

ML-Aircraft-Identification es un conjunto de pesos entrenados para la identificación de aeronaves militares y civiles, desarrollado por el usuario Fahilaly como parte del proyecto de grupo AI4201. El repositorio no contiene un modelo único, sino cinco archivos de pesos organizados en dos pipelines: uno militar y otro civil. Cada pipeline combina un detector YOLO11s (denominado "finder") que localiza aeronaves en la imagen con un clasificador basado en DINOv2 ViT-B/14 (denominado "namer") que asigna la clase concreta.

La relevancia del proyecto es acotada: se trata de un trabajo académico con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y con documentación limitada a la model card y al repositorio de GitHub asociado. Aun así, resulta interesante como ejemplo de pipeline en dos etapas (detección más clasificación fina) aplicado a un dominio con clases muy desbalanceadas y visualmente sutiles, como son los tipos de aeronaves.

El tamaño total del repositorio es de 1,1 GB, lo que es coherente con almacenar varios pesos de YOLO11s y de DINOv2 ViT-B/14. No se dispone de información sobre arquitectura de despliegue, cuantizaciones publicadas ni idiomas, ya que el modelo es puramente visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline en dos etapas: detector YOLO11s (finder) + clasificador DINOv2 ViT-B/14 (namer) |
| Parametros totales | no disponible (depende del archivo; YOLO11s y ViT-B/14 tienen orden de magnitud de decenas de millones cada uno) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (solo se publican pesos .pt) |
| Idiomas soportados | no disponible (modelo visual, sin componente de texto) |
| Licencia | no disponible en la model card; los pesos derivan de YOLO11 (AGPL-3.0) y DINOv2 (Apache-2.0), lo que condiciona la redistribución |
| Formato de pesos | .pt (PyTorch, formato Ultralytics para YOLO y checkpoint de DINOv2) |

## Arquitectura y entrenamiento

El pipeline militar usa `military/find_s960_best.pt`, un YOLO11s de una sola clase entrenado a 960 píxeles, que localiza aeronaves en la imagen. La clasificación la realiza `military/namer_vitb336_best.pt`, un DINOv2 ViT-B/14 con 114 clases (103 tipos militares y 11 familias de aerolíneas). El pipeline civil replica el esquema con `civil/det_s960_v2_best.pt` como detector y dos variantes de clasificador: `civil/cls_vitb336_v3other_best.pt` (11 familias más una clase "other") y `civil/cls_vitb336_v4aug_final.pt`, con la misma arquitectura pero augmentación más agresiva.

El entrenamiento se realizó sobre el Military Aircraft Detection Dataset de Kaggle (subido por a2015003713). No se especifican en la información disponible el número de épocas, el tamaño del dataset, la composición exacta ni si hubo ajuste fino adicional sobre DINOv2 más allá de la cabeza de clasificación. Tampoco se documenta el uso de técnicas como decodificación especulativa, atención lineal o destilación. La innovación principal es la separación explícita entre localización y clasificación fina, que permite reutilizar el detector y sustituir el clasificador sin reentrenar todo el pipeline.

## Capacidades

- Detección de aeronaves en imágenes mediante YOLO11s a resolución de 960 píxeles.
- Clasificación de 103 tipos de aeronaves militares y 11 familias de aerolíneas en el pipeline militar.
- Clasificación de 11 familias de aerolíneas civiles más una clase "other" en el pipeline civil.
- Dos variantes de clasificador civil con distinto nivel de augmentación, lo que permite comparar robustez.
- Procesamiento de imagen estática (no se documenta soporte de vídeo en tiempo real).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Identificación de aeronaves en fotografías de aviación: el pipeline detector más clasificador permite etiquetar automáticamente imágenes de spotting con el tipo militar o la familia de aerolínea, usando el detector para recortar la aeronave y el namer para asignar la clase.
- Catalogación de archivos fotográficos históricos: dadas las 114 clases militares, el modelo puede asistir en la organización de colecciones de fotografía aérea militar, con revisión humana posterior dado el 90,1 % de acierto reportado.
- Análisis de imágenes satelitales o aéreas de baja resolución: el detector a 960 píxeles está pensado para objetos pequeños en la imagen, lo que encaja con escenas donde la aeronave ocupa una fracción reducida del encuadre.
- Investigación académica en clasificación fina: el par de clasificadores civiles (v3 y v4aug) permite estudiar el efecto de la augmentación en un dominio con clases visualmente próximas, como familias de Airbus y Boeing.
- Prototipado de sistemas de vigilancia o monitorización: el detector de una sola clase puede integrarse en un pipeline mayor que primero localice aeronaves y después consulte el clasificador, aunque el uso en producción requeriría validación adicional.
- Docencia y reproducción de experimentos: al publicarse pesos, código, informe e instrucciones en GitHub, el proyecto sirve como caso práctico de pipeline detección más clasificación con YOLO11 y DINOv2 para cursos de visión por computador.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son los del conjunto de test del proyecto:

| Tarea | Metrica | Valor |
|---|---|---|
| Pipeline militar | Porcentaje de aeronaves identificadas | 90,1 % |
| Pipeline militar | Precision | 91,3 % |
| Pipeline civil (familias de aerolíneas) | Porcentaje identificado | 86,1 % |
| Pipeline civil (familias de aerolíneas) | Precision | 80,3 % |

No se han publicado resultados de benchmarks estándar (ImageNet, COCO, etc.) en la información disponible, ni comparaciones con otros modelos de identificación de aeronaves.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un YOLO11s en FP32 ocupa del orden de decenas de MB y un ViT-B/14 en FP32 alrededor de 350 MB de pesos, por lo que el pipeline completo cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM debería poder ejecutar ambos modelos en FP32; una RTX 3060 o superior es suficiente para inferencia interactiva.
- Cabe en GPU de consumo: sí, previsiblemente en modelos como RTX 3060, RTX 4060, RTX 4090 y equivalentes.
- Opciones de despliegue: los pesos son .pt, por lo que el despliegue natural es PyTorch con Ultralytics para el detector y timm o el código de DINOv2 para el clasificador. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos visuales de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ML-Aircraft-Identification (este) | Detección + clasificación | 103 militares + 11 familias | 960 px | no disponible (derivados AGPL-3.0 y Apache-2.0) | Hugging Face, 0 descargas |
| YOLO11 (Ultralytics) | Detección genérica | 80 clases COCO | configurable | AGPL-3.0 | Ampliamente disponible |
| DINOv2 ViT-B/14 (Meta) | Backbone visual auto-supervisado | no aplica (features) | 518 px nativo | Apache-2.0 | Ampliamente disponible |

No se conocen en la información disponible otros modelos públicos específicos de identificación fina de aeronaves militares con los que comparar directamente.

## Limitaciones y advertencias

- No se declara licencia en la model card. Al derivar de YOLO11 (AGPL-3.0), el uso comercial y la redistribución están sujetos a esa licencia, lo que puede obligar a liberar el código que lo integre.
- El proyecto es un trabajo académico con cero descargas y cero likes; no hay evidencia de validación independiente ni de mantenimiento.
- Los resultados reportados (90,1 % y 86,1 %) proceden del propio autor y de un único conjunto de test; no hay validación cruzada publicada.
- El clasificador civil tiene una precisión del 80,3 %, lo que implica un porcentaje relevante de falsos positivos en producción.
- Riesgo de sobreajuste al Military Aircraft Detection Dataset de Kaggle, con posible sesgo hacia las condiciones de captura de ese dataset (iluminación, ángulos, resoluciones).
- No se documentan sesgos demográficos ni geográficos, pero al ser un dataset de aeronaves militares puede infrarrepresentar tipos de otros países o épocas.
- No hay información sobre calibración de confianza ni sobre umbrales recomendados para producción.
- Al ser un modelo visual, no aplican limitaciones de contexto o idioma, pero tampoco ofrece explicaciones textuales de sus predicciones.

## Enlaces

- Hugging Face: https://huggingface.co/Fahilaly/ML-Aircraft-Identification
- Repositorio GitHub del proyecto: https://github.com/fahilaly/ML-Aircraft-Identification
- Dataset de entrenamiento (Military Aircraft Detection Dataset, Kaggle, uploader a2015003713): no se proporciona URL directa en la información disponible
- Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- DINOv2 (Meta): https://github.com/facebookresearch/dinov2
