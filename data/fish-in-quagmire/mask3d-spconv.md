# Fish-in-Quagmire/mask3d-spconv

## Resumen

Mask3D-spconv es una reproducción desde cero del modelo Mask3D para segmentación de instancias en nubes de puntos 3D, implementada sobre el framework Pointcept y sustituyendo el operador de convolución dispersa original por spconv. Lo publica el usuario Fish-in-Quagmire en Hugging Face bajo licencia MIT, y su repositorio ocupa 1,3 GB con pesos en formato cargable por Pointcept.

El modelo resuelve la tarea de segmentación de instancias 3D: identificar y separar objetos individuales dentro de una escena capturada como nube de puntos. Se distribuyen pesos tanto para ScanNet-20 como para S3DIS Area 5, en dos variantes: pesos convertidos desde el checkpoint oficial de cvg/Mask3D y pesos entrenados por el propio autor de la reproducción.

Su relevancia es acotada pero práctica: sirve como referencia verificable de que la reimplementación con spconv alcanza cifras prácticamente idénticas a las del Mask3D original, lo que facilita reutilizar el pipeline en entornos donde spconv resulta más cómodo de desplegar que el stack original. No es un modelo de lenguaje ni un modelo generativo, sino un modelo de visión 3D especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mask3D (transformer sobre nube de puntos con superpuntos y decodificador de máscaras), reimplementado con spconv sobre Pointcept |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión 3D, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | pesos en formato cargable por Pointcept (checkpoints de entrenamiento) |

## Arquitectura y entrenamiento

Mask3D es un transformer diseñado para segmentación de instancias en nubes de puntos. El pipeline habitual agrupa los puntos en superpuntos, extrae características por superpunto con un backbone de convolución dispersa y aplica un decodificador tipo transformer que predice máscaras de instancia y sus etiquetas. Esta reproducción mantiene ese esquema, pero sustituye la capa de convolución dispersa por spconv dentro del ecosistema Pointcept.

El autor publica dos familias de pesos: los convertidos desde el checkpoint oficial de cvg/Mask3D y los entrenados desde cero por él mismo. Según la model card, el entrenamiento se realiza sobre ScanNet v2 y S3DIS, y la evaluación se hace con un protocolo unificado propio; el autor advierte que las diferencias frente a las cifras oficiales pueden deberse a detalles de preprocesado y de gridsample. No se detallan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de refinamiento posteriores.

## Capacidades

- Segmentación de instancias 3D en interiores: predice máscaras por objeto y su clase semántica sobre nubes de puntos.
- Soporte de dos benchmarks: ScanNet-20 (20 clases) y S3DIS Area 5 (13 clases).
- Pesos en dos variantes por benchmark: conversión del checkpoint oficial y entrenamiento propio desde cero.
- Integración con Pointcept: los checkpoints se cargan directamente en ese framework.
- Inferencia sobre escenas completas de interior, no sobre objetos aislados.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión 2D, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Segmentación de escenas de interior para robótica móvil: el modelo separa sillas, mesas, paredes y suelo en la nube de puntos captada por un sensor RGB-D, lo que permite a un robot construir un mapa semántico por instancias y planificar la navegación evitando obstáculos concretos.
- Digitalización de espacios para arquitectura y BIM: a partir de un escaneo láser de una habitación, el modelo etiqueta cada instancia (mesa, estantería, puerta) y facilita la generación semiautomática de modelos de información del edificio.
- Anotación asistida de datasets 3D: preetiquetar nubes de puntos con instancias reduce el coste de anotación manual; los revisores solo corrigen las máscaras propuestas en lugar de dibujarlas desde cero.
- Inventario de activos en interiores: en un almacén o una oficina escaneados, el modelo enumera y localiza instancias de mobiliario y equipamiento, lo que sirve para auditorías de inventario físico.
- Investigación en percepción 3D: al ser una reproducción con spconv sobre Pointcept, permite comparar el impacto del cambio de operador de convolución dispersa frente al Mask3D original con un protocolo de evaluación común.
- Base para experimentos de segmentación abierta: los pesos de ScanNet-20 y S3DIS sirven como punto de partida para fine-tuning en dominios propios (logística, retail, domótica) con un conjunto reducido de escenas etiquetadas.
- Validación de pipelines de preprocesado: la diferencia documentada entre la conversión cero-shot y el entrenamiento propio permite aislar el efecto de los detalles de preprocesado y gridsample en los resultados finales.

## Benchmarks y rendimiento

Resultados reportados en la model card. La fila "oficial" corresponde a las cifras publicadas por cvg/Mask3D; las otras dos se remiden con el protocolo unificado del repositorio.

ScanNet v2 val (312 escenas), segmentación de instancias:

| Modelo | mAP | AP50 | AP25 |
|---|---:|---:|---:|
| Mask3D oficial (reportado) | 0,5510 | 0,7370 | 0,8350 |
| Port cero-shot (ckpt oficial + tester del repo) | 0,5576 | 0,7482 | 0,8371 |
| Esta reproducción | 0,5546 | 0,7426 | 0,8284 |

S3DIS Area 5 (68 escenas), media de AP sobre 13 clases:

| Modelo | mAP | AP50 | AP25 |
|---|---:|---:|---:|
| Mask3D oficial (reportado) | 0,5660 | 0,6840 | 0,7520 |
| Port cero-shot (ckpt oficial + tester del repo) | 0,5548 | 0,6706 | 0,7571 |
| Esta reproducción | 0,5562 | 0,6840 | 0,7578 |

En S3DIS, la reproducción iguala el AP50 oficial y supera el AP25 en 0,0058 puntos; en ScanNet queda ligeramente por debajo del oficial en las tres métricas (0,0036 en mAP). El autor atribuye las discrepancias a diferencias de preprocesado y de gridsample entre implementaciones.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El tamaño del repositorio (1,3 GB) incluye los checkpoints, pero no desglosa la memoria de inferencia.
- GPU recomendadas: no disponibles. El modelo requiere GPU con soporte de operaciones dispersas (spconv) y suficiente memoria para procesar escenas completas de nube de puntos.
- Cabe en GPU de consumo: no disponible; depende del número de puntos por escena y del tamaño de batch, parámetros que no se detallan.
- Opciones de despliegue: inferencia a través de Pointcept, que es el framework para el que están preparados los pesos. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | mAP ScanNet val | mAP S3DIS Area 5 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Mask3D-spconv (esta reproducción) | Segmentación de instancias 3D | 0,5546 | 0,5562 | MIT | Pesos en Hugging Face, vía Pointcept |
| Mask3D oficial (cvg) | Segmentación de instancias 3D | 0,5510 | 0,5660 | Según repositorio oficial | Checkpoints en el repositorio de cvg/Mask3D |
| Pointcept (framework) | Suite de modelos 3D | no disponible | no disponible | Según repositorio | Repositorio de código, no un modelo único |

La comparación se limita a las dos implementaciones de Mask3D documentadas; no se dispone de cifras de alternativas como SPFormer o SoftGroup en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en nubes de puntos de interiores; no procesa texto, imágenes 2D ni audio, y no ofrece generación ni razonamiento.
- Las cifras de la reproducción no son idénticas a las oficiales: en ScanNet queda 0,0036 por debajo en mAP, y el propio autor señala que preprocesado y gridsample pueden introducir discrepancias.
- Dependencia del ecosistema Pointcept y de spconv: los pesos están pensados para cargarse en ese framework, lo que limita su portabilidad a otros stacks sin conversión.
- Rendimiento ligado a los dominios de entrenamiento (ScanNet y S3DIS, escenas de interior); el comportamiento en exteriores, industria o escenas muy densas no está documentado.
- Sesgos no documentados: la model card no analiza sesgos por tipo de escena, iluminación, sensor o geografía.
- Riesgo de máscaras incompletas o fusionadas en escenas con objetos muy próximos o parcialmente ocluidos, habitual en segmentación de instancias 3D; no se cuantifica en la información disponible.
- Licencia MIT para los pesos de la reproducción, pero los pesos convertidos desde cvg/Mask3D y los datasets ScanNet y S3DIS quedan sujetos a sus propias licencias, que hay que revisar antes de un uso comercial.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria independiente de los resultados.
- No se documentan requisitos de memoria, latencia ni instrucciones de despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fish-in-Quagmire/mask3d-spconv
- Repositorio oficial de Mask3D: https://github.com/cvg/Mask3D
- Framework Pointcept: https://github.com/Pointcept/Pointcept
- Proyecto spconv: no disponible en la información proporcionada
- Paper de Mask3D: no disponible en la información proporcionada
