# domi29/vit-table-segmentation-geometry-aware

## Resumen

`domi29/vit-table-segmentation-geometry-aware` es un modelo de segmentacion semantica basado en un Vision Transformer encoder-decoder (VitED) de 87,6 millones de parametros, desarrollado por Dominik Hommer y Stefanie Vogl y publicado en la revista *Array* (volumen 32, 2026). Su tarea es segmentar las regiones de celda en imagenes de tablas, un paso previo imprescindible para reconstruir la estructura de tablas en pipelines de document AI.

El problema que aborda es concreto: las funciones de perdida clasicas a nivel de pixel (BCE-Dice) alcanzan un pixel F1 cercano a 0,99, pero generan mascaras con agujeros, bordes irregulares y puentes finos entre celdas. Esos defectos degradan gravemente la conversion de la mascara en instancias de celda. La aportacion del modelo es una funcion de perdida con tres priors geometricos (alineacion de ejes, cierre de regiones y supresion de artefactos finos) aplicada solo durante el entrenamiento, sin cambiar la arquitectura ni el coste de inferencia.

La relevancia practica es directa: con la misma arquitectura y el mismo coste computacional que el baseline BCE-Dice, el region F1@0.5 en el subconjunto de test de PubTables-1M sube de 0,83 a 0,92. El modelo se distribuye con licencia MIT y pesos en safetensors, junto con el codigo completo de entrenamiento y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer encoder-decoder (VitED) |
| Parametros totales | 87.571.456 (87,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |
| Tarea (pipeline) | image-segmentation |
| Tamano del repositorio | 0,4 GB |
| Datasets de entrenamiento | docling-project/PubTables-1M_OTSL, bsmock/pubtables-1m |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer encoder-decoder (VitED) de 87,6 M de parametros que recibe una imagen de tabla y produce una mascara de segmentacion de regiones de celda. Comparte arquitectura, datos y ajustes de optimizador con el modelo baseline `domi29/vit-table-segmentation-baseline`; la unica diferencia entre ambos es la funcion objetivo de entrenamiento.

El entrenamiento parte de BCE-Dice (ponderacion 0,5 / 0,5) y anade tres terminos geometricos: `L_align` (penaliza fronteras no alineadas con los ejes), `L_close` (favorece regiones cerradas, sin huecos) y `L_spur` (penaliza artefactos finos y puentes espurios entre celdas). Los pesos de cada termino son hiperparametros (`λ_align`, `λ_close`, `λ_spur`) que no se detallan en la informacion disponible. El checkpoint publicado corresponde a la epoca 66, seleccionada por menor perdida de validacion; el baseline converge en la epoca 32.

El articulo incluye un control de rendimiento emparejado (hipotesis H1) que compara pares de checkpoints con BCE y Dice de validacion equivalentes: el pixel F1 se mantiene dentro de 0,01 en todos los pares, mientras que la brecha a nivel de region se abre durante el entrenamiento. Esto respalda que la mejora proviene del prior geometrico y no de una mejor optimizacion de BCE-Dice. No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas de aumento de datos.

## Capacidades

- Segmentacion semantica de regiones de celda en imagenes de tablas (salida: mascara binaria por pixel).
- Reconocimiento de estructura de tabla (table structure recognition) como paso previo a la extraccion de la rejilla.
- Generacion de mascaras con regiones cerradas, bordes alineados a los ejes y ausencia de puentes finos entre celdas.
- Evaluacion tanto a nivel de pixel (pixel F1) como a nivel de region (region F1@0.5 con matching greedy uno a uno a IoU >= 0,5), en mascara y en bounding box.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de razonamiento (etiquetas think) ni de capacidades de vision general fuera del dominio de tablas.

## Casos de uso

- Digitalizacion de informes financieros: el modelo segmenta las celdas de tablas escaneadas en PDF para que un pipeline posterior (OCR por celda y reconstruccion de la rejilla) produzca una tabla estructurada. La mejora de region F1@0.5 de 0,83 a 0,92 reduce directamente los errores de fusion y division de celdas en la salida final.
- Extraccion de tablas de articulos cientificos: en corpus como PubTables-1M o documentos academicos con tablas densas, la mascara de regiones sirve de entrada a un parser de estructura; las regiones cerradas y rectangulares simplifican la inferencia de filas y columnas.
- Pipelines de document AI en produccion: el modelo se integra como etapa de segmentacion dentro de un sistema de comprension documental (por ejemplo, junto a detectores de layout y OCR). Al tener el mismo coste de inferencia que el baseline, puede sustituirlo sin cambios en la infraestructura.
- Procesamiento de facturas y albaranes: las tablas de lineas de pedido suelen tener bordes tenues o ausentes; el prior de cierre de regiones ayuda a reconstruir celdas completas aunque la linea impresa sea discontinua.
- Control de calidad de pipelines OCR: comparar la mascara predicha con la rejilla detectada por el OCR permite marcar paginas con tablas mal segmentadas para revision humana.
- Investigacion en funciones de perdida para segmentacion: el repositorio incluye codigo completo de entrenamiento y evaluacion, por lo que sirve como referencia reproducible para probar priors geometricos en otras tareas de segmentacion estructurada.
- Extraccion de tablas de documentos historicos o de baja calidad: el modelo tolera ruido de escaneo gracias a la regularizacion geometrica, que evita que el ruido se traduzca en huecos o puentes en la mascara.

## Benchmarks y rendimiento

Resultados declarados por el autor en el articulo (Hommer & Vogl, *Array* 32, 2026, tabla 6). Evaluacion sobre 1.000 imagenes de validacion y 1.000 de test de PubTables-1M (`docling-project/PubTables-1M_OTSL`), binarizacion en la probabilidad media por imagen y matching greedy uno a uno a IoU >= 0,5.

| Split | Metrica | Geometry-aware | Baseline | Delta |
|---|---|---|---|---|
| Validacion | Pixel F1 | 0,99 | 0,99 | +0,00 |
| Validacion | Region F1@0.5 (mask) | 0,93 | 0,85 | +0,08 |
| Validacion | Region F1@0.5 (bbox) | 0,93 | 0,85 | +0,08 |
| Test | Pixel F1 | 0,99 | 0,98 | +0,01 |
| Test | Region F1@0.5 (mask) | 0,92 | 0,83 | +0,09 |
| Test | Region F1@0.5 (bbox) | 0,92 | 0,82 | +0,09 |

Comparacion con rendimiento emparejado (tabla 5 del articulo, split de test): en ocho hitos con BCE y Dice de validacion equivalentes, el pixel F1 se mantiene dentro de 0,01 en todos los pares, mientras que el mask F1@0.5 del modelo geometry-aware pasa de 0,85 a 0,92 y el del baseline se estanca entre 0,82 y 0,88.

Metricas geometricas (validacion, tablas 3 y 4): en el hito 6, la mediana del ratio de relleno contorno-caja es 0,987 frente a 0,972 del baseline, y la mediana de desviacion de frontera es 0,0071 frente a 0,0105.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 87,6 M de parametros en precision completa (fp32) los pesos ocupan aproximadamente 0,35 GB; en fp16, unos 0,18 GB. La memoria total depende de la resolucion de imagen de entrada, que no se detalla en la informacion disponible.
- GPU recomendadas: no disponible. Por tamano, el modelo cabe con holgura en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) para procesamiento por lotes.
- Cabe en GPU consumer: si, dado el tamano de 87,6 M de parametros.
- Opciones de despliegue: el modelo se distribuye como checkpoint PyTorch en safetensors con `library_name: pytorch`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentacion de vision). El repositorio incluye codigo de entrenamiento y evaluacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Region F1@0.5 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| domi29/vit-table-segmentation-geometry-aware | 87,6 M | imagen de tabla (resolucion no disponible) | 0,92 | MIT | Hugging Face |
| domi29/vit-table-segmentation-baseline | 87,6 M | imagen de tabla (resolucion no disponible) | 0,83 | no disponible | Hugging Face |
| Otros modelos de table structure recognition | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable documentado en la informacion disponible es el baseline del mismo autor, que comparte arquitectura, datos y optimizador y difiere solo en la funcion de perdida. No se dispone de datos de otros sistemas de segmentacion de tablas (por ejemplo, detectores de layout o modelos de table structure recognition de terceros) en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: el modelo solo segmenta regiones de celda en imagenes de tablas; no realiza OCR, no reconoce el contenido textual ni reconstruye filas y columnas por si mismo.
- Riesgo de alucinacion estructural: como todo modelo de segmentacion, puede predecir celdas inexistentes o fusionar celdas adyacentes en tablas con bordes muy tenues o layouts atipicos; el region F1@0.5 de 0,92 implica que aproximadamente un 8 % de las regiones no se recupera con IoU >= 0,5 en el conjunto de test.
- Dependencia de la binarizacion: los resultados publicados usan binarizacion en la probabilidad media por imagen y matching greedy a IoU >= 0,5; otros umbrales o estrategias de post-procesado pueden alterar las metricas.
- Evaluacion limitada a PubTables-1M: no hay resultados publicados en otros dominios (facturas, formularios, documentos historicos), por lo que la generalizacion fuera de ese dataset no esta verificada.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligacion habitual de conservar el aviso de copyright y la licencia.
- Caveat de produccion: los checkpoints intermedios de los hitos de comparacion no forman parte de esta release; solo se publica el checkpoint de la epoca 66.
- No se dispone de informacion sobre sesgos, resolucion de entrada recomendada ni requisitos de preprocesado mas alla de lo indicado en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/domi29/vit-table-segmentation-geometry-aware
- Modelo baseline: https://huggingface.co/domi29/vit-table-segmentation-baseline
- Articulo (DOI): https://doi.org/10.1016/j.array.2026.101347
- PDF del articulo (open access): paper/Hommer_Vogl_2026_Geometry-aware_losses_Array.pdf (en el repositorio del modelo)
- Dataset PubTables-1M (OTSL): https://huggingface.co/datasets/docling-project/PubTables-1M_OTSL
- Dataset PubTables-1M (original): https://huggingface.co/datasets/bsmock/pubtables-1m
