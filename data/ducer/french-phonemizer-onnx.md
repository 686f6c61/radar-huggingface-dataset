# ducer/french-phonemizer-onnx

## Resumen

french-phonemizer-onnx es una exportación a ONNX del modelo Cnam-LMSSC/wav2vec2-french-phonemizer, desarrollado originalmente por el CNAM-LMSSC (Laboratoire des Sciences et Sociétés du Numérique, CNAM París). El modelo realiza reconocimiento de fonemas en francés: recibe audio a 16 kHz y emite secuencias de fonemas en alfabeto IPA mediante decodificación CTC. No transcribe ortografía, sino la cadena fonética real del habla, lo que lo hace útil para aplicaciones de evaluación de pronunciación, fonética clínica o enseñanza de lenguas.

La contribución de este repositorio, publicado por el usuario ducer, es exclusivamente de conversión y cuantización: toma los pesos originales de wav2vec2-base y los exporta a ONNX con cuantización dinámica int8, reduciendo el artefacto a 122 MB y permitiendo inferencia en CPU y en navegador mediante onnxruntime-web. El modelo base tiene arquitectura wav2vec2-base (unos 95 millones de parámetros) y una cabeza CTC con 63 tokens fonéticos.

Su relevancia actual radica en que demuestra un flujo de despliegue de un modelo de fonetización en el cliente (navegador o dispositivo de gama baja) sin GPU, algo poco habitual en este tipo de tareas. La licencia MIT del modelo original se mantiene, lo que facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-base con cabeza CTC (transformer convolucional + atención) |
| Parametros totales | no disponible (el modelo base wav2vec2-base ronda los 95 M, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de entrada variable; sin límite declarado) |
| Tipos de cuantizacion | int8 dinámica (archivo model.int8.onnx, 122 MB) |
| Idiomas soportados | francés (fr) |
| Licencia | MIT |
| Formato de pesos | ONNX (model.int8.onnx) más vocab.json y preprocessor.json |
| Entrada | input_values float32 [1, samples], 16 kHz mono, normalizado a media cero y varianza unitaria |
| Salida | logits [1, frames, 63] |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un wav2vec2-base de Cnam-LMSSC entrenado para fonetización del francés con pérdida CTC sobre un vocabulario de 63 fonemas IPA. wav2vec2 combina un extractor de características convolucional que opera sobre la forma de onda cruda con un codificador transformer que modela dependencias temporales; la cabeza CTC permite alinear audio y fonemas sin necesidad de transcripciones a nivel de fotograma. La información proporcionada no detalla el volumen de datos de entrenamiento, la composición del corpus ni si se aplicaron etapas de ajuste fino con RLHF o DPO; esos datos deben consultarse en la model card del modelo original.

La innovación de este repositorio es de despliegue: la exportación a ONNX con cuantización dinámica int8 reduce el tamaño y permite ejecución en CPU y en navegador con onnxruntime-web. El autor reporta que la decodificación CTC voraz del modelo int8 produce las mismas cadenas de fonemas que el modelo PyTorch original en 136 de 144 clips de prueba (habla nativa francesa y TTS), lo que supone una tasa de coincidencia exacta aproximada del 94,4 % y una degradación acotada por la cuantización.

## Capacidades

- Reconocimiento de fonemas en francés con salida en alfabeto IPA (63 tokens).
- Decodificación CTC voraz integrada en el flujo de inferencia (el repositorio no incluye un decoder aparte).
- Procesamiento de audio a 16 kHz mono con normalización media cero y varianza unitaria.
- Ejecución en CPU y en navegador mediante onnxruntime-web, sin dependencia de GPU.
- Puntuación fonema a fonema de grabaciones de aprendices (caso de uso declarado por el autor).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo acústico-fonético, no un modelo generativo de propósito general.
- No incluye capacidades de visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Evaluación de pronunciación en apps de aprendizaje de francés: el modelo compara la secuencia de fonemas IPA emitida para la grabación del alumno con la secuencia de referencia y permite puntuar errores a nivel de fonema, tal como hace la aplicación personal del autor.
- Fonética clínica y logopedia: análisis de la cadena fonética producida por pacientes para detectar sustituciones, omisiones o distorsiones de fonemas de forma objetiva y repetible.
- Investigación lingüística de corpus orales: anotación automática de fonemas sobre grabaciones en francés para estudios de variación fonética, con exportación a IPA reutilizable en herramientas de análisis.
- Herramientas educativas en navegador: al ejecutarse con onnxruntime-web y 122 MB de pesos int8, permite un corrector de pronunciación que funciona íntegramente en el cliente, sin enviar audio a servidores y con coste de infraestructura nulo.
- Preprocesado para pipelines de síntesis de voz (TTS): generación de transcripciones fonéticas a partir de audio para alinear o validar modelos de voz en francés.
- Sistemas de accesibilidad y subtitulado fonético: conversión de audio a representación IPA para aplicaciones de lectura asistida o visualización de la pronunciación.
- Evaluación de calidad de TTS: comparación de la cadena fonética generada por un sintetizador con la esperada, usando la coincidencia de fonemas como métrica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la coincidencia de decodificación entre el modelo int8 ONNX y el modelo PyTorch original: 136 de 144 clips de prueba producen la misma cadena de fonemas (94,4 % de coincidencia exacta).

## Requisitos de hardware

- VRAM: no requiere GPU; el artefacto int8 de 122 MB está pensado para CPU.
- GPU recomendadas: no aplica para el flujo principal; cualquier GPU compatible con onnxruntime podría acelerar la inferencia, pero no se documenta.
- GPU de consumo: el modelo cabe holgadamente en cualquier GPU de consumo si se desea acelerar, aunque el diseño apunta a CPU.
- Memoria RAM estimada: unos pocos cientos de MB para cargar el modelo y procesar clips cortos; no se especifica cifra exacta.
- Opciones de despliegue: onnxruntime (CPU), onnxruntime-web (navegador); también es posible usar el modelo PyTorch original vía transformers si se necesita la referencia sin cuantizar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ducer/french-phonemizer-onnx | wav2vec2-base (≈95 M, no confirmado) | audio variable | fonemas IPA (63) | MIT | ONNX int8, CPU/navegador |
| Cnam-LMSSC/wav2vec2-french-phonemizer | wav2vec2-base | audio variable | fonemas IPA | MIT | PyTorch (transformers) |
| Modelos ASR franceses tipo wav2vec2-base fine-tuned | ≈95 M | audio variable | texto ortográfico | variable | PyTorch |

La comparación relevante es con el modelo original del que deriva: misma arquitectura y mismos pesos, pero este repositorio añade cuantización int8 y formato ONNX para despliegue ligero, a costa de una pequeña pérdida de coincidencia (8 clips de 144). Frente a modelos ASR que emiten texto, la salida fonética IPA es la diferencia funcional clave. No se dispone de datos de benchmarks comparativos con otros fonetizadores franceses en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre francés; no se ha validado para otros idiomas ni para acentos no representados en el corpus de entrenamiento original.
- La cuantización int8 introduce divergencias: 8 de 144 clips de prueba produjeron cadenas de fonemas distintas a las del modelo PyTorch, por lo que no es una réplica exacta.
- El repositorio no documenta sesgos demográficos, de acento o de género; deben asumirse los del corpus original de Cnam-LMSSC, no descrito aquí.
- Riesgo de alucinación fonética en audio ruidoso, con solapamiento de hablantes o con muestras alejadas de las condiciones de entrenamiento; la decodificación CTC voraz no incorpora modelo de lenguaje que corrija secuencias implausibles.
- Requiere preprocesado estricto (16 kHz mono, normalización media cero y varianza unitaria); un preprocesado incorrecto degrada la salida sin aviso.
- El autor indica que el modelo se usa en una aplicación personal; no hay evidencia de validación en producción a gran escala.
- Licencia MIT: permite uso comercial y modificación, pero exige conservar el aviso de copyright y atribución a Cnam-LMSSC por el entrenamiento y a ducer por la conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ducer/french-phonemizer-onnx
- Modelo base: https://huggingface.co/Cnam-LMSSC/wav2vec2-french-phonemizer
- Documentación de onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
- Documentación de ONNX Runtime: https://onnxruntime.ai/
