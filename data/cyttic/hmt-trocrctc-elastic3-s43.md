# cyttic/hmt-trocrctc-elastic3-s43

## Resumen

`cyttic/hmt-trocrctc-elastic3-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado por el autor `cyttic` como parte de un estudio de aumento de datos denominado `htr-metrics-transfer`. La variante concreta corresponde al modelo `trocrctc` combinado con el esquema de aumento `elastic3` y la semilla 43, y está especializada en escritura manuscrita en hebreo (`he`).

El modelo parte de la familia TrOCR (encoder de visión más decoder tipo transformer) y sustituye la decodificación autoregresiva por una cabeza CTC, lo que permite alineamiento secuencial sin necesidad de modelo de lenguaje externo. Cuenta con 87.279.756 parámetros y un repositorio de 0,3 GB en formato safetensors.

Su relevancia es metodológica: forma parte de una matriz de experimentos para medir cómo distintas estrategias de aumento de datos (en este caso transformaciones elásticas) afectan a las métricas CER y WER en HTR hebreo. Sobre el conjunto de test HHD Option-B y con decodificación greedy sin LM, reporta CER 0,0955 y WER 0,3964. La licencia CC BY-NC-SA 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabeza CTC (encoder de vision + decoder transformer con salida CTC) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es `trocrctc`, es decir, una variante de TrOCR que emplea un encoder visual seguido de un decoder transformer y una cabeza de Connectionist Temporal Classification (CTC) en lugar de decodificacion autoregresiva condicionada por token previo. Este esquema permite procesar lineas de texto manuscrito de forma paralela en la salida y reduce dependencias de decodificacion, a cambio de requerir alineamiento CTC durante el entrenamiento.

El entrenamiento se realizo sobre el split de entrenamiento del dataset `cyttic/hhd-optionb-split`, excluyendo los escritores que forman parte del conjunto de desarrollo. La configuracion de aumento aplicada es `elastic3`, una estrategia de distorsiones elasticas de la imagen (desplazamientos y deformaciones suaves), con semilla 43. La evaluacion se llevo a cabo sobre el test HHD Option-B con decodificacion greedy y sin modelo de lenguaje, lo que explica un WER relativamente alto (0,3964) frente a un CER moderado (0,0955). No se dispone de informacion sobre el numero de tokens, composicion del dataset ni sobre tecnicas de RLHF o DPO, que no resultan aplicables en esta tarea.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a nivel de linea mediante decodificacion CTC.
- Salida secuencial de caracteres alineada con la imagen de entrada.
- Decodificacion greedy sin integracion de modelo de lenguaje en la configuracion evaluada.
- Funcionamiento como componente dentro de un pipeline de HTR (deteccion/segmentacion de lineas más reconocimiento).
- No dispone de capacidades documentadas de generacion de texto libre, razonamiento, codigo, matematicas, vision general, tool calling, agentes o multimodalidad adicional.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Digitalizacion de archivos historicos en hebreo: el modelo se aplica linea a linea sobre imagenes de manuscritos para obtener transcripciones editables, aprovechando su especializacion en alfabeto hebreo y su entrenamiento con escritores diversos.
- Procesamiento de colecciones documentales con pipelines de vision: integrado tras un detector de lineas y un segmentador de palabra, permite convertir lotes de imagenes en texto plano con un CER aproximado del 9,5 % antes de aplicar correcciones.
- Pre-anotacion para proyectos de transcripcion colaborativa: sus salidas pueden servir como borradores que revisores humanos corrigen, reduciendo el tiempo de etiquetado en corpus hebreos.
- Linea base de investigacion en HTR: al publicar configuracion, semilla y metricas, sirve como referencia reproducible para comparar estrategias de aumento de datos (elastic3 frente a otras) en reconocimiento de escritura hebrea.
- Extraccion de contenido en aplicaciones de investigacion academica: permite buscar y analizar textos manuscritos en hebreo sin transcripcion manual completa, siempre en entornos no comerciales por la licencia.
- Evaluacion de tecnicas de aumento de datos: el propio modelo forma parte de un estudio (`htr-metrics-transfer`) cuyo proposito es medir el efecto del aumento sobre CER y WER, por lo que es util como objeto de comparacion experimental.
- Integracion en visores de documentos: como componente de un visor que resalta la zona de imagen correspondiente a cada caracter reconocido, aunque el modelo no expone directamente las alineaciones en la documentacion disponible.

## Benchmarks y rendimiento

| Conjunto | Decodificacion | CER | WER |
|---|---|---|---|
| HHD Option-B test | Greedy, sin LM | 0,0955 | 0,3964 |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K) en la informacion disponible, ya que la tarea no es de lenguaje general. Los datos de resultados completos se remiten a un archivo `results.json` del autor que no se ha proporcionado en el material disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,35 GB solo de pesos (87,3 M parámetros), más overhead de activaciones y del encoder visual; en FP16/BF16 bajaría a unos 0,18 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia por linea; tarjetas como RTX 3060, RTX 4070, RTX 4090, A100 o H100 permiten además procesar lotes grandes.
- Cabe en GPU de consumo: sí, en practicamente cualquier GPU consumer moderna (GTX 1660, RTX 2060 en adelante) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: al exportarse en safetensors y ser un modelo de vision-lenguaje tipo TrOCR, puede servirse con frameworks de transformers (PyTorch), convertir a ONNX y, si hay soporte, a GGUF para llama.cpp; no hay confirmacion de integracion en Ollama, vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del tamaño de la imagen de linea y del backend. El modelo es lo bastante pequeño como para esperar decenas o centenares de lineas por segundo en GPU consumer, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-elastic3-s43 | 87,3 M | HTR hebreo (CTC) | no disponible | CC BY-NC-SA 4.0 | Hugging Face |
| TrOCR (variantes base/large de Microsoft) | no disponible en la informacion | HTR multilingue (mayoritariamente latin/ingles) | no disponible | MIT (segun version) | Hugging Face |
| Modelos HTR especificos para hebreo (p. ej. variantes de la misma serie `cyttic/hmt-*`) | no disponible | HTR hebreo | no disponible | no disponible | Hugging Face |

La comparativa con alternativas externas no puede completarse con datos verificados en la informacion disponible; el propio autor mantiene otras variantes de la serie `hmt-*` que actuan como comparadores directos dentro de su estudio de aumento de datos.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas; revisar implicaciones si se integra en productos.
- Entrenado solo en hebreo; no se espera buen rendimiento en otros alfabetos o idiomas.
- Evaluacion con decodificacion greedy y sin modelo de lenguaje, lo que produce un WER elevado (0,3964) y limita la precision en produccion sin postprocesado.
- Riesgo de alucinacion de caracteres en lineas con caligrafia atipica, ruido o resolucion baja, inherente a los modelos CTC en HTR.
- Sesgos derivados de la distribucion de escritores del dataset `cyttic/hhd-optionb-split` (se excluyeron escritores de desarrollo en entrenamiento), por lo que puede generalizar peor a escritores fuera de la distribucion.
- Sin informacion sobre longitudes maximas de linea o imagen soportadas; conviene fijar un tamaño de entrada consistente con el preprocesado de entrenamiento.
- No se documentan cuantizaciones, requisitos de contexto ni resultados en otros conjuntos; no asumir cifras no publicadas.
- El modelo no es un modelo de lenguaje general: no dispone de tool calling, agentes ni generacion libre.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-elastic3-s43
- Dataset de entrenamiento referenciado: `cyttic/hhd-optionb-split` (no se ha proporcionado URL directa en la busqueda)
- Paper o blog del estudio: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
