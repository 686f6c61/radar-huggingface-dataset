# domi29/vit-table-segmentation-geometry-aware

## Resumen

`vit-table-segmentation-geometry-aware` es un modelo de segmentacion semantica basado en Vision Transformer (arquitectura encoder-decoder VitED, 87,6 M de parametros) desarrollado por Dominik Hommer y Stefanie Vogl, publicado en la revista *Array* (2026). Su tarea es segmentar regiones de celdas en imagenes de tablas, un paso intermedio critico en pipelines de document AI para convertir tablas escaneadas o renderizadas en estructuras de datos explotables.

La aportacion principal no es arquitectonica sino de funcion de perdida: el modelo se entrena con BCE-Dice al que se anaden tres priors geometricos (alineacion de bordes a ejes, cierre de regiones de celda y penalizacion de artefactos finos espurios). Esto reduce defectos como agujeros en las mascaras, bordes irregulares y puentes delgados entre celdas, que degradan gravemente la conversion de mascaras en instancias de celda.

Es relevante porque demuestra que una mejora puramente en el objetivo de entrenamiento eleva el F1 a nivel de region de 0,83 a 0,92 en el subconjunto de test de PubTables-1M, manteniendo identicos arquitectura, numero de parametros y coste de inferencia respecto al baseline. Se distribuye con licencia MIT, pesos en safetensors y exportacion ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer encoder-decoder (VitED) |
| Parametros totales | 87.571.456 (87,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos safetensors y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (tarea visual; el contenido textual de las tablas no se procesa como lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX, PyTorch |
| Tarea (pipeline) | image-segmentation |
| Tamano del repositorio | 1,0 GB |
| Datasets de entrenamiento | docling-project/PubTables-1M_OTSL, bsmock/pubtables-1m |
| Checkpoint | epoca 66 (menor perdida de validacion del run) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer encoder-decoder denominado VitED, con 87,6 M de parametros. Procesa la imagen de la tabla y produce una mascara de segmentacion a nivel de pixel que delimita las regiones de celda. La arquitectura, el recuento de parametros y el coste de inferencia son identicos a los del modelo baseline del mismo autor; la unica diferencia es la funcion de perdida empleada durante el entrenamiento.

El entrenamiento parte de BCE-Dice (ponderacion 0,5 / 0,5) y anade tres terminos geometricos: `λ_align·L_align` (alineacion de bordes a los ejes de la imagen), `λ_close·L_close` (cierre de regiones de celda) y `λ_spur·L_spur` (supresion de artefactos finos espurios). Los datos provienen de PubTables-1M, con anotaciones en formato OTSL. El checkpoint publicado corresponde a la epoca 66, seleccionada por menor perdida de validacion. El articulo reporta tambien un analisis de pares de checkpoints con BCE y Dice de validacion iguales (hipotesis H1), que muestra que la brecha a nivel de region aparece durante el entrenamiento aunque el F1 de pixel se mantenga dentro de 0,01 en todos los pares.

## Capacidades

- Segmentacion semantica de regiones de celda en imagenes de tablas (mascara binaria por pixel).
- Delimitacion de celdas con bordes alineados a los ejes, regiones cerradas y sin puentes finos entre celdas, gracias a los priors geometricos del objetivo de entrenamiento.
- Salida compatible con conversion a instancias de celda mediante coincidencia uno-a-uno voraz a IoU >= 0,5.
- Exportacion a ONNX para despliegue sin dependencia de PyTorch.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, no tiene modo de razonamiento ni capacidades multilingues.
- No procesa audio ni video.

## Casos de uso

- Digitalizacion de tablas en documentos escaneados: el modelo segmenta las celdas de una tabla renderizada y la mascara resultante se convierte en instancias de celda para reconstruir la estructura (filas, columnas, celdas combinadas) en pipelines de document AI. El F1 de region de 0,92 en test lo hace adecuado para este paso intermedio.
- Extraccion de tablas de informes financieros y memorias anuales: al producir regiones rectangulares y cerradas (ratio de relleno mediano 0,987 frente a 0,972 del baseline), reduce el trabajo de post-procesado necesario para asociar cada celda a su fila y columna.
- Integracion en pipelines OCR: la mascara de celdas se usa para recortar cada region antes de pasar el texto por un motor OCR, evitando que texto de celdas adyacentes se mezcle por puentes delgados en la mascara.
- Procesamiento de literatura cientifica: con datos de entrenamiento de PubTables-1M (tablas de articulos cientificos), es adecuado para extraer tablas de PDFs academicos convertidos a imagen.
- Despliegue en produccion con ONNX Runtime: la exportacion ONNX permite servir el modelo en entornos sin PyTorch, con un coste de inferencia equivalente al de un ViT de 87,6 M de parametros.
- Evaluacion comparativa de funciones de perdida: el repositorio incluye codigo completo de entrenamiento y evaluacion, util para investigadores que quieran reproducir el experimento o aplicar los priors geometricos a otras tareas de segmentacion estructurada.
- Demo interactiva en navegador: el Space asociado permite probar la segmentacion sobre imagenes propias sin infraestructura local.

## Benchmarks y rendimiento

Resultados declarados por el autor en el articulo (Hommer & Vogl, *Array* 32 (2026), tabla 6), evaluados sobre 1.000 imagenes de validacion y 1.000 de test de PubTables-1M, con binarizacion en la media de probabilidad por imagen y coincidencia uno-a-uno voraz a IoU >= 0,5. Los valores del model-index no estan verificados por el Hub.

| Split | Metrica | Geometry-aware | Baseline | Delta |
|---|---|---:|---:|---:|
| Validacion | Pixel F1 | 0,99 | 0,99 | +0,00 |
| Validacion | Region F1@0.5 (mask) | 0,93 | 0,85 | +0,08 |
| Validacion | Region F1@0.5 (bbox) | 0,93 | 0,85 | +0,08 |
| Test | Pixel F1 | 0,99 | 0,98 | +0,01 |
| Test | Region F1@0.5 (mask) | 0,92 | 0,83 | +0,09 |
| Test | Region F1@0.5 (bbox) | 0,92 | 0,82 | +0,09 |

Comparativa con BCE y Dice de validacion iguales (test, tabla 5 del articulo):

| Hito | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Epoca geometry-aware / baseline | 6 / 5 | 10 / 8 | 15 / 9 | 20 / 10 | 30 / 13 | 35 / 15 | 44 / 18 | 49 / 23 |
| Mask F1@0.5 geometry-aware | 0,85 | 0,84 | 0,86 | 0,85 | 0,87 | 0,90 | 0,90 | 0,92 |
| Mask F1@0.5 baseline | 0,88 | 0,84 | 0,83 | 0,83 | 0,84 | 0,83 | 0,83 | 0,82 |

Metricas geometricas en validacion (hito 6): ratio mediano de relleno contorno-caja de 0,987 frente a 0,972 del baseline; desviacion mediana de borde de 0,0071 frente a 0,0105.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 87,6 M de parametros en fp32 los pesos ocupan aproximadamente 350 MB; en fp16 aproximadamente 175 MB. La memoria total depende de la resolucion de entrada, que no se documenta.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU con al menos 2-4 GB de VRAM deberia ser suficiente en fp16, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo, aunque no se especifican modelos concretos.
- Opciones de despliegue: PyTorch (libreria declarada) y ONNX Runtime (pesos ONNX incluidos en el repositorio). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentacion de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Region F1@0.5 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit-table-segmentation-geometry-aware | 87,6 M | Segmentacion de celdas | 0,92 | MIT | Hugging Face |
| vit-table-segmentation-baseline | 87,6 M | Segmentacion de celdas | 0,83 | MIT | Hugging Face |
| Otros modelos de table structure recognition | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al baseline del mismo autor, con arquitectura, datos y optimizador identicos y distinta funcion de perdida. No se proporcionan datos de otros modelos de reconocimiento de estructura de tablas (por ejemplo, detectores tipo Table Transformer) en la informacion disponible.

## Limitaciones y advertencias

- El modelo segmenta regiones de celda; no reconstruye por si solo la estructura logica completa de la tabla (cabeceras, celdas combinadas, jerarquia). Se requiere post-procesado para pasar de mascara a estructura.
- Los resultados se han evaluado unicamente sobre PubTables-1M (tablas de articulos cientificos). El rendimiento en tablas de otros dominios (formularios, facturas, tablas manuscritas) no esta documentado.
- Los valores de benchmark del model-index figuran como no verificados por el Hub; proceden del articulo del autor.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en la mascara, especialmente en tablas con lineas tenues, celdas vacias o resolucion baja.
- No se documentan sesgos especificos ni analisis de robustez ante dominios fuera de distribucion.
- La licencia MIT permite uso comercial sin restricciones documentadas, pero el usuario debe verificar el cumplimiento de las licencias de los datasets de entrenamiento (PubTables-1M) si redistribuye derivados.
- No se documentan requisitos de resolucion de entrada ni preprocesado; es necesario consultar el codigo del repositorio antes de integrarlo en produccion.
- El modelo no procesa texto: el contenido de las celdas debe extraerse con un OCR independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/domi29/vit-table-segmentation-geometry-aware
- Modelo baseline: https://huggingface.co/domi29/vit-table-segmentation-baseline
- Demo en Space: https://huggingface.co/spaces/domi29/vit-table-segmentation-demo
- Articulo: Hommer, D. y Vogl, S. "Geometry-aware losses for structurally consistent table segmentation", *Array* 32 (2026) 101347. https://doi.org/10.1016/j.array.2026.101347
- PDF de acceso abierto: paper/Hommer_Vogl_2026_Geometry-aware_losses_Array.pdf (en el repositorio del modelo)
- Dataset OTSL: https://huggingface.co/datasets/docling-project/PubTables-1M_OTSL
- Dataset PubTables-1M: https://huggingface.co/datasets/bsmock/pubtables-1m
