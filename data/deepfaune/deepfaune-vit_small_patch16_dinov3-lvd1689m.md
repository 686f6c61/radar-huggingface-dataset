# DeepFaune/deepfaune-vit_small_patch16_dinov3.lvd1689m

## Resumen

DeepFaune es un clasificador de imágenes para fauna salvaje europea, desarrollado por la iniciativa DeepFaune del CNRS francés. Esta variante concreta utiliza la arquitectura ViT-Small (Vision Transformer Small) con parches de 16x16, inicializada a partir de los pesos de DINOv3 y afinada específicamente para la tarea de clasificación de especies animales en fotografías de cámaras de trampeo. El modelo distingue 40 clases de fauna (mamíferos y aves), desde el lobo y el jabalí hasta micromamíferos y aves genéricas.

El modelo resuelve un problema concreto en ecología y conservación: el procesamiento automático de grandes volúmenes de imágenes capturadas por cámaras trampa, que de otro modo requerirían revisión manual. Se trata de una versión reducida del modelo principal DeepFaune basado en ViT-Large, pensada para ejecutarse en hardware menos potente a costa de una precisión inferior. Es relevante para investigadores y gestores de fauna que necesitan desplegar clasificación de especies en campo o en equipos con recursos limitados.

Con un tamaño de repositorio de 0,1 GB, el modelo se distribuye bajo licencia CC-BY-SA 4.0, lo que permite uso comercial con atribución y compartir bajo la misma licencia. La clasificación se realiza sobre recortes cuadrados de 224x224 píxeles, un tamaño menor que el 256x256 por defecto de DINOv3, elegido para acelerar la inferencia sin pérdida significativa de precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Small, patch size 16), inicializado desde DINOv3 |
| Parametros totales | no disponible (ViT-Small, del orden de 22M según la arquitectura, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | no disponible (repo de 0,1 GB; se infiere compatible con timm/PyTorch, no confirmado) |

## Arquitectura y entrenamiento

El modelo emplea un Vision Transformer de tamaño Small con parches de 16x16 píxeles, inicializado a partir de los pesos preentrenados de DINOv3 (auto-supervisión sobre imágenes). Sobre esa base se realiza un ajuste fino supervisado para la clasificación de 40 clases de fauna. La entrada se procesa a 224x224 píxeles, tamaño elegido explícitamente por los autores para obtener una inferencia más rápida con precisión equivalente respecto al tamaño nativo de DINOv3 (256x256).

Los datos de entrenamiento provienen de la iniciativa DeepFaune y consisten en imágenes de cámaras trampa etiquetadas por especie. La model card proporciona el soporte de entrenamiento por clase, que varía enormemente: desde 616 imágenes para mangosta hasta 484.170 para corzo, pasando por 370.657 para ciervo rojo y 292.876 para jabalí. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un clasificador de imágenes). No se documentan innovaciones técnicas adicionales más allá del uso de DINOv3 como inicialización y el ajuste a 224x224.

## Capacidades

- Clasificación de imágenes de fauna salvaje en 40 clases: bisonte, tejón, íbice, castor, ciervo rojo, chacal dorado, gamuza, gato, cabra, corzo, perro, perro mapache, gamo, ardilla, alce, équido, gineta, glotón, erizo, lagomorfo, lobo, nutria, lince, mangosta, marmota, micromamífero, muflón, oveja, mustélido, ave, oso, puercoespín, nutria (ragondin), rata almizclera, mapache, zorro, zorro ártico, reno, jabalí y vaca.
- Clasificación de imagen única (pipeline image-classification).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un clasificador de imágenes, no un modelo generativo).
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales más allá de la clasificación visual.

## Casos de uso

- Monitorización de fauna con cámaras trampa: el modelo procesa lotes de imágenes capturadas en campo y asigna una especie a cada recorte, reduciendo drásticamente el tiempo de revisión manual en estudios de biodiversidad.
- Seguimiento de poblaciones de ungulados: para clases con alto soporte de entrenamiento como corzo, jabalí o ciervo rojo, el modelo permite estimar frecuencias de avistamiento y ocupación del territorio con precisión alta (recall superior al 93% en test fuera de muestra).
- Detección de especies protegidas o invasoras: clases como lince, oso o mapache pueden monitorizarse en proyectos de conservación, aunque con la cautela de las limitaciones de recall por clase.
- Despliegue en hardware de campo: al ser ViT-Small, puede ejecutarse en dispositivos con recursos limitados (Raspberry Pi con acelerador, mini-PC, portátiles sin GPU dedicada), lo que facilita su uso en estaciones de campo o vehículos de investigación.
- Filtrado previo en pipelines de ecología: actuar como primer clasificador para descartar imágenes vacías o separar aves de mamíferos antes de un análisis más fino con modelos mayores.
- Educación y divulgación: aplicación para identificar especies en imágenes de cámaras trampa en contextos de ciencia ciudadana, con la ventaja de su licencia abierta CC-BY-SA 4.0.
- Investigación en visión por computador: servir como baseline ligero para experimentos de clasificación fine-grained en dominios de fauna, comparando con la versión ViT-Large del mismo proyecto.

## Benchmarks y rendimiento

La model card proporciona el recall por clase en un conjunto de test fuera de muestra. Se reproduce a continuación la tabla completa tal como aparece en la información disponible.

| Clase | Recall (test fuera de muestra) | Soporte test | Soporte entrenamiento |
|---|---|---|---|
| bisonte | 99,63% | 4604 | 56951 |
| tejón | 96,18% | 7490 | 110525 |
| íbice | NA | 0 | 10918 |
| castor | 95,71% | 70 | 7542 |
| ciervo rojo | 93,55% | 126686 | 370657 |
| chacal dorado | 72,85% | 2394 | 10449 |
| gamuza | 92,07% | 5674 | 139071 |
| gato | 90,50% | 22263 | 63646 |
| cabra | 52,63% | 1237 | 6442 |
| corzo | 95,69% | 63557 | 484170 |
| perro | 88,73% | 2422 | 54548 |
| perro mapache | 87,77% | 556 | 19099 |
| gamo | 86,05% | 1176 | 244446 |
| ardilla | 97,94% | 2426 | 28598 |
| alce | 92,33% | 6372 | 61257 |
| équido | 67,90% | 2966 | 43051 |
| gineta | 93,82% | 2524 | 917 |
| glotón | 91,53% | 5465 | 3494 |
| erizo | 87,69% | 65 | 718 |
| lagomorfo | 97,42% | 17980 | 76669 |
| lobo | 93,29% | 2383 | 37136 |
| nutria | 100,00% | 2 | 2325 |
| lince | 98,85% | 1047 | 10741 |
| mangosta | 86,96% | 23 | 616 |
| marmota | 85,39% | 1485 | 2338 |
| micromamífero | 92,06% | 403 | 35596 |
| muflón | 72,38% | 7848 | 4758 |
| oveja | 95,29% | 6546 | 197586 |
| mustélido | 93,87% | 5836 | 31782 |
| ave | 98,64% | 57884 | 213822 |
| oso | 86,58% | 3732 | 13091 |
| puercoespín | 96,39% | 581 | 9319 |
| nutria (ragondin) | 62,60% | 770 | 1303 |
| rata almizclera | 37,50% | 24 | 1444 |
| mapache | 81,90% | 11419 | 60071 |
| zorro | 92,40% | 49444 | 254662 |
| zorro ártico | 87,72% | 8746 | 336544 |
| reno | 96,53% | 518 | 11906 |
| jabalí | 95,84% | 172129 | 292876 |
| vaca | 87,39% | 7647 | 148429 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un clasificador de imágenes, no de un modelo de lenguaje. No se proporcionan métricas globales agregadas (accuracy, F1) más allá del recall por clase.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al tratarse de un ViT-Small (repo de 0,1 GB), la huella de memoria es reducida y probablemente inferior a 1 GB en FP32, aunque este dato no está confirmado por los autores.
- GPU recomendadas: no especificadas. Por el tamaño del modelo, cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU es suficiente para inferencia por lotes.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2 GB de VRAM; también es viable en CPU.
- Opciones de despliegue: el código mínimo de la model card usa PyTorch, timm, torchvision y OpenCV. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles. Los autores indican que el ajuste a 224x224 se eligió para acelerar la inferencia respecto a 256x256, pero no publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepFaune ViT-Small (este modelo) | ViT-Small patch16 DINOv3 | no disponible | 224x224 | Recall variable por clase (37,5%–100%) | CC-BY-SA 4.0 | Hugging Face |
| DeepFaune ViT-Large | ViT-Large patch16 DINOv3 | no disponible | no disponible | Superior al ViT-Small según los autores | no disponible en la información | Hugging Face |
| Otros clasificadores de fauna | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con la versión ViT-Large del mismo proyecto, que los autores describen como de mayor rendimiento pero más exigente en hardware. No se dispone de datos de benchmarks de terceros para establecer comparaciones cuantitativas con otros clasificadores de fauna.

## Limitaciones y advertencias

- Rendimiento inferior a la versión ViT-Large del mismo proyecto, tal como advierten explícitamente los autores.
- Recall muy bajo en varias clases: rata almizclera (37,50%), cabra (52,63%), nutria/ragondin (62,60%), équido (67,90%), chacal dorado (72,85%) y muflón (72,38%). Estas clases no son fiables para uso en producción sin revisión humana.
- Clases con soporte de test muy reducido o nulo (íbice: 0 muestras; nutria: 2 muestras; mangosta: 23; rata almizclera: 24), lo que hace que sus métricas sean poco representativas.
- Riesgo de confusión entre especies morfológicamente similares (por ejemplo, cabra/oveja/muflón, o zorro/zorro ártico), agravado por el menor tamaño del modelo.
- Sesgos potenciales derivados de la composición del dataset de entrenamiento (distribución desigual de clases, posible sobrerrepresentación de especies europeas comunes).
- No es un modelo generativo: no admite prompts, tool calling ni razonamiento; su uso está limitado a clasificación de imágenes.
- Licencia CC-BY-SA 4.0: permite uso comercial con atribución, pero obliga a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- No se documentan limitaciones de idioma (no aplica) ni restricciones adicionales de uso comercial más allá de la licencia.
- Para producción, se recomienda validar el rendimiento en el dominio específico de despliegue (tipo de cámara, iluminación, geografía) antes de confiar en las predicciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepFaune/deepfaune-vit_small_patch16_dinov3.lvd1689m
- Modelo DeepFaune ViT-Large: https://huggingface.co/DeepFaune/deepfaune-vit_large_patch16_dinov3.lvd1689m
- Iniciativa DeepFaune (CNRS): https://www.deepfaune.cnrs.fr/en/
