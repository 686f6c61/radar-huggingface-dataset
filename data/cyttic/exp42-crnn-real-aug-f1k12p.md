# cyttic/exp42-crnn-real-aug-f1k12p

## Resumen

exp42-crnn-real-aug-f1k12p es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el autor cyttic en el marco de un proyecto piloto denominado exp42. El modelo se ha entrenado desde cero (finetune from scratch) sobre 374 líneas reales del corpus Pinkas, un conjunto de documentos históricos manuscritos en hebreo, con el objetivo de leer texto manuscrito en imágenes de página completa.

El modelo es un experimento de investigación de escala reducida: cuenta con 5.329.926 parámetros y está publicado bajo licencia MIT. Su relevancia radica en que aborda la transcripción de manuscritos históricos, un dominio donde los modelos OCR genéricos rinden mal, y en que documenta de forma transparente sus métricas de validación (CER 0.1418, WER 0.4661 sobre 108 líneas de tres páginas de desarrollo).

No se dispone de información sobre arquitectura detallada más allá de la descripción CRNN+CTC, ni sobre longitud de contexto, idiomas soportados o cuantizaciones disponibles. El repositorio ocupa 0.0 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento es manuscrito hebreo del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con salida CTC, un esquema clasico para reconocimiento de texto en imagen: una pila convolucional extrae caracteristicas visuales de la linea de texto, una capa recurrente modela la secuencia y la cabeza CTC permite alinear secuencias de longitud variable sin segmentacion previa a nivel de caracter. El autor lo describe como "crnn CTC reader" entrenado desde cero (finetune from scratch) con semilla 42.

El entrenamiento se realizo sobre 374 lineas reales del corpus Pinkas, distribuidas en 12 paginas adaptadas. Se aplico aumento de datos en tiempo de entrenamiento mediante el modulo `exp42_pinkas/pinkas_augment.py`, con una rotacion A1 en el pliegue 1. Las paginas retenidas para evaluacion fueron pinkas:Page 130_2, pinkas:Page 115_1, pinkas:Page 121_2, pinkas:Page 130_1, pinkas:Page 107_1 y pinkas:Page 122_1. El conjunto de desarrollo consta de 3 paginas y 108 lineas, evaluadas con contraste estirado y decodificacion greedy. No se documentan numero de tokens, composicion completa del dataset ni tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de linea o pagina, orientado al corpus historico Pinkas.
- Transcripcion de escritura hebrea manuscrita historica (el corpus de entrenamiento pertenece a ese dominio).
- Decodificacion CTC greedy sobre secuencias de longitud variable.
- Aumento de datos integrado en el pipeline de entrenamiento (rotacion A1).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del dominio de entrenamiento.
- No se documenta modo thinking, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Transcripcion de manuscritos historicos hebreos: el modelo esta entrenado especificamente sobre lineas del corpus Pinkas, por lo que puede emplearse para digitalizar paginas de ese corpus y facilitar su consulta textual.
- Investigacion en OCR historico: sirve como linea base reproducible (semilla 42, configuracion documentada) para comparar tecnicas de aumento de datos y arquitecturas CRNN en dominios de bajo recurso.
- Prototipado de pipelines de digitalizacion de archivos: al ser un modelo pequeno (5,3 M de parametros) y con licencia MIT, puede integrarse en flujos de preprocesado de imagenes y decodificacion CTC para experimentar con nuevas fuentes documentales.
- Generacion de transcripciones auxiliares para revision humana: con un CER de 0,1418 en desarrollo, puede usarse como primer paso de transcripcion que un revisor humano corrige, reduciendo el esfuerzo manual.
- Evaluacion de robustez frente a rotaciones: el aumento A1 documentado permite estudiar como afecta la orientacion del texto a la calidad de la transcripcion en documentos escaneados.
- Docencia y experimentacion con CTC: el modelo y sus artefactos (results.json, dev_predictions.tsv, train log) permiten reproducir el entrenamiento y analizar la alineacion CTC en un caso real.

## Benchmarks y rendimiento

| Metrica | Conjunto | Valor |
|---|---|---|
| CER | Dev (3 paginas, 108 lineas, contraste estirado, greedy) | 0.1418 |
| WER | Dev (3 paginas, 108 lineas, contraste estirado, greedy) | 0.4661 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo es un OCR especializado y no un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 5,3 M de parametros el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer, aunque no se documentan requisitos oficiales.
- GPU recomendadas: no disponible; por tamano, cualquier GPU con al menos unos pocos GB de VRAM es suficiente.
- Cabe en GPU consumer: si, por el reducido numero de parametros.
- Opciones de despliegue: no disponible; al ser un CRNN con pesos safetensors, requeriria un runtime compatible con la arquitectura definida por el autor (no se documenta integracion con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (OCR historico CRNN+CTC sobre el corpus Pinkas) en la informacion disponible.

## Limitaciones y advertencias

- Entrenado sobre un corpus muy reducido (374 lineas reales de 12 paginas), lo que limita su generalizacion fuera del dominio Pinkas.
- El WER en desarrollo es alto (0,4661), lo que indica errores frecuentes a nivel de palabra; el CER (0,1418) es mas moderado pero no despreciable.
- La evaluacion se realizo con contraste estirado y decodificacion greedy, condiciones que pueden no reproducirse en produccion.
- No se documentan sesgos conocidos, pero el dominio historico y la escritura manuscrita hebrea pueden introducir sesgos de estilo y caligrafia.
- Riesgo de alucinacion: en OCR, el modelo puede producir caracteres o palabras plausibles pero incorrectos, especialmente en lineas degradadas.
- Restricciones de licencia: MIT permite uso comercial, pero el corpus Pinkas subyacente se distribuye bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que debe respetarse la atribucion correspondiente.
- No se documentan limitaciones de contexto ni de idioma mas alla de las derivadas del corpus de entrenamiento.
- El repositorio no registra descargas ni likes, y no se documenta un pipeline de inferencia estandar, lo que puede complicar su adopcion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-f1k12p
- Dataset Pinkas (referencia citada en la model card): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la busqueda web disponible.
