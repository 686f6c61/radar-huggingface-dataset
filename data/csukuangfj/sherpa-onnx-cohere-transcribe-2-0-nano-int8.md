# csukuangfj/sherpa-onnx-cohere-transcribe-2.0-nano-int8

## Resumen

`sherpa-onnx-cohere-transcribe-2.0-nano-int8` es una exportación a ONNX en cuantización int8 del modelo de reconocimiento automático de voz (ASR) `CohereLabs/cohere-transcribe-2.0-nano`, publicada por el desarrollador csukuangfj (autor principal del proyecto sherpa-onnx). El modelo original lo desarrolla Cohere Labs y esta orientado a transcripción de audio a texto. Esta versión concreta no es un modelo nuevo entrenado desde cero, sino un artefacto de despliegue: pesos convertidos a formato ONNX int8 para su uso con el runtime sherpa-onnx.

El interés de esta ficha es fundamentalmente práctico: permite ejecutar un modelo ASR de Cohere en entornos de producción sin dependencia de PyTorch, con inferencia optimizada en CPU y sin necesidad de GPU. El repositorio ocupa 1.0 GB e incluye los ficheros del encoder y decoder en ONNX, el vocabulario (`tokens.txt`) y muestras de audio de prueba.

La información pública disponible es escasa: la model card es mínima y se limita a indicar el origen del modelo y un comando de ejemplo de `sherpa-onnx-offline`. No se documentan parámetros, arquitectura interna, idiomas soportados ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR encoder-decoder exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (depende de la ventana de audio soportada por el modelo original) |
| Tipos de cuantizacion | int8 (única variante publicada en este repo) |
| Idiomas soportados | no disponible; el comando de ejemplo usa `--cohere-transcribe-language=en` |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (encoder y decoder en `.int8.onnx`), vocabulario en `tokens.txt` |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo original en la documentación proporcionada. Por el nombre y el flujo de uso (`--cohere-transcribe-encoder` y `--cohere-transcribe-decoder`), se trata de un modelo ASR con estructura encoder-decoder, exportado a dos grafos ONNX independientes. El modelo base es `CohereLabs/cohere-transcribe-2.0-nano`, del que no se detallan en esta ficha datos de entrenamiento, número de tokens, composición del dataset ni si hubo ajuste con RLHF o DPO.

La innovación relevante de esta publicación no está en el entrenamiento sino en el empaquetado: la exportación a ONNX int8 mediante `scripts/cohere_transcribe/v2/export_onnx.py` y su integración con sherpa-onnx, lo que habilita inferencia offline en CPU con un runtime ligero en C++.

## Capacidades

- Reconocimiento automático de voz (transcripción de audio a texto).
- Ejecución offline mediante `sherpa-onnx-offline`, sin conexión de red.
- Selección de idioma mediante el parámetro `--cohere-transcribe-language` (el ejemplo documenta `en`).
- Inferencia en CPU gracias a la cuantización int8 y al runtime ONNX.
- Procesamiento por fichero de audio (el ejemplo usa un WAV de prueba).
- No se documentan capacidades de tool calling, agentes, visión, audio generation ni modo de razonamiento.

## Casos de uso

- Transcripción offline de reuniones: procesar grabaciones WAV localmente con sherpa-onnx, sin enviar audio a servicios en la nube, útil en entornos con requisitos de privacidad.
- Subtitulado por lotes: integrar `sherpa-onnx-offline` en un pipeline que recorra directorios de audio y genere transcripciones en texto para su posterior alineación.
- Despliegue en dispositivos sin GPU: al ser ONNX int8, puede ejecutarse en servidores CPU o equipos de gama media donde no hay acelerador disponible.
- Prototipado rápido de ASR: usar las muestras de `test_wavs/` incluidas en el repo para validar el pipeline antes de integrarlo en una aplicación mayor.
- Integración en aplicaciones C++ o Python mediante las bindings de sherpa-onnx, aprovechando que el modelo ya está en el formato nativo del runtime.
- Preprocesado de datos de audio para investigación: transcribir corpus de audio de forma reproducible con un modelo de licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecución en CPU; para GPU no se dispone de estimación.
- El repositorio pesa 1.0 GB, por lo que el modelo int8 ocupa del orden de esa cifra en disco y en memoria al cargarse.
- GPU recomendadas: no disponibles; el flujo documentado es CPU con sherpa-onnx.
- Cabe en equipos de consumo sin GPU dedicada, siempre que dispongan de memoria RAM suficiente para cargar los grafos ONNX.
- Opciones de despliegue: sherpa-onnx (`sherpa-onnx-offline`) y, en general, cualquier runtime compatible con ONNX. No se documentan vLLM, TGI ni llama.cpp para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable con alternativas de la misma categoría (ASR) en la documentación proporcionada. No se conocen en esta ficha parámetros, contexto ni rendimiento del modelo base `CohereLabs/cohere-transcribe-2.0-nano` que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| sherpa-onnx-cohere-transcribe-2.0-nano-int8 | no disponible | no disponible | apache-2.0 | ONNX int8 |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | no disponible en esta ficha | no disponible |
| Alternativas ASR | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card es mínima: no documenta sesgos, idiomas soportados ni limitaciones del modelo original.
- Riesgo de alucinación en la transcripción: como todo modelo ASR, puede generar texto plausible no presente en el audio, especialmente con ruido o acentos no vistos en entrenamiento.
- Idiomas: solo se confirma el uso con `en` en el ejemplo; el resto de idiomas no está documentado en esta ficha.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar la licencia del modelo base original antes de redistribuir.
- El artefacto está ligado al runtime sherpa-onnx; su uso fuera de ese ecosistema requiere adaptar los grafos ONNX manualmente.
- Sin métricas de calidad publicadas en esta fuente: no se puede garantizar un nivel de precisión (WER) concreto para producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-cohere-transcribe-2.0-nano-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Proyecto sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Script de exportación (referenciado en la model card): `scripts/cohere_transcribe/v2/export_onnx.py` dentro del repositorio de sherpa-onnx
