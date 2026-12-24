# cyttic/hmt-htrvt-geom2-s42

## Resumen

cyttic/hmt-htrvt-geom2-s42 es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) desarrollado por el usuario cyttic dentro de un estudio de aumento de datos denominado htr-metrics-transfer (wave 1). El modelo combina un backbone denominado htrvt con un cabezal CTC (Connectionist Temporal Classification) para transcribir imagenes de escritura manuscrita a texto en hebreo (`he`). Cuenta con 13.821.574 parametros y un repositorio de aproximadamente 0,1 GB en formato safetensors.

La relevancia de esta publicacion es acotada: se trata de un punto de control experimental (semilla 42, configuracion de aumento `geom2`) orientado a medir la transferencia de metricas de HTR bajo distintas estrategias de aumento de datos, entrenado sobre el split `cyttic/hhd-optionb-split` con exclusión de los escritores de desarrollo. No es un modelo de proposito general ni un modelo de lenguaje: su unica tarea es la transcripcion de lineas o documentos manuscritos en hebreo, y no incluye modelo de lenguaje en la decodificacion (decodificacion greedy).

El resultado principal reportado por el autor es CER 0,0598 y WER 0,2669 sobre el conjunto de test HHD Option-B, sin LM y con decodificacion greedy. Dado que el repositorio tiene 0 descargas y 0 likes y fue creado en octubre de 2026, debe considerarse material de investigacion reproducible mas que un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone `htrvt` con cabezal CTC (reconocimiento de texto manuscrito basado en vision) |
| Parametros totales | 13.821.574 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de secuencia de texto; la longitud de entrada depende de las imagenes) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en safetensors; no se publican versiones cuantizadas) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |
| Pipeline declarado en el Hub | No disponible |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de HTR neuronal: un backbone de vision (`htrvt`) que extrae una secuencia de representaciones a partir de la imagen de texto manuscrito y un cabezal CTC que alinea esas representaciones con la secuencia de caracteres objetivo sin necesidad de segmentacion previa. Con 13,8 millones de parametros, el modelo es lo bastante compacto como para entrenarse y ejecutarse en una unica GPU de gama media.

El entrenamiento se realizo sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores presentes en el conjunto de desarrollo (esto es, una division por escritor que evita fuga de identidad entre train y dev). La configuracion corresponde a la semilla 42 y a la estrategia de aumento de datos `geom2`, dentro de la wave 1 del estudio `htr-metrics-transfer`, cuyo objetivo es comparar como distintas perturbaciones geometricas afectan a las metricas de reconocimiento. La evaluacion se hizo con decodificacion greedy y sin modelo de lenguaje, lo que hace que las cifras reportadas sean directamente atribuibles al modelo acustico-visual y no a un rescoring externo. Los detalles completos del experimento se remiten a un archivo `results.json` del repositorio.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo a partir de imagenes.
- Salida a nivel de caracteres mediante decodificacion CTC, con alineacion implicita sin segmentacion manual.
- Decodificacion greedy sin modelo de lenguaje (configuracion evaluada por el autor).
- Entrenamiento con aumento geometrico de datos (`geom2`), lo que aporta cierta robustez frente a variaciones de escala, rotacion o desplazamiento de la escritura.
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas, vision general, tool calling, modo de pensamiento ni capacidades de agente.
- No es multilingue: el unico idioma declarado es el hebreo.

## Casos de uso

- Digitalizacion de archivos manuscritos en hebreo: el modelo transcribe imagenes de lineas o fragmentos manuscritos a texto plano, lo que permite indexar y buscar en fondos documentales historicos o administrativos. Es adecuado por su tamano reducido y su entrenamiento especifico en hebreo.
- Extraccion de texto en proyectos de humanidades digitales: investigadores pueden procesar colecciones de manuscritos y obtener transcripciones iniciales con CER en torno al 6 % que luego se corrigen manualmente, reduciendo el coste de transcripcion.
- Pipeline de preprocesado para OCR de documentos mixtos: combinado con un detector de regiones manuscritas, el modelo se aplica solo a los recortes que contienen escritura a mano, mientras que el texto impreso se deriva a un OCR convencional.
- Generacion de datos etiquetados a escala: al ser un modelo pequeno y con licencia no comercial, sirve como etiquetador automatico en entornos de investigacion para preanotar corpus manuscritos antes de la revision humana.
- Reproduccion de experimentos de aumento de datos: el punto de control permite replicar la comparativa `geom2` frente a otras estrategias del estudio `htr-metrics-transfer` y verificar las cifras de CER y WER publicadas.
- Evaluacion comparativa de modelos HTR en hebreo: sirve como linea base ligera (13,8 M de parametros) frente a modelos mayores, midiendo la relacion entre tamano, aumento de datos y error de caracter.
- Integracion en aplicaciones de accesibilidad o formularios manuscritos: en un entorno controlado y con revision humana, puede transcribir campos manuscritos en hebreo en dispositivos con recursos limitados.

## Benchmarks y rendimiento

| Conjunto | Decodificacion | LM | CER | WER |
|---|---|---|---|---|
| HHD Option-B test | Greedy | No | 0,0598 | 0,2669 |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K) en la informacion disponible; no son aplicables a un modelo de HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 13,8 millones de parametros en safetensors (aproximadamente 55 MB en fp32, ~28 MB en fp16), el modelo cabe holgadamente en cualquier GPU con 2-4 GB de VRAM, incluyendo GPUs integradas o incluso CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien es viable en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer con al menos 2 GB de VRAM.
- Opciones de despliegue: al no publicarse versiones GGUF ni ONNX, el despliegue requiere cargar los pesos safetensors con PyTorch u otro runtime compatible; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-htrvt-geom2-s42 | 13,8 M | HTR en hebreo (CTC) | No aplica | CC-BY-NC-SA-4.0 | Hugging Face (`cyttic/hmt-htrvt-geom2-s42`) |
| Otras variantes del estudio `htr-metrics-transfer` (wave 1) | No disponible | HTR en hebreo (CTC) | No aplica | No disponible | No disponible en la informacion proporcionada |
| Modelos HTR genericos multilingues | No disponible | HTR | No aplica | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas; las unicas referencias directas son las demas ejecuciones del mismo estudio de aumento de datos.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas.
- Modelo especializado en un unico idioma (hebreo) y en una unica tarea (HTR); no generaliza a otros idiomas ni a texto impreso.
- Evaluado con decodificacion greedy y sin modelo de lenguaje, por lo que el WER (0,2669) es sensiblemente mayor que el CER (0,0598); un rescoring con LM podria cambiar el balance de errores.
- Repositorio sin descargas ni likes: no hay evidencia de uso en produccion ni de validacion independiente de las cifras reportadas.
- El pipeline del Hub no esta declarado, lo que complica el uso automatico con la libreria `transformers` sin conocer el codigo de inferencia del autor.
- No se publican detalles sobre sesgos del conjunto de entrenamiento ni sobre la distribucion de escritores o estilos, lo que limita la evaluacion de su robustez fuera del dominio HHD Option-B.
- Riesgo de alucinacion en el sentido de sustituciones o inserciones de caracteres en la transcripcion, especialmente con escritura degradada; se recomienda revision humana en usos documentales.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-geom2-s42
- Dataset de entrenamiento referenciado por el autor: `cyttic/hhd-optionb-split`
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la busqueda web realizada.
