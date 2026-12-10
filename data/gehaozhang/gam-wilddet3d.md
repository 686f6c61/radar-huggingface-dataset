# gehaozhang/gam-wilddet3d

## Resumen

GAM-WildDet3D es un conjunto de pesos de deteccion 3D de proposito general que forma parte de GAM (Grounded Action Model), un marco de investigacion orientado a robótica presentado por Gehao Zhang, Weikai Huang, Shailesh Shailesh, Yiyan Peng, Jiafei Duan y Ranjay Krishna (arXiv:2609.23863). El repositorio contiene dos artefactos: el detector WildDet3D general, construido sobre un backbone SAM 3 con cabezas de caja 2D y 3D y una cabeza de profundidad, y una "span head" universal que convierte una instruccion de tarea en frases de objetos a localizar.

El modelo resuelve el problema del grounding 3D open-vocabulary en entornos roboticos: dada una imagen y un prompt de texto o de clic, localiza objetos y estima sus cajas 3D y nubes de puntos sin necesidad de etiquetado manual. Es la pieza de percepcion por defecto de la linea LeRobot de GAM (configuracion `configs/lerobot_bimanual.yaml`), lo que permite entrenar politicas sobre datasets de robot con una simple cadena de tarea como supervision.

Estos pesos son deliberadamente independientes de benchmark: no estan ajustados a ninguna escena concreta, por lo que en un robot, camara u objetos nuevos el detector y la span head pueden requerir fine-tuning. El repositorio ocupa 4,8 GB y la licencia de los pesos del detector es la SAM License, mientras que la span head y el codigo se distribuyen bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector WildDet3D sobre backbone SAM 3 (con LingBot-Depth) con cabezas de caja 2D, caja 3D y profundidad; span head con encoder flan-t5-large congelado y cabeza transformer de 2 capas |
| Parametros totales | No disponible (pesos del detector: 4,7 GB; span head: 26 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada visual letter-boxed a 1008 x 1008 pixeles) |
| Tipos de cuantizacion | No disponible (pesos en `.pt` de PyTorch; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible (prompts de texto en lenguaje natural; no se especifica cobertura linguistica) |
| Licencia | SAM License para los pesos de WildDet3D; MIT para span heads, checkpoints de politica y caches; codigo GAM bajo MIT |
| Formato de pesos | PyTorch `.pt` (`wilddet3d_general_v1.pt`, `span_head_universal.pt`) |

## Arquitectura y entrenamiento

WildDet3D es un detector de objetos con backbone SAM 3 que acepta prompts de texto o de clic y produce, ademas de cajas 2D, cajas 3D y nubes de puntos mediante una cabeza de profundidad basada en LingBot-Depth. La version incluida aqui (`wilddet3d_general_v1.pt`) se ha entrenado sobre una mezcla general que incluye el dataset DROID; el orden de ejes de las extensiones es `[h, l, w]` con `box_whl_perm: [1, 2, 0]`. La entrada nativa ronda los 1000 pixeles: las imagenes se letter-boxean a 1008 x 1008 antes del backbone, lo que degrada la calidad en datasets de baja resolucion (256 x 256 o 224 x 224) que se reescalan hacia arriba.

La span head (`span_head_universal.pt`) es un encoder flan-t5-large congelado seguido de un transformer de 2 capas, entrenado sobre plantillas de RoboTwin, LIBERO, anotaciones de DROID y aproximadamente 80.000 cadenas de tarea de datasets LeRobot del Hub. Su funcion es extraer las frases de objeto de una instruccion; despues, `GAM.text.phrases.manipulation_objects()` descarta referencias espaciales ("from the top drawer", "beside the box") para que solo los objetos sobre los que se actua se conviertan en slots. El pipeline de percepcion detecta las frases en el primer frame y las sigue con CoTracker offline a lo largo del episodio, de modo que el entrenamiento puede usar esos puntos como prompt frame a frame. La receta monoculo (`detector_depth: zero`, `geometry_depth: pred`) no necesita profundidad ni calibracion mas alla de las intrinsecas de camara del yaml. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si se aplico RLHF o DPO.

## Capacidades

- Deteccion open-vocabulary de objetos guiada por prompts de texto y de clic.
- Grounding 3D: estimacion de cajas 3D y nubes de puntos a partir de una sola imagen monoculo.
- Estimacion de profundidad mediante cabeza dedicada (LingBot-Depth).
- Extraccion de frases de objeto desde instrucciones de tarea en lenguaje natural (span head).
- Seguimiento de objetos a lo largo de episodios mediante CoTracker offline.
- Integracion nativa con LeRobot: entrenamiento sobre datasets de robot sin etiquetado manual.
- Dos modos de entrenamiento: `precompute` (cache de caracteristicas, 36x36 patch tokens, cajas 3D y nubes de puntos; 0,3-1 GB por 1000 frames) y `e2e` (detector dentro del bucle, 0,6-1 s por muestra).
- Reentrenamiento de la span head con instrucciones propias mediante `GAM.text.train_span_head`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni audio.

## Casos de uso

- Manipulacion bimanual con LeRobot: entrenar una politica sobre un dataset propio usando la cadena de tarea como unica supervision; el detector genera las cajas 3D y nubes de puntos que alimentan al policy, eliminando el etiquetado manual frame a frame.
- Grounding de instrucciones en entornos nuevos: dado "coge la taza roja de la estanteria", la span head extrae "taza roja" y el detector la localiza en 3D para que el planificador robotico calcule el punto de agarre.
- Precalculo de percepcion para entrenamiento rapido: ejecutar el detector congelado una vez sobre cada frame y almacenar las caracteristicas (0,3-1 GB por 1000 frames) para iterar sobre la politica sin repetir la inferencia.
- Seguimiento de objetos durante episodios largos: usar CoTracker para mantener la identidad del objeto tras la deteccion inicial, util en tareas de pick-and-place con oclusiones.
- Prototipado de pipelines de robotica monoculo: la receta `detector_depth: zero` con `geometry_depth: pred` permite desplegar sin sensor de profundidad ni calibracion extrínseca, solo con las intrinsecas de camara.
- Generacion de anotaciones 3D para datasets de robot: procesar grabaciones existentes a 640 x 480 o superior para obtener cajas 3D y nubes de puntos que sirvan como pseudo-etiquetas en un dataset de entrenamiento.
- Fine-tuning de percepcion por dominio: ajustar el detector y la span head a una celula de fabricacion o a un conjunto de objetos concreto partiendo de estos pesos generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos del detector ocupan 4,7 GB en precision original, por lo que en fp32 se requiere al menos esa cantidad mas activaciones del backbone SAM 3 a 1008 x 1008, lo que en la practica exige GPU de gama alta.
- GPU recomendadas: no especificadas por el autor; por el tamano del backbone y la resolucion de entrada, se situa en el rango de A100, H100 o RTX 4090/A6000 con suficiente memoria.
- Cabe en GPU de consumo: no confirmado; una RTX 4090 (24 GB) es la candidata mas plausible, pero no hay datos publicados de consumo real.
- Opciones de despliegue: el codigo de referencia usa PyTorch y LeRobot (`benchmarks/lerobot/train.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector visual de este tipo.
- Latencia y throughput: en modo `e2e` el autor reporta aproximadamente 0,6-1 s por muestra; el modo `precompute` elimina ese coste del bucle de entrenamiento a cambio de almacenar la cache en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GAM-WildDet3D | No disponible (4,7 GB) | 1008 x 1008 pixeles | Deteccion open-vocabulary + grounding 3D + profundidad | SAM License | Hugging Face (gehaozhang/gam-wilddet3d) |
| WildDet3D (Allen Institute for AI) | No disponible | No disponible | Deteccion 3D open-vocabulary | No disponible en la informacion | GitHub allenai/WildDet3D |
| SAM 3 (Meta) | No disponible | No disponible | Segmentacion y deteccion con prompts | SAM License | GitHub facebookresearch/sam3 |

GAM-WildDet3D es un fine-tuning de WildDet3D, que a su vez se apoya en SAM 3 y LingBot-Depth, por lo que la comparativa directa con esos modelos padre es la mas relevante. No se dispone de datos de benchmarks que permitan comparar rendimiento numerico entre ellos.

## Limitaciones y advertencias

- Los pesos son independientes de benchmark y no estan ajustados a ninguna escena; en un robot, camara u objetos nuevos el detector y la span head pueden necesitar fine-tuning para un grounding fiable.
- La resolucion importa: con datasets por debajo de 640 x 480 (por ejemplo 256 x 256 o 224 x 224) las imagenes se reescalan, los objetos pequenos pierden detalle y la calidad de deteccion y de cajas 3D cae de forma notable.
- La licencia SAM License de los pesos del detector impone restricciones que deben revisarse antes de un uso comercial; el codigo, las span heads y los checkpoints de politica son MIT.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo de percepcion, el riesgo principal es la deteccion erronea o la mala estimacion de cajas 3D, no la generacion de texto.
- La cobertura linguistica de los prompts de texto no esta especificada; la span head se entreno sobre plantillas y cadenas de tarea mayoritariamente en ingles.
- El modo `precompute` exige mantener la cache en disco (0,3-1 GB por 1000 frames) y reconstruirla cuando cambien los ajustes de percepcion.
- No hay resultados de benchmarks publicados en la informacion disponible, lo que impide validar el rendimiento frente a alternativas.
- El modelo no genera texto ni razona; no debe evaluarse como un LLM.

## Enlaces

- Hugging Face: https://huggingface.co/gehaozhang/gam-wilddet3d
- Paper: https://arxiv.org/abs/2609.23863
- Codigo: https://github.com/GehaoZhang6/Grounded-Action-Model
- Benchmark GAM-LIBERO-PRO: https://huggingface.co/gehaozhang/gam-libero-pro
- Benchmark GAM-RoboTwin: https://huggingface.co/gehaozhang/gam-robotwin
- WildDet3D (Allen Institute for AI): https://github.com/allenai/WildDet3D
- Licencia SAM: https://github.com/facebookresearch/sam3/blob/main/LICENSE
