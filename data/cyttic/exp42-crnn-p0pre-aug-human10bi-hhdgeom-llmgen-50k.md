# cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k

## Resumen

El modelo `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` es un lector de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenado desde cero por el autor `cyttic`. No se trata de un modelo de lenguaje generativo pese a la etiqueta "llmgen" en su nombre, sino de un reconocedor de texto manuscrito orientado a documentos históricos hebreos del corpus Pinkas. El modelo se ha entrenado sobre un conjunto sintético denominado `cyttic/heb-human10bi-hhdgeom-llmgen-50k` y cuenta con 5.329.926 parámetros totales, un tamaño muy reducido que lo sitúa en la categoría de modelos ligeros para tareas específicas de visión.

La relevancia de este modelo radica en su enfoque de dominio muy concreto: la transcripción de manuscritos históricos en hebreo, un problema con escasez de datos anotados y gran variabilidad caligráfica. El autor emplea aumentación de datos en tiempo de entrenamiento (mediante el módulo `pinkas_augment.py`) para mejorar la robustez frente a esa variabilidad. Los resultados publicados en la model card son, sin embargo, muy limitados: sobre 3 páginas de desarrollo (108 líneas) con contraste estirado y decodificación greedy, se reporta un CER de 0,6607 y un WER de 0,9937, lo que indica un rendimiento todavía muy alejado de un uso productivo.

Se trata de un experimento piloto (exp42, run `crnn_p0pre_aug`) con semilla 42, de licencia MIT y publicado en formato safetensors. No dispone de pipeline declarado en Hugging Face, no tiene descargas registradas y la información sobre idiomas no está disponible en los metadatos, aunque por el corpus de entrenamiento (Pinkas, hebreo histórico) cabe inferir que su ámbito es el hebreo manuscrito. Es, por tanto, un artefacto de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision OCR, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; corpus de entrenamiento en hebreo historico (Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clasico para reconocimiento de texto en imagen: una pila convolucional extrae rasgos visuales de la linea de texto y una capa recurrente modela la secuencia de caracteres, que se decodifica mediante CTC sin necesidad de alineamiento previo. El modelo se ha entrenado desde cero ("pretrain from scratch") con semilla 42 sobre el conjunto sintetico `cyttic/heb-human10bi-hhdgeom-llmgen-50k`, generado a partir de geometria de lineas base ("hhdgeom") y texto sintetico ("llmgen"). Se aplica aumentacion de datos en tiempo de entrenamiento mediante el modulo `pinkas_augment.py` del repositorio `exp42_pinkas`.

El corpus de referencia es el Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0), que recoge paginas de registros manuscritos hebreos historicos. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de refinamiento como RLHF o DPO (no aplicables en un modelo OCR). La innovacion tecnica destacable es el uso de datos sinteticos con aumentacion geometrica para compensar la escasez de anotaciones reales en este dominio.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas o paginas de documentos historicos hebreos.
- Decodificacion CTC greedy de secuencias de caracteres a partir de rasgos visuales.
- Entrenamiento orientado a documentos con contraste estirado (contrast-stretched), segun la evaluacion reportada.
- Aumentacion de datos integrada en el pipeline de entrenamiento para mejorar la robustez caligrafica.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales.
- Capacidades multilingues: no disponibles; el modelo esta especializado en hebreo manuscrito historico.

## Casos de uso

- Digitalizacion de archivos historicos hebreos: el modelo puede integrarse en un pipeline de transcripcion de paginas del corpus Pinkas, aunque su CER de 0,6607 exige revision humana posterior en cada linea transcrita.
- Investigacion en OCR de manuscritos: sirve como linea base reproducible (semilla 42, datos sinteticos publicos) para comparar futuras mejoras en reconocimiento de escritura hebrea historica.
- Generacion de datos sinteticos de entrenamiento: el pipeline asociado (`heb-human10bi-hhdgeom-llmgen-50k`) puede reutilizarse para producir corpus anotados de bajo coste en dominios con pocos datos reales.
- Prototipado de lectores CTC: al ser un modelo de 5,3 millones de parametros, permite experimentar con arquitecturas CRNN y decodificacion CTC en hardware modesto.
- Preprocesado de documentos para busqueda: las transcripciones, aun con alta tasa de error, pueden alimentar indices de recuperacion aproximada sobre colecciones historicas.
- Estudio de aumentacion de datos: el modulo `pinkas_augment.py` y la configuracion de entrenamiento permiten evaluar el impacto de la aumentacion geometrica en tareas de OCR con datos escasos.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los de desarrollo del propio autor:

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,6607 | 3 paginas de dev, 108 lineas, contraste estirado, greedy |
| WER | 0,9937 | 3 paginas de dev, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con otros sistemas OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamano de 5,3 millones de parametros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, A100, H100); el modelo no aprovechara la capacidad de GPU de gama alta.
- Cabe en GPU consumer: si, en practicamente todas las tarjetas actuales, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al ser un modelo CRNN y no un transformer de lenguaje, las herramientas habituales (vLLM, TGI, Ollama, llama.cpp) no son aplicables; el despliegue requeriria el codigo de inferencia del autor o una implementacion propia en PyTorch a partir de los pesos safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros sistemas OCR de manuscritos hebreos ni con modelos CRNN de referencia, y no se dispone de datos de rendimiento de alternativas en la misma informacion.

## Limitaciones y advertencias

- Rendimiento muy bajo en la evaluacion publicada: CER de 0,6607 y WER de 0,9937 sobre solo 3 paginas de desarrollo, insuficiente para uso productivo sin revision humana.
- Evaluacion extremadamente reducida (108 lineas), por lo que las metricas tienen alta varianza y no son representativas del rendimiento global.
- Riesgo elevado de errores de transcripcion y de alucinacion de caracteres, inherente a la decodificacion CTC con modelos poco entrenados.
- Ambito limitado al hebreo manuscrito historico; no se documenta soporte de otros idiomas ni de texto impreso.
- Dependencia de preprocesado especifico (contraste estirado) para reproducir los resultados reportados.
- Licencia MIT: permite uso comercial, pero el corpus Pinkas subyacente esta bajo CC-BY-4.0 y requiere atribucion.
- Sin pipeline declarado en Hugging Face ni documentacion de inferencia, lo que incrementa el coste de integracion.
- Sin descargas ni validacion por parte de la comunidad; se trata de un experimento piloto sin garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset sintetico de entrenamiento: https://huggingface.co/datasets/cyttic/heb-human10bi-hhdgeom-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/records/3235201
