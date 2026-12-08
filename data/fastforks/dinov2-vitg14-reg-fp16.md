# fastforks/dinov2-vitg14-reg-fp16

## Resumen

dinov2-vitg14-reg-fp16 es una conversion a float16 del checkpoint DINOv2 ViT-g/14 con 4 tokens de registro (dinov2_vitg14_reg4_pretrain), el modelo de vision auto-supervisado publicado por Meta AI Research (Facebook AI Research). No es un modelo nuevo: es el mismo conjunto de pesos del autor original, recomprimido de float32 a float16 por el proyecto fastforks, sin reentrenamiento ni cambios en nombres, formas ni tensores enteros. El objetivo es reducir el peso en disco de 4546,1 MB a 2279,3 MB (aproximadamente la mitad) manteniendo la fidelidad numerica verificada contra el original.

DINOv2 es un encoder de vision transformer (ViT) entrenado con aprendizaje auto-supervisado (self-distillation con teacher-student y perdida de consistencia entre vistas) sobre un corpus curado de imagenes a gran escala. Produce representaciones visuales densas y de alta calidad que funcionan como backbone congelado para clasificacion, segmentacion, deteccion, recuperacion de imagenes y estimacion de profundidad, sin necesidad de ajuste fino en muchos casos. La variante g/14 corresponde al tamano giant con parches de 14x14 pixeles.

La relevancia de esta ficha es practica: para quien despliega DINOv2 en produccion o en una GPU de consumo, esta version float16 reduce el uso de VRAM y el ancho de banda de memoria a costa de una precision numerica controlada. La model card documenta la verificacion byte a byte de los tensores en modo portable y kernels sobre una RTX 5060 Ti, con errores medios y maximos identicos a los del original float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (ViT) con 4 tokens de registro, encoder auto-supervisado DINOv2 |
| Parametros totales | no disponible (el tamano del archivo float16 es de 2279,3 MB; el original float32 es de 4546,1 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto; la resolucion de entrada no se documenta en la informacion proporcionada) |
| Tipos de cuantizacion | float16 (163 de 568 tensores flotantes convertidos; el resto permanece en float32) |
| Idiomas soportados | no disponible (modelo de vision, sin interfaz de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (flat, float16 con tensores float32 conservados) |

## Arquitectura y entrenamiento

El modelo base es un ViT giant con parches de 14x14 y 4 tokens de registro (register tokens), una modificacion introducida por DINOv2 para evitar artefactos en los mapas de atencion y mejorar la calidad de las representaciones densas. Se entrena de forma auto-supervisada combinando self-distillation (un teacher y un student que procesan vistas aumentadas de la misma imagen) con perdidas de consistencia, sin etiquetas humanas. El checkpoint original se distribuye como torch pickle float32 (dinov2_vitg14_reg4_pretrain.pth) y esta publicado bajo licencia Apache-2.0 por Facebook Research.

La conversion realizada por fastforks no modifica el entrenamiento ni la topologia: lee el pickle con `torch.load(weights_only=True)`, lo aplana a un safetensors float32 y aplica `convert_fp16.py`, que redondea cada valor float32 a float16 salvo en los tensores que float16 degradaria de forma perceptible. Se mantienen en float32 las estadisticas de normalizacion, los embeddings de posicion y de token, los tensores 0-d y 1-d, y cualquier matriz con valores fuera del rango float16 (|x| > 65504) o con error relativo superior a 1e-3. En total, 163 de 568 tensores flotantes pasan a float16; los nombres de claves, las formas y los tensores enteros no cambian. La verificacion documentada compara la salida del archivo convertido con la del original en CUDA: en modo portable y en modo kernels, el error medio y maximo de last_hidden_state coincide exactamente con el del original (0,004815 / 0,02756 en portable; 0,007785 / 0,04094 en kernels) y la salida es identica byte a byte.

## Capacidades

- Extraccion de caracteristicas visuales densas (features por parche y representacion global CLS) para imagenes.
- Backbone congelado para clasificacion de imagenes y tareas de reconocimiento visual sin ajuste fino.
- Segmentacion semantica y de instancias mediante cabezas ligeras sobre las features densas.
- Deteccion de objetos y estimacion de profundidad monocular con cabezas especificas.
- Recuperacion de imagenes (image retrieval) y similitud visual mediante embeddings.
- Coincidencia densa entre imagenes (correspondencia de puntos y partes) por su calidad de features por parche.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder de vision, no un modelo generativo de lenguaje.
- No tiene capacidades multilingues ni de generacion de texto.

## Casos de uso

- Clasificacion de imagenes en produccion: se congela el encoder y se entrena una cabeza lineal o un MLP ligero sobre las features CLS; el coste de entrenamiento es minimo y el modelo base aporta representaciones robustas sin necesidad de grandes datasets etiquetados.
- Segmentacion semantica en pipelines de vision industrial: se usan las features por parche como entrada a un decodificador ligero para delimitar piezas, defectos o regiones en imagenes de inspeccion, aprovechando la resolucion densa de los mapas de atencion.
- Recuperacion de imagenes por similitud: se indexan los embeddings globales en una base vectorial (FAISS, Milvus) para busqueda visual en catalogos, archivos fotograficos o sistemas de recomendacion visual.
- Deteccion de objetos con cabezas acopladas: se conecta un detector ligero (por ejemplo, basado en DETR) sobre las features del backbone para tareas de conteo o localizacion en entornos con GPU limitada, ya que la version float16 reduce la VRAM necesaria.
- Estimacion de profundidad monocular: se entrena una cabeza de regresion sobre las features densas para generar mapas de profundidad en robotica movil o reconstruccion 3D, con la ventaja de que el encoder ya captura estructura geometrica y semantica.
- Preprocesado para modelos multimodales: se usa como extractor de vision congelado en arquitecturas vision-language, alimentando las features al modulo de proyeccion, con un coste de memoria menor que el checkpoint float32.
- Despliegue en GPU de consumo: al ocupar aproximadamente 2,3 GB en float16, cabe en tarjetas con 8 GB o mas (RTX 3060, RTX 4060, RTX 5060 Ti) junto con cabezas de tarea y batches moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la verificacion numerica de la conversion (error medio y maximo de last_hidden_state frente al original float32) y no incluye metricas de tareas como ImageNet, ADE20K o COCO.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB solo para los pesos en float16; con activaciones y un batch pequeno en resolucion estandar, el consumo practico se situa en el rango de 4 a 6 GB, aunque este dato no esta documentado en la informacion proporcionada.
- GPU recomendadas: cualquier GPU con soporte float16 nativo y al menos 8 GB de VRAM para inferencia comoda; para entrenamiento de cabezas o batches grandes, A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4070, RTX 5060 Ti y superiores, siempre que se use float16.
- Opciones de despliegue: el ecosistema fastforks (libreria declarada en la model card) carga el archivo directamente en float16 sobre CUDA; alternativamente, al ser un safetensors plano con los nombres de claves del autor, se puede cargar con `load_state_dict` en el modelo DINOv2 original de PyTorch, que castea los tensores float16 al dtype del modelo. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de vision.
- Latencia y throughput: no disponibles en la informacion proporcionada. La verificacion se realizo en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130, pero sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2-vitg14-reg-fp16 (esta ficha) | no disponible (archivo de 2279,3 MB en float16) | ViT encoder auto-supervisado | no disponible | Apache-2.0 | Hugging Face (fastforks) |
| DINOv2 ViT-g/14 original (float32) | no disponible (archivo de 4546,1 MB en float32) | ViT encoder auto-supervisado | no disponible | Apache-2.0 | Facebook Research (URL directa) |
| DINOv2 ViT-L/14 | no disponible | ViT encoder auto-supervisado | no disponible | Apache-2.0 | Facebook Research |
| CLIP ViT-L/14 | no disponible | ViT + encoder de texto contrastivo | no disponible | Licencia de OpenAI (no Apache-2.0) | OpenAI |

La comparativa se limita a variantes del mismo linaje porque la informacion proporcionada no incluye datos de rendimiento de alternativas. La diferencia clave frente al original es el formato (float16 frente a float32) y el peso en disco; frente a CLIP, la diferencia conceptual es que DINOv2 no tiene torre de texto y esta optimizado para features visuales densas, no para alineamiento imagen-texto.

## Limitaciones y advertencias

- La conversion a float16 introduce redondeo: aunque la verificacion documenta errores identicos al original en las pruebas realizadas, no se garantiza que todas las tareas downstream se comporten exactamente igual; conviene validar en el caso de uso concreto.
- Algunos tensores permanecen en float32 por diseno (normalizacion, embeddings, tensores 0-d y 1-d); el archivo no es float16 puro y requiere un cargador que respete los dtypes mixtos.
- Es un encoder de vision: no genera texto, no soporta tool calling ni agentes, y no debe presentarse como modelo de lenguaje.
- Riesgo de sesgo: DINOv2 se entrena con un corpus de imagenes curado por los autores; los sesgos de representacion de ese corpus pueden propagarse a las features y a las tareas downstream. La model card no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las cabezas acopladas (segmentacion, profundidad) pueden producir predicciones erroneas con alta confianza en dominios fuera de distribucion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los derechos de autor del modelo base siguen siendo de los autores originales; la conversion es de los mantenedores de fastforks. Se debe conservar el aviso de licencia y el NOTICE.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion es 2026-12-08; es un artefacto reciente y poco validado por la comunidad, por lo que conviene verificar el SHA-256 antes de usarlo en produccion.
- No se documentan limitaciones de contexto ni de idioma porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/dinov2-vitg14-reg-fp16
- Checkpoint original: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitg14/dinov2_vitg14_reg4_pretrain.pth
- Repositorio DINOv2 de Facebook Research: https://github.com/facebookresearch/dinov2
- Licencia Apache-2.0 del modelo base: https://github.com/facebookresearch/dinov2/blob/HEAD/LICENSE
- Proyecto fastforks: https://github.com/kleinicke/fastforks
