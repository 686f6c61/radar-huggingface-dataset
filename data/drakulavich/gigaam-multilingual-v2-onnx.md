# drakulavich/gigaam-multilingual-v2-onnx

## Resumen

`drakulavich/gigaam-multilingual-v2-onnx` es un paquete de conversion a ONNX en precision int8 del modelo de reconocimiento automatico del habla (ASR) GigaAM-Multilingual-v2, desarrollado originalmente por el equipo Giga (ai-sage). El modelo base es un sistema ASR end-to-end de tipo RNN-T (transducer) entrenado para transcribir voz en 22 idiomas, con especial foco en ruso y otras lenguas de la esfera postsovietica. Esta variante no introduce cambios en los pesos: cada archivo es identico byte a byte al de la fuente original, y solo reorganiza los artefactos para su consumo desde `kesha-voice-kit` en Linux y Windows.

La relevancia de esta ficha es practica: ofrece una via de despliegue en CPU mediante ONNX Runtime sin dependencias de frameworks de Python pesados, algo util para aplicaciones de escritorio y pipelines de transcripcion locales. El repositorio ocupa 0,8 GB e incluye el encoder, el decodificador `e2e`, la red conjunta (joint) en int8, el vocabulario, la configuracion y el grafo de extraccion de caracteristicas acusticas `gigaam_v4.onnx` tomado del paquete `onnx-asr` 0.13.0.

Conviene subrayar que se trata de una redistribucion no oficial: ni los autores de GigaAM ni el autor de `onnx-asr` la respaldan. Para uso desde Python con precision fp32 o fp16 y con la cabeza `raw`, el propio autor recomienda acudir al repositorio fuente con `onnx-asr`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer): encoder + decodificador `e2e` + red joint |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; limite de entrada de 400 s de audio (`max_audio_samples`), con perdida de palabras en pasadas largas |
| Tipos de cuantizacion | int8 (esta variante ONNX); fp32 y fp16 disponibles en el repositorio fuente |
| Idiomas soportados | 22: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

El modelo base GigaAM-Multilingual-v2 emplea una arquitectura RNN-T, un esquema transducer habitual en ASR que combina un encoder acustico, un predictor o decodificador de texto y una red conjunta que modela la alineacion entre ambos. En esta distribucion ONNX, el encoder, el decodificador `e2e` y la red joint se exportan en int8, junto con el vocabulario `e2e` y un grafo separado, `gigaam_v4.onnx`, responsable de calcular las caracteristicas acusticas de entrada a partir del audio bruto. Ese grafo procede del wheel `onnx-asr` 0.13.0 publicado en PyPI por Ilya Stupakov.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales del modelo base en la informacion proporcionada. El autor de esta conversion indica explicitamente que no ha modificado ningun archivo respecto a la fuente `istupakov/gigaam-multilingual-v2-onnx` (revision `0e92fa547f4432217d92cbe3540dd909b8a7f98b`), por lo que las caracteristicas de entrenamiento deben consultarse en la model card de ai-sage.

## Capacidades

- Transcripcion de voz a texto (ASR) end-to-end en 22 idiomas, con enfasis en ruso y lenguas de la region: kazajo, kirguis, uzbeco, bielorruso, bashkir, georgiano, armenio, rumano, turcomano, azeri, tayiko, aleman, italiano, neerlandes, polaco, portugues, tatar, frances, espanol e ingles.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU ni de stack de PyTorch.
- Ejecucion local en Linux y Windows a traves de `kesha-voice-kit`.
- Entrada de audio de hasta 400 s por pasada (`max_audio_samples`), aunque con degradacion en pasadas largas.
- No se documentan capacidades de traduccion, diarizacion de hablantes, puntuacion, marcas de tiempo ni tool calling en la informacion disponible.

## Casos de uso

- Transcripcion local de reuniones y notas de voz en escritorio: el paquete ONNX int8 permite integrar ASR en aplicaciones Linux o Windows sin GPU, troceando el audio en segmentos cortos para evitar la perdida de palabras documentada en pasadas largas.
- Subtitulado de contenido en ruso y lenguas postsovieticas: el soporte de 22 idiomas cubre escenarios donde los modelos occidentales rinden peor, como kazajo, kirguis o tatar.
- Asistentes de voz offline con requisitos de privacidad: al ejecutarse en CPU con ONNX Runtime, el audio no sale del equipo, lo que encaja en entornos sanitarios, legales o corporativos con datos sensibles.
- Pipelines de transcripcion por lotes en servidores sin GPU: el formato ONNX int8 reduce el consumo de memoria y permite procesar archivos en paralelo en maquinas modestas.
- Indexacion y busqueda de archivos de audio en archivos historicos: transcripcion masiva de grabaciones en multiples idiomas para generar texto buscable.
- Prototipado rapido en Python con `onnx-asr`: el autor recomienda acudir al repositorio fuente para obtener fp32, fp16 y la cabeza `raw`, util cuando se necesita mayor precision o acceso a salidas intermedias.
- Integracion en herramientas de accesibilidad: dictado por voz en sistemas operativos de escritorio con soporte multilingue, aprovechando la licencia MIT para redistribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU; el repositorio completo ocupa 0,8 GB en disco, y los pesos int8 reducen la huella en memoria frente a fp32 (no se detalla el pico de RAM).
- GPU recomendadas: no disponible; el paquete esta orientado a inferencia en CPU via ONNX Runtime.
- Cabe en cualquier equipo consumer: al ejecutarse en CPU, no requiere GPU dedicada; el limite practico es la RAM disponible y la velocidad del procesador.
- Opciones de despliegue: ONNX Runtime (integrado en `kesha-voice-kit`), `onnx-asr` para uso desde Python; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| drakulavich/gigaam-multilingual-v2-onnx | no disponible | 400 s de audio | 22 | MIT | ONNX int8 |
| ai-sage/GigaAM-Multilingual-v2 | no disponible | no disponible | 22 | MIT | pesos originales |
| istupakov/gigaam-multilingual-v2-onnx | no disponible | 400 s de audio | 22 | MIT | ONNX (fp32, fp16, int8) |

El modelo base y la conversion de `istupakov` son las referencias directas; esta variante se limita a empaquetar los archivos int8 junto al grafo de caracteristicas `gigaam_v4.onnx` para `kesha-voice-kit`. No se dispone de datos de rendimiento comparado con otros sistemas ASR como Whisper en la informacion proporcionada.

## Limitaciones y advertencias

- Redistribucion no oficial: ni los autores de GigaAM ni el autor de `onnx-asr` respaldan este repositorio.
- Perdida de palabras en pasadas largas: el autor advierte explicitamente que el modelo omite palabras en transcripciones extensas, por lo que hay que trocear el audio antes de transcribir. El limite de 400 s de `max_audio_samples` es solo un tope de entrada, no una garantia de calidad.
- Solo int8: esta variante no incluye fp32, fp16 ni la cabeza `raw`; para esos casos hay que usar el repositorio fuente con `onnx-asr`.
- Riesgo de alucinacion y errores de transcripcion: no se documentan tasas de error (WER) en la informacion disponible.
- Cobertura desigual por idioma: aunque se listan 22 idiomas, no se detalla el rendimiento por lengua; el enfasis del modelo base esta en ruso y lenguas de la region.
- Sin datos de sesgos: no se proporciona informacion sobre sesgos acusticos o dialectales.
- Licencia MIT: permite uso comercial y redistribucion, pero conserva los avisos de copyright de Giga (2026) y de Ilya Stupakov (2025) para el grafo de caracteristicas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/drakulavich/gigaam-multilingual-v2-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Fuente de los archivos ONNX: https://huggingface.co/istupakov/gigaam-multilingual-v2-onnx
- Proyecto kesha-voice-kit: https://github.com/drakulavich/kesha-voice-kit
- Proyecto onnx-asr: https://github.com/istupakov/onnx-asr
