# Aminovic06/whisper-small-kabyle-ONNX

## Resumen

Whisper-small kabyle ONNX es una version cuantizada a 8 bits del modelo de reconocimiento automatico del habla Aminovic06/whisper-small-kabyle, adaptado al kabyle (codigo ISO `kab`). Lo desarrolla el usuario Aminovic06 y esta pensado para ejecutarse directamente en el navegador mediante Transformers.js, lo que lo hace adecuado para aplicaciones web de transcripcion sin backend de inferencia.

La version ONNX reduce el peso del modelo de 967 Mo a 287 Mo (un 70 % menos), a cambio de un pequeno deterioro de calidad: en 500 frases del conjunto de test de Common Voice 22, el WER sube del 29,7 % al 31,1 % y el CER del 10,9 % al 11,6 %. La arquitectura de base es Whisper-small de OpenAI, un encoder-decoder transformer de unos 244 millones de parametros, pero el modelo no publica su ficha tecnica completa en este repositorio.

Es relevante para desarrolladores que necesitan transcripcion de voz de bajo recurso en entornos cliente, sin servidor, y para la comunidad de lenguas minorizadas (bereber/kabyle), donde los modelos ASR desplegables en navegador siguen siendo escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper-small (encoder-decoder transformer, derivado de OpenAI Whisper-small) |
| Parametros totales | no disponible (Whisper-small base: aproximadamente 244 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado a 8 bits (q8) |
| Idiomas soportados | kab (kabyle); usa el token de idioma de hausa durante la inferencia |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (transformers.js) |

## Arquitectura y entrenamiento

El repositorio es una version optimizada para navegador del modelo Aminovic06/whisper-small-kabyle, a su vez derivado de Whisper-small. La arquitectura subyacente es el encoder-decoder transformer de Whisper: el encoder procesa audio a 16 kHz y el decoder genera texto, con tokens especiales de tarea (`transcribe`) y de idioma. En esta variante los pesos se han exportado a ONNX y cuantizado a 8 bits para su ejecucion con Transformers.js.

La ficha original no detalla en este repositorio los datos de entrenamiento (numero de tokens, composicion del dataset, uso de fine-tuning o tecnicas de RL, etc.); el autor remite a la ficha del modelo original. Un detalle relevante para la inferencia es que el modelo fue entrenado usando el token de idioma de hausa para el kabyle, por lo que la llamada debe mantener `language: "hausa"` y `task: "transcribe"`.

## Capacidades

- Reconocimiento automatico del habla (ASR) para audio en kabyle, con salida en texto.
- Transcripcion de audio de una sola pasada; el modelo usa la tarea `transcribe`.
- Ejecucion en navegador mediante Transformers.js (WebAssembly/WebGPU segun entorno), sin servidor de inferencia.
- Entrada de audio como array de tipo `Float32Array` muestreado a 16 kHz.
- Soporte limitado a un único idioma (kabyle); no es multilingüe en esta adaptacion.
- No se documentan capacidades de traduccion, diarizacion, timestamps o tool calling en la informacion disponible.

## Casos de uso

- Aplicacion web de transcripcion en cliente: un desarrollador puede cargar el modelo ONNX en el navegador y transcribir grabaciones de usuarios sin enviar audio a un servidor, gracias a que pesa 287 Mo y corre con Transformers.js.
- Aplicaciones educativas para el aprendizaje del kabyle: transcripcion de material oral para generar subtitulos o ejercicios de comprension de audio de forma local.
- Subtitulado de videos o podcasts en kabyle: procesado por lotes con el modelo cuantizado para obtener transcripciones aproximadas que luego se corrigen manualmente, dado el WER del 31 %.
- Digitalizacion de archivos orales comunitarios: proyectos de preservacion de lengua y cultura bereber que transcriben grabaciones historicas en entornos sin GPU dedicada.
- Herramientas de accesibilidad: transcripcion en vivo de entrevistas o conversaciones para personas con dificultades auditivas, integrada en una web sin coste de infraestructura.
- Investigacion en ASR de bajos recursos: linea base rapida y reproducible para comparar metodologias de adaptacion de Whisper a lenguas minorizadas, con el modelo original como referencia.

## Benchmarks y rendimiento

Evaluacion sobre 500 frases del conjunto de test de Common Voice 22 (kabyle), segun la model card:

| Metrica | Modelo original | Version ONNX q8 (Transformers.js) |
|---|---|---|
| WER | 29,7 % | 31,1 % |
| CER | 10,9 % | 11,6 % |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamanos: 287 Mo la version ONNX 8 bits frente a 967 Mo del modelo original.
- Inferencia en navegador: cabe en consumidores estandar gracias a su baja huella (pocas centenas de MB de memoria).
- VRAM estimada: no disponible; para Whisper-small en precision baja se situa tipicamente en el rango de 1-2 GB, pero el autor no aporta cifras.
- GPU recomendadas: no se especifican; la ejecucion de transformers.js no requiere GPU dedicada, aunque puede acelerarse con WebGPU en navegadores compatibles.
- Opciones de despliegue: Transformers.js (libreria declarada); al ser ONNX de Whisper, podria ejecutarse tambien con ONNX Runtime en otros entornos, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativa con otros modelos kabyle ASR en la informacion proporcionada. Como referencias contextuales:

| Modelo | Parametros | Contexto | License | Disponibilidad |
|---|---|---|---|---|
| Aminovic06/whisper-small-kabyle-ONNX | no disponible (base Whisper-small, aprox. 244 M) | no disponible | Apache 2.0 | Hugging Face, ONNX para navegador |
| Aminovic06/whisper-small-kabyle | no disponible | no disponible | no disponible | Hugging Face |
| Otros ASR kabyle | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El WER del 31,1 % implica que aproximadamente una de cada tres palabras puede ser erronea; no es adecuado para transcripciones criticas sin revision humana.
- El modelo espera el token de idioma de hausa (`language: "hausa"`) para transcribir kabyle; usar `kab` u otro token puede degradar el resultado o fallar.
- Es un modelo especifico para kabyle; no debe usarse para castellano ni otros idiomas.
- La cuantizacion a 8 bits introduce una perdida de calidad medible respecto al modelo original.
- No se documentan sesgos conocidos, riesgo de alucinacion en segmentos sin voz ni limites de duracion del audio en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y sin garantias.
- La model card esta redactada en frances y no incluye detalles de entrenamiento; conviene consultar la ficha del modelo original antes de llevarlo a produccion.
- La dependencia de Transformers.js limita la integracion a ecosistemas JavaScript/TypeScript o navegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aminovic06/whisper-small-kabyle-ONNX
- Modelo original: https://huggingface.co/Aminovic06/whisper-small-kabyle
- Transformers.js: https://huggingface.co/docs/transformers.js
- Dataset Common Voice 22: https://commonvoice.mozilla.org/
- Whisper (OpenAI, trabajo original): https://github.com/openai/whisper
