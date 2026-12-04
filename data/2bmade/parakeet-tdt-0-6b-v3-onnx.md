# 2bmade/parakeet-tdt-0.6b-v3-onnx

## Resumen

Parakeet TDT 0.6B v3 ONNX es la exportación al formato ONNX del modelo de reconocimiento automático del habla (ASR) Parakeet TDT 0.6B v3 desarrollado por NVIDIA. El repositorio, publicado por el usuario 2bmade, redistribuye los pesos originales sin cambios de precisión (fp32), únicamente convertidos desde el checkpoint NeMo original al formato ONNX para su uso en la librería AudioDiff como motor de reconocimiento de voz totalmente local. Se trata, por tanto, de una conversión de formato y no de un modelo nuevo entrenado desde cero.

El modelo subyacente emplea la arquitectura Token-and-Duration Transducer (TDT), una variante de los transductores recurrentes que predice conjuntamente tokens y duraciones, lo que reduce el número de pasos de decodificación frente a un RNN-T clásico. Con aproximadamente 0,6 mil millones de parámetros, está diseñado para transcripción multilingüe de audio con un equilibrio entre precisión y coste computacional, y cubre 25 idiomas europeos, entre ellos el castellano.

Su relevancia actual radica en que permite desplegar un sistema ASR de calidad en entornos sin conectividad ni dependencia de servicios en la nube, gracias a la portabilidad del formato ONNX y a su licencia permisiva CC-BY-4.0, que facilita el uso comercial con atribución. El repositorio ocupa 2,5 GB y no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Token-and-Duration Transducer (TDT), encoder + decoder + joint |
| Parametros totales | aproximadamente 0,6 mil millones (0.6B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (audio de entrada variable; encoder procesa `audio_signal` [1, 128, T]) |
| Tipos de cuantizacion | solo fp32 en este repositorio; cuantizaciones adicionales no disponibles |
| Idiomas soportados | 25: en, de, fr, es, it, pt, nl, pl, ru, uk, cs, sk, sl, hr, bg, ro, hu, el, sv, da, fi, et, lv, lt, mt |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (fp32); ficheros `encoder.fp32.onnx`, `encoder.fp32.onnx.data`, `decoder_joint.fp32.onnx`, `vocab.txt` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Token-and-Duration Transducer, compuesta por un encoder que transforma la señal de audio en representaciones latentes y un módulo decoder-joint que genera la secuencia de tokens junto con predicciones de duración. La entrada del encoder es un tensor `audio_signal` de forma [1, 128, T] correspondiente a características log-mel de NeMo (128 bins, salto de 10 ms, normalización por característica), y su salida es un tensor [1, 1024, T/8], lo que indica un factor de submuestreo temporal de 8. El decoder-joint recibe las salidas del encoder, los tokens objetivo y estados internos de forma [2, 1, 640], y produce logits sobre un vocabulario de 8192 tokens más el token blank y cinco duraciones TDT posibles (0 a 4).

La innovación principal de TDT frente a un RNN-T convencional es la predicción conjunta de token y duración, que permite emitir varios fotogramas por paso de decodificación y reduce la latencia. No se dispone en la información proporcionada de detalles sobre el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste supervisado; tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. La conversión a ONNX no altera los pesos ni el comportamiento del modelo original.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en 25 idiomas europeos, incluido el castellano.
- Manejo de audio de duración variable mediante entrada tensorial con longitud explícita (`length`).
- Decodificación TDT con predicción de duraciones, orientada a reducir pasos de decodificación y latencia.
- Ejecución totalmente local mediante runtime ONNX, sin dependencia de servicios externos.
- Salida de logits sobre vocabulario de 8192 tokens más blank, apta para decodificación greedy o con beam search implementada por el usuario.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión, audio generativo o modo thinking: no disponibles; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo convierte audio en texto sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad y para su integración en la aplicación AudioDiff.
- Subtitulado automático de vídeo en varios idiomas: al cubrir 25 lenguas europeas, permite generar pistas de subtítulos para contenido multilingüe con un único modelo.
- Asistentes de voz embebidos: la exportación ONNX facilita el despliegue en dispositivos con runtime ONNX y sin GPU dedicada, útil para interfaces de voz en aplicaciones de escritorio.
- Análisis de llamadas de atención al cliente: la transcripción por lotes de grabaciones permite alimentar sistemas de análisis de sentimiento o extracción de entidades sobre el texto resultante.
- Accesibilidad: generación de transcripciones en tiempo real para personas con discapacidad auditiva en entornos donde no se permite el envío de audio a terceros.
- Investigación en ASR multilingüe: sirve como línea base reproducible en formato ONNX para comparar técnicas de decodificación o cuantización sobre el modelo original de NVIDIA.
- Pipelines de datos: conversión masiva de archivos de audio a texto para construir corpus etiquetados o índices de búsqueda sobre contenido hablado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 2,5 GB en fp32 (encoder de aproximadamente 2,4 GB más decoder-joint de unos 72 MB), por lo que se requiere al menos ese orden de memoria si se carga todo en memoria.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar funcionamiento en GPU de consumo, aunque no se documentan requisitos oficiales.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño de los pesos sugiere que sí en tarjetas con suficiente memoria, pero no hay datos oficiales.
- Opciones de despliegue: runtime ONNX (por ejemplo, ONNX Runtime); integración con AudioDiff según la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / idiomas | Licencia | Formato |
|---|---|---|---|---|
| Parakeet TDT 0.6B v3 ONNX (este) | ~0,6B | 25 idiomas europeos | CC-BY-4.0 | ONNX fp32 |
| NVIDIA Parakeet TDT 0.6B v3 (original) | ~0,6B | 25 idiomas europeos | CC-BY-4.0 | NeMo |
| Alternativas ASR de otros proveedores | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos comparables de otros proveedores, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse presumiblemente con corpus mayoritariamente europeos, el rendimiento podría degradarse en variedades dialectales o acentos no representados.
- Riesgo de alucinación: inherente a los sistemas ASR; puede generar texto plausible en segmentos de audio con ruido o silencio, especialmente con decodificación greedy.
- Limitaciones de contexto o idioma: cubre 25 idiomas europeos; no se garantiza soporte para otras lenguas ni para code-switching.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución a NVIDIA; es obligatorio conservar la atribución indicada en la model card.
- Caveat para producción: el repositorio es una conversión de terceros (2bmade) y no está mantenido por NVIDIA; conviene verificar la integridad mediante los SHA-256 publicados y validar el comportamiento frente al checkpoint original antes de desplegar.
- El repositorio no registra descargas ni validación comunitaria, lo que reduce la evidencia empírica sobre su correcto funcionamiento en distintos entornos.

## Enlaces

- Repositorio ONNX: https://huggingface.co/2bmade/parakeet-tdt-0.6b-v3-onnx
- Modelo base original: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
