# HexaAiCompany/Hexa-1-VL-3B-Arabic

## Resumen

Hexa-1-VL-3B-Arabic es un ajuste fino experimental del modelo multimodal Qwen2.5-VL-3B-Instruct, desarrollado por HexaAiCompany, orientado a tareas de vision artificial en arabe: descripcion de imagenes, respuesta a preguntas sobre imagenes y OCR de texto arabe. El problema que aborda es la baja calidad del modelo base en arabe: segun la propia model card, Qwen2.5-VL-3B-Instruct obtiene una tasa de error de caracteres (CER) del 137,2 % en OCR arabe, frente al 27,7 % del modelo ajustado.

Se trata de un modelo de 3B de parametros (tamano esperado por el nombre, no verificado en la informacion disponible) basado en la arquitectura Qwen2.5-VL, con fine-tuning mediante LoRA sobre el modelo base. Es relevante ahora porque la mayoria de los modelos de vision-lenguaje de 3B ofrecen un soporte muy deficiente de arabe, y este ajuste reduce drasticamente el error en lectura de lineas de texto arabe, lo que lo hace candidato para pipelines de digitalizacion documental en esa lengua.

La model card advierte de que las imagenes de evaluacion pertenecen a los mismos datasets que el entrenamiento, por lo que parte de la mejora es esperada, y de que las metricas publicadas (CER y chrF) no miden la correccion factual de las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformador multimodal vision-lenguaje) |
| Parametros totales | 3B (segun nombre del modelo; no verificado en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Arabe (ar) |
| Licencia | other (qwen-research, segun LICENSE del repositorio) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5-VL de Qwen/Qwen2.5-VL-3B-Instruct, un modelo multimodal image-text-to-text, y se ha ajustado mediante LoRA (tag lora) para especializarlo en arabe. No se dispone en la informacion proporcionada de detalles sobre el mecanismo de fusion visual, el numero de capas o la configuracion de atencion.

El entrenamiento combina dos datasets: toloka/JEEM, con descripciones y preguntas en arabe, incluidas cuatro variantes dialectales, y gagan3012/NewArOCRDatasetv3, orientado a OCR arabe. La model card no indica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF, DPO u otra fase de alineamiento posterior. La innovacion principal es precisamente el ajuste especifico de un modelo multimodal pequeno para la lectura de lineas de texto arabe y la generacion de descripciones y respuestas en arabe, areas donde el modelo base fallaba con frecuencia y ocasionalmente mezclaba caracteres chinos en las salidas (visible en los ejemplos de la model card).

## Capacidades

- Generacion de descripciones de imagenes en arabe.
- Respuesta a preguntas visuales (VQA) sobre imagenes en arabe, incluidas preguntas de tipo si/no y comparativas.
- OCR de lineas de texto arabe, con mejora notable respecto al modelo base.
- Capacidad conversacional (tag conversational).
- Soporte de los formatos de transformers y TGI (text-generation-inference) y compatibilidad con endpoints.
- Capacidad multilingue limitada: la model card declara solo arabe, aunque por su base Qwen2.5-VL el modelo puede conservar capacidades linguisticas del base no documentadas por el autor.
- No se documentan en la informacion disponible capacidades de tool calling, agents, razonamiento multi-paso, vision de video, audio o modo de pensamiento.

## Casos de uso

- Digitalizacion de documentos arabes: el modelo puede transcribir lineas de texto impresas en imagenes con una CER del 27,7 % en la evaluacion publicada, lo que lo hace util como primer paso de un pipeline de OCR sobre documentos historicos o administrativos en arabe, prestando atencion a la revision humana.
- Atencion al cliente en arabe con soporte visual: permite que un usuario envie una captura de pantalla o foto de un producto y reciba una descripcion o respuesta en arabe, aprovechando su capacidad VQA en esa lengua.
- Accesibilidad para usuarios araboparlantes: generacion automatica de descripciones en arabe de imagenes para lectores de pantalla o sistemas de accesibilidad, con un chrF de 25,6 frente a 19,1 del base en la evaluacion publicada.
- Moderacion y catalogacion de contenido visual: clasificacion y descripcion en arabe de imagenes de inventario o redes sociales mediante preguntas estructuradas (por ejemplo, "que edificio aparece" o "el texto esta en arabe").
- Extraccion de texto de anuncios y carteles: transcripcion de letreros, cartelerias y paneles en arabe, tarea en la que el modelo base tendia a alucinar texto en otros alfabetos.
- Investigacion en dialectos arabes: el dataset JEEM incluye cuatro variantes dialectales, por lo que el modelo puede utilizarse para generar respuestas en arabe dialectal en estudios de NLP o prototipos de asistentes regionales.
- Procesamiento de imagenes de entornos urbanos y turisticos: descripcion de escenas (por ejemplo, paisajes de ciudades arabes) para aplicaciones de guias o turismo, con la caveat de que las descripciones pueden contener alucinaciones.

## Benchmarks y rendimiento

Resultados publicados en la model card (imagenes no usadas en entrenamiento, aunque procedentes de los mismos datasets):

| Metrica | Qwen2.5-VL-3B-Instruct | Hexa-1-VL-3B-Arabic |
|---|---|---|
| OCR arabe, tasa de error de caracteres, CER (100 lineas, menor es mejor) | 137,2 % | 27,7 % |
| Descripciones y respuestas, chrF (80 ejemplos, mayor es mejor) | 19,1 | 25,6 |

La model card aclara que las imagenes de test provienen de los mismos datasets que el entrenamiento, por lo que parte de la mejora es esperada, y que chrF compara formulacion con una referencia humana y no mide si la respuesta es correcta. No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 7,5 GB (pesos en safetensors).
- GPU recomendadas: no disponible. Por tamano nominal de 3B parametros, cabria esperar ejecucion en GPU de consumo (por ejemplo, RTX 3090/4090 con cuantizacion en BF16/FP16 o inferior), pero no esta confirmado en la informacion disponible.
- Cabida en consumer GPU: no confirmado; no disponible.
- Opciones de despliegue: transformers (libreria declarada) y text-generation-inference (TGI), con compatibilidad de endpoints; no se documentan otros backends (llama.cpp, Ollama, vLLM) en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento arabe (dato publicado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hexa-1-VL-3B-Arabic | 3B (segun nombre) | no disponible | CER 27,7 %; chrF 25,6 | qwen-research | Hugging Face |
| Qwen2.5-VL-3B-Instruct | 3B | no disponible | CER 137,2 %; chrF 19,1 | Qwen (según licencia del base) | Hugging Face |
| Otros modelos de OCR/VQA en arabe | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de otros modelos comparables especializados en arabe para establecer una comparativa mas amplia.

## Limitaciones y advertencias

- La evaluacion se realizo sobre imagenes procedentes de los mismos datasets de entrenamiento, lo que sobreestima la mejora real frente a datos externos.
- chrF no mide correccion factual: las descripciones generadas pueden contener errores o alucinaciones, como se observa en los ejemplos de la model card (por ejemplo, confusiones de lugares o personas).
- El modelo base llega a mezclar caracteres chinos y otros alfabetos en las salidas; el ajuste lo mitiga en parte, pero no hay garantia de que desaparezca.
- El reconocimiento OCR comete errores de caracteres y palabras, especialmente en texto con poco contraste o destellos; la CER publicada del 27,7 % implica casi un tercio de caracteres erroneos en promedio en la evaluacion.
- El soporte linguistico declarado es exclusivamente arabe; no se garantiza calidad en otros idiomas.
- La licencia es `other` con nombre `qwen-research`, lo que implica restricciones de uso comercial segun la licencia Qwen; hay que revisar el archivo LICENSE antes de usarlo en produccion.
- Es un ajuste experimental, sin descargas ni likes registrados en el momento de la ficha, y sin documentacion de alineamiento (RLHF/DPO) que reduzca sesgos o comportamientos indeseados.
- No se documentan longitudes de contexto, cuantizaciones probadas ni requisitos de hardware; cualquier despliegue requiere validacion propia.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/HexaAiCompany/Hexa-1-VL-3B-Arabic
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Dataset toloka/JEEM: https://huggingface.co/datasets/toloka/JEEM
- Dataset gagan3012/NewArOCRDatasetv3: https://huggingface.co/datasets/gagan3012/NewArOCRDatasetv3
- Licencia (archivo en el repositorio): https://huggingface.co/HexaAiCompany/Hexa-1-VL-3B-Arabic/blob/main/LICENSE
