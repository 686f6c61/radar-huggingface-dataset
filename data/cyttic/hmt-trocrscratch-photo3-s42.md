# cyttic/hmt-trocrscratch-photo3-s42

## Resumen

`cyttic/hmt-trocrscratch-photo3-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por el usuario cyttic en Hugging Face. Se trata de un estudio de ablacion sobre aumentado de datos ("htr-metrics-transfer") en el que se entrena una variante de TrOCR desde cero (`trocrscratch`) con la configuracion de aumentado `photo3` y semilla 42. El modelo cuenta con 22.421.004 parametros y un repositorio de 0,1 GB en formato safetensors.

El modelo resuelve la transcripcion de lineas de texto manuscrito en hebreo (`he`) mediante un cabezal de clasificacion CTC, y esta pensado como pieza experimental para medir como afecta el aumentado de datos (en concreto el pipeline `photo3`) a las metricas CER y WER. Su relevancia es acotada: no es un modelo de proposito general, sino un punto de comparacion dentro de una matriz de experimentos que el autor publica para estudiar la transferencia de metricas entre condiciones de entrenamiento.

Los resultados declarados por el autor sobre el conjunto de test HHD Option-B, con decodificacion greedy y sin modelo de lenguaje, son CER 0,3847 y WER 0,9562. Son cifras bajas de rendimiento en terminos absolutos, coherentes con un modelo entrenado desde cero y con un WER muy alto, por lo que debe interpretarse como referencia experimental y no como un sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder-decoder transformer para OCR/HTR) entrenado desde cero, con decodificacion CTC |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es TrOCR en su variante entrenada desde cero (`trocrscratch`), es decir, sin inicializar el encoder de vision ni el decoder de lenguaje a partir de checkpoints preentrenados de imagen o texto. El modelo incorpora un cabezal CTC, segun las etiquetas del repositorio (`htr`, `ctc`), lo que implica una decodificacion por alineamiento temporal en lugar de una generacion autorregresiva clasica. Con 22,4 millones de parametros, el modelo es muy compacto en comparacion con los TrOCR preentrenados habituales, lo que encaja con un entrenamiento desde cero sobre un corpus limitado.

Los datos de entrenamiento proceden del split `train` del dataset `cyttic/hhd-optionb-split`, excluyendo los escritores del conjunto de desarrollo (*dev writers*), una particion disenada para evaluar la generalizacion a escritores no vistos. La evaluacion se realizo sobre el conjunto de test HHD Option-B con decodificacion greedy y sin modelo de lenguaje. El experimento forma parte de un estudio de aumentado de datos: la condicion concreta es `photo3` con semilla 42, y los detalles completos se remiten a un fichero `results.json` del repositorio. No se dispone de informacion sobre el numero de tokens, la composicion del dataset, ni sobre fases de RLHF o DPO, que no se contemplan en este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en lineas de escritura en hebreo.
- Transcripcion a nivel de caracter mediante decodificacion CTC y estrategia greedy.
- Capacidad de servir como punto de comparacion en experimentos de aumentado de datos y transferencia de metricas.
- No dispone de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo de razonamiento tipo *thinking*.
- No soporta vision general mas alla de la lectura del texto en imagen, ni audio.
- Soporte multilingue limitado exclusivamente al hebreo.

## Casos de uso

- Investigacion en aumentado de datos para HTR: comparar la condicion `photo3` (semilla 42) frente a otras condiciones del estudio con la misma particion de escritores, midiendo el efecto en CER y WER sobre el test HHD Option-B.
- Reproducibilidad de experimentos: al ser un checkpoint con semilla fija y particion documentada, permite reproducir la curva de transferencia de metricas del proyecto "htr-metrics-transfer".
- Linea base (*baseline*) para modelos preentrenados: sirve como referencia de un TrOCR desde cero de 22 millones de parametros frente a TrOCR preentrenados en la misma tarea y dataset.
- Analisis de generalizacion a escritores no vistos: los *dev writers* se excluyen del entrenamiento, por lo que el modelo es util para estudiar el sobreajuste a escritores concretos.
- Estudio del impacto del sesgo de cuantizacion: con un modelo de solo 0,1 GB en safetensors, es facil de desplegar en entornos de laboratorio con GPU consumer para comparar precisiones y formatos.
- Prototipado academico de digitalizacion de manuscritos en hebreo: util en entornos de investigacion donde se disponga de un modelo de lenguaje posterior que corrija las salidas, dado el alto WER del modelo base.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,3847 | Test HHD Option-B, decodificacion greedy, sin LM |
| WER | 0,9562 | Test HHD Option-B, decodificacion greedy, sin LM |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son las unicas declaradas por el autor en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: con 22,4 millones de parametros en safetensors y un repositorio de 0,1 GB, la inferencia en precision completa (fp32) ocupa aproximadamente 90 MB de pesos; en fp16 unos 45 MB. La VRAM total para inferencia es inferior a 1 GB en practicamente cualquier configuracion.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Modelos como RTX 3060, RTX 4070 o RTX 4090 ejecutarian la inferencia sin cuello de botella de memoria.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: al ser un modelo safetensors de TrOCR, puede cargarse con la libreria `transformers`; llama.cpp, Ollama y vLLM no son opciones habituales para este tipo de checkpoint y no consta soporte especifico.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratch-photo3-s42 | 22,4 M | no disponible | CC-BY-NC-SA-4.0 | Hugging Face | TrOCR desde cero, condicion `photo3`, semilla 42, hebreo |
| Otros checkpoints del estudio cyttic (otras condiciones y semillas) | no disponible | no disponible | CC-BY-NC-SA-4.0 | no disponible | Misma particion y evaluacion; comparables directamente en CER y WER |
| TrOCR preentrenado (variantes publicas de Microsoft) | no disponible en esta ficha | no disponible | no disponible | Hugging Face | Modelo de referencia del que `trocrscratch` prescinde al no inicializar sus pesos |

No se dispone de datos de otros modelos en la informacion proporcionada; la comparativa se limita a los checkpoints del mismo estudio y a la referencia generica de TrOCR preentrenado.

## Limitaciones y advertencias

- Rendimiento bajo en terminos absolutos: CER 0,3847 y WER 0,9562 sobre test HHD Option-B, con decodificacion greedy y sin modelo de lenguaje, implican que casi la totalidad de las palabras se transcriben con errores.
- Riesgo alto de alucinacion y errores de transcripcion: al ser un modelo reducido entrenado desde cero, no dispone de conocimiento linguistico para corregir caracteres erroneos.
- Idioma unico: solo se declara soporte de hebreo; no se ha verificado su comportamiento en otros idiomas ni con mezclas de alfabetos.
- Sesgos de datos: al excluir los *dev writers* del entrenamiento, el modelo puede tener menor rendimiento con escritores cuyo estilo se parezca a la particion de desarrollo.
- Licencia restringida: CC-BY-NC-SA-4.0 prohibe el uso comercial y obliga a compartir obras derivadas bajo la misma licencia, por lo que no es apto para produccion comercial sin autorizacion adicional.
- Caveat de produccion: el hallazgo de un WER de 0,9562 sugiere que `photo3` degrada seriamente la transcripcion en esta configuracion; se recomienda revisar `results.json` y el estudio completo antes de adoptar este checkpoint para cualquier uso que no sea experimental.
- Sin informacion sobre contextos de entrada, limitaciones de longitud de imagen o tolerancia a ruido del dominio de OCR; no disponibles en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratch-photo3-s42
- No se han encontrado en la busqueda web enlaces adicionales al paper, blog, repositorio o demo del modelo.
