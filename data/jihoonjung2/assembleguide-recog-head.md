# JihoonJung2/assembleguide-recog-head

## Resumen

AssembleGuide es un cabezal de embeddings pequeño (una MLP de dos capas) desarrollado por JihoonJung2 en el contexto del proyecto académico "AssembleGuide" (Gachon University AI P-실무프로젝트 2026-2), orientado a la asistencia de montaje con realidad aumentada. No es un modelo generativo ni un LLM: se trata de un componente de reconocimiento visual que se apoya sobre características congeladas de un backbone (DINOv2 ViT-S/14 o ResNet18) y produce un vector de 128 dimensiones normalizado en L2, pensado para clasificación few-shot mediante prototipos.

El problema que resuelve es concreto: reconocer piezas de LEGO (bloques Duplo) en imágenes cenitales para guiar al usuario durante un montaje, permitiendo dar de alta piezas nuevas con solo 3-5 fotos de registro, sin reentrenar. La innovación práctica es la separación entre un cabezal entrenado una única vez sobre piezas existentes y un mecanismo de prototipos que generaliza a piezas nunca vistas.

Es relevante por su enfoque de metric learning aplicado a un caso de uso de visión en el borde (edge): el cabezal añade solo 0,1 ms de coste de inferencia sobre las características del backbone, y el sistema completo se ejecuta en CPU de portátil. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB (pesos no publicados en el repo o de tamaño despreciable).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 2 capas sobre backbone congelado (DINOv2 ViT-S/14 o ResNet18) |
| Parametros totales | no disponible (cabezal: 384→256→128 o 512→256→128; recuento exacto no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto; la model card está en coreano) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch, state dict) |
| Entrada / salida | 384 (DINOv2 CLS) o 512 (ResNet18) → 256 → 128, salida L2-normalizada |
| Backbone | DINOv2 ViT-S/14 (CLS) o ResNet18 (ImageNet), congelados |
| Dominio | Bloques LEGO Duplo, recortes cenitales |

## Arquitectura y entrenamiento

El cabezal es una MLP de dos capas que transforma la característica del backbone congelado (384 dimensiones para DINOv2 ViT-S/14 usando el token CLS, 512 para ResNet18) en un embedding de 128 dimensiones normalizado en L2. La configuración final recomendada por el autor es la de DINOv2; el cabezal sobre ResNet18 se incluye solo como comparación y el propio autor indica que ResNet18 rinde mejor sin cabezal.

El entrenamiento usa pérdida prototípica (prototypical loss) con temperatura 0,1 y aumentación de 4 rotaciones por 2 volteos horizontales. Los datos combinan el conjunto "Images of LEGO Bricks" de Kaggle (20 clases, configuración "strict" que excluye todas las piezas inclinadas y las piezas Technic) con 6 clases propias (R2x2, R2x4, B2x2, B2x4, Y2x2, Y2x8), de las que solo se usó el 40% de las colocaciones para entrenamiento. Los pesos relativos entre el dataset de Kaggle y el propio se seleccionaron por validación con un esquema de "dejar una clase fuera" como si fuera nueva. Las piezas nuevas R2x2S y B2x2S (bloques inclinados 2x2) no se usaron en entrenamiento ni validación. Se fijó la semilla 0; la variación entre semillas 0, 1 y 2 es de ±0,2 puntos porcentuales. El entrenamiento se ejecutó en una Kaggle T4 con el código `experiments/exp2_recog/d1_head_joint.py` (commit 89ca75b).

La inferencia few-shot se hace por prototipos: la media de las características de 3-5 fotos de registro de una pieza nueva constituye su prototipo, y la clasificación se resuelve por similitud en el espacio de embeddings.

## Capacidades

- Reconocimiento de piezas de LEGO Duplo en recortes cenitales mediante embeddings de 128 dimensiones.
- Clasificación few-shot de piezas nuevas con 3-5 imágenes de registro, sin reentrenamiento.
- Extracción de características visuales reutilizable sobre DINOv2 ViT-S/14 o ResNet18 congelados.
- Combinación con reglas de color HSV y área para el filtrado de candidatos (según la evaluación del autor).
- Inferencia en CPU: 257 ms para 3 imágenes con DINOv2 más 0,1 ms del cabezal en un i7-1165G7.
- No soporta tool calling, agentes, generación de texto, código, matemáticas, audio ni modo thinking: es un componente puramente visual.

## Casos de uso

- Asistencia de montaje con realidad aumentada: el cabezal identifica la pieza que el usuario tiene en la mano o sobre la mesa y el sistema AR superpone la siguiente instrucción, apoyándose en la ventana de contexto visual de 3-5 fotos registradas por pieza.
- Alta de inventario sin reentrenamiento: un usuario fotografía 3-5 veces una pieza nueva y el sistema calcula su prototipo, integrándola en el catálogo sin pasar por un pipeline de entrenamiento.
- Control de calidad en líneas de clasificación de piezas: el embedding permite agrupar y verificar piezas por similitud en un espacio métrico, con umbrales de distancia configurables.
- Verificación de inventario doméstico: dado un conjunto de piezas conocidas, el sistema detecta si una pieza observada coincide con un prototipo registrado o es desconocida.
- Robótica de pick-and-place de bajo coste: el cabezal puede ejecutarse en CPU junto a un backbone DINOv2 para clasificar piezas antes de la manipulación, con latencias compatibles con ciclos de pocos cientos de milisegundos.
- Investigación en metric learning: sirve como referencia reproducible de un cabezal prototípico sobre características congeladas, con evaluación few-shot documentada y semillas controladas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto D1 (escenario de campo: 6 clases existentes preregistradas y 2 clases nuevas registradas con K imágenes, combinando color y área):

| Metodo | Existentes (antes→despues de registro) | Nuevas K=5 | Media por bloque K=5 |
|---|---|---|---|
| Reglas HSV color + area | 100 → 77,1 | 49,2 | 70,7 |
| ResNet18 sin cabezal | 100 → 97,2 | 84,8 | 94,1 |
| DINOv2 + este cabezal | 100 → 99,3 | 84,7 | 95,5 ± 0,2 |

Tiempo de inferencia en CPU (i7-1165G7): 257 ms para 3 imágenes con DINOv2 y 0,1 ms para el cabezal. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es de texto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el cabezal es una MLP de 384→256→128 (o 512→256→128), con un peso en memoria del orden de centenares de miles de parámetros, despreciable frente al backbone.
- GPU recomendadas: el autor entrenó en una Kaggle T4; para inferencia, cualquier GPU con suficiente memoria para DINOv2 ViT-S/14 (unos 22 M de parámetros) es suficiente.
- Cabe en GPU de consumo: sí, y también en CPU; el autor reporta ejecución en un Intel i7-1165G7.
- Opciones de despliegue: PyTorch nativo (carga del `.pt` con `load_head`), descarga vía `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 257 ms para 3 imágenes DINOv2 más 0,1 ms de cabezal en CPU i7-1165G7; throughput no publicado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento few-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AssembleGuide recog-head (DINOv2) | Cabezal metric learning sobre DINOv2 | no disponible (MLP pequeña) | no aplica | 95,5 media K=5 en D1 | MIT | Hugging Face |
| AssembleGuide recog-head (ResNet18) | Cabezal metric learning sobre ResNet18 | no disponible | no aplica | 94,1 media K=5 en D1 | MIT | Hugging Face |
| DINOv2 ViT-S/14 sin cabezal | Backbone auto-supervisado | ~22 M | no aplica | No evaluado en la model card | Apache 2.0 (upstream) | Hugging Face / Meta |
| ResNet18 sin cabezal | CNN supervisada | ~11,7 M | no aplica | 94,1 media K=5 en D1 | BSD-3 (upstream) | Ampliamente disponible |

La comparativa con modelos de propósito general no es significativa: el cabezal está especializado en un dominio muy estrecho (bloques Duplo cenitales) y no es intercambiable con backbones genéricos sin reevaluación.

## Limitaciones y advertencias

- La precisión sobre piezas existentes se midió en el mismo entorno de captura que el entrenamiento (misma superficie, iluminación y cámara); en otros entornos puede degradarse.
- La precisión few-shot con K=5 para piezas nuevas es del 84,7%; el error principal es confundir piezas inclinadas con bloques regulares del mismo color y tamaño (R2x2S → R2x2, 26% de los casos).
- El modelo está diseñado exclusivamente para recortes cenitales de bloques LEGO Duplo (el doble de tamaño que el LEGO estándar); no se ha validado con LEGO clásico ni con otras vistas.
- No procesa texto ni imágenes fuera del dominio de bloques; no debe presentarse como un modelo multimodal general.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos en la clasificación por similitud cuando las piezas comparten color y geometría.
- Sesgos conocidos: el conjunto de entrenamiento excluye piezas inclinadas y Technic, por lo que el modelo no está calibrado para esas categorías.
- La licencia MIT permite uso comercial, pero el rendimiento publicado corresponde a una evaluación académica con un conjunto pequeño (D1); no hay validación en producción a mayor escala.
- El repositorio no incluye información sobre sesgos demográficos (no aplica) ni sobre robustez frente a oclusiones, reflejos o cambios de escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JihoonJung2/assembleguide-recog-head
- Dataset de referencia citado en la model card: Kaggle "Images of LEGO Bricks" (no se proporciona URL directa en la información disponible)
- Repositorio de código: `experiments/exp2_recog/d1_head_joint.py` (commit 89ca75b), sin URL pública en la información disponible
- DINOv2 (backbone): no se proporciona enlace en la información disponible
- No se han encontrado papers, blogs ni demos adicionales en la búsqueda web.
