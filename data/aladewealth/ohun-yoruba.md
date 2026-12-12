# aladewealth/ohun-yoruba

## Resumen

Ohùn Yoruba TTS es un modelo de sintesis de voz (text-to-speech) especifico para el yoruba, desarrollado por Atoms Intelligence Labs (autor `aladewealth`). Se trata de un checkpoint temprano (v0.1, publicado el 12 de noviembre de 2026) cuyo objetivo es resolver un problema concreto: la mayoria de sistemas TTS genericos tratan mal los tonos del yoruba, un idioma tonal en el que el tono alto, medio y bajo cambian el significado de las palabras. Ohùn aborda esto con un front-end G2P basado en reglas que convierte los diacriticos del yoruba en fonemas IPA con marcas de tono.

Tecnicamente es un modelo VITS de calidad media entrenado con la herramienta Piper y exportado a ONNX, lo que permite inferencia en CPU sin GPU. Cuenta con aproximadamente 19 millones de parametros (77 MB en fp32), salida a 22,05 kHz y soporte multi-hablante con 36 identificadores de voz en la configuracion. Se inicializo a partir del checkpoint publico `en_US-ljspeech-medium` de Piper (warm start) y se entreno sobre el corpus OpenSLR 86 de Google.

Es relevante ahora porque cubre una lengua africana con recursos limitados y porque publica tanto los pesos ONNX como el checkpoint de entrenamiento, de modo que cualquiera puede reanudar el entrenamiento. No obstante, es una version temprana: el propio autor advierte que la calidad tonal y la naturalidad aun no se han evaluado con oyentes nativos ni con MOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (entrenado con Piper), exportado a ONNX |
| Parametros totales | ~19 M (calidad media de Piper) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS; la entrada es texto fonemizado, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32, 77 MB) |
| Idiomas soportados | yoruba (`yo`) |
| Licencia | CC BY-SA 4.0 (pesos); codigo en `voice/` y `training/` bajo Apache-2.0 |
| Formato de pesos | ONNX (`ohun_yo.onnx` + `ohun_yo.onnx.json`); checkpoint de entrenamiento `checkpoints/last.ckpt` |
| Frecuencia de muestreo | 22,05 kHz |
| Hablantes | multi-hablante, 36 speaker IDs en la configuracion; la API expone una voz femenina y una masculina |
| Tamano del repositorio | 2,1 GB |

## Arquitectura y entrenamiento

La arquitectura es VITS, un modelo generativo de sintesis de voz de extremo a extremo que combina un encoder de texto, un prior normalizing flow, un decoder basado en HiFi-GAN y un discriminador adversarial para el entrenamiento. El modelo se entreno con Piper y se exporto a ONNX para ejecucion en CPU. La innovacion principal no esta en la arquitectura sino en el front-end: un G2P de yoruba basado en reglas (`voice/yoruba_g2p.py`) que lee los diacriticos y los convierte en IPA con marcas de tono (alto, medio y bajo), vocales nasales y los caracteres con punto suscrito (ẹ, ọ, ṣ). Los tonos se modelan de forma explicita en lugar de dejarlos a un fonemizador generico.

El entrenamiento partio de un warm start con el checkpoint de dominio publico `en_US-ljspeech-medium` de Piper y uso el corpus OpenSLR 86 (*Crowdsourced high-quality Yoruba speech* de Google), con unas 3.600 lineas grabadas (1.892 femeninas y 1.691 masculinas) de aproximadamente 36 hablantes. El autor indica que el checkpoint actual se obtuvo tras cuatro sesiones de entrenamiento en Kaggle con GPU T4, que el entrenamiento continua y que futuras versiones reemplazaran esta. El notebook de reproduccion (`training/train_yoruba_kaggle.ipynb`) descarga los datos, ejecuta el G2P, entrena y exporta a ONNX. No se mencionan fases de RLHF ni DPO (no aplicables a un TTS de este tipo).

## Capacidades

- Sintesis de voz en yoruba a partir de texto con diacriticos, con modelado explicito de tonos alto, medio y bajo.
- Manejo de vocales nasales y caracteres con punto suscrito (ẹ, ọ, ṣ) mediante el G2P basado en reglas.
- Sintesis multi-hablante: 36 identificadores de voz en la configuracion; la API alojada expone una voz femenina (`yo-female-1`) y una masculina (`yo-male-1`).
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Salida de audio a 22,05 kHz en formato WAV mono de 16 bits.
- Control de prosodia basico a traves de los parametros de inferencia de VITS (`noise_scale`, `length_scale`, `noise_w`).
- API HTTP alojada con limite de demostracion de 300 caracteres y 6 peticiones por minuto.
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente text-to-speech.

## Casos de uso

- Accesibilidad para hablantes de yoruba: conversion de texto a voz para lectores de pantalla y aplicaciones de accesibilidad en yoruba, aprovechando el modelado tonal para una pronunciacion inteligible.
- Audiolibros y contenido educativo: narracion de materiales en yoruba con una de las dos voces expuestas, adecuada para contenidos de dominio general dado el corpus de entrenamiento.
- Asistentes de voz y chatbots de atencion al cliente en yoruba: integracion del endpoint HTTP o del modelo ONNX en un pipeline de respuesta por voz, con la limitacion de que la calidad aun es de checkpoint temprano.
- Investigacion en TTS para lenguas de bajos recursos: el checkpoint de entrenamiento incluido permite reanudar el ajuste y experimentar con el G2P tonal, sirviendo como base para otros idiomas tonales africanos.
- Prototipado en dispositivos sin GPU: al ejecutarse en CPU con ONNX Runtime, es viable en entornos edge o servidores modestos para demos y pruebas de concepto.
- Generacion de avisos y anuncios automatizados: sintesis de mensajes cortos (por debajo del limite de 300 caracteres de la demo) para sistemas de megafonia o notificaciones en yoruba.
- Docencia y preservacion linguistica: produccion de material audio con pronunciacion tonal explicita para ensenanza del yoruba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la precision tonal y la naturalidad aun no se han evaluado con oyentes nativos ni mediante MOS (Mean Opinion Score).

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo ONNX de 77 MB en fp32 se ejecuta en CPU con ONNX Runtime.
- GPU recomendadas: no aplica para inferencia (CPU suficiente); el entrenamiento se realizo en GPU T4 (Kaggle, cuatro sesiones).
- Cabe en cualquier GPU consumer, aunque no es necesario usarla; tambien en CPU de portatil.
- Opciones de despliegue: ONNX Runtime (probado con `CPUExecutionProvider`), API alojada en Hugging Face Spaces; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: el repositorio completo ocupa 2,1 GB, aunque la inferencia solo necesita `ohun_yo.onnx` (77 MB) y los ficheros de `voice/`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas plausibles de la misma categoria (TTS multilingue y TTS para lenguas africanas), sin datos de rendimiento:

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ohùn Yoruba TTS | ~19 M | yoruba | CC BY-SA 4.0 | ONNX | TTS especifico con G2P tonal; checkpoint temprano |
| Piper (voces genericas) | ~19 M (calidad media) | varios (en, es, fr, etc.) | MIT (codigo) / voces con licencias variables | ONNX | Misma base tecnica; sin soporte tonal especifico para yoruba |
| Modelos TTS multilingue de gran escala | no disponible | decenas de idiomas | variable | variable | Cobertura amplia pero sin modelado tonal explicito del yoruba |

No se dispone de datos de rendimiento comparativo (MOS, WER de sintesis) para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Checkpoint temprano (v0.1): la precision tonal y la naturalidad no se han evaluado con oyentes nativos ni con MOS; el autor advierte que deben esperarse errores.
- El G2P basado en reglas exige texto correctamente diacritizado; el yoruba sin marcas se leera con tonos medios, lo que altera el significado.
- La calidad esta acotada por el corpus de entrenamiento: unas 3.600 lineas de audio crowdsourced, cuyas transcripciones no fueron verificadas manualmente en su totalidad segun el propio dataset.
- Riesgo de alucinacion no aplicable en el sentido de generacion de texto, pero si de pronunciacion incorrecta o prosodia atipica en palabras fuera de distribucion.
- Licencia CC BY-SA 4.0 por herencia del dataset: cualquier peso derivado debe compartirse bajo la misma licencia y debe atribuirse a Ohùn y a OpenSLR 86; esto puede condicionar su uso en productos comerciales cerrados.
- El codigo en `voice/` y `training/` es Apache-2.0, pero los pesos no.
- Limitacion de la API de demostracion: 300 caracteres por peticion y 6 peticiones por minuto.
- Solo soporta yoruba; no hay capacidades multilingues.
- El entrenamiento continua y versiones posteriores reemplazaran este checkpoint, por lo que la API o los pesos pueden cambiar sin aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aladewealth/ohun-yoruba
- Repositorio GitHub: https://github.com/aladewealth/-Ohun
- Organizacion en GitHub: https://github.com/aladewealth
- Space de demostracion (API Ohùn): https://huggingface.co/spaces/aladewealth/ohun-api
- Dataset OpenSLR 86: https://www.openslr.org/86/
- Muestras de audio: `samples/yo-female-1.wav` y `samples/yo-male-1.wav` en el repositorio del modelo
