# cyttic/hmt-trocrctc-elastic3-s42

## Resumen

cyttic/hmt-trocrctc-elastic3-s42 es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario cyttic y publicado en Hugging Face. Emplea una cabeza de decodificacion CTC sobre una arquitectura derivada de TrOCR, con 87,28 millones de parametros totales, y esta especializado en hebreo (`he`). Forma parte de un estudio de aumento de datos denominado `htr-metrics-transfer`, en su primera oleada, y corresponde a la variante de modelo `trocrctc` con aumento `elastic3` y semilla 42.

El modelo se entrena sobre el conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores del split de desarrollo, y se evalua sobre el split de test HHD Option-B con decodificacion greedy y sin modelo de lenguaje. En esa configuracion alcanza un CER de 0,0965 y un WER de 0,4027. Su relevancia es fundamentalmente metodologica: sirve como punto de referencia reproducible para medir como distintos esquemas de aumento de datos (aqui, deformaciones elasticas) transfieren rendimiento en HTR hebreo, mas que como modelo de uso general.

Es un modelo de investigacion, con descargas y likes nulos en el momento de la consulta, licencia no comercial y un unico idioma soportado, por lo que su interes se limita a quienes trabajan en transcripcion de manuscritos en hebreo o en evaluacion de tecnicas de aumento para OCR/HTR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabeza CTC (familia `trocrctc`) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia `trocrctc`, es decir, una variante de TrOCR que sustituye la cabeza de generacion autoregresiva por una cabeza de conexion temporal (CTC) con decodificacion greedy. Esto reduce latencia de inferencia y evita la necesidad de un modelo de lenguaje externo, al precio habitual del enfoque CTC: la salida es una secuencia alineada directamente con la imagen y no explota contexto linguistico largo. El repositorio ocupa 0,3 GB y contiene pesos en formato safetensors con 87.279.756 parametros.

El entrenamiento se realizo sobre el split de entrenamiento de `cyttic/hhd-optionb-split` tras eliminar los escritores presentes en el split de desarrollo, con el objetivo declarado de evitar fuga de identidad entre entrenamiento y evaluacion. La variante `elastic3` corresponde a un esquema de aumento con deformaciones elasticas, y `s42` identifica la semilla aleatoria 42. No se documentan en la model card el numero de tokens o pasos de entrenamiento, la composicion detallada del dataset, ni si se aplico refinamiento con RLHF o DPO; ninguno de estos datos esta disponible. Los resultados completos del estudio se remiten a un fichero `results.json` que no se incluye en la informacion proporcionada.

## Capacidades

- Transcripcion de texto manuscrito en hebreo a partir de imagenes de linea o fragmentos de pagina, con salida por decodificacion CTC greedy.
- Evaluacion reproducible con metricas CER y WER, orientada a comparar esquemas de aumento de datos.
- Inferencia sin modelo de lenguaje acoplado, lo que simplifica el despliegue y reduce dependencias.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- No dispone de modo de razonamiento (*thinking*) ni de capacidades de vision generalistas fuera del reconocimiento de texto en imagen.
- No dispone de capacidades de audio.
- Soporte multilingue: no; unicamente hebreo.

## Casos de uso

- Investigacion en aumento de datos para HTR: el modelo sirve como punto de referencia frente a otras variantes del mismo estudio (distintos esquemas de aumento y semillas) para medir el efecto de las deformaciones elasticas sobre CER y WER en hebreo.
- Digitalizacion de archivos manuscritos en hebreo de baja criticidad: transcripcion asistida de lineas de manuscrito con revision humana posterior, dado el CER de 0,0965 y un WER de 0,4027 que aun exige correccion.
- Generacion de pseudoetiquetas para preanotacion: al ser un modelo ligero (87,3 M de parametros) y sin LM acoplado, puede ejecutarse en lote para preetiquetar corpus manuscritos antes de un etiquetado humano.
- Evaluacion comparativa de pipelines OCR: integrado en un banco de pruebas que compare TrOCR-CTC frente a modelos autoregresivos sobre el mismo split HHD Option-B.
- Reproduccion academica: la semilla y la configuracion de aumento explicitas permiten replicar experimentos y analizar varianza entre semillas.
- Prototipado en entornos con recursos limitados: el tamano de pesos (repo de 0,3 GB) permite cargar el modelo en GPUs de consumo para pruebas de concepto, siempre que el uso sea no comercial.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test HHD Option-B, con decodificacion greedy y sin modelo de lenguaje:

| Metrica | Valor |
|---|---|
| CER | 0,0965 |
| WER | 0,4027 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 87,28 millones de parametros en safetensors (aproximadamente 0,35 GB en fp32 y 0,17 GB en fp16), la huella de pesos es inferior a 1 GB, a la que hay que sumar la memoria de activaciones del codificador de vision, no documentada.
- GPU recomendadas: no disponibles; por tamano, el modelo es compatible con GPUs de consumo, aunque el autor no publica recomendaciones.
- Cabe en GPU de consumo: si, por volumen de parametros, en tarjetas con al menos unos pocos GB de VRAM; no se especifican modelos concretos.
- Opciones de despliegue: no documentadas; al publicarse en safetensors, requiere un runtime que cargue pesos de Hugging Face (por ejemplo, la libreria transformers) en lugar de formatos GGUF listos para llama.cpp u Ollama, que no se distribuyen en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento HTR hebreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-elastic3-s42 | 87,28 M | no disponible | CER 0,0965 / WER 0,4027 (HHD Option-B) | cc-by-nc-sa-4.0 | Hugging Face |
| Otras variantes del estudio `htr-metrics-transfer` | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | no disponible |
| TrOCR base (referencia de arquitectura) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa numerica con alternativas concretas.

## Limitaciones y advertencias

- Licencia cc-by-nc-sa-4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas; revisar compatibilidad antes de integrarlo en productos.
- Unico idioma soportado: hebreo; no hay evidencia de generalizacion a otros idiomas o alfabetos.
- El WER de 0,4027 es alto en terminos absolutos, lo que implica que aproximadamente dos de cada cinco palabras presentan errores; no es apto para transcripcion automatica sin revision humana.
- El entrenamiento excluye los escritores del split de desarrollo, pero no se documenta el rango de escritores, estilos o calidad de escaneo cubiertos, por lo que el rendimiento fuera de la distribucion de HHD Option-B es desconocido.
- Decodificacion CTC greedy y sin modelo de lenguaje: no se corrige coherencia linguistica ni se aprovecha contexto, lo que aumenta errores en palabras poco frecuentes.
- Es un modelo de investigacion con cero descargas y cero likes en el momento de la consulta; no hay evidencia de validacion externa ni mantenimiento.
- No se publican datos de sesgo, robustez frente a ruido o degradacion de imagen, ni pruebas de seguridad.
- Riesgo de alucinacion en el sentido de sustitucion de caracteres o palabras plausibles por confusiones visuales, inherente a los sistemas CTC.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-elastic3-s42
- Dataset de entrenamiento citado: cyttic/hhd-optionb-split (referencia en la model card; no se proporciona URL directa)
- Fichero de resultados citado: results.json (referencia en la model card; no se proporciona URL directa)
