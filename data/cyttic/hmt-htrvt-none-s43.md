# cyttic/hmt-htrvt-none-s43

## Resumen

`cyttic/hmt-htrvt-none-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) para hebreo, desarrollado por el usuario `cyttic`. Forma parte de un estudio de aumento de datos denominado `htr-metrics-transfer`, en el que esta variante corresponde al modelo `htrvt` entrenado sin aumento (`none`) y con semilla 43. El problema que resuelve es la transcripcion automatica de texto manuscrito en hebreo a partir de imagenes de linea o pagina, una tarea tipica de digitalizacion de archivos historicos y documentos.

El modelo tiene 13.821.574 parametros y un repositorio de aproximadamente 0,1 GB en formato safetensors. Se entrenó sobre el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores de dev, y se evalua con decodificacion greedy sin modelo de lenguaje (CER 0,0613; WER 0,2774 sobre el test HHD Option-B). Es relevante para investigadores que necesiten un punto de referencia reproducible en HTR hebreo con arquitectura y protocolo de evaluacion explicitos.

La ficha se basa unicamente en los metadatos del Hub y la model card; no hay publicacion de arquitectura detallada, datos de entrenamiento completos ni benchmarks comparativos en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (salida CTC; probablemente red neuronal tipo encoder para HTR, no confirmado) |
| Parametros totales | 13.821.574 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR por lineas; no se documenta ventana de tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin versiones cuantizadas publicadas) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC-BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica que se trata de un modelo con cabecera de clasificacion temporal conexionista (CTC), con tags `htr` y `ctc`. Pertenece al estudio `htr-metrics-transfer`, en la configuracion de modelo `htrvt` con aumento de datos `none` y semilla 43. No se proporciona informacion sobre el backbone (CNN, transformer o hibrido), la resolucion de entrada, el vocabulario o el tamaño de la salida CTC.

El entrenamiento utiliza el conjunto `cyttic/hhd-optionb-split`, tomando el split de train y excluyendo los escritores de dev para evitar fuga de datos. La evaluacion se realiza sobre HHD Option-B test con decodificacion greedy y sin modelo de lenguaje, obteniendo CER 0,0613 y WER 0,2774. Los detalles adicionales se remiten a `results.json`, no incluido en la informacion proporcionada. No se documenta el numero de tokens/paginas, la composicion del dataset ni el uso de RLHF/DPO (no aplicable a un modelo CTC supervisado).

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imagenes.
- Salida a nivel de caracter/secuencia mediante decodificacion CTC.
- Evaluacion reproducible en el benchmark interno HHD Option-B.
- Soporte de tool calling o function calling: no disponible (no aplica).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a hebreo segun el metadato `language: he`.
- Capacidades especiales (modo thinking, vision general, audio): no disponible; la vision se limita presumiblemente a la entrada de imagen para HTR, no confirmado en detalle.

## Casos de uso

- Digitalizacion de archivos historicos en hebreo: el modelo transcribe lineas manuscritas con una tasa de error moderada (CER ~6%), util para generar borradores de catalogacion que luego revisa un paleografo.
- Procesamiento masivo de colecciones documentales: al ser un modelo pequeno (~13,8 M de parametros, 0,1 GB), puede desplegarse en CPU o GPU de gama baja para procesar miles de lineas sin gran coste de infraestructura.
- Linea base en investigacion HTR: sirve como referencia sin aumento de datos (`none`) para comparar tecnicas de data augmentation en el mismo protocolo (semilla 43).
- Filtrado previo en pipelines de OCR: usar la salida CTC como primera pasada para discriminar lineas legibles de ilegibles antes de aplicar un modelo mayor o un LM de rescoring.
- Sistemas de transcripcion asistida con correccion humana: integrar el modelo en una interfaz donde el transcriptor acepta o corrige la hipotesis greedy.
- Evaluacion y replicacion cientifica: reproducir el CER/WER publicado en HHD Option-B para validar transferencia de metricas entre condiciones de entrenamiento.

## Benchmarks y rendimiento

| Conjunto | Decodificacion | CER | WER |
|---|---|---|---|
| HHD Option-B test | Greedy, sin LM | 0,0613 | 0,2774 |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros no aplican a este modelo; solo consta el resultado HTR interno arriba).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en detalle; con 13,8 M de parametros en fp32 el peso ocupa ~55 MB y la activacion depende de la resolucion de imagen y longitud de secuencia.
- GPU recomendadas: no especificadas; por tamano, cualquier GPU consumer moderna (p. ej. RTX 3060 o superior) es ampliamente suficiente, e incluso CPU.
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: no se documentan; el formato safetensors requiere cargar el modelo con la implementacion del autor (no se publica codigo en la informacion disponible). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni resultados de terceros para HTR en hebreo.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA 4.0: prohibido el uso comercial y requiere atribucion y compartir igual.
- Modelo orientado exclusivamente a hebreo; no se garantiza rendimiento en otros idiomas.
- WER de 0,2774 en el test HHD Option-B: la tasa de error por palabra es significativa, por lo que en produccion conviene revision humana o rescoring con modelo de lenguaje.
- Evaluacion solo con decodificacion greedy y sin LM; no se reportan mejoras con beam search o LM externo.
- Entrenado excluyendo los escritores de dev, por lo que el rendimiento puede degradarse en estilos de escritura fuera de la distribucion del dataset.
- No hay informacion sobre sesgos, robustez a ruido, calidad de escaneo o sesgos por demografia de escritores.
- No se publica codigo de inferencia ni configuracion de arquitectura; la integracion requiere reproducir el pipeline del autor.
- Riesgo de alucinacion en OCR: el modelo puede producir caracteres plausibles en regiones dañadas o ilegibles; conviene validar en documentos degradados.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-none-s43
- Dataset de entrenamiento referenciado en la model card: `cyttic/hhd-optionb-split` (sin URL directa proporcionada; accesible en el Hub de Hugging Face)
- `results.json` mencionado en la model card: no disponible como enlace directo en la informacion proporcionada
