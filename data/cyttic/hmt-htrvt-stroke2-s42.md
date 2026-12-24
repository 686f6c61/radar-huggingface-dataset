# cyttic/hmt-htrvt-stroke2-s42

## Resumen

cyttic/hmt-htrvt-stroke2-s42 es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado por el autor cyttic dentro de un estudio de aumento de datos denominado *htr-metrics-transfer*, concretamente en su primera oleada (*wave 1*). El modelo combina un backbon de arquitectura `htrvt` (variante de Vision Transformer para HTR) con una cabeza de decodificación CTC y está especializado en escritura manuscrita en hebreo (`he`).

El propósito del experimento es medir cómo afecta una estrategia concreta de aumentación de datos, identificada como `stroke2` (transformaciones sobre trazos), al rendimiento final de transcripción. La semilla utilizada es 42, y el conjunto de entrenamiento es la partición *train* del dataset `cyttic/hhd-optionb-split` excluyendo los escritores de validación.

Con 13.821.574 parámetros y un repositorio de 0,1 GB en formato safetensors, se trata de un modelo de tamaño medio-pequeño, orientado a investigación y evaluación comparativa de técnicas de aumentación más que a despliegue comercial. Su relevancia actual radica en que publica métricas reproducibles (CER 0,0608 y WER 0,2762) sobre un test estandarizado (HHD Option-B) sin modelo de lenguaje, lo que facilita comparaciones limpias entre variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | htrvt (backbone tipo Vision Transformer para HTR) con cabeza CTC |
| Parametros totales | 13.821.574 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada por imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema `htrvt`, un backbone de tipo Vision Transformer adaptado a la tarea de reconocimiento de texto manuscrito, acoplado a una cabeza de decodificación CTC (Connectionist Temporal Classification). La decodificación reportada en la model card es greedy, sin modelo de lenguaje externo, lo que implica que las métricas reflejan únicamente la capacidad del modelo acústico-visual sin corrección léxica posterior.

El entrenamiento se realizó sobre la partición *train* de `cyttic/hhd-optionb-split` excluyendo los escritores de validación (*dev writers*), aplicando la aumentación `stroke2` con semilla 42. No se dispone de información sobre número de tokens, composición detallada del dataset, número de épocas, optimizador ni si hubo fases de ajuste con RLHF o DPO; al tratarse de un modelo HTR con CTC, dichas fases no son de aplicación habitual. La innovación principal del trabajo es metodológica: aislar el efecto de una aumentación concreta (`stroke2`) sobre el rendimiento de transcripción medido con CER y WER en un split fijo.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imágenes.
- Decodificación CTC greedy sin modelo de lenguaje.
- Transcripción a nivel de carácter y de palabra (evaluada con CER y WER).
- Modelo especializado en una única tarea (HTR); no es un modelo generativo de propósito general.
- No dispone de soporte de tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades de visión general (descripción de imágenes, VQA), audio ni multilingüismo más allá del hebreo.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo transcribe líneas o regiones de manuscrito a texto plano, útil en proyectos de preservación documental y bibliotecas históricas.
- Evaluación de técnicas de aumentación de datos: sirve como referencia reproducible (semilla 42, split fijo) para comparar `stroke2` frente a otras estrategias de aumentación en HTR.
- Línea base para investigación en HTR hebreo: al reportar CER y WER sin modelo de lenguaje, permite medir la ganancia marginal de añadir un LM o de cambiar el backbone.
- Extracción de texto en formularios y registros manuscritos en hebreo, como paso previo a un pipeline de indexación o búsqueda.
- Generación de pseudoetiquetas para preentrenar o ampliar datasets de HTR hebreo en escenarios de bajo recurso.
- Componente de un sistema de OCR/HTR híbrido donde el modelo aporte la transcripción cruda y un módulo posterior aplique corrección léxica o normalización.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,0608 | HHD Option-B test, decodificacion greedy, sin LM |
| WER | 0,2762 | HHD Option-B test, decodificacion greedy, sin LM |

No se han publicado resultados de benchmarks en la informacion disponible más allá de CER y WER sobre el conjunto HHD Option-B test. No hay comparación con MMLU, HumanEval, GSM8K ni otros benchmarks generales, dado que el modelo es específico de HTR.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 55 MB solo para pesos (13,8 M parámetros), más memoria de activaciones dependiente de la resolución de imagen de entrada; no disponible el dato exacto de activaciones.
- En fp16/bf16, los pesos ocupan unos 28 MB; el cuello de botella real será la memoria de activaciones del backbone ViT según el tamaño de imagen.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia por lotes pequeños; modelos como RTX 3060, RTX 4090, A100 o H100 son válidos y el modelo no aprovechará en exceso las GPU de gama alta.
- Cabe holgadamente en GPU de consumo (incluso en GPUs integradas o CPU para inferencia individual).
- Opciones de despliegue: al ser un modelo de visión con pesos safetensors, requiere un runtime compatible con la arquitectura `htrvt`; no se dispone de confirmación de soporte en vLLM, llama.cpp, Ollama o TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-htrvt-stroke2-s42 | 13.821.574 | imagen (no disponible resolucion) | CER 0,0608 / WER 0,2762 en HHD Option-B | cc-by-nc-sa-4.0 | Hugging Face (0 descargas) |
| Otras variantes del estudio htr-metrics-transfer (mismo autor) | no disponible | no disponible | no disponible | cc-by-nc-sa-4.0 (presumible) | no disponible |
| Modelos HTR hebreo de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de HTR en hebreo en la información proporcionada; la única comparación posible es contra otras variantes del mismo estudio, cuyos datos no están disponibles en esta ficha.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige atribución y compartir igual; no es apta para productos comerciales sin autorización adicional.
- Modelo de investigación con 0 descargas y 0 likes en el Hub: no hay evidencia de uso en producción ni de validación comunitaria.
- Entrenado únicamente en hebreo; no debe esperarse rendimiento en otros idiomas ni en escritura impresa.
- Decodificación greedy sin LM: la tasa de error a nivel de palabra (WER 0,2762) es notablemente alta en comparación con el CER (0,0608), lo que sugiere errores de segmentación o de palabras completas que un LM podría mitigar.
- Riesgo de sobreajuste al split HHD Option-B; las métricas no garantizan generalización a otros dominios, estilos de escritura o escritores no vistos.
- Dependencia total de las convenciones del dataset `cyttic/hhd-optionb-split` (normalización, segmentación de líneas, etc.); usos fuera de ese preprocesado pueden degradar el rendimiento.
- Sin información sobre sesgos demográficos ni sobre el origen de los escritores del dataset.
- No es un modelo de lenguaje: no genera texto libre, no razona y no soporta instrucciones conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-stroke2-s42
- Dataset de entrenamiento: `cyttic/hhd-optionb-split` (referenciado en la model card; no se proporciona URL directa)
- Archivo de resultados: `results.json` (referenciado en la model card; no se proporciona URL directa)
