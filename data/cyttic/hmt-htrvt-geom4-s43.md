# cyttic/hmt-htrvt-geom4-s43

## Resumen

`cyttic/hmt-htrvt-geom4-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) desarrollado por el usuario `cyttic` como parte de un estudio de aumento de datos denominado `htr-metrics-transfer`. El modelo corresponde a la variante arquitectónica `htrvt` entrenada con la estrategia de *augmentation* `geom4` y la semilla 43, dentro de una serie de experimentos sistemáticos que comparan configuraciones de aumento sobre el mismo conjunto de datos.

El modelo está especializado en hebreo (`he`) y se entrenó sobre el conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores del conjunto de desarrollo, con evaluación greedy y sin modelo de lenguaje externo. En el conjunto de test HHD Option-B alcanza un CER de 0,0666 y un WER de 0,2899. Con aproximadamente 13,8 millones de parámetros y un repositorio de unos 0,1 GB, está pensado como pieza reproducible de una investigación académica más que como modelo de producción.

Su relevancia es metodológica: publica artefactos de una ablación controlada (arquitectura fija `htrvt`, aumento fijo `geom4`, semilla fija 43) para medir la transferencia de métricas HTR entre configuraciones, lo que permite a investigadores reproducir y comparar resultados dentro de la misma familia de experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `htrvt` (modelo de reconocimiento de texto manuscrito con cabeza CTC); detalles internos no disponibles |
| Parametros totales | 13.821.574 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, repo de 0,1 GB) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia `htrvt`, una arquitectura de reconocimiento de texto manuscrito entrenada con pérdida CTC (*Connectionist Temporal Classification*), tal como indican las etiquetas `htr` y `ctc` del repositorio. La etiqueta del experimento (`hmt-htrvt-geom4-s43`) desglosa la configuración: `hmt` corresponde al estudio `htr-metrics-transfer`, `htrvt` a la arquitectura, `geom4` a la política de aumento geométrico y `s43` a la semilla 43.

El entrenamiento se realizó sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, restando los escritores incluidos en el conjunto de desarrollo. La decodificación empleada es greedy (argmax sobre las salidas de la CTC) y sin modelo de lenguaje, lo que significa que no hay corrección léxica posterior. El autor remite a un fichero `results.json` en el repositorio para el detalle completo de hiperparámetros y métricas, que no está reproducido en la información disponible.

No se documentan en la información proporcionada el número de tokens o muestras de entrenamiento, la composición del dataset, ni el uso de técnicas de ajuste como RLHF o DPO (procedimientos propios de modelos de lenguaje, pocos habituales en HTR basado en CTC).

## Capacidades

- Reconocimiento de texto manuscrito CTC sobre líneas o regiones de imagen, con salida de secuencia de caracteres.
- Decodificación greedy sin LM, orientada a medir el rendimiento crudo del reconocedor.
- Entrenamiento específico en hebreo (`he`), con vocabulario y normalización derivados del dataset HHD.
- Métricas de evaluación documentadas: CER (0,0666) y WER (0,2899) sobre HHD Option-B test.
- Reproducibilidad: semilla fija (43) y configuración de aumento (`geom4`) identificadas en el nombre del modelo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de documentos históricos en hebreo: el modelo puede aplicarse a líneas manuscritas digitalizadas procedentes de colecciones con estilos compatibles con el dataset HHD, ya que su entrenamiento se ha hecho íntegramente sobre hebreo y con métricas verificables (CER 0,0666, WER 0,2899).
- Investigación en aumento de datos para HTR: es un punto de comparación directo dentro de la familia `geom4-s43`, útil para medir cuánto mejora o degrada un cambio de *augmentation* manteniendo arquitectura, datos y semilla.
- Reproducción de ablaciones: al publicar el identificador de semilla y de aumento en el nombre, permite reconstruir exactamente el experimento en un entorno académico.
- Línea base de referencia: con decodificación greedy y sin LM, ofrece un suelo de rendimiento contra el que comparar sistemas con modelo de lenguaje o post-procesado léxico.
- Prototipado en digitalización de archivos: un pipeline de segmentación de líneas + inferencia CTC puede usar el modelo para pre-anotar transcripciones y enviar a revisión humana, reduciendo coste de etiquetado.
- Docencia y formación en HTR: sirve como ejemplo compacto (13,8 M parámetros, 0,1 GB) de cómo se documenta y se compara un reconocedor CTC real en un entorno de investigación.

## Benchmarks y rendimiento

| Conjunto / metrica | Valor |
|---|---|
| HHD Option-B test, CER | 0,0666 |
| HHD Option-B test, WER | 0,2899 |
| Decodificacion | Greedy, sin LM |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los valores anteriores. No hay comparación numérica con otros modelos en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 13,8 M de parámetros, los pesos en fp32 ocupan del orden de 55 MB (y la mitad en fp16), por lo que la huella de memoria dominante será la de los *activations* de imagen, no los pesos.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU consumer reciente (por ejemplo, una RTX 3060 o superior) debería ser suficiente, aunque no hay cifras publicadas.
- Cabe en GPU consumer: sí, por tamaño de pesos (0,1 GB de repositorio); no hay confirmación explícita de latencia ni de throughput.
- Opciones de despliegue: no documentadas en la información disponible; los pesos están en `safetensors`, por lo que requiere un *runtime* compatible con la arquitectura `htrvt` del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/hmt-htrvt-geom4-s43` | 13,8 M | No disponible | CER 0,0666 / WER 0,2899 (HHD Option-B) | CC-BY-NC-SA-4.0 | Hugging Face |
| Otras variantes del estudio `hmt` (`htrvt` con otros *augment* o semillas) | No disponible | No disponible | No disponible | No disponible | No verificadas en esta ficha |
| Modelos HTR generalistas (por ejemplo, TrOCR o Kraken) | No disponible en la fuente | No disponible | No disponible en la fuente | No disponible en la fuente | No comparados en la fuente |

No se dispone en la información proporcionada de resultados de modelos comparables de la misma categoría con los que contrastar numéricamente. No disponible.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige atribución y *share-alike*, por lo que no es apta para productos en producción sin licencia adicional.
- Idioma único: entrenado y etiquetado solo para hebreo; no se ha validado en otros idiomas.
- Entrenamiento de alcance reducido a un dataset académico (`hhd-optionb-split`) y a un subconjunto de escritores (excluidos los de *dev*); el rendimiento fuera de esa distribución no está caracterizado.
- Decodificación greedy sin LM: el WER (0,2899) es sensiblemente mayor que lo que cabría esperar añadiendo corrección léxica; conviene no tratarlo como techo.
- Riesgo de alucinación en CTC: aunque no hay generación libre, la decodificación greedy puede producir sustituciones y segmentaciones incorrectas, especialmente en estilos de escritura alejados del dominio de entrenamiento.
- Sin contexto documentado: al no publicarse longitud de entrada, resolución esperada ni preprocesado, es necesaria lectura del `results.json` y del código del autor para integrarlo.
- Adopción nula (0 descargas, 0 likes en el momento de la ficha) y actualización reciente: el modelo es un artefacto de investigación sin madurez de ecosistema ni soporte de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-geom4-s43
- Dataset referenciado en la model card: `cyttic/hhd-optionb-split` (no se proporciona URL directa)
- Fichero de resultados citado en la model card: `results.json` (dentro del repositorio; no se proporciona URL directa)
