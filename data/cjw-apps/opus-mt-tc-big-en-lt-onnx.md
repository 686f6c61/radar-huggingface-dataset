# cjw-apps/opus-mt-tc-big-en-lt-onnx

## Resumen

`opus-mt-tc-big-en-lt-onnx` es la exportación a formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-tc-big-en-lt`, desarrollado originalmente por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce texto del inglés al lituano y forma parte de la familia de modelos Marian entrenados sobre corpus paralelos del proyecto OPUS. Esta versión concreta ha sido exportada por el usuario cjw-apps para su uso en la aplicación de escritorio TTS Voice Studio (Windows), con el objetivo de ofrecer traducción totalmente offline en un entorno de escritorio.

La exportación conserva los pesos originales sin cuantizar y modifica únicamente el formato de los ficheros, generando un encoder y un decoder merged con past key values en precisión completa, exportados mediante Hugging Face Optimum. El modelo se distribuye bajo licencia CC BY 4.0, la misma del modelo base, y está pensado para su consumo desde la librería transformers.js, lo que permite ejecutar la traducción directamente en el navegador o en entornos JavaScript sin depender de Python.

Se trata de un modelo especializado y de nicho: un único par de idiomas (inglés-lituano), sin capacidades generales de razonamiento ni generación libre, y con un ecosistema de uso limitado a pipelines de traducción. Su relevancia radica en que demuestra el patrón de despliegue de modelos OPUS-MT en ONNX para aplicaciones de escritorio y web, y en que proporciona una alternativa offline a los servicios de traducción en la nube para ese par de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la exportacion es en precision completa, sin cuantizar) |
| Idiomas soportados | ingles y lituano (par en-lt) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model_merged.onnx`), tokenizer y config en formato original |

## Arquitectura y entrenamiento

El modelo base es un Marian, una arquitectura transformer encoder-decoder diseñada específicamente para traducción automática neuronal. La exportación ONNX mantiene la estructura original: un encoder que procesa la secuencia fuente y un decoder merged que incorpora los past key values para decodificación autorregresiva eficiente. La exportación se realizó con Hugging Face Optimum bajo la tarea `text2text-generation-with-past`, con ONNX IR versión 9, y el autor verificó que los ids de tokens y las traducciones greedy coinciden con el modelo PyTorch original en frases de prueba.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; estos datos corresponden al modelo base y no se detallan en la model card de esta exportación. El proyecto OPUS-MT entrena sus modelos sobre corpus paralelos agregados del proyecto OPUS, y la variante `tc-big` corresponde a la versión de mayor tamaño de la familia para ese par de idiomas, aunque no se especifican los parámetros concretos en la información disponible.

## Capacidades

- Traducción automática de texto del inglés al lituano.
- Generación de texto condicionada a la tarea de traducción (text2text-generation).
- Ejecución offline en entornos de escritorio y navegador mediante transformers.js y ONNX Runtime.
- Decodificación autorregresiva con past key values, lo que permite generar traducciones token a token de forma eficiente.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües limitadas estrictamente al par inglés-lituano.

## Casos de uso

- Traducción offline en aplicaciones de escritorio: integración en herramientas como TTS Voice Studio para traducir contenido del inglés al lituano sin conexión a internet, aprovechando el formato ONNX y la ausencia de dependencias de red.
- Traducción en el navegador con transformers.js: despliegue de un traductor inglés-lituano directamente en el cliente, sin enviar texto a servidores externos, lo que resulta adecuado para aplicaciones con requisitos de privacidad.
- Localización de documentación técnica: traducción por lotes de manuales y guías del inglés al lituano en pipelines automatizados, dado que el modelo es determinista en decodificación greedy y fácil de integrar en scripts.
- Preprocesamiento en pipelines multilingües: uso del modelo como etapa de traducción intermedia antes de otro procesamiento en lituano, por ejemplo en análisis de sentimiento o extracción de información sobre texto traducido.
- Herramientas de accesibilidad: traducción de contenido de interfaz o subtítulos del inglés al lituano en aplicaciones de escritorio que requieren funcionamiento sin red.
- Prototipado rápido de servicios de traducción: al ser un modelo pequeño y en formato ONNX, permite levantar un servicio de traducción en-lt con requisitos de infraestructura mínimos para pruebas o demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,2 GB en precisión completa, por lo que se estima un consumo de memoria en el rango de 1 a 2 GB en función del runtime y del tamaño de los lotes.
- GPU recomendadas: no se especifican; al ser un modelo de traducción de tamaño moderado, puede ejecutarse en GPU consumer como RTX 3060, RTX 4060 o superiores, así como en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2 GB de VRAM, aunque el dato exacto no está confirmado en la información disponible.
- Opciones de despliegue: transformers.js con ONNX Runtime (objetivo principal de esta exportación), ONNX Runtime nativo, y el modelo PyTorch original mediante transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cjw-apps/opus-mt-tc-big-en-lt-onnx | no disponible | no disponible | en-lt | CC BY 4.0 | ONNX |
| Helsinki-NLP/opus-mt-tc-big-en-lt | no disponible | no disponible | en-lt | CC BY 4.0 | PyTorch (safetensors/bin) |
| Helsinki-NLP/opus-mt-en-lt | no disponible | no disponible | en-lt | CC BY 4.0 | PyTorch |

La comparativa se limita a variantes del mismo proyecto OPUS-MT, ya que no se dispone de datos de rendimiento ni de parámetros para establecer comparaciones cuantitativas con alternativas de otros proveedores. La diferencia principal entre esta exportación y el modelo base es el formato (ONNX frente a PyTorch) y el ecosistema de consumo (transformers.js frente a transformers).

## Limitaciones y advertencias

- Modelo especializado en un único par de idiomas (inglés-lituano); no traduce otros pares ni realiza tareas generales de generación.
- No se dispone de información sobre sesgos específicos del modelo; como todo sistema de traducción neuronal, puede reflejar sesgos presentes en los corpus de entrenamiento.
- Riesgo de alucinación y de traducciones incorrectas en dominios especializados, terminología técnica o frases ambiguas.
- La longitud de contexto no está documentada en la información disponible, lo que dificulta planificar el truncamiento de textos largos.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero exige citar la autoría original (Universidad de Helsinki, proyecto OPUS-MT).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Al ser una exportación de un tercero, no existe garantía de mantenimiento ni de actualizaciones por parte del autor original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cjw-apps/opus-mt-tc-big-en-lt-onnx
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-lt
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/OPUS-MT
- Hugging Face Optimum: https://huggingface.co/docs/optimum
- transformers.js: https://github.com/huggingface/transformers.js
