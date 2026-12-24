# cyttic/hmt-trocrsmall-geom2-s42

## Resumen

`cyttic/hmt-trocrsmall-geom2-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) con cabeza CTC, desarrollado por el usuario `cyttic` en el contexto de un estudio de aumentación de datos denominado htr-metrics-transfer. El modelo corresponde a la variante `trocrsmall` con el esquema de aumentación `geom2` y la semilla 42, y esta especializado en escritura manuscrita en hebreo (`he`).

Con 22.421.004 parametros de pesos almacenados y un repositorio de 0,1 GB en formato safetensors, se trata de un modelo pequeno orientado a inferencia ligera sobre lineas o fragmentos de texto manuscrito. Su relevancia radica en que documenta un experimento reproducible de transferencia de metricas de HTR: se entrena sobre el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo a los escritores del conjunto de desarrollo, y se evalua sobre el conjunto de test HHD Option-B.

La model card reporta una evaluacion con decodificacion voraz (*greedy*) y sin modelo de lenguaje: CER de 0,1214 y WER de 0,4888. No se publican resultados de benchmarks adicionales ni detalles de arquitectura mas alla de las etiquetas `htr` y `ctc`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con cabeza CTC para reconocimiento de texto manuscrito (detalles de backbone no disponibles) |
| Parametros totales | 22.421.004 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision/secuencia para lineas de texto manuscrito) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo emplea una salida CTC (*Connectionist Temporal Classification*) para alinear secuencias de caracteres sin segmentacion previa, un esquema habitual en reconocimiento de texto manuscrito a nivel de linea. La etiqueta `trocrsmall` sugiere una variante pequena dentro de la familia de modelos del autor, pero no se especifican el backbone visual, el numero de capas, la dimension de las representaciones ni el mecanismo de atencion o recurrencia.

El entrenamiento se realizo sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo a los escritores presentes en el conjunto de desarrollo, lo que configura una evaluacion con separacion por escritor. La variante de aumentacion es `geom2` y la semilla es 42. No se detalla el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si se aplico algun tipo de ajuste posterior (RLHF, DPO u otros), que en un modelo HTR no resultan aplicables en el sentido habitual.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imagenes, con salida de secuencia de caracteres mediante decodificacion CTC.
- Decodificacion voraz (*greedy*) sin modelo de lenguaje, segun la evaluacion reportada.
- Especializacion en el dominio del dataset HHD Option-B, con separacion por escritores entre entrenamiento y evaluacion.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni modo de pensamiento.
- Capacidad multilingue limitada al hebreo (`he`) segun la metadata del Hub.

## Casos de uso

- Digitalizacion de manuscritos en hebreo: el modelo puede transcribir lineas de texto manuscrito escaneadas y producir una secuencia de caracteres util para indexacion posterior, gracias a su cabeza CTC que evita la segmentacion manual previa.
- Investigacion en transferencia de metricas HTR: sirve como punto de referencia reproducible (aumentacion `geom2`, semilla 42) para comparar el efecto de distintas estrategias de aumentacion sobre CER y WER.
- Evaluacion con separacion por escritor: al haberse entrenado excluyendo a los escritores de desarrollo, es adecuado para medir generalizacion a escritores no vistos en el conjunto HHD Option-B.
- Prototipado de pipelines de OCR/HTR en entornos con recursos limitados: con 22,4 millones de parametros y 0,1 GB de pesos, puede integrarse en pruebas de concepto sin infraestructura GPU de gran escala.
- Analisis de sensibilidad a la decodificacion: al reportarse resultados con decodificacion voraz y sin modelo de lenguaje, permite medir la ganancia potencial de anadir un LM o un decodificador con haz (*beam search*).
- Linea base en estudios comparativos de modelos pequenos: util como referencia de bajo coste frente a modelos HTR mas grandes o con modelos de lenguaje acoplados.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1214 | HHD Option-B test, decodificacion greedy, sin LM |
| WER | 0,4888 | HHD Option-B test, decodificacion greedy, sin LM |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, no aplicables a un modelo HTR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 22,4 millones de parametros en safetensors y un repositorio de 0,1 GB, el modelo es compatible con GPUs de consumo y con ejecucion en CPU para cargas pequenas.
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU con al menos unos pocos GB de VRAM es suficiente, incluidas RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna dada la escala del modelo.
- Opciones de despliegue: no se documentan; al estar en safetensors, requeriria un loader compatible con la arquitectura del autor (no disponible en la informacion). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrsmall-geom2-s42 | 22.421.004 | No disponible | CER 0,1214 / WER 0,4888 (HHD Option-B, greedy, sin LM) | CC BY-NC-SA 4.0 | Hugging Face |
| Otras variantes de la familia `trocrsmall` del autor | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |
| Modelos HTR generales para hebreo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas.
- Especializacion estrecha: entrenado y evaluado sobre el dataset HHD Option-B; el rendimiento fuera de ese dominio (otras fuentes, escritores o condiciones de captura) no esta documentado.
- Unico idioma soportado: hebreo (`he`).
- WER elevado (0,4888) frente a un CER de 0,1214, lo que indica errores frecuentes a nivel de palabra pese a una tasa de error por caracter relativamente contenida; la evaluacion sin modelo de lenguaje penaliza especialmente la salida de palabras.
- Riesgo de alucinacion en el sentido de sustituciones o inserciones de caracteres propios de la decodificacion CTC voraz; no hay LM que corrija secuencias improbables.
- Sin datos sobre sesgos, composicion del dataset ni cobertura de estilos de escritura.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.
- No se documentan requisitos de preprocesado de imagen ni formato de entrada esperado, lo que puede complicar la reproduccion de los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrsmall-geom2-s42
- Dataset referenciado en la model card: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la informacion disponible)
- Fichero `results.json` mencionado en la model card (ubicacion no especificada en la informacion disponible)
