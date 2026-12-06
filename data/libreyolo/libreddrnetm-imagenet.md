# LibreYOLO/LibreDDRNetm-imagenet

## Resumen

LibreDDRNetm-imagenet es un espejo byte a byte del checkpoint oficial DDRNet-23 preentrenado en ImageNet-1K, publicado por el proyecto LibreYOLO. No se trata de un modelo nuevo ni de un reentrenamiento: es una copia verificada por SHA-256 del fichero `DDRNet23_imagenet.pth` del repositorio original de DDRNet (ydhongHIT/DDRNet), con licencia MIT. Su funcion dentro del ecosistema LibreYOLO es servir como inicializacion de la red troncal para el entrenamiento de segmentacion semantica con `LibreDDRNet`.

DDRNet (Deep Dual-Resolution Network) es una arquitectura de segmentacion semantica en tiempo real que combina dos ramas de resolucion (alta y baja) con fusion bilateral, y que en su variante de clasificacion actua como backbone. Este checkpoint corresponde a la etapa de preentrenamiento en clasificacion sobre ImageNet-1K, con un error top-1 del 24,1 % segun reporta el autor original. El modelo tiene aproximadamente 5,7 millones de parametros en su variante de segmentacion, aunque el checkpoint de clasificacion incluye la cabeza de clasificacion adicional.

La relevancia actual es de nicho: para desarrolladores que trabajan con el framework LibreYOLO y quieren reproducir el flujo de entrenamiento de segmentacion con pesos preentrenados verificados criptograficamente, evitando descargas manuales desde Google Drive. No es un modelo de proposito general ni un clasificador de uso directo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDRNet-23 (Deep Dual-Resolution Network), red dual-resolution con fusion bilateral y bloque DAPPM |
| Parametros totales | no disponible (el checkpoint corresponde a DDRNet-23 con cabeza de clasificacion; la variante de segmentacion reporta ~5,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | MIT (interpretacion implicita de LibreYOLO, no confirmada por el publicador original) |
| Formato de pesos | `.pth` (PyTorch), verificado por SHA-256 `571959df93dce2db4b57d788362eb049a941e21b1b076a57112f8256216d1c08` |

## Arquitectura y entrenamiento

DDRNet emplea una arquitectura de dos ramas paralelas: una de alta resolucion que preserva detalle espacial y otra de baja resolucion que captura contexto semantico, conectadas mediante fusiones bilaterales repetidas. La variante DDRNet-23 incluye el modulo DAPPM (Deep Aggregation Pyramid Pooling Module) para agregacion multi-escala. En su uso como clasificador, se anade una cabeza de clasificacion sobre la representacion agregada.

El entrenamiento del checkpoint original se realizo sobre ImageNet-1K (1,28 millones de imagenes, 1000 clases) siguiendo la receta del repositorio upstream. No se dispone de informacion sobre el numero exacto de tokens/epochs, composicion del dataset mas alla de ImageNet-1K, ni sobre si se aplico RLHF/DPO (no aplica en vision). La innovacion tecnica relevante es el diseno dual-resolution con fusion bilateral, orientado a segmentacion en tiempo real con bajo coste computacional. En el contexto de LibreYOLO, el checkpoint se carga conservando solo los tensores compartidos con la red de segmentacion; DAPPM y las cabezas de segmentacion quedan en inicializacion aleatoria, replicando el procedimiento upstream.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1K (uso directo del checkpoint de clasificacion).
- Inicializacion de backbone para entrenamiento de segmentacion semantica con `LibreDDRNet` (uso previsto principal).
- Extraccion de caracteristicas visuales mediante las ramas duales de la red.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision-language, audio ni otras capacidades multimodales.
- Carga verificada por SHA-256 en el cargador personalizado de LibreYOLO (`libreyolo-custom-loader`).

## Casos de uso

- Entrenamiento de segmentacion semantica urbana: inicializar `LibreDDRNet(size="m")` con estos pesos y entrenar sobre Cityscapes para obtener un segmentador en tiempo real, aprovechando que el checkpoint ya contiene representaciones visuales genericas de ImageNet.
- Reproducibilidad de experimentos: usar el SHA-256 fijado en `libreyolo/models/ddrnet/convert.py` para garantizar que cualquier ejecucion descarga exactamente los mismos pesos, eliminando variabilidad entre entornos.
- Pipelines de investigacion en vision embebida: servir como backbone ligero (bajo numero de parametros) para tareas de percepcion en dispositivos con recursos limitados.
- Clasificacion rapida de imagenes en 1000 clases: usar directamente la cabeza de clasificacion para tareas de etiquetado grueso o pre-filtrado en datasets propios.
- Fine-tuning de clasificacion en dominios especificos: partir del checkpoint ImageNet-1K y adaptar a un dataset propio de pocas clases, aprovechando la inicializacion preentrenada.
- Baseline en comparativas de segmentacion en tiempo real: emplear el modelo como referencia DDRNet-23 frente a otras arquitecturas ligeras (BiSeNet, PIDNet, etc.) dentro del framework LibreYOLO.
- Integracion en flujos de formacion o docencia: disponer de un checkpoint verificable y con licencia MIT para ensenar tecnicas de segmentacion sin depender de descargas manuales desde Google Drive.

## Benchmarks y rendimiento

El unico dato publicado en la informacion disponible es el error top-1 del 24,1 % en ImageNet-1K reportado por el autor upstream para DDRNet-23. No se han publicado tablas completas de benchmarks (mIoU en Cityscapes, latencia, throughput) en la informacion proporcionada.

| Metrica | Valor | Fuente |
|---|---|---|
| Top-1 error (ImageNet-1K) | 24,1 % | Reportado upstream (model card) |
| mIoU Cityscapes | no disponible | — |
| Latencia / throughput | no disponible | — |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB para el checkpoint de clasificacion en precision FP32, dado el reducido numero de parametros (~5,7 M en la variante de segmentacion).
- GPU recomendadas: cualquier GPU moderna; el modelo esta disenado para tiempo real incluso en hardware modesto. Se beneficia de GPUs con soporte CUDA (RTX 3060 en adelante) para entrenamiento.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1650, RTX 3050, RTX 4090) e incluso en CPU para inferencia.
- Opciones de despliegue: el cargador nativo es `libreyolo` (clase `LibreDDRNet`). Al ser pesos PyTorch `.pth`, puede cargarse con PyTorch estandar. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a vision). Para despliegue en produccion se podria exportar a ONNX o TensorRT, aunque no se detalla en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreDDRNetm-imagenet (DDRNet-23) | ~5,7 M (segmentacion) | Imagen ImageNet-1K | Top-1 error 24,1 % | MIT (implicita) | Hugging Face (LibreYOLO) |
| BiSeNet (variantes) | ~3-13 M | Imagen | no disponible en esta ficha | MIT / otras | Repositorios academicos |
| PIDNet | ~7-30 M | Imagen | no disponible en esta ficha | MIT | GitHub oficial |
| DDRNet-39 (upstream) | mayor que 23 | Imagen | no disponible en esta ficha | MIT | GitHub upstream |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparacion cuantitativa rigurosa con alternativas.

## Limitaciones y advertencias

- No es un modelo nuevo: es un espejo del checkpoint oficial de DDRNet-23; cualquier merito o defecto del original aplica por igual.
- Licencia ambigua: LibreYOLO publica bajo MIT sobre una base implicita, pero el publicador original no confirma explicitamente esa licencia para los pesos. Para uso comercial conviene verificar con el autor upstream.
- Terminos del dataset: los pesos se entrenaron sobre ImageNet-1K, cuyos terminos de acceso son para investigacion y uso educativo no comercial. Esto puede restringir el uso comercial de los pesos derivados.
- Sesgos conocidos: hereda los sesgos de ImageNet-1K (clases desequilibradas, anotaciones ruidosas, sesgo geografico y cultural en las imagenes).
- Riesgo de alucinacion: no aplica directamente (clasificacion), pero puede producir etiquetas erroneas con alta confianza en imagenes fuera de distribucion.
- Limitaciones de contexto o idioma: no aplica; es un modelo puramente visual sin capacidades de texto ni multilingues.
- Caveat para produccion: el checkpoint incluye la cabeza de clasificacion y no los pesos de DAPPM ni de las cabezas de segmentacion, que quedan en inicializacion aleatoria al cargar en `LibreDDRNet`. No debe usarse directamente como segmentador sin entrenamiento adicional.
- Solo 75 descargas y 0 likes: comunidad muy reducida, lo que implica escaso soporte y validacion externa.
- Verificacion SHA-256 obligatoria: el cargador de LibreYOLO verifica el hash; cualquier modificacion local del fichero rompera la carga.

## Enlaces

- Hugging Face: https://huggingface.co/LibreYOLO/LibreDDRNetm-imagenet
- Repositorio upstream DDRNet: https://github.com/ydhongHIT/DDRNet
- Commit upstream referenciado: de0db317c5af4b0946231f475cf74ca4f51b8ac2
- Checkpoint original (Google Drive): https://drive.google.com/file/d/1VoUsERBeuCaiuQJufu8PqpKKtGvCTdug
- Ficheros LICENSE y NOTICE del repositorio de Hugging Face: https://huggingface.co/LibreYOLO/LibreDDRNetm-imagenet/blob/main/LICENSE
