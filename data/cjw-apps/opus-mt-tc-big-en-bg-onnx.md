# cjw-apps/opus-mt-tc-big-en-bg-onnx

## Resumen

opus-mt-tc-big-en-bg-onnx es una exportación a formato ONNX del modelo de traducción automática Helsinki-NLP/opus-mt-tc-big-en-bg, desarrollado originalmente por el grupo de investigación en tecnología del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce texto del inglés al búlgaro y está pensado para su uso con Transformers.js en aplicaciones de escritorio con inferencia totalmente offline. Esta exportación concreta la firma cjw-apps y se emplea en su aplicación TTS Voice Studio para Windows.

Se trata de un modelo basado en la arquitectura Marian (transformer encoder-decoder), la misma familia que el resto de modelos OPUS-MT. La exportación mantiene los pesos originales sin cuantizar y solo cambia el formato de los ficheros, de modo que el comportamiento es equivalente al del modelo PyTorch de referencia. El repositorio ocupa aproximadamente 1,2 GB e incluye el encoder y el decoder fusionado con gestión de past key values, exportados mediante Hugging Face Optimum.

Su relevancia es práctica: permite incorporar traducción inglés-búlgaro de calidad en entornos sin conexión, integrados en el navegador o en aplicaciones de escritorio mediante ONNX Runtime, sin depender de servicios en la nube. No obstante, se trata de una exportación de nicho, con cero descargas y cero likes en el momento de redactar esta ficha, y sin datos publicados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportacion en precision completa, sin cuantizar) |
| Idiomas soportados | ingles y bulgaro (direccion en a bg) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder_model.onnx y decoder_model_merged.onnx), ONNX IR 9 |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Marian, un transformer encoder-decoder orientado a traducción automática neuronal. La exportación incluye el encoder en un fichero ONNX y el decoder en un fichero fusionado con past key values, lo que permite decodificación autorregresiva eficiente con caché de claves y valores. La tarea declarada en la exportación es text2text-generation-with-past. Los ficheros de tokenizador y configuración se copian sin modificar del modelo original.

No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de ajuste como RLHF o DPO. El modelo pertenece a la familia tc-big de OPUS-MT, que en el proyecto original se asocia a variantes de mayor tamaño entrenadas sobre corpus de OPUS, pero esta ficha no puede confirmar cifras concretas. La exportación fue verificada contra el modelo PyTorch original: produce los mismos token ids y las mismas traducciones con decodificación greedy en frases de prueba.

## Capacidades

- Traducción de texto del inglés al búlgaro.
- Generación de texto condicionada (text2text-generation) con decodificación autorregresiva y caché de past key values.
- Inferencia offline mediante ONNX Runtime y Transformers.js, sin dependencia de red.
- Integración en aplicaciones de escritorio y entornos JavaScript/TypeScript.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada a un único par de idiomas (inglés-búlgaro).

## Casos de uso

- Traducción offline en aplicaciones de escritorio: el modelo se ejecuta con ONNX Runtime dentro de una app Windows, como en TTS Voice Studio, sin enviar texto a servidores externos, lo que resulta adecuado por privacidad y por funcionamiento sin conexión.
- Localización de interfaces y documentación: traducción por lotes de cadenas de texto de inglés a búlgaro en pipelines de build, aprovechando la ejecución local y la ausencia de coste por token.
- Subtitulado y transcripción: integración en flujos que generan texto en inglés y necesitan una versión en búlgaro, ya que el modelo acepta frases cortas de forma eficiente con decodificación greedy.
- Traducción dentro del navegador con Transformers.js: aplicaciones web que cargan el modelo ONNX y traducen contenido en el cliente, sin backend de traducción.
- Preprocesamiento de datos multilingües: generación de pares inglés-búlgaro para aumentar corpus de entrenamiento o evaluación en proyectos de PLN.
- Asistencia a la lectura: extensión o herramienta que traduzca al búlgaro artículos y correos en inglés de forma local, adecuada para usuarios que priorizan la confidencialidad del contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 1,2 GB en disco y la exportación es de precisión completa, por lo que la memoria necesaria para cargar los pesos será del orden de ese tamaño más el espacio de activaciones.
- GPU recomendadas: no disponibles en la información proporcionada; al ser un modelo Marian de tamaño moderado, es plausible su ejecución en GPU de consumo, pero no hay datos que lo confirmen.
- Cabe en GPU de consumo: no confirmado por el autor; el tamaño del repositorio (1,2 GB) sugiere que podría ejecutarse en GPU con 4-8 GB de VRAM, pero es una estimación no verificada.
- Opciones de despliegue: ONNX Runtime, Transformers.js; el modelo no se distribuye en formato GGUF ni está pensado para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cjw-apps/opus-mt-tc-big-en-bg-onnx | no disponible | no disponible | en-bg | CC BY 4.0 | ONNX |
| Helsinki-NLP/opus-mt-tc-big-en-bg | no disponible | no disponible | en-bg | CC BY 4.0 | PyTorch (safetensors/bin) |
| Helsinki-NLP/opus-mt-en-bg | no disponible | no disponible | en-bg | CC BY 4.0 | PyTorch |

La diferencia principal frente al modelo base es el formato: la versión ONNX permite inferencia en Transformers.js y ONNX Runtime, mientras que la versión PyTorch requiere el stack de Hugging Face Transformers. No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo traduce en la dirección inglés-búlgaro; no soporta el par inverso ni otros idiomas.
- No hay datos publicados de benchmarks ni de calidad de traducción en esta exportación.
- Al ser una exportación sin cuantizar, el consumo de memoria y disco es mayor que el de una versión cuantizada.
- Riesgo de alucinación y de traducciones inexactas inherente a los modelos de traducción neuronal, especialmente en frases largas, terminología especializada o texto con ruido.
- Posibles sesgos heredados del corpus de entrenamiento original de OPUS, no documentados en esta ficha.
- Licencia CC BY 4.0: permite uso comercial con atribución obligatoria al proyecto OPUS-MT y a los autores originales.
- Repositorio sin descargas ni validación comunitaria; conviene verificar la integridad de los ficheros antes de usarlo en producción.
- No se documentan límites de longitud de contexto; el modelo base Marian suele trabajar con secuencias de hasta 512 tokens, pero este dato no se confirma en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cjw-apps/opus-mt-tc-big-en-bg-onnx
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-bg
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Paper OPUS-MT (EAMT 2020), referenciado en la model card: Tiedemann y Thottingal, "OPUS-MT — Building open translation services for the World"
