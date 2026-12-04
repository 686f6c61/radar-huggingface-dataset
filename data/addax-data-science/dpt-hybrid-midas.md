# Addax-Data-Science/DPT-HYBRID-MIDAS

## Resumen

DPT-HYBRID-MIDAS es un espejo sin modificaciones del modelo `Intel/dpt-hybrid-midas`, publicado por Addax-Data-Science bajo licencia Apache-2.0. Se trata de un modelo de estimacion de profundidad densa (depth estimation) basado en la arquitectura DPT (Dense Prediction Transformer) y entrenado con la metodologia MiDaS 3, que combina un backbone transformer con un decodificador convolucional para producir mapas de profundidad a partir de una unica imagen RGB.

El modelo resuelve el problema de la prediccion de profundidad monoculo, es decir, inferir la distancia relativa de cada pixel de una escena sin disponer de informacion estereoscopica ni de sensores de profundidad. Es relevante en el contexto de AddaxAI porque se emplea para estimacion de distancia en trampas camara (camera traps), siguiendo el trabajo de Haucke et al. 2022, lo que permite automatizar el analisis de fauna salvaje en imagenes de campo.

Con aproximadamente 122 millones de parametros y un tamano de repositorio de 0,5 GB, es un modelo ligero y desplegable en hardware modesto. No obstante, la model card es extremadamente escueta: no documenta el numero de tokens de entrenamiento, los idiomas soportados (irrelevante en una tarea puramente visual) ni resultados de benchmarks propios. La fecha de creacion indicada (2026-12-01) resulta anomala y debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DPT (Dense Prediction Transformer) con backbone hibrido ViT + CNN (MiDaS 3) |
| Parametros totales | 122.377.985 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (tarea de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), mas `config.json` y `preprocessor_config.json` |

## Arquitectura y entrenamiento

La arquitectura DPT (Dense Prediction Transformer), descrita en Ranftl, Bochkovskiy y Koltun 2021 (arXiv:2103.13413), sustituye el decodificador convolucional clasico de las redes de prediccion densa por un transformer que opera sobre tokens de parches de imagen. En la variante "hybrid", el extractor de caracteristicas combina capas convolucionales con bloques de atencion (ViT hibrido), lo que reduce el coste computacional frente a un ViT puro y conserva detalle espacial de alta resolucion. El decodificador reensambla los tokens en un mapa denso de profundidad mediante operaciones de fusión y refinamiento progresivo.

El modelo se entrena con la receta MiDaS 3, que combina multiples datasets de profundidad con distintas escalas y tipos de anotacion (profundidad relativa, disparidad estereo, datos sinteticos) mediante una funcion de perdida invariante a la escala y al desplazamiento. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en este tipo de tarea). Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Estimacion de profundidad densa monoculo: genera un mapa de profundidad relativa por pixel a partir de una imagen RGB.
- Prediccion de profundidad relativa invariante a escala y desplazamiento (caracteristica de la familia MiDaS).
- Procesamiento de imagenes de resolucion variable mediante el preprocesador incluido (`preprocessor_config.json`).
- Integracion con la libreria `transformers` mediante el pipeline `depth-estimation`.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite despliegue gestionado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo thinking, vision multimodal (mas alla de la entrada de imagen) ni procesamiento de audio.

## Casos de uso

- Analisis de trampas camara para fauna: el modelo estima la distancia relativa de los animales respecto a la camara, permitiendo filtrar o clasificar avistamientos por proximidad, tal como lo emplea AddaxAI siguiendo Haucke et al. 2022.
- Monitorizacion de infraestructuras: a partir de imagenes de drones o camaras fijas, generar mapas de profundidad para detectar obstrucciones, grietas o cambios de volumen en estructuras.
- Robotica movil de bajo coste: usar el mapa de profundidad como senal de navegacion y evitacion de obstaculos en robots con una sola camara RGB, reduciendo el coste frente a soluciones LiDAR o estereo.
- Realidad aumentada y efectos visuales: extraer profundidad para segmentar primer plano y fondo, permitiendo composicion de capas o desenfoque selectivo en postproduccion.
- Agricultura de precision: estimar la altura y densidad de cultivos a partir de imagenes cenitales capturadas por drones, apoyando el calculo de biomasa o la deteccion de estrés hidrico.
- Generacion de datos sinteticos y aumentacion: producir mapas de profundidad para entrenar otros modelos (segmentacion, deteccion) o para generar pares imagen-profundidad en pipelines de datos.
- Analisis de imagenes medicas o microscopicas: estimar la topografia relativa de muestras en imagenes 2D como paso previo a la segmentacion o al analisis morfologico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas (RMSE, AbsRel, delta1) ni comparaciones cuantitativas con otros modelos de profundidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en precision FP32 para los 122 millones de parametros, mas el espacio de activaciones segun la resolucion de entrada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona correctamente en NVIDIA T4, RTX 3060, RTX 4090, A100 o H100, aunque el modelo es lo bastante pequeno como para no requerir GPU de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1060 6 GB en adelante) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con pipeline `depth-estimation`, endpoints compatibles, exportacion a ONNX o TorchScript; no se documenta soporte nativo en llama.cpp, Ollama o vLLM (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| DPT-HYBRID-MIDAS (este) | 122,4 M | Depth estimation | Apache-2.0 | Hugging Face (`Addax-Data-Science`) |
| Intel/dpt-hybrid-midas | no disponible en la informacion | Depth estimation | Apache-2.0 | Hugging Face (`Intel`) |
| Intel/dpt-large | no disponible en la informacion | Depth estimation | Apache-2.0 | Hugging Face (`Intel`) |
| MiDaS v3.1 (varias variantes) | no disponible en la informacion | Depth estimation | MIT / Apache-2.0 segun variante | Repositorio oficial de Intel ISL |

Este modelo es un espejo exacto de `Intel/dpt-hybrid-midas`, por lo que sus caracteristicas tecnicas coinciden con las del original. La comparativa cuantitativa de rendimiento con `dpt-large` u otras variantes de MiDaS no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La model card es minima: no documenta datos de entrenamiento, sesgos, ni evaluacion cuantitativa, lo que dificulta la validacion en produccion.
- Riesgo de alucinacion estructural: en escenas ambiguas, texturas repetitivas o superficies reflectantes, el mapa de profundidad puede ser inconsistente.
- Profundidad relativa, no metrica: el modelo predice profundidad invariante a escala; obtener distancias absolutas requiere calibracion externa.
- Sin soporte de lenguaje ni multilingue: no apto para tareas de texto, tool calling o agentes.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion, pero exige conservar el aviso de licencia y atribucion; al ser un espejo, conviene verificar la procedencia original de Intel.
- Fecha de creacion anomala (2026-12-01) y escaso numero de descargas (30): la trazabilidad y el mantenimiento del repositorio no estan garantizados.
- No se documenta robustez frente a dominios distintos del de entrenamiento (por ejemplo, imagenes nocturnas de trampas camara o condiciones de baja iluminacion).

## Enlaces

- Hugging Face: https://huggingface.co/Addax-Data-Science/DPT-HYBRID-MIDAS
- Modelo original: https://huggingface.co/Intel/dpt-hybrid-midas
- Paper DPT: https://arxiv.org/abs/2103.13413
- Referencia Haucke et al. 2022: no disponible en la informacion proporcionada
- Repositorio MiDaS (Intel ISL): no disponible en la informacion proporcionada
- Demo o space: no disponible en la informacion proporcionada
