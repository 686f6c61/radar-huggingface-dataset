# cjw-apps/opus-mt-tc-big-en-lv-onnx

## Resumen

`opus-mt-tc-big-en-lv-onnx` es una exportación a formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-tc-big-en-lv`, desarrollado originalmente por el grupo de investigación en tecnología del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce texto del inglés al letón y forma parte de la familia de modelos Marian de traducción neuronal de OPUS, en su variante "big" (mayor tamaño que la versión estándar). La exportación la firma el usuario `cjw-apps`, que la preparó para el motor de traducción offline de su aplicación TTS Voice Studio en Windows.

La relevancia de esta ficha radica en que el artefacto publicado no es un modelo nuevo, sino una conversión de formato: los pesos son idénticos a los del modelo original y solo cambia el contenedor (de PyTorch a ONNX), lo que permite ejecutar la traducción con el runtime de ONNX y con transformers.js, sin dependencia de PyTorch. Se distribuye en precisión completa (sin cuantizar), con encoder y decoder fusionado con past key values, lo que lo hace adecuado para inferencia incremental en entornos de escritorio.

Al tratarse de un modelo de traducción dedicado y no de un LLM generativo, sus capacidades se limitan a la traducción unidireccional inglés-letón; no soporta conversación, tool calling ni razonamiento multietapa. La licencia es CC BY 4.0, lo que permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT, familia OPUS-MT "big") |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en esta exportacion (pesos en precision completa, sin cuantizar) |
| Idiomas soportados | ingles (origen) y leton (destino) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model_merged.onnx`), tokenizer y config copiados del original |

## Arquitectura y entrenamiento

La arquitectura es MarianMT, un transformer encoder-decoder con atención estándar, en la variante "big" del proyecto OPUS-MT, que emplea un modelo de mayor capacidad que las variantes base de la familia. El modelo original fue entrenado por el grupo de la Universidad de Helsinki sobre datos paralelos del corpus OPUS, siguiendo la metodología descrita en Tiedemann y Thottingal (EAMT 2020). No se dispone en la información proporcionada del número exacto de parámetros, de tokens de entrenamiento ni de la composición detallada del dataset.

La innovación de esta publicación concreta es puramente de ingeniería de despliegue: la exportación se realizó con Hugging Face Optimum bajo la tarea `text2text-generation-with-past`, con ONNX IR 9, generando un encoder independiente y un decoder fusionado que conserva los past key values para decodificación autorregresiva eficiente. El autor verificó la equivalencia funcional frente al modelo PyTorch original, comprobando que produce los mismos token ids y las mismas traducciones greedy en frases de prueba. No se aplicó cuantización.

## Capacidades

- Traducción de texto unidireccional del inglés al letón.
- Generación de texto secuencial con decodificación greedy (verificada por el autor) y, presumiblemente, beam search estándar de Marian.
- Ejecución offline mediante runtime ONNX y transformers.js, sin necesidad de PyTorch.
- Soporte de decodificación incremental gracias a los past key values del decoder fusionado.
- No soporta tool calling ni function calling.
- No soporta razonamiento multietapa ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada estrictamente al par inglés-letón.

## Casos de uso

- Traducción integrada en aplicaciones de escritorio: el formato ONNX permite embeber el modelo en una app Windows (como TTS Voice Studio) y traducir sin conexión, sin depender de servicios en la nube ni de PyTorch.
- Localización de contenido al letón: traducción de documentación, interfaces o textos de marketing del inglés al letón en pipelines por lotes, usando el runtime ONNX para procesar grandes volúmenes.
- Subtitulado y doblaje: combinado con un motor TTS, el modelo permite generar pistas de audio en letón a partir de guiones en inglés, que es precisamente el escenario para el que se exportó.
- Traducción en el navegador: gracias a transformers.js, puede ejecutarse en cliente web (WebAssembly/WebGPU) para traducir formularios o contenido sin enviar datos a un servidor.
- Preprocesado en pipelines de NLP: traducir corpus ingleses al letón antes de tareas posteriores de análisis, clasificación o indexación de búsqueda.
- Prototipado de sistemas de traducción de bajo coste: al ser un modelo pequeño y con licencia permisiva, sirve para validar arquitecturas de traducción antes de invertir en modelos mayores.
- Investigación en traducción automática: como baseline reproducible en formato ONNX para comparar con otros sistemas en el par inglés-letón.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 1,2 GB en precisión completa, por lo que la inferencia requiere del orden de 1 a 2 GB de memoria en función del runtime y del tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; una RTX 3060 o superior es más que suficiente. Para CPU, el modelo es viable en equipos de escritorio modernos.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo actual e incluso en iGPU y en CPU.
- Opciones de despliegue: ONNX Runtime (Python/C++/C#), transformers.js (navegador y Node), y cualquier runtime compatible con ONNX. No se distribuye en GGUF ni en formato nativo de vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de traducción pequeño y en precisión completa, la latencia por frase será baja en GPU y moderada en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cjw-apps/opus-mt-tc-big-en-lv-onnx | no disponible (variante big) | no disponible | en-lv | CC BY 4.0 | ONNX |
| Helsinki-NLP/opus-mt-tc-big-en-lv | no disponible (variante big) | no disponible | en-lv | CC BY 4.0 | PyTorch (safetensors/bin) |
| Helsinki-NLP/opus-mt-en-lv | no disponible (variante base) | no disponible | en-lv | CC BY 4.0 | PyTorch |

La comparación directa se establece con el modelo original del que deriva: mismos pesos y licencia, pero distinto formato de distribución. Frente a la variante base `opus-mt-en-lv`, la versión "big" ofrece mayor capacidad a costa de un tamaño y unos requisitos de memoria superiores. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Traducción unidireccional: solo inglés a letón; no traduce en sentido inverso ni a otros idiomas.
- Riesgo de alucinación y errores de traducción inherentes a los modelos Marian, especialmente en frases largas, terminología especializada o dominios fuera del corpus OPUS.
- Sesgos potenciales heredados de los datos de entrenamiento del corpus OPUS (predominio de ciertos dominios como textos religiosos, legislativos o técnicos).
- Longitud de contexto no documentada en esta ficha; las frases muy largas pueden truncarse o degradar la calidad.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribución al grupo OPUS-MT de la Universidad de Helsinki.
- El artefacto no está cuantizado, por lo que el tamaño en disco (1,2 GB) es mayor que el de una versión cuantizada; para despliegues con restricciones de memoria convendría generar una versión INT8.
- Al ser una exportación de un tercero, no cuenta con el respaldo oficial del grupo OPUS; la verificación de equivalencia la realizó el autor de la exportación.
- No apta para tareas generativas generales: no es un LLM y no debe usarse para conversación, código o razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cjw-apps/opus-mt-tc-big-en-lv-onnx
- Modelo base original: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-lv
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/OPUS-MT
- Corpus OPUS: https://opus.nlpl.eu/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Hugging Face Optimum (herramienta de exportación): https://huggingface.co/docs/optimum
- transformers.js: https://huggingface.co/docs/transformers.js
