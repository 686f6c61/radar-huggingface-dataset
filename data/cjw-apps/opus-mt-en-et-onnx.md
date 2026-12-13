# cjw-apps/opus-mt-en-et-onnx

## Resumen

opus-mt-en-et-onnx es una exportación al formato ONNX del modelo de traducción automática Helsinki-NLP/opus-mt-en-et, desarrollado originalmente por el grupo de investigación en Tecnología del Lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce texto del inglés al estonio y está pensado para su uso embebido y offline en aplicaciones de escritorio, en este caso concreto en la herramienta TTS Voice Studio de CJW Apps para Windows.

La arquitectura subyacente es Marian, un transformer encoder-decoder especializado en traducción automática neuronal, con pesos en precisión completa (sin cuantizar). La exportación se ha realizado con Hugging Face Optimum en la tarea text2text-generation-with-past, generando los ficheros encoder_model.onnx y decoder_model_merged.onnx con valores de clave-valor pasados para decodificación autorregresiva eficiente.

El interés de esta ficha reside en que se trata de un artefacto de despliegue más que de un modelo nuevo: los pesos son idénticos al modelo original y el autor declara haber verificado que produce los mismos IDs de token y las mismas traducciones greedy que la versión PyTorch. Es relevante para desarrolladores que necesiten integrar traducción inglés-estonio en entornos sin conexión o con transformers.js, sin depender de infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportación en precisión completa, sin cuantizar) |
| Idiomas soportados | inglés y estonio (par de traducción en→et) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder_model.onnx, decoder_model_merged.onnx); tokenizer y config en formato original |

## Arquitectura y entrenamiento

El modelo es un Marian de traducción, una arquitectura transformer encoder-decoder desarrollada por Microsoft y adoptada de forma masiva por el proyecto OPUS-MT para sus más de mil pares de lenguas. El modelo original Helsinki-NLP/opus-mt-en-et se entrenó sobre corpus paralelos del proyecto OPUS, aunque la model card no detalla el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (habitualmente ausentes en modelos de traducción de este tipo).

La contribución de esta versión concreta es únicamente de formato: se ha exportado con Hugging Face Optimum a ONNX IR 9, separando encoder y decoder fusionado con past key values, lo que permite decodificación incremental eficiente en runtimes ONNX. El autor indica que el tokenizer y los ficheros de configuración se copiaron sin cambios y que se validó la equivalencia funcional contra el modelo PyTorch original en frases de prueba. No hay innovaciones arquitectónicas propias: es una conversión fiel del modelo de Helsinki.

## Capacidades

- Traducción automática de texto del inglés al estonio.
- Generación de texto secuencia a secuencia (text2text-generation) en modo greedy.
- Decodificación con past key values, adecuada para generación token a token en streaming.
- Ejecución offline mediante ONNX Runtime o transformers.js.
- Integración en aplicaciones de escritorio Windows (caso de uso declarado: TTS Voice Studio de CJW Apps).
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni uso como agente.
- Capacidades multilingües limitadas al par inglés-estonio; no es un modelo multilingüe general.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Traducción integrada en aplicaciones de escritorio: el modelo puede empaquetarse con ONNX Runtime dentro de una app Windows para traducir interfaces, menús o contenido de usuario del inglés al estonio sin conexión a internet, aprovechando que el repo pesa solo 0,4 GB.
- Traducción en el navegador con transformers.js: al estar etiquetado como transformers.js y en ONNX, puede cargarse en un cliente web para traducir contenido localmente, evitando enviar texto a servidores externos y reduciendo costes de infraestructura.
- Localización de documentación técnica: útil para equipos que mantienen documentación en inglés y necesitan una primera versión en estonio antes de la revisión humana, dado que el modelo está especializado en un único par de lenguas y produce traducciones directas.
- Preprocesado de datos para pipelines de NLP: traducción de corpus ingleses a estonio para aumentar datos de entrenamiento o para tareas posteriores de análisis, clasificación o generación en estonio.
- Subtitulado y transcripción asistida: combinado con un sistema de reconocimiento de voz en inglés, el modelo puede generar subtítulos en estonio en tiempo casi real en un entorno local, sin depender de APIs de traducción.
- Herramientas de accesibilidad: traducción de contenido leído por un sintetizador de voz (el caso de TTS Voice Studio), permitiendo que un usuario estonio escuche contenido originalmente en inglés.
- Prototipado rápido de servicios de traducción: al ser un export ONNX ligero, sirve para validar flujos de traducción en CPU antes de invertir en modelos de mayor calidad o en servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente declara una verificación cualitativa de equivalencia con el modelo PyTorch original (mismos IDs de token y mismas traducciones greedy en frases de prueba), sin métricas BLEU, COMET ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 0,4 GB en precisión completa, por lo que la inferencia cabe holgadamente en menos de 1 GB de memoria, incluso en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente para este tamaño. Una GPU consumer (GTX 1650, RTX 3060 o superior) aceleraría la inferencia pero no es necesaria.
- Cabe en cualquier GPU consumer e incluso en dispositivos de gama baja y en el navegador vía WebAssembly/WebGPU con transformers.js.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, y cualquier runtime compatible con ONNX IR 9.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un modelo Marian de tamaño moderado y precisión completa, se espera latencia de decenas de milisegundos por frase en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cjw-apps/opus-mt-en-et-onnx | no disponible | no disponible | en→et | CC BY 4.0 | ONNX |
| Helsinki-NLP/opus-mt-en-et | no disponible | no disponible | en→et | CC BY 4.0 | PyTorch (safetensors/bin) |
| Otros modelos OPUS-MT en→et | no disponible | no disponible | en→et | CC BY 4.0 | PyTorch |
| Modelos NLLB de Meta (en→et) | no disponible | no disponible | multilingüe | CC BY-NC 4.0 | PyTorch |

La alternativa más directa es el modelo original Helsinki-NLP/opus-mt-en-et, con los mismos pesos pero en formato PyTorch; esta versión ONNX añade portabilidad a runtimes sin Python. Frente a modelos multilingües como NLLB, este export es más ligero y de licencia permisiva para uso comercial, aunque cubre un único par de lenguas. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Es un export de formato, no un modelo nuevo: hereda todas las limitaciones del OPUS-MT original, incluida la calidad variable según el dominio y el registro del texto.
- Riesgo de alucinación y de traducciones erróneas en frases ambiguas, terminología especializada o textos muy largos; no se han publicado evaluaciones de calidad para este par concreto.
- La longitud de contexto no está documentada en la información disponible; los modelos Marian suelen limitarse a segmentos de unas pocas centenas de tokens, por lo que conviene dividir textos largos.
- Solo cubre inglés→estonio; no traduce en sentido inverso ni a otras lenguas.
- Licencia CC BY 4.0: permite uso comercial con atribución al proyecto OPUS-MT y a la Universidad de Helsinki; es necesario conservar el aviso de atribución y la cita bibliográfica.
- El autor no ofrece garantías sobre el modelo; la verificación de equivalencia es cualitativa y limitada a frases de prueba.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción por parte de la comunidad.
- Al ser precisión completa, el consumo de memoria y el tamaño en disco son mayores que una versión cuantizada equivalente.

## Enlaces

- Hugging Face: https://huggingface.co/cjw-apps/opus-mt-en-et-onnx
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-et
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Paper OPUS-MT (Tiedemann y Thottingal, EAMT 2020): https://aclanthology.org/2020.eamt-1.61/
- Proyecto OPUS: https://opus.nlpl.eu/
- Hugging Face Optimum: https://huggingface.co/docs/optimum/
- transformers.js: https://huggingface.co/docs/transformers.js
