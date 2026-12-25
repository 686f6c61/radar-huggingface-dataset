# kornia/orinet

## Resumen

kornia/orinet es el repositorio de pesos preentrenados de OriNet, una red neuronal convolucional que regresiona la orientación dominante del gradiente en un parche de imagen asociado a un punto de interés (keypoint). Forma parte del ecosistema Kornia y se utiliza desde `kornia.feature.LAFOrienter` para normalizar la orientación de regiones afines locales (LAF, *Local Affine Frames*) antes de extraer descriptores. El modelo se publicó originalmente en el artículo de AffNet (ECCV 2018) de Mishkin, Radenović y Matas, y OriNet funciona como su compañero para la estimación de orientación.

Técnicamente se trata de una CNN entrenada con una configuración siamesa para producir orientaciones consistentes entre distintos puntos de vista de una misma región, lo que mejora la repetibilidad de los detectores de características en tareas de emparejamiento de imágenes. No es un modelo generativo ni un LLM: no procesa texto ni tiene ventana de contexto, y su uso está restringido a visión por computador clásica dentro de pipelines de *feature matching*.

Su relevancia actual es acotada pero práctica: permite reproducir el pipeline clásico de AffNet, HardNet y OriNet integrado en Kornia con pesos listos para usar, sin necesidad de descargar del repositorio original del autor. El repositorio ocupa 0.0 GB, no registra descargas ni *likes*, y el único fichero de pesos documentado es `OriNet.pth`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional (regresor de orientacion entrenado en configuracion siamesa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no procesa texto) |
| Tipos de cuantizacion | no disponible (se distribuye en punto flotante en PyTorch) |
| Idiomas soportados | no disponible (sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`OriNet.pth`) |

## Arquitectura y entrenamiento

OriNet es una red neuronal convolucional de tipo *patch encoder* que recibe un parche de imagen centrado en un keypoint y regresa un ángulo de orientación. Según la model card, se entrenó con un esquema siamesa: dos parches que corresponden a la misma región bajo puntos de vista distintos deben producir orientaciones coherentes, lo que fuerza consistencia frente a rotación y cambios de perspectiva. El detalle exhaustivo de capas, canales, número de parámetros y función de pérdida no está disponible en la información proporcionada.

El artículo de referencia (Mishkin, Radenović y Matas, ECCV 2018, *Repeatability is Not Enough: Learning Affine Regions via Discriminability*) cubre el marco completo de AffNet y OriNet, incluidos los datos de entrenamiento utilizados. No se dispone en la información facilitada de número de tokens, composición del dataset, estrategia de aumento de datos ni detalles de RLHF/DPO, que no aplican a un modelo de este tipo.

## Capacidades

- Estimación de orientación dominante de parches de imagen centrados en keypoints.
- Normalización de regiones afines locales (LAF) para hacerlos invariantes a rotación antes de la extracción de descriptores.
- Integración directa en Kornia mediante `kornia.feature.LAFOrienter`.
- Emparejamiento e indexación de imágenes mediante descriptores invariantes a orientación.
- Operación como componente del pipeline clásico AffNet + OriNet + HardNet.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo *thinking*, visión generativa, audio ni procesamiento de texto.

## Casos de uso

- Emparejamiento de imágenes en reconocimiento de lugares: OriNet normaliza la orientación de los parches extraídos por detectores de keypoints, de modo que el descriptor posterior (por ejemplo, HardNet) compare regiones con orientación homogénea y aumente el número de correspondencias correctas en escenas con rotación.
- Reconstrucción 3D y estructura a partir de movimiento (SfM): en pipelines tipo COLMAP con pesos propios, la orientación de los parches afecta a la fase de *matching*. OriNet permite sustituir o complementar los estimadores clásicos con una CNN entrenada específicamente para ello.
- Registro de imágenes médicas o satelitales: cuando las imágenes pueden aparecer rotadas o tomadas bajo ángulos distintos, la estimación de orientación por CNN mejora la robustez del registro por características frente a estimadores basados en gradientes simples.
- *Tracking* visual y aumentación de realidad: la consistencia de orientación entre fotogramas reduce la deriva en el seguimiento de puntos entre vistas con cambio de punto de vista o giro de cámara.
- SLAM visual basado en características: OriNet puede integrarse en el hilo de extracción de características para producir orientaciones estables por keypoint antes de la triangulación y la estimación de poses.
- Sistemas de inspección industrial: comparación de piezas fabricadas fotografiadas desde ángulos distintos; la orientación normalizada endurece el emparejamiento frente a rotaciones en la línea de producción.
- Investigación en visión por computador: reproducción exacta del modelo de AffNet ECCV 2018 dentro de Kornia con un único *checkpoint*, útil para evaluaciones comparativas y experimentos de *benchmarking* de detectores y descriptores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Perfil de memoria: no disponible en la información proporcionada. Al tratarse de una CNN pequeña de regresión de orientación sobre parches, es esperable que quepa en cualquier GPU con muy poca VRAM, pero no se aportan cifras.
- GPU recomendadas: no disponible. Por su naturaleza de modelo de visión clásico, puede ejecutarse en CPU sin problema; no se especifica soporte CUDA.
- GPU de consumo: no disponible.
- Opciones de despliegue: uso nativo desde PyTorch a través de `kornia.feature.LAFOrienter`. No se documenta exportación a ONNX, TensorRT, llama.cpp ni formatos GGUF, y no aplica vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: en la información proporcionada no se listan alternativas concretas con parámetros, contexto y licencias comparables. El único modelo mencionado como compañero es AffNet, que resuelve una tarea distinta (estimación de región afín) y no se compara en rendimiento.

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kornia/orinet | Estimacion de orientacion de parches | no disponible | no aplica | MIT | Hugging Face (kornia/orinet) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no admite prompts ni tiene ventana de contexto; no debe confundirse con un LLM.
- El repositorio no declara idiomas soportados ni metadatos de tarea de pipeline; la integración debe hacerse desde Kornia.
- Licencia MIT: permite uso comercial y modificación con atribución, pero no se acompaña de garantías ni de soporte del autor.
- La información sobre número de parámetros, datos de entrenamiento y métricas no está publicada en el repositorio; desconfiar de cifras no documentadas.
- El modelo proviene de un artículo de 2018 (ECCV) y no registra descargas ni *likes*; su mantenimiento y compatibilidad con versiones futuras de Kornia no están garantizados.
- Al tratarse de un estimador de orientación en parches, su precisión depende de la calidad del detector de keypoints subyacente y del tamaño del parche; no es una solución extremo a extremo.

## Enlaces

- Hugging Face: https://huggingface.co/kornia/orinet
- Documentacion de LAFOrienter en Kornia: https://kornia.readthedocs.io/en/latest/feature.html
- Repositorio original del articulo: https://github.com/ducha-aiki/affnet
- Referencia del articulo: Mishkin, Radenovic y Matas, "Repeatability is Not Enough: Learning Affine Regions via Discriminability", ECCV 2018 (el repositorio no enlaza un DOI o arXiv en la informacion disponible)
