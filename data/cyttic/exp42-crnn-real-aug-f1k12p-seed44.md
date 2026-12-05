# cyttic/exp42-crnn-real-aug-f1k12p-seed44

## Resumen

exp42-crnn-real-aug-f1k12p-seed44 es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HTR) desarrollado por cyttic dentro del proyecto "Pinkas pilot" (experimento 42, ejecución `crnn_f1k12p_real_aug_s44`). Se trata de un lector CRNN con decodificación CTC entrenado desde cero (finetune from scratch) sobre 374 líneas reales del dataset Pinkas correspondientes a 12 páginas adaptadas, con aumento de datos activado en tiempo de entrenamiento. El modelo cuenta con 5.329.926 parámetros y se distribuye en formato safetensors bajo licencia MIT.

Su relevancia es acotada y específica: se enmarca en la investigación sobre reconocimiento de escritura manuscrita histórica, concretamente sobre el corpus Pinkas (documentos manuscritos hebreos históricos recopilados por Rabaev, Kurar Barakat y El-Sana, publicados en Zenodo en 2019 con licencia CC-BY-4.0). No es un modelo de lenguaje general ni un asistente conversacional, sino un componente especializado de transcripción de líneas de texto manuscrito. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB, lo que sugiere que los pesos pueden no estar materializados o que el artefacto es de tamaño muy reducido.

La model card reporta un rendimiento en el conjunto de desarrollo de 3 páginas (108 líneas, con contraste estirado y decodificación greedy) de CER 0.1293 y WER 0.4290. Se desconoce el pipeline declarado y los idiomas soportados no están especificados en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus Pinkas es de manuscritos hebreos historicos) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN (convolutional recurrent neural network) con salida CTC para transcripcion de lineas de imagen a secuencia de caracteres. Se entrena desde cero (finetune from scratch segun la model card) sobre 374 lineas reales del dataset Pinkas, distribuidas en 12 paginas adaptadas. El entrenamiento incorpora aumento de datos en tiempo de ejecucion mediante el script `exp42_pinkas/pinkas_augment.py`, con una variante A1 de rotacion (rotation fold 1). Las paginas de validacion retenidas (held-out) son: Page 130_2, Page 115_1, Page 121_2, Page 130_1, Page 107_1 y Page 122_1.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset mas alla de las 374 lineas, ni si se aplicaron tecnicas de RLHF, DPO u otras optimizaciones posteriores. Tampoco se detalla la profundidad de la parte convolucional, el tipo de capa recurrente (LSTM/GRU), el numero de capas ni el vocabulario de salida. La semilla de la ejecucion es 44.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea de imagen (HTR/OCR offline) mediante decodificacion CTC.
- Transcripcion de lineas de manuscritos historicos del corpus Pinkas.
- No dispone de generacion de texto libre, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el dominio de entrenamiento es el corpus Pinkas (manuscritos hebreos historicos).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del reconocimiento de imagen de texto.

## Casos de uso

- Digitalizacion de manuscritos historicos: el modelo transcribe lineas de imagenes de documentos del corpus Pinkas, adecuado para proyectos de preservacion documental que trabajen con ese dominio concreto.
- Investigacion en HTR: sirve como linea base reproducible (semilla 44, configuracion documentada) para comparar tecnicas de aumento de datos en reconocimiento de escritura manuscrita historica.
- Pipeline de transcripcion asistida: integrado como componente de reconocimiento de lineas dentro de un sistema mayor que segmenta paginas en lineas y luego aplica este CRNN para obtener la secuencia de caracteres.
- Evaluacion de aumento de datos: la model card documenta la variante de rotacion A1, lo que permite estudiar el impacto del aumento en el CER/WER sobre paginas retenidas.
- Prototipado academico: por su tamano reducido (5,3 M de parametros), es viable para experimentacion en entornos con recursos limitados y para reproducir resultados sobre el split de desarrollo indicado.
- Analisis de errores en transcripcion historica: el repositorio incluye `dev_predictions.tsv`, lo que facilita el estudio cualitativo de fallos de reconocimiento sobre las 108 lineas de desarrollo.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0.1293 |
| WER (dev) | 0.4290 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo cual es esperable dado que se trata de un modelo de reconocimiento de escritura y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 5,3 M de parametros, los pesos en precision completa ocupan del orden de 21 MB (5.329.926 x 4 bytes), por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutar el modelo sin problemas.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1060 en adelante, RTX 20/30/40, etc.).
- Opciones de despliegue: no se especifican en la informacion disponible; al ser un CRNN con pesos safetensors, requeriria un runtime compatible con la arquitectura concreta (por ejemplo, PyTorch), no siendo directamente desplegable en vLLM, llama.cpp u Ollama, que estan orientados a modelos transformer de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables de HTR sobre el corpus Pinkas (parametros, contexto, rendimiento, licencia y disponibilidad). Por tanto, la comparativa se indica como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-f1k12p-seed44 | 5.329.926 | no aplica | CER 0.1293 / WER 0.4290 (dev) | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: entrenado sobre 374 lineas de 12 paginas del corpus Pinkas; probablemente no generaliza fuera de ese estilo de escritura ni de ese tipo de documento.
- Conjunto de evaluacion pequeno (3 paginas, 108 lineas), por lo que las metricas CER/WER tienen alta varianza y no deben interpretarse como rendimiento robusto en produccion.
- El WER de 0.4290 indica una tasa de error por palabra elevada; el modelo comete errores frecuentes a nivel de palabra aunque el CER sea moderado.
- Riesgo de alucinacion en el sentido de transcripciones incorrectas: la decodificacion CTC puede producir secuencias plausibles pero erroneas, sin mecanismo de confianza calibrado documentado.
- Idiomas soportados no declarados en los metadatos; el corpus de entrenamiento es de manuscritos hebreos historicos, lo que limita su uso a ese ambito.
- Licencia MIT permite uso comercial, pero el dataset Pinkas subyacente es CC-BY-4.0, por lo que deben respetarse las condiciones de atribucion del corpus original.
- No se documentan sesgos especificos, pero al entrenarse sobre un corpus historico limitado puede heredar sesgos de estilo y de las condiciones de digitalizacion del dataset.
- El repositorio muestra 0 descargas y tamano de 0.0 GB; conviene verificar la integridad y disponibilidad real de los pesos antes de usarlo en produccion.
- No es un modelo de lenguaje: no debe emplearse para generacion de texto, razonamiento ni tareas conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-f1k12p-seed44
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana, CC-BY-4.0): no se proporciona URL directa en la informacion disponible; referencia citada en la model card como *The Pinkas Dataset*, Zenodo 2019.
- Script de aumento de datos `exp42_pinkas/pinkas_augment.py`: referenciado en la model card, sin URL publica en la informacion disponible.
- Resultados y predicciones: `results.json` y `dev_predictions.tsv` incluidos en el repositorio de Hugging Face.
