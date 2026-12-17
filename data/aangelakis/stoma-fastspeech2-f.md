# aangelakis/stoma-fastspeech2-F

## Resumen

STOMA voice F es un modelo de sintesis de voz (text-to-speech) para griego moderno, desarrollado por el autor de Hugging Face aangelakis a partir del corpus STOMA. Se trata de un sistema acustico FastSpeech2 entrenado desde cero que se combina con un vocoder HiFi-GAN entrenado sobre la voz femenina principal del corpus. Es un modelo ligero, con 51,08 millones de parametros en total y un tamano de repositorio de 0,2 GB, lo que lo hace adecuado para despliegue en entornos con recursos limitados.

El modelo resuelve la necesidad de sintesis de voz en griego moderno con una calidad de estudio, usando grabaciones de habla leida del corpus STOMA (4.674 clips, 7 horas y 46 minutos). La entrada se procesa mediante fonemas de espeak-ng para griego con marcas de acento, y la salida es audio mono a 22.050 Hz. Es relevante porque forma parte de una familia de seis voces (F, M, F1, F2, M1, M2) que cubren voces femeninas y masculinas, y porque su licencia CC BY 4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (modelo acustico) + HiFi-GAN (vocoder) |
| Parametros totales | 51,08 M (37,16 M FastSpeech2 + 13,93 M HiFi-GAN generador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | griego moderno (el) |
| Licencia | CC BY 4.0 |
| Formato de pesos | no disponible (repositorio ESPnet, 204,71 MB en ficheros) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de dos etapas propia de los sistemas TTS neuronales: un modelo acustico FastSpeech2 que predice mel-espectrogramas a partir de fonemas, y un vocoder HiFi-GAN que convierte esos mel-espectrogramas en forma de onda. El FastSpeech2 se entreno desde cero con duraciones obtenidas de un profesor Tacotron2, y el vocoder HiFi-GAN se entreno sobre la voz femenina principal del corpus. La entrada son fonemas de espeak-ng para griego con marcas de acento, y la salida es audio mono a 22.050 Hz.

Los datos de entrenamiento proceden del corpus STOMA: 4.674 clips de habla leida con una duracion total de 7 horas, 46 minutos y 21 segundos, con una frecuencia fundamental media (F0) de 195,53 Hz para esta voz femenina. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Sintesis de voz (text-to-speech) en griego moderno a partir de texto.
- Generacion de audio mono a 22.050 Hz con calidad de estudio.
- Procesamiento de texto mediante fonemas de espeak-ng para griego con marcas de acento.
- Parte de una familia de seis voces (F, M, F1, F2, M1, M2) con voces femeninas y masculinas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).
- No dispone de capacidades de vision, audio de entrada ni modo thinking.

## Casos de uso

- Asistentes de voz en griego: el modelo puede sintetizar respuestas de un asistente conversacional en griego moderno, integrandose en pipelines de TTS para generar audio a partir de texto generado por un LLM.
- Audiolibros y lectura de contenido: gracias a los 22.050 Hz de salida y a las 7 horas y 46 minutos de habla leida de entrenamiento, es adecuado para narrar textos largos en griego con una voz femenina consistente.
- Accesibilidad para personas con discapacidad visual: puede convertir articulos, noticias o documentos en griego a audio, aprovechando su ligereza (51,08 M de parametros) para ejecutarse en dispositivos con recursos limitados.
- Sistemas de atencion telefonica automatizada: el modelo puede generar mensajes pregrabados dinamicos en griego para menus de IVR y respuestas de voz en call centers.
- Generacion de contenido educativo: sintetizacion de lecciones, vocabulario o ejercicios de pronunciacion en griego moderno para plataformas de aprendizaje de idiomas.
- Prototipado de interfaces de voz: al requerir solo 0,2 GB de repositorio y ejecutarse con ESPnet, es util para desarrollar y validar prototipos de interfaces de voz en griego antes de pasar a sistemas de mayor escala.
- Doblaje y locucion de bajo coste: generacion de locuciones sinteticas para videos, presentaciones o contenido multimedia en griego, con la advertencia de indicar que el audio es sintetico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 51,08 M de parametros totales (204,71 MB en ficheros), la huella en memoria es muy reducida y cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (por ejemplo, GTX 1050, RTX 3060, RTX 4090), dado su reducido tamano.
- Opciones de despliegue: ESPnet (espnet2.bin.tts_inference.Text2Speech), con dependencias torch, espnet, espnet_model_zoo, pyworld, phonemizer, h5py, soundfile y parallel_wavegan; requiere espeak-ng instalado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STOMA voice F (este modelo) | 51,08 M | no aplica (TTS) | sin benchmarks publicados | CC BY 4.0 | Hugging Face (ESPnet) |
| STOMA voice M | no disponible | no aplica (TTS) | sin benchmarks publicados | CC BY 4.0 | Hugging Face |
| STOMA voice F1 / F2 | no disponible | no aplica (TTS) | sin benchmarks publicados | CC BY 4.0 | Hugging Face |
| STOMA voice M1 / M2 | no disponible | no aplica (TTS) | sin benchmarks publicados | CC BY 4.0 | Hugging Face |

No se dispone de datos de benchmarks ni de parametros de las otras voces de la familia STOMA en la informacion proporcionada; las alternativas mas cercanas son las otras cinco voces del mismo corpus, con las que comparte arquitectura y licencia.

## Limitaciones y advertencias

- Solo griego moderno: palabras en ingles, abreviaturas y numeros inusuales pueden pronunciarse incorrectamente.
- Entrenado con habla leida, por lo que no es adecuado para entrega conversacional ni altamente emocional.
- La voz pertenece a un hablante real: no debe usarse para suplantar a nadie ni para enganar, y debe indicarse que el audio es sintetico al compartirlo.
- Riesgo de alucinacion: no aplica en el sentido habitual de LLM, pero la pronunciacion de texto fuera de dominio puede ser incorrecta.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion; es necesario citar el articulo del corpus STOMA.
- Caveat para produccion: requiere espeak-ng instalado y, en Windows, configurar la variable PHONEMIZER_ESPEAK_LIBRARY con la ruta de libespeak-ng.dll; tambien requiere un parche de compatibilidad (scipy.signal.kaiser = scipy.signal.windows.kaiser) para parallel_wavegan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/stoma-fastspeech2-F
- Corpus STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Voz M: https://huggingface.co/aangelakis/stoma-fastspeech2-M
- Voz F1: https://huggingface.co/aangelakis/stoma-fastspeech2-F1
- Voz F2: https://huggingface.co/aangelakis/stoma-fastspeech2-F2
- Voz M1: https://huggingface.co/aangelakis/stoma-fastspeech2-M1
- Voz M2: https://huggingface.co/aangelakis/stoma-fastspeech2-M2
- espeak-ng: https://github.com/espeak-ng/espeak-ng
- Articulo del corpus STOMA: Raptakis et al., "STOMA: A Multi-Speaker Greek Speech Corpus", Language Resources and Evaluation, Springer, 2026 (aceptado para publicacion).
