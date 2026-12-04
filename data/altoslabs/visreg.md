# altoslabs/visreg

## Resumen

VISReg (Variance-Invariance-Sketching Regularization) es un metodo de preentrenamiento auto-supervisado para vision transformers desarrollado por Altos Labs en colaboracion con la Brown University (Haiyu Wu, Randall Balestriero y Morgan Levine). El modelo resuelve el problema del aprendizaje de representaciones visuales sin etiquetas mediante un objetivo de tipo JEPA (joint-embedding predictive architecture) que no requiere red profesora ni codificador de momento, simplificando notablemente el pipeline de entrenamiento frente a alternativas como DINOv2.

El objetivo combina cuatro terminos: uno de centrado, uno de escala por dimension, uno de forma que ajusta proyecciones aleatorias unidimensionales ordenadas a cuantiles gaussianos, y un termino de invariancia a la vista. El resultado empuja la distribucion del lote hacia una gaussiana isotropica, evitando el colapso de representaciones sin los mecanismos heuristicos habituales.

Se publican tres checkpoints (ViT-B/16 y ViT-L/14 preentrenados en ImageNet-1K, y ViT-L/14 en ImageNet-22K) orientados a extraccion de caracteristicas con backbone congelado. Su relevancia actual radica en que iguala a DINOv2 ViT-L/14 en un benchmark de out-of-distribution linear-probe (72,94 frente a 72,93), con una receta de entrenamiento mas sencilla. La licencia es exclusivamente academica y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16 y ViT-L/14) con cabeza de proyeccion para preentrenamiento JEPA |
| Parametros totales | ViT-B/16: 85.798.656 (backbone) + 6.312.194 (cabeza); ViT-L/14: 303.178.752 (backbone) + 7.098.754 (cabeza) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors y state_dict de PyTorch en precision original) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Altos Academic Research License (solo uso no comercial) |
| Formato de pesos | safetensors y .pt (state_dict de PyTorch); config.json con metadatos por checkpoint |

## Arquitectura y entrenamiento

La arquitectura es un vision transformer estandar de timm (ViT-B/16 con parches de 16x16 y ViT-L/14 con parches de 14x14) entrenado con un objetivo auto-supervisado propio de tipo JEPA. A diferencia de DINO o DINOv2, no hay red profesora ni codificador de momento: el objetivo VISReg opera directamente sobre las proyecciones del propio encoder. La funcion de perdida consta de un termino de centrado, un termino de escala por dimension, un termino de forma que compara proyecciones aleatorias unidimensionales ordenadas con cuantiles de una gaussiana, y un termino de invariancia entre vistas aumentadas. El efecto conjunto empuja la distribucion del lote hacia una gaussiana isotropica y previene el colapso de representaciones.

Los datos de preentrenamiento son ImageNet-1K para dos de los checkpoints e ImageNet-22K para el tercero. No se detalla en la informacion disponible el numero de tokens o imagenes vistas, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO (no aplicables en un modelo de vision auto-supervisado). La innovacion tecnica destacable es la eliminacion del par profesor-estudiante y del momentum encoder, lo que reduce la complejidad de la receta de entrenamiento manteniendo resultados competitivos en evaluacion linear-probe out-of-distribution.

## Capacidades

- Extraccion de caracteristicas visuales con backbone congelado: devuelve el token CLS de la ultima capa (768 dimensiones para ViT-B/16, 1024 para ViT-L/14).
- Aprendizaje de representaciones auto-supervisado sin etiquetas, util para transfer learning en dominios con pocos datos etiquetados.
- Evaluacion linear-probe: las features congeladas admiten clasificadores lineales entrenados sobre ellas con buen rendimiento out-of-distribution.
- Fine-tuning y preentrenamiento continuado: se puede cargar el backbone junto con la cabeza de proyeccion mediante el cargador del repositorio de codigo.
- Robustez a cambios de distribucion: el benchmark reportado se centra en seis datasets out-of-distribution (DTD, Galaxy10, AID, ChestX-ray14, RetinaMNIST y OrganAMNIST).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es exclusivamente un extractor de caracteristicas de imagen.
- No dispone de modo thinking, vision generativa ni procesamiento de audio.

## Casos de uso

- Clasificacion medica con pocas etiquetas: usar las features congeladas de `visreg-vit-l-inet22k` como entrada a un clasificador lineal o una regresion logistica para tareas como deteccion de patologia en ChestX-ray14 o clasificacion de RetinaMNIST, aprovechando que el modelo fue evaluado especificamente en esos dominios out-of-distribution.
- Busqueda y recuperacion de imagenes: extraer embeddings CLS de 1024 dimensiones con el backbone congelado e indexarlos en una base vectorial para recuperacion por similitud coseno en catalogos visuales.
- Clasificacion de imagenes astronomicas: aplicar el modelo a Galaxy10 para separar morfologias de galaxias, un dominio muy alejado de ImageNet donde el benchmark reporta buen comportamiento out-of-distribution.
- Analisis de imagenes aereas y satelitales: usar el checkpoint como extractor para AID (Aerial Image Dataset) en tareas de clasificacion de uso del suelo, con fine-tuning ligero de la cabeza.
- Preentrenamiento base para dominios cientificos: partir de los pesos VISReg y hacer preentrenamiento continuado con el cargador `load_visreg_encoder` sobre datos propios no etiquetados, reduciendo el coste frente a entrenar desde cero.
- Deteccion de texturas y materiales: emplear las features para tareas de clasificacion de texturas (DTD) en control de calidad industrial o inspeccion visual automatizada.
- Investigacion en representaciones auto-supervisadas: usar los checkpoints como linea base reproducible para comparar objetivos JEPA frente a DINOv2 u otros metodos en benchmarks linear-probe.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden al benchmark linear-probe out-of-distribution de seis datasets (DTD, Galaxy10, AID, ChestX-ray14, RetinaMNIST, OrganAMNIST), expresados como precision media.

| Modelo | Datos de preentrenamiento | Precision media OOD |
|---|---|---|
| visreg-vit-l-inet1k (ViT-L/14) | ImageNet-1K | 70,63 |
| visreg-vit-l-inet22k (ViT-L/14) | ImageNet-22K | 72,94 |
| DINOv2 ViT-L/14 | LVD-142M | 72,93 |

No se han publicado en la informacion disponible resultados desagregados por dataset, ni metricas de MMLU, HumanEval o GSM8K (no aplicables a un modelo de vision).

## Requisitos de hardware

- VRAM estimada para inferencia: ViT-B/16 en fp32 requiere aproximadamente 0,4 GB de pesos (unos 0,2 GB en fp16); ViT-L/14 en fp32 ronda 1,3 GB (unos 0,65 GB en fp16), mas activaciones segun el tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente para inferencia por lotes pequenos; para extraccion masiva se recomienda A100, H100 o RTX 4090 por throughput.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, incluso en fp32 para el ViT-L.
- Opciones de despliegue: carga directa con timm y safetensors (recomendado por el autor), o via el cargador del repositorio de codigo (`load_visreg_encoder`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros (backbone) | Contexto / entrada | Precision media OOD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VISReg ViT-L/14 (inet22k) | 303 M | imagen 224x224 | 72,94 | Academica no comercial | Hugging Face (altoslabs/visreg) |
| DINOv2 ViT-L/14 | ~300 M | imagen 224x224 (parches 14) | 72,93 | Apache 2.0 (uso comercial permitido) | Hugging Face (facebook/dinov2) |
| VISReg ViT-B/16 (inet1k) | 85,8 M | imagen 224x224 | no disponible | Academica no comercial | Hugging Face (altoslabs/visreg) |

La comparativa directa con DINOv2 se limita al benchmark reportado por los autores; no se dispone de datos de otros metodos como MAE, I-JEPA o SimCLR en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia Altos Academic Research License: prohibido el uso comercial de pesos y codigo; cualquier despliegue en produccion requiere autorizacion expresa o una licencia alternativa.
- Modelo exclusivamente de vision: no procesa texto, audio ni realiza generacion; no debe evaluarse como modelo de lenguaje.
- Riesgo de sesgo heredado de ImageNet-1K e ImageNet-22K: las representaciones pueden reflejar los sesgos de clase y geograficos de esos datasets.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero las features pueden producir clasificaciones erroneas con alta confianza en dominios muy alejados del preentrenamiento.
- Resultados out-of-distribution reportados solo sobre seis datasets concretos; el rendimiento en otros dominios (por ejemplo, imagen medica 3D o video) no esta validado.
- Sin cuantizaciones oficiales publicadas: no hay versiones GGUF, ONNX ni int8 en el repositorio, lo que limita el despliegue en entornos con restricciones de memoria.
- Repositorio con muy pocas descargas (4) y sin likes en el momento de la consulta: ecosistema de soporte y comunidad reducidos.
- La model card no detalla el numero de imagenes vistas ni la receta exacta de aumentos, lo que dificulta la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/altoslabs/visreg
- Preprint arXiv: https://arxiv.org/abs/2606.02572
- Repositorio de codigo: https://github.com/altoslabs/visreg
- Licencia: https://github.com/altoslabs/visreg/blob/main/LICENSE.md
