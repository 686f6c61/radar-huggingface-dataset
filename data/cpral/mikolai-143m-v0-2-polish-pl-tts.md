# cpral/MikolAI-143M-v0.2-Polish-PL-TTS

## Resumen

MikołAI 143M v0.2 es un modelo de síntesis de voz (text-to-speech) en polaco desarrollado por el usuario cpral, entrenado desde cero sobre habla sintética generada por el modelo VoxCPM2. Con aproximadamente 143 millones de parámetros y una frecuencia de muestreo de 48 kHz, el modelo produce una única voz masculina sintética y está diseñado para leer texto polaco en bruto sin necesidad de normalización previa del texto de entrada.

La versión v0.2 se entrenó sobre un corpus aproximadamente cuatro veces mayor que la v0.1, con un filtrado adicional que mejora la reproducción de números leídos en voz alta y reduce el ruido de fondo. La arquitectura sigue el diseño BlueTTS / Supertonic (flow matching), e incorpora contexto textual del fragmento anterior para mantener un tono uniforme al leer textos largos, mitigando los cortes perceptibles cada pocos segundos que aparecían en versiones previas.

El modelo es relevante para desarrolladores que necesiten un TTS ligero, de código abierto y específico para polaco, desplegable en hardware modesto gracias a su reducido tamaño (572,4 MB de pesos en safetensors). Se distribuye con licencia OpenMDW 1.1 y una biblioteca de inferencia propia (`mikolai`) que gestiona la división y el ensamblaje automático de fragmentos de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BlueTTS / Supertonic (flow matching) |
| Parametros totales | 143.078.869 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los pesos generan clips de ~25 segundos; el contexto textual del fragmento anterior se usa para continuidad de tono) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl) |
| Licencia | OpenMDW 1.1 (etiquetada como `other` en la model card) |
| Formato de pesos | safetensors (model.safetensors, 572,4 MB); salida de audio en Opus, WAV o FLAC |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura BlueTTS / Supertonic, un diseño basado en flow matching para la generación de formas de onda de audio a 48 kHz. Consta de 143 millones de parámetros y está entrenado desde cero sobre un conjunto de datos de habla sintética generada por VoxCPM2, compuesto por tres subconjuntos publicados por RockTheBoat: `VoxCPM2-pol-one-voice-partia1-czyste`, `VoxCPM2-pol-one-voice-partia2-czyste` y `VoxCPM2-pol-one-voice-liczby-slownie-czyste2`. La v0.2 utilizó aproximadamente cuatro veces más datos que la v0.1, con un filtrado adicional orientado a mejorar la lectura de números y reducir el ruido.

Una innovación destacable es el uso de historial textual (y opcionalmente historial de audio previo, marcado como WIP) como contexto durante la síntesis, lo que permite mantener un tono homogéneo a lo largo de textos largos. Los pesos generan clips de audio de hasta aproximadamente 25 segundos, por lo que la biblioteca de inferencia divide el texto y ensambla los fragmentos. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz mono-hablante en polaco a 48 kHz con una única voz masculina sintética.
- Lectura de texto polaco en bruto, incluyendo números leídos en voz alta con calidad mejorada en v0.2.
- Mantenimiento de tono uniforme en textos largos mediante contexto textual del fragmento anterior.
- Generación de clips individuales de hasta ~25 segundos; el ensamblaje de fragmentos lo realiza la biblioteca `mikolai`.
- Parámetros de inferencia ajustables: `cfg` (guidance) y `kroki` (número de pasos de flow matching, por ejemplo 8 u 16).
- Exportación de audio en Opus (64 kbit/s), WAV o FLAC.
- No soporta tool calling, function calling, agentes, visión ni audio de entrada; es exclusivamente TTS.
- Capacidad multilingüe: únicamente polaco.

## Casos de uso

- Audiolibros y lectura de ficción: el modelo puede convertir textos largos de decenas de miles de caracteres (la model card demuestra 55.743 caracteres en 50 minutos de audio) en narración continua, manteniendo el tono gracias al contexto textual del fragmento anterior.
- Sistemas de atención telefónica en polaco: lectura dinámica de mensajes y confirmaciones de citas, como el ejemplo de la model card sobre una cita de peluquería, con salida Opus de 64 kbit/s adecuada para telefonía.
- Accesibilidad web: conversión de artículos y contenido textual polaco a voz para lectores de pantalla o servicios de audio-accesibilidad, aprovechando el tamaño reducido del modelo para despliegue en servidor modesto.
- Locución de contenido para redes y pódcast: generación de narraciones en polaco a 48 kHz con una voz consistente, exportable a WAV o FLAC para postproducción.
- Pruebas de voz en asistentes conversacionales: integración como capa TTS en pipelines de diálogo en polaco, con control de `cfg` y pasos para ajustar velocidad y calidad.
- Lectura de documentos y notificaciones: síntesis de avisos, correos o mensajes del sistema en polaco, incluyendo cifras y números, gracias a la mejora específica de v0.2 en la lectura de números.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos de 572,4 MB en safetensors, la huella en memoria es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU consumer con al menos ~2 GB de VRAM libre debería ser suficiente, aunque no se confirma.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas tipo RTX 3060, RTX 4060 o superiores, dado el tamaño del modelo.
- Opciones de despliegue: biblioteca oficial `mikolai` (paquete wheel `mikolai-0.2.0-py3-none-any.whl`) con API Python (`MikolAI.from_pretrained`, `synteza`, `zapisz`) y CLI (`mikolai --repo ...`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card menciona que con `cfg=1.0` y `kroki=8` se obtiene audio "más rápido pero algo peor", sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| MikołAI 143M v0.2 | 143 M | no disponible (clips ~25 s) | pl | OpenMDW 1.1 | safetensors |
| MikołAI 109M v0.1 (mismo autor) | ~109 M | no disponible | pl | no disponible en la informacion | safetensors |
| VoxCPM2 (generador del dataset) | no disponible | no disponible | pl (entre otros) | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo mono-hablante y mono-idioma: solo polaco y una única voz masculina sintética; no permite clonación ni selección de voz.
- Entrenado sobre habla sintética generada por VoxCPM2, por lo que puede heredar artefactos o sesgos acústicos del modelo generador.
- Los pesos generan clips de hasta ~25 segundos; es imprescindible dividir y ensamblar el texto, lo que puede introducir discontinuidades si no se usa la biblioteca oficial.
- El soporte de historial de audio previo está marcado como WIP (en desarrollo).
- Riesgo de errores de pronunciación en palabras extranjeras, siglas o dominios especializados no cubiertos por el corpus.
- Licencia OpenMDW 1.1: conviene revisar el archivo LICENSE antes de uso comercial, ya que la model card la etiqueta como `other`.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Proyecto de autor individual con 48 descargas y 0 likes en el momento de la consulta; soporte y mantenimiento no garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/cpral/MikolAI-143M-v0.2-Polish-PL-TTS
- Biblioteca de inferencia: https://github.com/adamo1139/mikolai
- Repositorio de entrenamiento y experimentos: https://github.com/adamo1139/syntezujemy_polska_mowe
- Modelo predecesor v0.1: https://huggingface.co/cpral/MikolAI-109M-v0.1-Polish-PL-TTS-Preview
- Dataset partia1: https://huggingface.co/datasets/RockTheBoat/VoxCPM2-pol-one-voice-partia1-czyste
- Dataset partia2: https://huggingface.co/datasets/RockTheBoat/VoxCPM2-pol-one-voice-partia2-czyste
- Dataset números: https://huggingface.co/datasets/RockTheBoat/VoxCPM2-pol-one-voice-liczby-slownie-czyste2
