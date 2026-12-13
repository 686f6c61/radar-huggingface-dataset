# Amirhossein75/ff-free-riding

## Resumen

El repositorio `Amirhossein75/ff-free-riding` no contiene un modelo generativo al uso, sino una coleccion de 85 checkpoints de investigacion entrenados con el algoritmo Forward-Forward (FF), un metodo de aprendizaje local que sustituye la retropropagacion por objetivos capa a capa basados en "bondad" (goodness). Los checkpoints acompanan al articulo *Cumulative-Goodness Free-Riding in Forward-Forward Networks: Real, Repairable, but Not Accuracy-Dominant* (Amirhossein Yousefiramandi, NeurIPS 2026), que estudia el fenomeno del "free-riding" entre capas cuando se acumula la bondad de forma cumulative.

Los datos cubren 47 ejecuciones de entrenamiento sobre CIFAR-10, CIFAR-100, Tiny ImageNet, IMDb, 20 Newsgroups y AG News, con redes densas y variantes MoE (hasta 32 expertos con top-4), ademas de una calibracion con retropropagacion clasica para comparar. El objetivo es permitir la reevaluacion y el sondeo de redes ya entrenadas sin necesidad de reentrenarlas.

Es relevante ahora porque ofrece artefactos reproducibles para estudiar alternativas a la retropropagacion en un momento de interes creciente por el aprendizaje local y bioinspirado. No obstante, el propio autor advierte que son artefactos de investigacion y no clasificadores de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes Forward-Forward (aprendizaje local capa a capa); variantes densas L4/D256 y L4/D128, y MoE de 16 y 32 expertos (top-4) |
| Parametros totales | Variable por checkpoint; el backbone FF de CIFAR-10 tiene 5,54 M y el CNN de calibracion BP 1,15 M |
| Parametros activos | No aplica de forma global; en las variantes MoE se activan top-4 expertos |
| Longitud de contexto | No disponible (clasificacion de imagenes y de texto, no generacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los datos de texto son en ingles: IMDb, 20 Newsgroups, AG News) |
| Licencia | CC BY 4.0 (checkpoints); el codigo asociado es Apache-2.0 |
| Formato de pesos | `.pt` (PyTorch, `state_dict` serializado) |

## Arquitectura y entrenamiento

Los checkpoints pertenecen a redes Forward-Forward, un paradigma de aprendizaje local en el que cada capa se optimiza con una funcion de "bondad" local en lugar de propagar gradientes desde la salida. El paper investiga el *cumulative goodness free-riding*: cuando la bondad se acumula entre capas, algunas capas pueden "aprovecharse" del progreso de otras sin contribuir realmente al objetivo. Las variantes incluyen terminos block-local (gamma=0), hardness-gated (kappa=0), cumulative (gamma=0,7), CP-FAIR con termino de bloque actual escalado por profundidad, y compensacion de gradiente ausente (MGC).

Las configuraciones cubren CIFAR-100 con L4/D256 densa (362 epocas de Stage-1), CIFAR-10 con MoE de 16 y 32 expertos (180 y 362 epocas), Tiny ImageNet con L4/D256 densa, y dominio de texto sobre embeddings congelados de `bert-base-uncased` (8 tokens virtuales) con MoE de 16 expertos top-4. Hay ademas 9 ejecuciones de calibracion con retropropagacion (AdamW, 362 epocas) para las filas BP de la Tabla 2. El entrenamiento incluye en algunos casos SAM (Sharpness-Aware Minimization) y aumentacion de datos debil o fuerte. Cada ejecucion produce un `stage1_best.pt` (red seleccionada por validacion) y un `stage2_best.pt` (misma red mas la cabeza de Stage-2).

## Capacidades

- Clasificacion de imagenes en CIFAR-10, CIFAR-100 y Tiny ImageNet.
- Clasificacion de texto en IMDb, 20 Newsgroups y AG News a partir de embeddings de BERT congelado.
- Reevaluacion y sondeo de redes FF entrenadas (readouts, probes, re-scoring) sin reentrenar.
- Analisis de contribucion por capa y de la cuota de gradiente (p. ej. Tabla 8, seed 42).
- Comparacion controlada FF frente a retropropagacion (redes de calibracion BP).
- Reproduccion de las tablas del paper NeurIPS 2026 a partir de los checkpoints publicados.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Investigacion sobre aprendizaje local: cargar los `stage1_best.pt` y reproducir las tablas del paper para verificar el fenomeno de free-riding sin reentrenar 47 ejecuciones.
- Estudio de alternativas a la retropropagacion: comparar directamente las redes FF con las 9 redes BP de calibracion sobre CIFAR-10 en igualdad de condiciones.
- Analisis de arquitecturas MoE en regimen local: usar los checkpoints de 16 y 32 expertos (top-4) para medir la cuota de gradiente por experto y detectar desbalance.
- Probes y readouts: aplicar cabezas lineales o sondas congeladas sobre las representaciones intermedias para evaluar la calidad de las features aprendidas localmente.
- Reproducibilidad de resultados NeurIPS: validar las Tablas 1-44 del camera-ready con los ficheros y hashes SHA-256 del manifiesto.
- Docencia y divulgacion: ilustrar el funcionamiento del algoritmo Forward-Forward con redes pequenas (1,15-5,54 M de parametros) que caben en cualquier GPU consumer.
- Auditoria de free-riding: re-scoring de los ficheros Stage-1 para cuantificar cuanto contribuye cada bloque al rendimiento final.

## Benchmarks y rendimiento

Datos extraidos directamente de la model card (precision top-1 con flip TTA en validacion, epoca seleccionada):

| Ejecucion | Dataset | Precision (val. top-1, flip TTA) |
|---|---|---|
| CIFAR-100 gamma=0, seed 42 | CIFAR-100 | 65,72 % (epoca 362) |
| CIFAR-100 gamma=0, seed 123 | CIFAR-100 | 67,44 % (epoca 360) |
| CIFAR-100 gamma=0, seed 456 | CIFAR-100 | 67,02 % (epoca 340) |

El resto de resultados (Tablas 1-44 del paper, incluidas las filas BP, MoE, Tiny ImageNet y dominio de texto) no se detallan en la informacion proporcionada. No se han publicado en esta ficha resultados completos de MMLU, HumanEval o GSM8K porque el modelo no aborda esas tareas.

## Requisitos de hardware

- VRAM estimada: los checkpoints FF Stage-1 ocupan en torno a 211 MB cada uno (redes de ~5,5 M de parametros en fp32), por lo que la inferencia cabe holgadamente en cualquier GPU con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, 4060, 4090) es suficiente; para procesar los 85 ficheros en lote conviene una A100 o H100 por ancho de banda de E/S.
- Cabe en GPU consumer: si, sin problema; el cuello de botella es el almacenamiento (40,3 GB de repo) y no el computo.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Paradigma | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ff-free-riding (este) | Forward-Forward, aprendizaje local | 1,15-5,54 M por red | No aplica | CC BY 4.0 | Checkpoints publicos |
| Redes BP de calibracion (mismo repo) | Retropropagacion clasica | 1,15 M (CNN) / 5,54 M (FF sin cabezas) | No aplica | CC BY 4.0 | Incluidas en el repo |
| Modelos de vision clasicos (ResNet, ViT) | Retropropagacion | Millones a cientos de millones | No aplica | Variable | Amplia |

La comparativa directa con modelos de vision de proposito general no es significativa: este repositorio no busca competir en precision, sino servir de base experimental para el estudio del aprendizaje local. El propio autor indica que los checkpoints "no son clasificadores de proposito general".

## Limitaciones y advertencias

- No son modelos de proposito general: solo clasifican sobre los datasets de entrenamiento y no deben desplegarse en produccion como clasificadores.
- Riesgo de sobreajuste a los dominios de entrenamiento (CIFAR, Tiny ImageNet, IMDb, AG News); sin garantias de generalizacion fuera de ellos.
- Idiomas: los datos de texto son exclusivamente en ingles; no hay soporte multilingue documentado.
- Sesgos: no se documentan analisis de sesgo; los datasets de origen (CIFAR, IMDb) tienen sesgos conocidos de etiquetado y composicion.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion, pero el codigo es Apache-2.0 y conviene revisar ambas por separado.
- 48 checkpoints adicionales no estan publicos: solo se obtienen bajo peticion al autor, lo que limita la reproducibilidad completa.
- Los ficheros de Tiny ImageNet estan etiquetados `cp_fair` pero su `cfg` almacenado tiene `gamma_scale=0`; hay que leer la configuracion interna y no fiarse del nombre.
- El repo pesa 40,3 GB; la descarga completa es costosa y muchos ficheros son redundantes entre Stage-1 y Stage-2.
- No hay cuantizaciones ni formatos GGUF/ONNX publicados, lo que dificulta el despliegue fuera de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Amirhossein75/ff-free-riding
- Paper (arXiv): https://arxiv.org/abs/2605.06240
- OpenReview: https://openreview.net/forum?id=TN0FvatX6A
- Pagina del proyecto: https://amirhossein-yousefi.github.io/ff-free-riding/
- Codigo (Apache-2.0): https://github.com/amirhossein-yousefi/ff-free-riding
