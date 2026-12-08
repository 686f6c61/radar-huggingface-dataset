# dronefreak/emsanet-r34-nbt1d-nyuv2-hypersim

## Resumen

EMSANet (ResNet34-NBt1D) es una red neuronal convolucional multi-tarea disenada para el analisis de escenas interiores a partir de imagenes RGB-D (color mas profundidad). La desarrolla el grupo de Neuroinformatica y Robotica Cognitiva de la TU Ilmenau (Daniel Seichter et al.) y se presento en el articulo "Efficient Multi-Task RGB-D Scene Analysis for Indoor Environments" (IJCNN 2022). El modelo resuelve simultaneamente segmentacion semantica, segmentacion de instancias, segmentacion panoptica, estimacion de orientacion de instancias y clasificacion de escena, todo con un unico backbone compartido.

Este checkpoint concreto es un espejo no oficial (community mirror) de los pesos originales publicados por los autores en Google Drive. El repositorio anade una copia en formato safetensors y un `config.json` con la procedencia, pero los pesos son identicos a los originales. El modelo parte de un preentrenamiento en ImageNet, pasa por un ajuste fino en el dataset sintetico Hypersim y finalmente se entrena sobre NYUv2 con 40 clases semanticas.

Con 64,3 millones de parametros, es un modelo compacto y eficiente, pensado para robotica movil y sistemas embebidos donde el coste computacional importa. No es un modelo de lenguaje: no genera texto ni soporta instrucciones, sino que produce mapas densos de etiquetas y predicciones estructuradas sobre imagenes de interiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EMSANet: dos codificadores ResNet34-NBt1D (RGB y profundidad) con fusion basada en atencion y cabezas multi-tarea |
| Parametros totales | 64.311.874 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo linguistico; las etiquetas de clase estan en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch `.pth` (`r34_NBt1D_pre.pth`) |
| Entrada | imagen RGB + mapa de profundidad |
| Tareas | semantica, instancias, panoptica, orientacion de instancia, clasificacion de escena |
| Clases semanticas | 40 (NYUv2) |
| Dataset de entrenamiento | NYUv2 (espejo `dronefreak/NYUv2`) |
| Preentrenamiento | ImageNet, despues Hypersim |

## Arquitectura y entrenamiento

EMSANet emplea una arquitectura de dos ramas: un codificador ResNet34-NBt1D para la modalidad RGB y otro identico para la profundidad. NBt1D hace referencia a la variante de convoluciones con normalizacion por lotes y kernel 1D empleada en los bloques residuales, una modificacion orientada a reducir coste manteniendo capacidad. Las caracteristicas de ambas ramas se combinan mediante un modulo de fusion basado en atencion, tras lo cual varias cabezas especializadas producen las predicciones de cada tarea (semantica, instancias, panoptica, orientacion y clasificacion de escena).

El entrenamiento sigue una cadena de tres etapas: preentrenamiento del codificador en ImageNet, ajuste en el dataset sintetico Hypersim (que aporta diversidad de escenas interiores renderizadas) y ajuste final supervisado sobre NYUv2 con 40 clases. El articulo original describe la eficiencia computacional como objetivo central del diseno, con un backbone unico compartido entre tareas en lugar de un modelo independiente por tarea. No se documenta en la informacion disponible el numero exacto de tokens o imagenes de entrenamiento, ni el uso de RLHF/DPO (no aplicable a este tipo de modelo).

## Capacidades

- Segmentacion semantica densa de escenas interiores con 40 clases (suelo, pared, muebles, objetos, etc.).
- Segmentacion de instancias y segmentacion panoptica (combinacion de semantica e instancias).
- Estimacion de orientacion de instancias (prediccion angular por objeto).
- Clasificacion de escena global (tipo de habitacion o entorno).
- Fusion multimodal RGB-D: aprovecha la profundidad para mejorar la separacion de objetos y la geometria.
- Procesamiento multi-tarea en una sola pasada, sin modelos separados por tarea.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni modo de razonamiento explicito.

## Casos de uso

- Robotica movil de interior: el modelo alimenta la percepcion de un robot para identificar suelo transitable, obstaculos y mobiliario usando RGB-D, con un coste de 64,3 M de parametros adecuado para computo embebido.
- Navegacion asistida para personas con discapacidad visual: la segmentacion panoptica y la orientacion de instancias permiten describir la escena y localizar objetos cercanos en tiempo real.
- Digitalizacion y modelado 3D de interiores: las etiquetas semanticas y de instancias sirven para enriquecer nubes de puntos o mallas capturadas con camaras de profundidad.
- Automatizacion de inventario en entornos domesticos o comerciales: la clasificacion de escena y la segmentacion de instancias facilitan contar y localizar objetos en estanterias.
- Investigacion en percepcion multi-tarea: sirve como linea base reproducible para comparar estrategias de fusion RGB-D y aprendizaje multi-tarea en NYUv2.
- Prototipado de realidad aumentada: la segmentacion densa permite ocluir objetos virtuales tras elementos reales y anclar contenido a superficies detectadas.
- Analisis de escenas para domotica: la clasificacion de escena y la segmentacion permiten adaptar la iluminacion o la climatizacion segun el tipo de habitacion y su ocupacion.

## Benchmarks y rendimiento

Resultados reportados por los autores para este checkpoint (NYUv2):

| Metrica | Valor |
|---|---|
| mIoU (semantica) | 53,34 |
| PQ (panoptica) | 47,38 |
| RQ (panoptica) | 55,95 |
| SQ (panoptica) | 83,74 |
| MAAE de orientacion | 15,91 |
| bAcc de clasificacion de escena | 75,25 |

No se han publicado en la informacion disponible comparaciones directas con otros modelos en esta ficha; las tablas completas estan en el README oficial del repositorio de EMSANet.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en fp32 para los pesos (64,3 M de parametros), mas memoria para activaciones; en la practica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, A100, H100). El modelo no requiere hardware de gama alta.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en placas integradas con suficiente memoria compartida.
- Opciones de despliegue: el codigo oficial de EMSANet (PyTorch), con carga directa via `torch.load` o `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada; el articulo original reporta velocidades de inferencia en el README oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Tareas | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EMSANet (este checkpoint) | 64,3 M | semantica, instancias, panoptica, orientacion, escena | RGB-D | Apache-2.0 | Hugging Face (espejo) y Google Drive oficial |
| EMSANet (otros checkpoints oficiales) | ~64 M | mismas tareas | RGB-D | Apache-2.0 | Google Drive oficial |
| Modelos de segmentacion RGB unicamente (p. ej. DeepLab, SegFormer) | variable | semantica | RGB | variable | Hugging Face |
| Modelos de segmentacion panoptica RGB (p. ej. Mask2Former) | variable (mayores) | panoptica | RGB | variable | Hugging Face |

No se dispone en la informacion proporcionada de una comparacion cuantitativa con alternativas concretas; las cifras de la tabla de benchmarks corresponden solo a este checkpoint.

## Limitaciones y advertencias

- Es un espejo no oficial: los pesos son identicos a los originales, pero el mantenimiento y el soporte dependen del autor del espejo, no de TU Ilmenau.
- Entrenado exclusivamente en NYUv2 (40 clases): el vocabulario de clases y la distribucion de escenas estan limitados a interiores de ese dataset; el rendimiento puede degradarse en dominios distintos.
- Requiere profundidad ademas de RGB; sin mapa de profundidad fiable el rendimiento cae.
- No es un modelo generativo ni linguistico: no produce texto, no sigue instrucciones y no soporta agentes ni tool calling.
- Riesgo de error en objetos pequenos, oclusiones o superficies reflectantes, comun en segmentacion RGB-D.
- Sesgos potenciales derivados de la composicion del dataset NYUv2 y del dataset sintetico Hypersim (entornos y geografias concretas).
- Licencia Apache-2.0: permite uso comercial, pero se recomienda citar el articulo original y respetar las condiciones del repositorio oficial.
- No se documentan variantes cuantizadas ni optimizaciones para despliegue en produccion mas alla del codigo oficial.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/emsanet-r34-nbt1d-nyuv2-hypersim
- Repositorio oficial de codigo: https://github.com/TUI-NICR/EMSANet
- Articulo (arXiv): https://arxiv.org/abs/2207.04526
- DOI del articulo: https://doi.org/10.1109/IJCNN55064.2022.9892852
- Dataset NYUv2 (espejo): https://huggingface.co/datasets/dronefreak/NYUv2
