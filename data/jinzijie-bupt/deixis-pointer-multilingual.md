# jinzijie-bupt/deixis-pointer-multilingual

## Resumen

Deixis pointer multilingual es un modelo de vision-lenguaje especializado en grounding visual para robotica, desarrollado por jinzijie-bupt y publicado en Hugging Face. Se trata de un fine-tune completo de Qwen3-VL-4B-Instruct de aproximadamente 4.437 millones de parametros, entrenado para localizar en imagen el punto de agarre (pick) y el punto de destino (place) a partir de instrucciones en lenguaje natural, devolviendo coordenadas normalizadas en una rejilla de 0 a 1000.

El modelo resuelve un problema concreto en manipulación robotica: traducir instrucciones como "pick up the ramekin and place it on the plate" en dos coordenadas de imagen que una politica independiente (X-VLA, π0.5) convierte en acciones robot. Su relevancia actual radica en que soporta instrucciones multilingues (ingles, chino, español y aleman) y que se publica bajo licencia Apache 2.0 con pesos en safetensors, lo que facilita su integracion en pipelines abiertos.

La arquitectura sigue el diseño de Qwen3-VL (transformer multimodal con codificador visual), y el entrenamiento se realizo sobre un pool de 572.157 consultas etiquetadas, con un 82 % en ingles y un 6 % por cada uno de los otros tres idiomas mediante traduccion automatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (vision-lenguaje) |
| Parametros totales | 4.437.815.808 (4,4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, chino, español, aleman |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen3-VL-4B-Instruct, con un codificador de vision y un transformer de lenguaje acopladas para aceptar una imagen de 512 x 512 junto con texto en un unico mensaje de usuario y generar texto. La salida esperada es un par de enteros `(x, y)` en la rejilla 0-1000, codificados como texto, lo que permite decodificacion greedy con un limite de 24 tokens nuevos por rol.

El entrenamiento es un fine-tune completo de los 4,4B parametros durante 3.659 pasos con AdamW (β = 0.9, 0.95), batch size 32, calculo en bf16 con pesos maestros en fp32, learning rate con warmup de 100 pasos hasta 1e-5 y schedule coseno hasta cero; el codificador visual usa 0,2 veces ese learning rate. El conjunto de entrenamiento suma 572.157 consultas etiquetadas: un 82 % de ejemplos en ingles (incluida negacion antes de reformular) y un 6 % por idioma para chino, español y aleman, manteniendo imagen, rol y punto en cada traduccion. Las etiquetas de LIBERO se generan a partir de los centroides de las mascaras del simulador, desplazandolos al interior de la mascara si es necesario.

## Capacidades

- Localizacion de puntos de agarre (pick) y de destino (place) en imagenes de escenas simuladas, devolviendo coordenadas normalizadas en rejilla 0-1000.
- Comprension de instrucciones en ingles, chino, español y aleman (el texto de la pregunta se mantiene en ingles y la instruccion en su idioma original).
- Razonamiento visual para grounding de objetos en escenas robotica del benchmark LIBERO.
- Generacion de salida estructurada como par de enteros `(x, y)` consumible por un modulo de conversion a pixel: `n / 1000 * lado - 0.5`.
- Integracion en bucles cerrados con politicas robotica (X-VLA, π0.5), aportando el punto objetivo por paso.
- Manejo de negacion en instrucciones en ingles (categoria presente en el conjunto de entrenamiento).
- Ejecucion con decodificacion greedy y limite de 24 tokens nuevos por rol.

## Casos de uso

- Manipulacion robotica en simulacion LIBERO: el modelo localiza pick y place en la primera imagen de un episodio y la politica (X-VLA o π0.5) ejecuta la accion; adecuado por su entrenamiento directo sobre centroides de LIBERO.
- Automatizacion de tareas pick-and-place con instrucciones multilingues: operarios que emiten ordenes en español, chino o aleman obtienen el punto objetivo sin traducir previamente la instruccion.
- Integracion en pipelines de investigacion en robotica: reemplaza la capa de grounding de referencia por un modelo ligero (4,4B) Apache 2.0 con inferencia en transformers sobre CUDA.
- Gestion de escenas con negacion: instrucciones del tipo "no cojas X, coge Y" aprovechan los ejemplos de negacion del entrenamiento en ingles.
- Generacion de overlays de depuracion: el script oficial `scripts/point.py` dibuja los puntos sobre la imagen, util para inspeccionar predicciones antes de pasarlas a una politica.
- Evaluacion comparativa de politicas: el modelo se mantiene fijo para medir precisión de politicas como X-VLA y π0.5 en episodios CF-Spatial por idioma.
- Prototipado de asistentes visuales de bajo coste en entornos simulados con escenas de cocina (ramekin, plato) y orientacion de camara controlada.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Pick accuracy CF-Spatial, ingles | 100,0 % |
| Pick accuracy CF-Spatial, español | 100,0 % |
| Pick accuracy CF-Spatial, chino | 93,3 % |
| Pick accuracy CF-Spatial, aleman | 93,7 % |
| X-VLA, chino (seed 0) | 289/600 (48,2 %) |
| X-VLA, aleman (seed 0) | 313/600 (52,2 %) |
| π0.5, chino (seed 0) | 356/600 (59,3 %) |
| π0.5, aleman (seed 0) | 364/600 (60,7 %) |

Las metricas de pick accuracy se calcularon sobre los primeros fotogramas de 600 episodios de validacion CF-Spatial por idioma. Las filas de X-VLA y π0.5 corresponden a exito de episodio en bucle cerrado con la seed 0 de politica; en el pool de tres seeds por politica los resultados chinos y alemanes fueron 567/1.200 (47,3 %), 606/1.200 (50,5 %), 692/1.200 (57,7 %) y 730/1.200 (60,8 %) respectivamente. La ganancia frente al pointer de referencia en ingles es de 24,6 y 17,3 puntos porcentuales (chino) y 24,0 y 15,4 puntos (aleman) para X-VLA y π0.5.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 9-10 GB en bf16 para los 4,4B parametros; cuantizaciones inferiores (4-bit) reducirian el consumo aproximadamente a 3-4 GB, aunque el autor no documenta formatos ni cuantizaciones.
- GPU recomendadas: A100, H100 o L40S para inferencia en bf16; RTX 4090 y RTX A6000 son suficientes en bf16.
- Compatible con GPU de consumo de gama alta (RTX 3090/4090, 24 GB) para inferencia en bf16; no se documenta soporte de modelos cuantizados en el repo.
- Opciones de despliegue: transformers con CUDA (script oficial `scripts/point.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano del repo: 8,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidad clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis pointer multilingual | 4,4B | No disponible | Grounding pick/place multilingue en LIBERO | Apache 2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct (base) | 4,4B | No disponible | Vision-lenguaje general | No disponible | Hugging Face |
| X-VLA | No disponible | No disponible | Politica robotica que consume el pointer | No disponible | No disponible |
| π0.5 | No disponible | No disponible | Politica robotica que consume el pointer | No disponible | No disponible |

Las politicas X-VLA y π0.5 se citan en la model card como consumidoras del pointer, no como alternativas de grounding equivalentes. No se dispone de datos comparativos con otros modelos de grounding especificos.

## Limitaciones y advertencias

- Evaluacion sobre traducciones con plantilla: las ganancias en chino y aleman pueden estar dominadas por unas pocas instrucciones.
- La precision puede bajar con nombres de productos de supermercado en ingles.
- Los experimentos cubren exclusivamente escenas simuladas de pick-and-place (LIBERO / CF-Spatial); no hay validacion en robot fisico.
- La salida es un par de puntos: no describe angulo de agarre, orientacion ni secuencia de movimiento.
- La imagen debe rotarse 180 grados respecto a la imagen cruda del simulador antes de la inferencia; un preprocesado incorrecto invalida las coordenadas.
- La pregunta textual debe permanecer en ingles aunque la instruccion este en otro idioma.
- Requiere inspeccionar el overlay antes de pasar los puntos a una politica, segun indique el autor.
- El modelo esta publicado el 29 de diciembre de 2026 con 0 descargas y 0 likes: no existe validacion externa por la comunidad.
- Licencia Apache 2.0: uso comercial permitido, pero el dataset Deixis y los activos del simulador y demostraciones originales se distribuyen por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-pointer-multilingual
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Repositorio de codigo: https://github.com/jinzijie-bupt/Deixis
- Articulo (referencia bibtex, arXiv 2026): "Deixis: Following Counterfactual Robot Instructions through Two Points", Jin, Zhao, Huang, Tao, Xu, Shi, Zhang y Qiu.
