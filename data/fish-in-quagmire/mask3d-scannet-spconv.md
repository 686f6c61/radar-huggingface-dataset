# Fish-in-Quagmire/mask3d-scannet-spconv

## Resumen

Mask3D es un modelo de segmentación de instancias 3D para nubes de puntos, originalmente desarrollado por el grupo CVG (Computer Vision Group) y publicado en el repositorio cvg/Mask3D. Esta ficha corresponde a una reproducción independiente del modelo, publicada por el usuario Fish-in-Quagmire bajo el identificador `Fish-in-Quagmire/mask3d-scannet-spconv`, que reimplementa la arquitectura desde cero sobre la librería Pointcept sustituyendo las operaciones de convolución dispersa originales por spconv.

El modelo resuelve la tarea de segmentación de instancias 3D: dado un escaneo de nube de puntos de una escena interior, predice máscaras por instancia de objeto junto con su clase semántica. Es relevante porque permite reproducir los resultados del Mask3D oficial con una pila de software distinta (Pointcept + spconv), lo que facilita la integración en pipelines de percepción 3D y sirve como referencia reproducible para investigación en segmentación de escenas.

El repositorio ocupa 4,6 GB y contiene pesos entrenados y evaluados sobre ScanNet v2 y S3DIS. No se dispone de información sobre el número de parámetros, la longitud de contexto (no aplica a este tipo de modelo) ni los idiomas soportados, ya que no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal 3D para segmentación de instancias en nubes de puntos, basada en Mask3D (transformer sobre superpuntos) reimplementada con Pointcept y spconv |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión 3D, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión 3D) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repo ocupa 4,6 GB; no se detalla el formato de los checkpoints) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño de Mask3D: un backbone de extracción de características sobre superpuntos de la nube de puntos, seguido de un decoder tipo transformer que predice máscaras de instancia y etiquetas semánticas. La diferencia clave de esta reproducción es que se implementa sobre Pointcept y utiliza spconv (convolución dispersa) en lugar de las operaciones originales, manteniendo el protocolo de entrenamiento y evaluación del trabajo original.

El entrenamiento se realiza sobre dos conjuntos de datos de referencia: ScanNet v2 (evaluación en el split de validación con 312 escenas) y S3DIS (protocolo de seis folds, dejando un Area fuera en cada fold y entrenando desde cero). El autor reporta que una transferencia zero-shot con los checkpoints oficiales reproduce las métricas publicadas, lo que valida que el pipeline de datos, superpuntos y evaluación no introduce sesgo. No se dispone de información sobre el número de tokens, composición del dataset ni si se empleó RLHF/DPO (no aplica en este dominio).

## Capacidades

- Segmentación de instancias 3D sobre nubes de puntos de escenas interiores.
- Clasificación semántica de cada instancia detectada.
- Predicción de máscaras por objeto en escenas completas de interior.
- Evaluación reproducible mediante protocolo unificado sobre ScanNet v2 y S3DIS.
- Transferencia zero-shot desde los checkpoints oficiales de Mask3D.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües, visión 2D, audio ni modo de razonamiento.

## Casos de uso

- Digitalización de interiores y gemelos digitales: el modelo segmenta objetos individuales (sillas, mesas, paredes) en escaneos de nubes de puntos, lo que permite generar inventarios 3D etiquetados por instancia a partir de capturas con LiDAR o fotogrametría.
- Robótica de interiores y navegación: un robot equipado con sensor de profundidad puede usar las máscaras de instancia para identificar obstáculos y objetos manipulables en una habitación, aprovechando la segmentación por instancia en lugar de solo semántica.
- Realidad aumentada y mixta: la segmentación por instancia facilita la oclusión correcta de objetos virtuales frente a objetos reales en escenas interiores reconstruidas.
- Análisis de espacios arquitectónicos: permite cuantificar y clasificar elementos de una estancia (mobiliario, estructura) a partir de nubes de puntos, útil en inspección de edificios y planificación de reformas.
- Investigación en percepción 3D: sirve como línea base reproducible para comparar nuevas arquitecturas de segmentación de instancias 3D bajo un protocolo de evaluación unificado en ScanNet v2 y S3DIS.
- Automatización de anotación de datasets 3D: el modelo puede preetiquetar instancias en nuevas nubes de puntos para reducir el coste de anotación manual en proyectos de visión 3D.
- Integración en pipelines de Pointcept: al estar implementado sobre Pointcept y spconv, se puede incorporar en flujos de entrenamiento y evaluación existentes de la comunidad sin necesidad de portar el código original.

## Benchmarks y rendimiento

Resultados en ScanNet v2 val (312 escenas):

| Modelo | mAP | AP50 | AP25 |
|---|---:|---:|---:|
| Oficial Mask3D | 0.5510 | 0.7370 | 0.8350 |
| Zero-shot (ckpt oficial + tester del repo) | 0.5576 | 0.7482 | 0.8371 |
| Esta reproducción | 0.5546 | 0.7426 | 0.8284 |

Resultados en S3DIS, seis folds (macro):

| Modelo | mAP | AP50 | AP25 |
|---|---:|---:|---:|
| Oficial Mask3D | 0.6452 | 0.7552 | 0.8162 |
| Zero-shot | 0.6196 | 0.7271 | 0.7947 |
| Esta reproducción | 0.6281 | 0.7389 | 0.7940 |

Desglose por Area en S3DIS (esta reproducción frente a zero-shot):

| Area | mAP | AP50 | AP25 | Δ mAP | Δ AP50 | Δ AP25 |
|---|---:|---:|---:|---:|---:|---:|
| Area 1 | 0.6908 | 0.8026 | 0.8530 | -0.0008 | +0.0178 | +0.0205 |
| Area 2 | 0.4118 | 0.5372 | 0.6020 | -0.0097 | -0.0134 | -0.0478 |
| Area 3 | 0.7843 | 0.8825 | 0.9190 | +0.0448 | +0.0439 | +0.0327 |
| Area 4 | 0.6380 | 0.7485 | 0.8061 | +0.0182 | +0.0218 | +0.0099 |
| Area 5 | 0.5562 | 0.6840 | 0.7578 | +0.0014 | +0.0134 | +0.0007 |
| Area 6 | 0.6877 | 0.7784 | 0.8259 | -0.0028 | -0.0128 | -0.0205 |

El autor señala que las cifras de "oficial Mask3D" son las reportadas por el trabajo original, mientras que zero-shot y esta reproducción se reevaluaron con el protocolo unificado del repositorio, por lo que pueden existir diferencias debidas al preprocesado o a gridsample.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 4,6 GB, lo que da una cota superior del espacio en disco de los checkpoints, pero no de la VRAM necesaria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. El proyecto se integra en Pointcept y requiere spconv, pero no se detallan servidores de inferencia (vLLM, llama.cpp, Ollama o TGI no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | mAP ScanNet v2 val | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Mask3D oficial (cvg/Mask3D) | Segmentación de instancias 3D | 0.5510 | Según repositorio oficial | Repositorio GitHub oficial |
| Esta reproducción (Pointcept + spconv) | Segmentación de instancias 3D | 0.5546 | MIT | Hugging Face |
| Zero-shot con ckpt oficial | Segmentación de instancias 3D | 0.5576 | Según repositorio oficial | Hugging Face (tester del repo) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado para escenas interiores de ScanNet v2 y S3DIS; su rendimiento en escenas exteriores o dominios distintos no está documentado.
- Existe variabilidad entre folds en S3DIS: en Area 2 y Area 6 esta reproducción obtiene métricas inferiores al zero-shot (Δ mAP de -0,0097 y -0,0028 respectivamente).
- El autor advierte de posibles discrepancias con las cifras oficiales por diferencias en preprocesado y gridsample.
- No se dispone de información sobre sesgos, riesgo de alucinación (no aplica en el sentido habitual de modelos generativos) ni limitaciones de contexto.
- La licencia MIT del repositorio no cubre necesariamente los pesos derivados de cvg/Mask3D ni el uso de los datasets ScanNet y S3DIS, que tienen sus propias licencias; conviene revisarlas antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación externa.
- No se detalla el formato de los pesos ni los requisitos de hardware, lo que dificulta planificar el despliegue sin consultar el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Fish-in-Quagmire/mask3d-scannet-spconv
- Repositorio oficial Mask3D: https://github.com/cvg/Mask3D
- Pointcept: https://github.com/Pointcept/Pointcept
