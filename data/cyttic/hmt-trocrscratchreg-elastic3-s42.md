# cyttic/hmt-trocrscratchreg-elastic3-s42

## Resumen

cyttic/hmt-trocrscratchreg-elastic3-s42 es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por el usuario cyttic como parte de un estudio de aumento de datos denominado htr-metrics-transfer. Se trata de una variante de TrOCR con pesos entrenados desde cero ("scratch") y regularización, entrenada con la augmentación "elastic3" y la semilla 42, y pensada para evaluar la transferencia de métricas de reconocimiento en hebreo.

El modelo emplea una arquitectura estándar de tipo encoder-decoder para visión y texto, con alrededor de 22,4 millones de parámetros, y se distribuye en formato safetensors con soporte declarado para CTC y HTR. Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto experimental de investigación cuyo interés reside en sus resultados comparativos de CER y WER sobre el conjunto de prueba HHD Option-B.

La información pública disponible es escasa: la model card se limita a indicar la configuración del experimento y las métricas obtenidas (CER 0,3474 y WER 0,9310 en decodificación greedy y sin modelo de lenguaje), sin detalles sobre el dataset de entrenamiento ni sobre el procedimiento de aumento de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo TrOCR (visión-texto), con entrenamiento desde cero y regularización |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema TrOCR (Transformer OCR), habitual en tareas HTR: un codificador de visión procesa la imagen de la línea de texto y un decodificador genera la transcripción. La model card indica que los pesos se entrenaron desde cero con regularización ("scratchreg") y que el entrenamiento incorpora aumento de datos de tipo elástico con intensidad 3 ("elastic3"), una técnica que deforma localmente la imagen para simular variabilidad en la escritura. La semilla utilizada es 42.

El conjunto de entrenamiento declarado es cyttic/hhd-optionb-split, excluyendo los escritores del conjunto de desarrollo. No se especifican el número de tokens o muestras, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en HTR). El modelo está etiquetado también con "ctc", aunque no se detalla si el decodificador combina CTC con generación autorregresiva.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imágenes de líneas o palabras.
- Generación de transcripciones mediante decodificación greedy.
- Evaluación comparativa dentro de un estudio de aumento de datos (métricas CER y WER).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (fuera del alcance del modelo).
- Capacidades multilingües: limitadas al hebreo según la model card.
- Modo de pensamiento, visión general o audio: no disponible; la entrada es imagen de texto manuscrito.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo transcribe líneas de texto escaneadas, útil para proyectos de preservación documental con corpus históricos o administrativos en hebreo.
- Investigación en HTR y aumento de datos: sirve como punto de comparación reproducible (semilla 42, configuración elastic3) para medir el efecto del aumento de datos sobre CER y WER.
- Análisis de transferencia de métricas: al formar parte del estudio htr-metrics-transfer, permite evaluar si mejoras en validación se trasladan al conjunto de prueba HHD Option-B.
- Prototipado de pipelines de OCR manuscrito: puede integrarse como componente de transcripción en flujos experimentales que segmenten páginas en líneas antes de pasar cada imagen al modelo.
- Evaluación de modelos base frente a modelos preentrenados: al estar entrenado desde cero, facilita comparar el coste y rendimiento de entrenar TrOCR sin preentrenamiento frente a variantes preentrenadas.
- Docencia y reproducción de experimentos: su tamaño reducido (22,4 M de parámetros) y licencia no comercial lo hacen adecuado para prácticas académicas de reconocimiento de escritura.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de prueba HHD Option-B (decodificación greedy, sin modelo de lenguaje):

| Metrica | Valor |
|---|---|
| CER | 0,3474 |
| WER | 0,9310 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 22,4 millones de parámetros en FP32 el peso ocupa aproximadamente 90 MB, por lo que la inferencia cabe en GPUs de gama baja, aunque no se detallan requisitos oficiales.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño de los pesos, aunque no se confirma en la documentación.
- Opciones de despliegue: no se especifican; al distribuirse en safetensors, sería necesario cargarlo con bibliotecas compatibles con TrOCR (por ejemplo, transformers), no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchreg-elastic3-s42 | 22,4 M | no disponible | CER 0,3474 / WER 0,9310 en HHD Option-B | cc-by-nc-sa-4.0 | Hugging Face |
| Otros modelos TrOCR | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros modelos HTR en hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados en la información proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia cc-by-nc-sa-4.0: prohíbe el uso comercial y exige compartir las obras derivadas bajo la misma licencia.
- Rendimiento limitado: un WER de 0,9310 y un CER de 0,3474 indican una tasa de error alta, insuficiente para producción sin revisión humana.
- Entrenado desde cero: al no partir de un modelo preentrenado, la calidad general es inferior a la de variantes TrOCR preentrenadas.
- Idiomas: solo se declara hebreo; no hay evidencia de generalización a otros alfabetos o idiomas.
- Sesgos y alucinación: no hay información disponible sobre sesgos; en HTR el riesgo principal es la transcripción errónea de caracteres, no la invención de contenido, aunque puede producir salidas incorrectas en textos degradados.
- Contexto y configuración: no se especifican límites de longitud ni condiciones de imagen, lo que dificulta su uso directo sin pruebas adicionales.
- Documentación escasa: la model card no detalla el dataset, el procedimiento de aumento de datos ni los hiperparámetros, lo que limita la reproducibilidad.
- Sin métricas de validación publicadas: solo se reportan resultados en el conjunto de prueba; no se indica el rendimiento en el conjunto de desarrollo.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchreg-elastic3-s42
- Dataset de entrenamiento citado: cyttic/hhd-optionb-split (referenciado en la model card, sin URL directa disponible)
- Results.json del experimento: mencionado en la model card, no se proporciona enlace directo
- Paper, blog, repositorio y demo: no disponible en la información proporcionada
