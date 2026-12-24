# cyttic/hmt-trocrscratchstem-photo4-s42

## Resumen

`cyttic/hmt-trocrscratchstem-photo4-s42` es un modelo de reconocimiento de texto manuscrito (HTR) basado en la arquitectura TrOCR, publicado por el usuario cyttic como parte de un estudio de aumento de datos denominado htr-metrics-transfer. El modelo emplea decodificación CTC y esta especializado en hebreo (codigo de idioma `he`), con unas 24,93 millones de parametros y un tamano de repositorio de 0,1 GB.

El modelo se entrena sobre el conjunto `cyttic/hhd-optionb-split` excluyendo los escritores de dev, y corresponde a la variante de aumento `photo4` con semilla 42 del estudio. Su interes practico radica en que documenta de forma reproducible el efecto de un esquema concreto de aumento de datos fotograficos sobre el rendimiento en HTR, con metricas publicadas (CER 0,1000 y WER 0,4165 en el conjunto de test HHD Option-B).

Se trata de un modelo de investigacion, no de un producto listo para produccion: la licencia CC BY-NC-SA 4.0 restringe el uso comercial y la model card es minima, limitandose a enlazar un fichero `results.json` para detalles adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder-decoder transformer para vision-texto) con decodificacion CTC |
| Parametros totales | 24.928.588 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia TrOCR, una arquitectura transformer de tipo encoder-decoder disenada para tareas de transcripcion de imagen a texto. En esta variante se utiliza decodificacion CTC (Connectionist Temporal Classification), lo que permite alinear directamente las secuencias de caracteres sin necesidad de un postprocesado de alineamiento explicito. La model card indica ademas "greedy decoding, no LM", es decir, se evalua sin modelo de lenguaje externo en la decodificacion.

El entrenamiento se realizo sobre la particion de entrenamiento del conjunto `cyttic/hhd-optionb-split` eliminando los escritores que componen el conjunto de desarrollo, lo que evita fuga de identidad de escritor entre particiones. La configuracion corresponde a un estudio de transferencia de metricas HTR (`htr-metrics-transfer`) con el esquema de aumento `photo4` y semilla 42. No se detallan en la model card el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO, por lo que esos datos se consideran no disponibles.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo a partir de imagenes de lineas o documentos.
- Decodificacion CTC con decodificacion greedy, apta para transcripcion directa sin modelo de lenguaje.
- Evaluacion sin LM, lo que facilita medir el rendimiento puro del reconocedor.
- Capacidad limitada al dominio de los datos de entrenamiento HHD y al esquema de aumento `photo4`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Digitalizacion de documentos historicos en hebreo: el modelo transcribe imagenes de texto manuscrito en hebreo y puede integrarse en un pipeline de digitalizacion por lotes, con la precaucion de revisar el CER (0,1000) antes de dar por valida la transcripcion.
- Investigacion en aumentado de datos para HTR: al formar parte del estudio htr-metrics-transfer, sirve como punto de referencia reproducible para comparar esquemas de aumento como `photo4` frente a otras variantes y semillas.
- Linea base de evaluacion HTR: con metricas CER y WER publicadas en el test HHD Option-B, puede usarse como baseline en experimentos academicos que necesiten una referencia con semilla fijada.
- Sistemas de transcripcion asistida con revision humana: el modelo puede pretranscribir y el operador corregir, reduciendo el coste manual en archivos hebreos cuando el uso es no comercial.
- Experimentos de transferencia de metricas: para equipos que estudian como las metricas de un esquema de aumento se transfieren entre particiones de escritores, este checkpoint cubre la configuracion `photo4` con semilla 42.
- Docencia y formacion en HTR: sirve como ejemplo practico de TrOCR con CTC y de organizacion de particiones por escritor en un conjunto de datos hebreo.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Condiciones |
|---|---|---|---|
| CER | 0,1000 | HHD Option-B test | greedy decoding, sin LM |
| WER | 0,4165 | HHD Option-B test | greedy decoding, sin LM |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparativas con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 24,9 millones de parametros (unos 100 MB en fp32), cabe holgadamente en GPU consumer de gama media y baja; la model card no proporciona cifras de VRAM medidas.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, por el tamano reducido del checkpoint (repo de 0,1 GB), en tarjetas como RTX 3060 o superiores y en GPUs integradas modestas.
- Opciones de despliegue: no disponibles en la model card; los pesos estan en safetensors, por lo que se puede cargar con bibliotecas de transformers o PyTorch, aunque no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no incluye comparativas con otros modelos de HTR en hebreo ni con otros checkpoints del mismo estudio.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial sin autorizacion expresa y obligacion de compartir igual (share-alike) en obras derivadas.
- Modelo de investigacion con 0 descargas y 0 likes publicados; no hay evidencia de uso en produccion.
- CER de 0,10 y WER de 0,4165 implican errores frecuentes en la transcripcion, especialmente a nivel de palabra; no es apto para transcripcion sin revision.
- Entrenado y evaluado solo en hebreo y en el dominio del conjunto HHD; el rendimiento fuera de ese dominio o con otros escritores no esta documentado.
- Posible riesgo de sobreajuste a los escritores de entrenamiento; la particion por escritor mitiga el problema en dev, pero no hay datos de generalizacion a escritores nuevos.
- Model card minima: no se detallan sesgos, composicion del dataset, requisitos de hardware ni procedimiento de cuantizacion.
- No se documenta el comportamiento ante documentos con ruido, rotaciones o resoluciones distintas a las del aumento `photo4`.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchstem-photo4-s42
- Dataset referenciado: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Fichero de resultados mencionado en la model card: `results.json` (en el repositorio del modelo, no se proporciona URL directa)
