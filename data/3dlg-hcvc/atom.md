# 3dlg-hcvc/atom

## Resumen

ATOM (Adaptive Tokens for Masked autoencoders) es un conjunto de pesos preentrenados para codificadores de nubes de puntos 3D, desarrollado por el 3DLG-HCVC Lab (Simon Fraser University) e investigadores del Italian Institute of Technology (Tommaso Galliena, Austin T. Wang y Angel X. Chang) y asociado al articulo arXiv:2502.13923. A diferencia de los codificadores 3D clasicos que dividen la escena con priors geometricos fijos (rejillas de vóxeles o farthest point sampling), ATOM aprende los limites de los tokens de forma adaptativa segun el contenido de la escena, sin etiquetas: un modelo ligero predice los puntos enmascarados a partir de su entorno y coloca las fronteras de los tokens donde cambia la prediccion.

El repositorio publica un tokenizador sorpresa (13 MB), tres variantes del MAE (390 MB cada una), tres cabezales de segmentacion semantica (350 MB) y dos adaptadores vision-lenguaje 3D de 810-840 MB que se acoplan a LLaVA-1.5-7B y Qwen2.5-VL-7B. En su configuracion mas precisa, ATOM usa 5,5 veces menos tokens y 5,7 veces menos GFLOPs que Volt-B en ScanNet, lo que reduce de forma sustancial el coste computacional de tareas de segmentacion, grounding visual y question answering en 3D.

El repo ocupa 3,9 GB e incluye todos los checkpoints en formato safetensors. Es relevante ahora porque propone una alternativa eficiente a los esquemas de tokenizacion fija para percepción 3D, con licencia MIT y encoders compatibles con modelos de lenguaje de vision de uso extendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de nubes de puntos con tokenizacion adaptativa (surprise tokenizer) y GridMaskedAutoencoder (MAE); base Volt-B para el encoder |
| Parametros totales | No disponible (los pesos publicados ocupan entre 13 MB y 840 MB por variante; el encoder Volt-B completo no se reporta en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los tokens representan regiones de la nube de puntos, no texto) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; no consta version cuantizada) |
| Idiomas soportados | No disponible (el componente 3D es agnostico al idioma; los adaptadores VL usan LLaVA-1.5-7B y Qwen2.5-VL-7B, cuyas lenguas dependen del modelo base) |
| Licencia | MIT |
| Formato de pesos | safetensors (acompanados de config.yaml y train_overrides.yaml) |

## Arquitectura y entrenamiento

ATOM separa dos etapas. Primero, un tokenizador sorpresa (T1, MaskedAttributePredictor, 13 MB) aprende a predecir los puntos enmascarados a partir de una bola de 10 cm alrededor y utiliza los cambios en esa prediccion como puntuación de sorpresa para situar los limites de los tokens: las superficies uniformes quedan particionadas en pocos tokens y las regiones con detalle en muchos. El tamaño de los tokens se controla con dos hiperparametros, la constante de fusion (`merge_c`, "c") y el tamaño minimo en vóxeles (`min_size`, "m"). Valores mas pequenos generan mas tokens y mas pequenos. El tokenizador se congela y se reutiliza para precomputar los tokens sorpresa de cualquier modelo que lo use.

En segundo lugar se entrena un GridMaskedAutoencoder con enmascarado de vóxeles independiente para evitar que los tokens enmascarados filtren informacion posicional. Las variantes publicadas son `mae/c05_m10`, `mae/c1_m20` y `mae/c1_m50`, todas con encoder Volt-B. Cuando el entrenamiento usó EMA se publican los pesos EMA, que son los evaluados en el articulo. Los cabezales de segmentacion se derivan de esos MAE y se ajustan con destilacion a partir de un teacher sparse-UNet congelado (no incluido y no necesario para inferir). Los adaptadores vision-lenguaje 3D se entrenaron a partir del encoder de `segmentation/c05_m10` en una epoca intermedia (50 para LLaVA-1.5, 67 para Qwen2.5-VL) con el encoder congelado, e incluyen un conector, un decoder de mascaras `[SEG]` y adaptadores LoRA de rango 32. Los VLMs no incluyen el modelo de lenguaje: se descargan aparte de llava-hf y Qwen.

## Capacidades

- Tokenizacion adaptativa de nubes de puntos 3D sin etiquetas, con control del numero de tokens mediante `merge_c` y `min_size`.
- Reconstruccion de puntos mediante MAE (predicción de puntos enmascarados para preentrenamiento autorregulado).
- Segmentacion semantica 3D con clasificadores por dataset: ScanNet20, ScanNet200, ScanNet++ (top 100), ARKitScenes (LabelMaker, 185 clases) y S3DIS (13 clases).
- Visual grounding 3D: localizacion de regiones de la escena referidas en lenguaje natural.
- 3D question answering y captioning en combinacion con LLaVA-1.5-7B o Qwen2.5-VL-7B.
- Integracion con modelos de lenguaje de vision mediante adaptadores LoRA (rango 32) y un decoder de mascaras `[SEG]`.
- Consumo reducido de tokens y GFLOPs: 5,5x y 5,7x menos que Volt-B en ScanNet en el ajuste mas preciso.
- No dispone de capacidades de generacion de texto propia: depende de los modelos base para la parte linguistica.

## Casos de uso

- Segmentacion semantica de escenas interiores: usar `segmentation/c05_m10` (o c1_m20, c1_m50) para etiquetar nubes de puntos de entornos captados con LiDAR o RGB-D; el modelo lleva clasificadores especificos para ScanNet, ScanNet++, ARKitScenes y S3DIS, por lo que cubre seis etiquetados distintos con un mismo backbone y reducir el coste por entorno.
- Localizacion de objetos por descripcion natural en 3D (visual grounding): acoplar `vlm/qwen25vl_7b` a Qwen2.5-VL-7B-Instruct para consultar "donde esta la silla junto a la ventana" y obtener la mascara `[SEG]` de la region correspondiente, util en robótica de asistencia o gestion de espacios.
- 3D question answering en asistentes de hogar: el adaptable `vlm/llava15_7b` con LLaVA-1.5-7B permite responder preguntas en lenguaje natural sobre escenas reconstruidas, tarea tipica en benchmarks como ScanQA o SQA3D.
- Preentrenamiento eficiente de codificadores 3D en pipelines propios: los MAE publicados se pueden reutilizar como backbone con la ruta `hf://3dlg-hcvc/atom/mae/c05_m10/model.safetensors` en `scripts/train.py`, reduciendo el coste de tokens frente a esquemas con voxel grids o FPS.
- Generacion de captions de escenas 3D para catalogos o gemelos digitales: el adaptador VLM se puede aplicar a reconstrucciones de interior para producir descripciones que alimenten un indice de activos de construccion.
- Investigación en tokenizacion adaptativa 3D: el tokenizador sorpresa (13 MB) se puede aplicar a nubes de puntos nuevas y comparar cómo cambia el rendimiento al variar `merge_c` y `min_size`, evaluando el compromiso entre precision y coste computacional.
- Eficiencia en despliegues en el borde: la combinacion de pocos tokens y pocos GFLOPs facilita ejecutar segmentacion 3D en plataformas con recursos limitados (drones, estaciones moviles) frente a codificadores densos.

## Benchmarks y rendimiento

No se han publicado resultados numericos detallados de benchmarks en la informacion disponible. La model card solo indica la mejora de eficiencia frente a Volt-B en ScanNet: 5,5x menos tokens y 5,7x menos GFLOPs en el ajuste mas preciso de ATOM, y que el modelo iguala o supera a otros MAE y a metodos de tokenizacion adaptativa en segmentacion, visual grounding y question answering.

## Requisitos de hardware

- Tokenizador sorpresa (`tokenizer/surprise_t1`, 13 MB): se ejecuta en CPU o en cualquier GPU consumer; es el componente mas ligero del repo.
- MAE (390 MB cada variante): cabe con holgura en GPUs consumer de 8 GB o menos con fp16/bf16; en CPU es viable para evaluacion puntual.
- Modelos de segmentacion (350 MB): requisito de memoria similar al MAE; los tokens sorpresa se precomputan una vez con `scripts/data/precompute_surprise_tokens.py` y se reutilizan.
- Adaptadores VLM (810-840 MB): requieren cargar ademas LLaVA-1.5-7B o Qwen2.5-VL-7B-Instruct, que ocuparian del orden de 14-16 GB en fp16/bf16; se recomienda GPU de 24 GB (RTX 4090, A6000) en adelante, o una A100/H100 para procesar lotes grandes de escenas. Los adaptadores LoRA de rango 32 anaden poca memoria adicional.
- Opciones de despliegue: el codigo oficial (`atom.hub.from_pretrained`) y los scripts `scripts/train.py` y `scripts/evaluation/evaluate.py`; el repo no publica integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje generativo, sino un codificador 3D mas adaptadores que dependen del runtime de los LLM base.
- Latencia y throughput: no disponibles; dependeran del numero de tokens generados por el tokenizador, controlado con `merge_c` y `min_size`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros publicados | Contexto / tokens | Rendimiento (segun fuentes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ATOM (este repo) | MAE adaptativo 3D + adaptadores VLM | Hasta 390 MB (MAE); 840 MB (adaptador VLM) | Tokens adaptativos; 5,5x menos tokens que Volt-B en ScanNet | Igual o superior a MAE y tokenizacion adaptativa; no se publican cifras detalladas | MIT | Hugging Face y GitHub |
| Volt-B | Encoder 3D Volt | No disponible en la informacion | Mas tokens y 5,7x mas GFLOPs que ATOM en ScanNet | Referencia de comparacion en la model card | No disponible | No disponible |
| MAE convencionales (Point-MAE, Point-M2AE) | Tokenizacion fija | No disponible | Depende del esquema de muestreo (FPS, voxels) | ATOM los iguala o supera segun la model card | No disponible | No disponible |
| Modelos de tokenizacion adaptativa (referencias de la model card) | Tokenizacion por contenido | No disponible | No disponible | ATOM los iguala o supera segun la model card | No disponible | No disponible |

No se han encontrado en la informacion proporcionada comparativas numericas con alternativas concretas: la model card cita a Volt-B y a otros metodos MAE y de tokenizacion adaptativa sin dar tablas de resultados.

## Limitaciones y advertencias

- La model card no reporta sesgos, tasas de alucinacion ni degradacion en dominios fuera de los datasets de entrenamiento (ScanNet, ScanNet++, ARKitScenes, S3DIS); cualquier uso fuera de entornos interiores similares debe validarse.
- Al tratarse de un codificador 3D y no de un LLM, todas las capacidades linguísticas dependen de LLaVA-1.5-7B o Qwen2.5-VL-7B-Instruct, que tienen sus propias licencias y limitaciones; el repo separa esos modelos y los descarga aparte.
- Los adaptadores VLM se entrenaron con el encoder congelado en una epoca intermedia (50 para LLaVA-1.5, 67 para Qwen2.5-VL) y no representan los pesos finales del encoder de segmentacion; si se necesita precision maxima, conviene reentrenar o revalidar.
- Las tareas dependen de tokens sorpresa precomputados con el tokenizador y los valores `c` y `m` concretos; si estos no coinciden con los del checkpoint, los resultados se degradaran.
- La segmentacion con destilacion usa un teacher sparse-UNet que no se publica; no es necesario para inferencia, pero limita la reproduccion exacta del entrenamiento.
- No se ha publicado informacion sobre cuantizacion ni versiones reducidas para inferencia en CPU; aunque los pesos son pequenos, la integracion con runtimes de LLM de alto rendimiento no esta documentada.
- La model card esta truncada al final ("Third-party models and lic..."), lo que sugiere que hay avisos de licencias de terceros pendientes de leer antes de reutilizar los modelos base.

## Enlaces

- Hugging Face: https://huggingface.co/3dlg-hcvc/atom
- Proyecto: https://3dlg-hcvc.github.io/atom
- Codigo: https://github.com/3dlg-hcvc/atom
- Articulo: https://arxiv.org/abs/2502.13923
- Referencia adicional etiquetada en el repo: arXiv:2612.29421 (no disponible para consulta en esta ficha)
- Modelo base LLaVA-1.5-7B: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- Modelo base Qwen2.5-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
