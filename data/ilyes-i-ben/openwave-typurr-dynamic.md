# ilyes-i-ben/openwave-typurr-dynamic

## Resumen

OpenWave Dynamic-Length Typurr Edit Tagger es una exportacion ONNX en INT8 del modelo JasonIr/typurr-edit-tagger, un etiquetador de ediciones a nivel de token basado en RoBERTa ligero. Su funcion no es generar texto, sino limpiar transcripciones de voz: elimina muletillas ("um", "uh", tartamudeos) y restaura mayusculas y puntuacion sobre la secuencia de tokens de entrada. Lo publica el usuario ilyes-i-ben dentro del proyecto OpenWave, orientado a procesamiento de voz en dispositivo.

El cambio principal respecto al export ONNX original es que la version upstream fija `input_ids` y `attention_mask` a una longitud de secuencia de 256 tokens, de modo que cualquier dictado, incluso uno de seis palabras, paga el coste cuadratico completo de la autoatencion sobre 256 posiciones. Esta version reescribe el grafo ONNX con un eje de secuencia dinamico, manteniendo exactamente los mismos pesos INT8 y las mismas predicciones de etiquetas, pero calculando solo sobre el numero real de tokens de cada utterance.

El resultado es un unico fichero ONNX de 81,9 MB (78,1 MiB) que se ejecuta en CPU mediante ONNX Runtime, sin dependencia de NPU ni GPU, pensado para Android. Segun las mediciones del autor, la latencia en dispositivo se reduce entre 2 y 4 veces en un Galaxy S23 Ultra y entre 3 y 6 veces en un Redmi Note 8 respecto al export estatico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa ligero con cabeza de etiquetado token-level (export ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | dinamica (eje de secuencia variable); el export upstream usaba 256 tokens fijos |
| Tipos de cuantizacion | INT8 (export u8); pesos cuantizados respecto al modelo base |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fichero unico `tagger-u8-dyn.onnx`, 81.851.306 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es un RoBERTa de tamano ligero con una cabeza de clasificacion a nivel de token que asigna a cada token una etiqueta de edicion: mantener, eliminar muletilla, capitalizar o puntuar. No es un modelo generativo ni un LLM: produce etiquetas por token que despues se aplican para reconstruir la transcripcion limpia. El export de ilyes-i-ben no reentrena ni modifica los pesos; parte de la version cuantizada a INT8 del modelo base y reescribe el grafo ONNX para declarar el eje de secuencia como dinamico.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La innovacion tecnica de esta ficha es exclusivamente de despliegue: eliminar el acolchado a 256 tokens para que el coste de autoatencion y de las capas feed-forward escale con la longitud real de la utterance. El autor reporta paridad exacta de pesos y de etiquetas respecto al export original.

## Capacidades

- Limpieza de transcripciones de voz: eliminacion de muletillas ("um", "uh") y tartamudeos a nivel de token.
- Restauracion de puntuacion sobre el texto transcrito.
- Restauracion de mayusculas.
- Etiquetado token-level con cuatro clases de edicion (mantener, eliminar muletilla, capitalizar, puntuar).
- Ejecucion en dispositivo via ONNX Runtime CPU, sin NPU ni GPU.
- Procesamiento de secuencias de longitud variable sin acolchado.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No realiza conversion de numeros hablados a formato escrito (ITN).
- No realiza autocorrecciones semanticas del hablante.
- Solo ingles.

## Casos de uso

- Dictado en movil: integrado en el teclado o en una app de notas, el modelo limpia cada utterance dictada en el propio dispositivo con latencias de 9 a 21 ms en hardware de gama alta, sin enviar audio ni texto a un servidor.
- Limpieza de transcripciones de reuniones: se aplica sobre la salida de un ASR para eliminar muletillas y restaurar puntuacion y mayusculas antes de mostrar el texto al usuario o guardarlo.
- Subtitulado en tiempo casi real: al escalar con la longitud real de cada frase, permite procesar fragmentos cortos con baja latencia en dispositivos de gama media como el Redmi Note 8 (40 a 88 ms medidos).
- Postprocesado por lotes en el servidor: el mismo fichero ONNX puede ejecutarse con ONNX Runtime en CPU para limpiar grandes volumenes de transcripciones sin necesidad de GPU.
- Aplicaciones de accesibilidad: limpieza de texto dictado para usuarios con dificultades motoras o de habla, donde las muletillas y las repeticiones son frecuentes, con procesamiento local que preserva la privacidad.
- Asistentes de voz embebidos: normalizacion del texto reconocido antes de pasarlo a un modulo de NLU o a un TTS, reduciendo ruido en la entrada.
- Pipelines de datos de voz: preprocesado de corpus transcritos para entrenar o evaluar otros sistemas, eliminando muletillas de forma consistente y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (tipo MMLU, HumanEval o GSM8K) en la informacion disponible; el modelo no es generativo y esas metricas no aplican. El autor si publica latencias medidas en dispositivo real con ONNX Runtime CPU sobre 14 casos de utterance de 10 a 25 palabras:

| Dispositivo | SoC / RAM | Export estatico 256 tokens | `tagger-u8-dyn.onnx` | Aceleracion |
|---|---|---:|---:|---|
| Samsung Galaxy S23 Ultra | Snapdragon 8 Gen 2 (SM8550), 8 GB | 28-40 ms | 9-21 ms (4-9 ms nucleo ORT) | ~2-4x |
| Xiaomi Redmi Note 8 | Snapdragon 665 (ARMv8.0), 3,7 GB | 243-256 ms | 40-88 ms (25-57 ms nucleo ORT) | ~3-6x |

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para CPU. El fichero ONNX ocupa 81,9 MB en disco y su huella en memoria es del mismo orden.
- GPU: no es necesaria; el autor no reporta uso de GPU ni NPU.
- CPU movil: funciona en ARMv8.0 y superiores; medido en Snapdragon 8 Gen 2 y Snapdragon 665.
- Cabe en cualquier dispositivo consumer, incluidos moviles de gama baja con 3,7 GB de RAM.
- Despliegue: ONNX Runtime (CPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 9-21 ms en Galaxy S23 Ultra y 40-88 ms en Redmi Note 8 para utterances de 10 a 25 palabras.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, la unica alternativa documentada es el export ONNX estatico del mismo modelo base (256 tokens fijos), que ofrece las mismas predicciones con mayor latencia en secuencias cortas.

| Modelo | Parametros | Contexto | Latencia medida | Licencia | Formato |
|---|---|---|---|---|---|
| openwave-typurr-dynamic (este) | no disponible | dinamico | 9-21 ms (S23 Ultra) | Apache 2.0 | ONNX INT8 |
| Export ONNX estatico del modelo base | no disponible | 256 tokens fijos | 28-40 ms (S23 Ultra) | Apache 2.0 | ONNX INT8 |
| Alternativas de limpieza de transcripciones | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo admite ingles; no hay soporte multilingue.
- Es un etiquetador de ediciones, no un LLM generativo: no reescribe frases ni corrige errores semanticos del hablante.
- No realiza conversion de numeros hablados a formato escrito (ITN).
- No corrige autocorrecciones del hablante ("quiero decir...").
- Al derivar de un modelo base cuantizado, puede heredar los sesgos del corpus de entrenamiento original, sobre el que no se aporta informacion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir etiquetas erroneas en entradas fuera de dominio (jerga, nombres propios, texto no ingles).
- El rendimiento medido corresponde a utterances de 10 a 25 palabras; no se documenta el comportamiento en secuencias muy largas.
- Licencia Apache 2.0, que permite uso comercial manteniendo la atribucion al modelo base Typurr Edit Tagger.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente nula.
- El modelo se publico con fecha de creacion 2026-12-13 segun los metadatos de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilyes-i-ben/openwave-typurr-dynamic
- Modelo base: https://huggingface.co/JasonIr/typurr-edit-tagger
