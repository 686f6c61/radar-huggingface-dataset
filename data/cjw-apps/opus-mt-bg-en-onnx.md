# cjw-apps/opus-mt-bg-en-onnx

## Resumen

opus-mt-bg-en-onnx es una exportación al formato ONNX del modelo de traducción automática Helsinki-NLP/opus-mt-bg-en, desarrollado originalmente por el grupo de investigación en tecnología del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce texto del búlgaro al inglés y se distribuye aquí empaquetado para su uso con transformers.js, lo que permite ejecutar la traducción de forma local y sin conexión en entornos JavaScript y Node.js.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de una conversión de formato realizada por el desarrollador cjw-apps para integrar la traducción offline en su aplicación TTS Voice Studio (Windows). Los pesos son los originales de OPUS-MT, exportados con Hugging Face Optimum en precisión completa y sin cuantizar, con los ficheros de tokenizador y configuración copiados sin cambios.

Al estar basado en la arquitectura Marian, es un modelo encoder-decoder de tamaño compacto (el repositorio ocupa aproximadamente 0,4 GB), pensado para traducción de frases y párrafos con una ventana de contexto limitada. Es una opción práctica para pipelines de traducción ligeros en el navegador o en aplicaciones de escritorio, no para tareas de razonamiento o generación abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportacion en precision completa, sin cuantizar) |
| Idiomas soportados | bulgaro a ingles |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder_model.onnx, decoder_model_merged.onnx con past key values) |

## Arquitectura y entrenamiento

El modelo subyacente es un Marian, la arquitectura de traducción neuronal desarrollada por el grupo de Helsinki, que sigue el esquema transformer encoder-decoder con atención multi-cabeza estándar. El decoder se exporta en su variante merged con past key values, lo que permite decodificación autoregresiva eficiente reutilizando el estado de atención de pasos anteriores. La exportación se realizó con Hugging Face Optimum usando la tarea text2text-generation-with-past y ONNX IR 9.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus ni si hubo etapas de ajuste fino con RLHF o DPO. El autor de la exportación indica que verificó el resultado contra el modelo original en PyTorch, comprobando que produce los mismos token ids y las mismas traducciones greedy en frases de prueba, lo que confirma la fidelidad de la conversión. No se documentan innovaciones técnicas adicionales más allá de la propia exportación a ONNX.

## Capacidades

- Traducción de texto del búlgaro al inglés, en modo texto a texto.
- Generación determinista mediante decodificación greedy verificada contra el modelo original.
- Ejecución local y offline gracias al formato ONNX y a la integración con transformers.js.
- Compatibilidad con entornos JavaScript y Node.js a través de la librería transformers.js.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al par búlgaro-inglés.

## Casos de uso

- Traducción offline en aplicaciones de escritorio: integración directa en TTS Voice Studio para traducir texto búlgaro antes de la síntesis de voz, sin depender de servicios en la nube.
- Traducción en el navegador: al ser un modelo ONNX compatible con transformers.js, puede ejecutarse en el cliente para traducir contenido sin enviar datos a un servidor, lo que reduce la latencia y protege la privacidad.
- Procesamiento por lotes de documentos búlgaros: conversión de corpus, subtítulos o documentación al inglés en pipelines locales con Node.js.
- Preprocesamiento en sistemas de voz: traducción previa de entradas búlgaras para alimentar motores TTS o asistentes que operan en inglés.
- Prototipado rápido de funcionalidades de traducción: el tamaño reducido del repositorio (0,4 GB) y la ausencia de cuantización facilitan la validación de la calidad antes de adoptar soluciones mayores.
- Aplicaciones de escritorio sin conectividad: escenarios con requisitos de funcionamiento en redes aisladas o entornos sin acceso a internet, donde un modelo local de traducción es imprescindible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del repositorio (0,4 GB) y la exportación en precisión completa, se espera un consumo moderado, apto para equipos de gama media.
- GPU recomendadas: no disponible; al ser un modelo compacto, debería funcionar en GPU de consumo convencionales, aunque el autor no especifica modelos concretos.
- Compatibilidad con GPU de consumo: probable por el tamaño del modelo, sin datos oficiales que lo confirmen.
- Opciones de despliegue: transformers.js (uso previsto por el autor) y entornos compatibles con ONNX Runtime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cjw-apps/opus-mt-bg-en-onnx | no disponible | no disponible | bg-en | CC BY 4.0 | ONNX |
| Helsinki-NLP/opus-mt-bg-en | no disponible | no disponible | bg-en | CC BY 4.0 | PyTorch (safetensors/bin) |
| Otros modelos OPUS-MT por par de idiomas | variable | no disponible | pares específicos | CC BY 4.0 | variable |

La comparación más directa es con el modelo original Helsinki-NLP/opus-mt-bg-en, del que esta exportación conserva los pesos y la licencia; la diferencia es únicamente el formato (ONNX frente a PyTorch) y el ecosistema de ejecución (transformers.js frente a transformers). No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Modelo especializado en un único par de idiomas (búlgaro-inglés); no sirve para otras combinaciones ni para generación abierta.
- No se documentan sesgos específicos, pero al ser un modelo de traducción entrenado con corpus OPUS puede heredar sesgos presentes en los datos originales.
- Riesgo de alucinación y de errores de traducción en frases ambiguas, terminología especializada o texto con formato complejo; el autor solo verifica fidelidad en frases de prueba.
- Ventana de contexto no documentada; probablemente limitada, adecuada para frases y párrafos pero no para documentos extensos.
- Licencia CC BY 4.0: permite uso comercial con atribución al grupo OPUS-MT de la Universidad de Helsinki.
- Exportación sin cuantizar: mayor precisión pero mayor tamaño y consumo que una versión cuantizada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; proyecto de nicho mantenido por un único desarrollador, sin garantías de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cjw-apps/opus-mt-bg-en-onnx
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-bg-en
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Publicación OPUS-MT (EAMT 2020): Proceedings of the 22nd Annual Conference of the European Association for Machine Translation, Lisboa, Portugal (Tiedemann y Thottingal)
