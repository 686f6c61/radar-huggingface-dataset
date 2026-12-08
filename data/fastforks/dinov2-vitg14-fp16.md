# fastforks/dinov2-vitg14-fp16

## Resumen

dinov2-vitg14-fp16 es una conversion a float16 de los pesos oficiales de DINOv2 ViT-g/14, el modelo de vision auto-supervisado desarrollado por Meta AI (Facebook AI Research). No es un modelo nuevo ni un fine-tuning: se trata de una cuantizacion de los pesos originales en float32 a float16 sin reentrenamiento, publicada por el proyecto fastforks. DINOv2 produce representaciones visuales densas (features) de propósito general que sirven como backbone para clasificacion, segmentacion, deteccion y recuperacion de imagenes, sin necesidad de ajuste fino en muchas tareas.

El modelo base es un Vision Transformer de arquitectura ViT-g/14, con aproximadamente 1.100 millones de parametros, parcheado a 14x14 y entrenado con un objetivo auto-supervisado (DINO + iBOT con regularizacion por centrado y destilacion). Esta version fp16 reduce el peso del checkpoint de 4.546 MB a 2.279 MB, lo que practicamente duplica la eficiencia de memoria y permite cargarlo en GPUs de consumo con holgura.

La relevancia de esta ficha es doble: por un lado, documenta un checkpoint de features visuales de referencia para pipelines de vision; por otro, ilustra un patron de cuantizacion conservador (solo 162 de 567 tensores flotantes pasan a fp16, preservando estadisticas de normalizacion, embeddings y matrices sensibles). Es util para desarrolladores que quieran ahorrar VRAM sin renunciar a la fidelidad numerica del original, aunque conviene tener claro que no incorpora ninguna mejora de capacidad respecto al DINOv2 ViT-g/14 de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-g/14), auto-supervisado DINO + iBOT |
| Parametros totales | aproximadamente 1.100 millones (ViT-g/14) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada por imagen, tipicamente 224x224 o 518x518 con parches de 14x14) |
| Tipos de cuantizacion | float16 (solo este checkpoint); el original esta en float32 |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fichero unico `dinov2-vitg14-fp16.safetensors`, 2.279 MB) |

## Arquitectura y entrenamiento

El modelo subyacente es un Vision Transformer con parches de 14x14 y escala "g" (giant), que en la familia DINOv2 corresponde a 24 capas, dimension oculta de 1536 y 16 cabezas de atencion, con alrededor de 1.100 millones de parametros. DINOv2 se entrena de forma auto-supervisada combinando la perdida DINO (autodestilacion con profesor y alumno sobre vistas aumentadas) con iBOT (prediccion de parches enmascarados), mas tecnicas de centrado y "koLeo" para estabilizar el espacio latente. El resultado es un extractor de features que generaliza bien a tareas downstream sin ajuste fino.

Sobre esta ficha concreta no hay entrenamiento: fastforks parte del checkpoint oficial `dinov2_vitg14_pretrain.pth` (float32, torch pickle) y lo convierte a safetensors float16 de forma determinista. La conversion es selectiva: se mantienen en float32 las estadisticas de normalizacion, los embeddings de posicion y de tokens, los tensores 0-d y 1-d y cualquier matriz que float16 alteraria de forma perceptible (valores absolutos mayores que 65504 o error relativo superior a 1e-3). Los nombres de claves, formas y tensores enteros no cambian. La verificacion reportada por el autor muestra que la salida `last_hidden_state` es identica entre este fichero y el original, con errores medios de 0,004295 (modo portable) y 0,007851 (modo kernels), dentro de los limites de la prueba golden.

## Capacidades

- Extraccion de features visuales densas de propósito general: representaciones por parche y por imagen listas para clasificacion lineal, segmentacion semantica, deteccion y recuperacion.
- Segmentacion semantica y de instancias cuando se combina con cabezas ligeras o metodos como Mask2Former o cabezas lineales.
- Recuperacion de imagenes (image retrieval) por similitud en el espacio de embeddings.
- Clasificacion de imagenes con solo entrenar una cabeza lineal sobre las features congeladas.
- Estimacion de profundidad y correspondencia densa entre imagenes (features geometricamente consistentes).
- No soporta tool calling, function calling, agentes, generacion de texto, codigo, matematicas ni razonamiento simbolico: es exclusivamente un modelo de vision.
- No tiene capacidades multilingues ni de audio.
- No dispone de modo "thinking" ni de etiquetas think; su salida es un tensor de features, no texto.

## Casos de uso

- Clasificacion de imagenes con cabeza lineal: se congelan los pesos del ViT-g/14 y se entrena una regresion logistica o MLP sobre el embedding CLS; con 1.100 millones de parametros y features de 1536 dimensiones, es una linea base solida para datasets de pocas clases y pocas muestras.
- Segmentacion semantica en produccion: se conecta el backbone a una cabeza tipo linear o a un decodificador ligero; la version fp16 reduce el coste de memoria a la mitad y permite procesar lotes mayores en una sola GPU.
- Recuperacion visual en catalogos de producto: se indexan embeddings de imagenes y se consultan por similitud coseno; el modelo generaliza a dominios no vistos sin reentrenamiento, lo que simplifica el despliegue.
- Preprocesado para sistemas multimodales: las features densas de DINOv2 se usan como entrada visual en pipelines de VLM o de generacion condicionada por imagen, donde un backbone congelado en fp16 ahorra VRAM.
- Deteccion y seguimiento en video: al ser features por parche, se pueden alimentar cabezas de deteccion o de tracking; la cuantizacion fp16 mantiene la fidelidad numerica verificada, lo que reduce el riesgo de degradar el detector.
- Prototipado en GPU de consumo: con 2,3 GB de checkpoint, se puede cargar en una RTX 4090 o RTX 5060 Ti y hacer experimentos de segmentacion o clasificacion sin infraestructura de centro de datos.
- Control de calidad industrial: extraccion de embeddings de imagenes de producto para detectar anomalias por distancia al centroide de la clase, aprovechando la robustez de las features auto-supervisadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la verificacion de fidelidad de la conversion: salida `last_hidden_state` identica entre el fichero fp16 y el original float32, con error medio de 0,004295 / maximo 0,02391 en modo portable y 0,007851 / 0,0449 en modo kernels, ambos dentro de los limites de la prueba golden. No hay cifras de ImageNet, ADE20K, COCO ni de tareas de retrieval en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 2,3 GB en fp16; con activaciones y lotes pequenos, cabe en torno a 4-6 GB de VRAM para una imagen de 224x224, y mas para 518x518 o lotes grandes.
- GPU recomendadas: RTX 4090, RTX 5060 Ti (usada en la verificacion), A100, H100 o L40S para lotes grandes y alta resolucion. Cualquier GPU con al menos 8 GB de VRAM puede cargar el modelo.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y equivalentes. En GPUs de 8 GB conviene usar lotes pequenos.
- Opciones de despliegue: el fichero es safetensors plano con los nombres de clave del autor; se carga con `load_state_dict` en PyTorch, o mediante el propio runner de fastforks. No hay integracion oficial con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. La verificacion se hizo en una RTX 5060 Ti con torch 2.14.1+cu130, pero sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| dinov2-vitg14-fp16 (esta ficha) | aproximadamente 1.100 M | imagen, parches 14x14 | Apache-2.0 | safetensors fp16 | Conversion fp16 del checkpoint oficial, sin reentrenamiento |
| DINOv2 ViT-g/14 original (Meta) | aproximadamente 1.100 M | imagen, parches 14x14 | Apache-2.0 | torch pickle float32 | Referencia oficial, 4.546 MB |
| DINOv2 ViT-L/14 (Meta) | aproximadamente 300 M | imagen, parches 14x14 | Apache-2.0 | torch pickle / safetensors | Version mas ligera de la misma familia, menor coste y menor calidad de features |
| CLIP ViT-L/14 (OpenAI) | aproximadamente 428 M | imagen + texto | MIT (pesos) | varios | Alineado imagen-texto, util para retrieval cero-shot, pero no es un extractor denso puro |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer diferencias cuantitativas entre estas alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no hace tool calling ni soporta agentes. Cualquier uso en esos escenarios es un error de categoria.
- La cuantizacion fp16, aunque verificada como fiel, puede introducir diferencias numericas minimas en tareas muy sensibles (por ejemplo, umbrales de segmentacion ajustados al bit); conviene validar en el dominio concreto antes de produccion.
- Sesgos conocidos: DINOv2 se entrena con datasets web a gran escala y hereda sesgos de representacion (geograficos, demograficos, de estilo visual); no hay analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero las features pueden producir similitudes espurias en dominios muy alejados del entrenamiento (imagenes medicas, satelitales de alta resolucion, etc.).
- Limitaciones de contexto o idioma: no aplica idioma; la resolucion de entrada condiciona el rendimiento, y el modelo esta pensado para 224x224 o 518x518 con parches de 14x14.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el copyright sigue siendo de los autores originales (Meta AI) y la conversion fp16 es de los mantenedores de fastforks; se debe conservar el aviso de licencia y el NOTICE.
- Caveat de produccion: el repo tiene 0 descargas y 0 likes en el momento de la consulta, y no hay integracion con frameworks de serving estandar; la carga requiere conocer los nombres de clave del autor o usar el runner de fastforks.
- La model card advierte que fastforks no esta afiliado a los autores del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/dinov2-vitg14-fp16
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Checkpoint original: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitg14/dinov2_vitg14_pretrain.pth
- Repositorio oficial DINOv2: https://github.com/facebookresearch/dinov2
- Licencia Apache-2.0 del original: https://github.com/facebookresearch/dinov2/blob/HEAD/LICENSE
