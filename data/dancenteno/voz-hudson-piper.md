# Dancenteno/voz-hudson-piper

## Resumen

Voz Hudson (Piper, English) es un modelo de síntesis de voz (text-to-speech) en formato Piper, desarrollado por el usuario Dancenteno, que reproduce una voz masculina sintética de narrador documental: grave, madura, pausada y con un tono de asombro contenido. Está pensado como la voz de narración en inglés de la aplicación DriveRead y se distribuye como un modelo `medium` de Piper a 22.050 Hz, con un único hablante y pesos en ONNX.

El modelo resuelve un caso de uso muy concreto: disponer de una voz narradora consistente, de calidad aceptable y con licencia permisiva para integrarla en una aplicación de lectura o narración en inglés. Su relevancia práctica radica en que Piper es un motor TTS ligero, ejecutable en CPU, con un formato de pesos compacto (el repositorio ocupa unos 0,1 GB), lo que facilita el despliegue local sin GPU.

No es un modelo de lenguaje ni un sistema multimodal: es exclusivamente un modelo acústico TTS. La información disponible no incluye detalles sobre el número de parámetros ni sobre métricas objetivas de calidad más allá de la referencia al checkpoint con mejor MOS durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper `medium` (modelo acústico TTS neuronal, single speaker) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS; entrada de texto por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | inglés (`en`, variante `en_US`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`en_US-hudson-mejor_mos-medium.onnx` y `en_US-hudson-ultimo-medium.onnx`, cada uno con su `.onnx.json`) |

Datos adicionales: frecuencia de muestreo de 22.050 Hz, un solo hablante, librería `onnx`, pipeline `text-to-speech`, tamaño del repositorio 0,1 GB.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de los modelos `medium` de Piper (proyecto piper1-gpl de OHF-voice), un sistema TTS neuronal ligero que convierte texto en audio a 22.050 Hz. Se trata de un modelo de un solo hablante, por lo que no requiere embeddings de hablante ni condicionamiento de estilo en tiempo de inferencia.

El proceso de creación documentado por el autor consta de cuatro pasos: primero se diseñó la voz con Qwen3-TTS (VoiceDesign, Apache 2.0) a partir de una descripción textual ("narrador documental masculino, grave, maduro, lento y constante, con asombro contenido"); después se generaron clips leyendo frases en inglés procedentes de Common Voice (CC0); esos clips se filtraron con Whisper large-v3; y finalmente se ajustó un modelo Piper `medium` partiendo del checkpoint de dominio público `ljspeech` de `rhasspy/piper-checkpoints`. El entrenamiento se prolongó durante 800 épocas, de las que se publican dos checkpoints: el de mejor puntuación MOS (`mejor_mos`) y el de comprobación final (`ultimo`).

Se trata, por tanto, de una voz completamente sintética que no imita a ninguna persona real. No se documentan en la información disponible detalles sobre el número de tokens de audio, la composición exacta del dataset ni técnicas de entrenamiento adicionales como RLHF o DPO (no aplicables en este tipo de modelo).

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto plano, con salida en audio WAV a 22.050 Hz.
- Voz única de narrador documental: tono grave, ritmo pausado y constante.
- Ejecución local mediante la librería `piper-tts` (comando `python -m piper`), sin necesidad de GPU.
- Formato ONNX acompañado de fichero de configuración `.onnx.json`, lo que facilita la integración en aplicaciones.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking: no es un modelo de lenguaje.
- No soporta visión ni audio de entrada; únicamente texto como entrada y audio como salida.
- Capacidad multilingüe limitada al inglés (`en_US`); no se documentan otros idiomas.
- No se documenta control de prosodia, emoción ni velocidad ajustable más allá de los parámetros propios del motor Piper.

## Casos de uso

- Narración de artículos y documentos en la aplicación DriveRead: el modelo se integra en la sección de narración en inglés de la app para leer en voz alta contenido textual con una voz documental consistente y de licencia permisiva.
- Audiolibros y relatos cortos: su timbre grave y ritmo pausado encaja con la lectura de ficción narrativa o no ficción en inglés, generando audio por frases mediante `piper-tts`.
- Contenido divulgativo y documental para vídeo o pódcast: permite generar locuciones en off sin contratar voz humana, ejecutando el modelo en local sobre CPU.
- Accesibilidad y lectura asistida: integración en lectores de pantalla o herramientas de apoyo para convertir texto en inglés en audio comprensible en dispositivos sin GPU.
- Prototipado rápido de asistentes de voz: al ser un modelo ONNX ligero (0,1 GB), sirve para validar pipelines TTS en entornos de desarrollo antes de escalar a voces comerciales.
- Generación de audio para aplicaciones offline: su reducido tamaño y su ejecución en CPU permiten empaquetarlo en aplicaciones de escritorio o móviles que funcionen sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona que uno de los checkpoints publicados (`en_US-hudson-mejor_mos-medium.onnx`) corresponde al de mejor puntuación MOS durante las 800 épocas de entrenamiento, pero no se incluye el valor numérico de dicha métrica ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma estricta; Piper está diseñado para ejecutarse en CPU. Al tratarse de un modelo `medium` con pesos ONNX y un repositorio de 0,1 GB, el consumo de memoria es reducido (del orden de cientos de MB, aunque no se documenta una cifra exacta).
- GPU recomendadas: no se requieren GPU; el modelo puede ejecutarse en CPU. No se documentan recomendaciones específicas de GPU (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer e incluso en CPU, aunque no se documentan requisitos mínimos concretos.
- Opciones de despliegue: `piper-tts` (instalación vía `pip install piper-tts` y ejecución con `python -m piper -m <modelo>.onnx -f out.wav`), así como cualquier runtime compatible con ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, este modelo pertenece a la familia de voces Piper `medium` a 22.050 Hz (como las voces públicas de Piper derivadas de `ljspeech`), pero no se han publicado comparaciones objetivas con ellas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voz Hudson (Piper, English) | no disponible | no aplica (TTS) | sin benchmarks publicados | Apache 2.0 | Hugging Face (`Dancenteno/voz-hudson-piper`) |
| Voces Piper `medium` públicas (p. ej. derivadas de ljspeech) | no disponible | no aplica (TTS) | no disponible | según voz (ljspeech es dominio público) | `rhasspy/piper-checkpoints` |
| Alternativas TTS neuronales comerciales | no disponible | no aplica (TTS) | no disponible | propietaria | no disponible |

## Limitaciones y advertencias

- Voz sintética: no imita a ninguna persona real, pero su uso debe respetar la licencia Apache 2.0 y las condiciones de la aplicación en la que se integre.
- Sesgos conocidos: no se documentan sesgos específicos; al ser una voz de un solo hablante y en inglés, no cubre otras variantes lingüísticas ni acentos.
- Riesgo de alucinación: no aplica en el sentido de un LLM, pero un modelo TTS puede producir errores de pronunciación, entonación o artefactos acústicos en textos complejos (nombres propios, siglas, números); no se documenta su comportamiento en esos casos.
- Limitaciones de idioma: únicamente inglés (`en_US`); no se documenta soporte para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; conviene revisar las condiciones del proyecto Piper (piper1-gpl) y de los datos de origen (Common Voice CC0, ljspeech de dominio público).
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se publican métricas objetivas de calidad (MOS numérico, WER de transcripción inversa); se recomienda evaluar la voz en el dominio concreto antes de desplegarla. Además, el autor publica dos checkpoints (`mejor_mos` y `ultimo`) sin documentar cuál es el recomendado para producción más allá del nombre.
- El modelo se creó con Qwen3-TTS (VoiceDesign) para generar los datos de entrenamiento; conviene verificar que el uso de esa herramienta y de los clips generados cumple con las condiciones de la licencia Apache 2.0 en el contexto de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Dancenteno/voz-hudson-piper
- Proyecto Piper (piper1-gpl): https://github.com/OHF-voice/piper1-gpl
- Checkpoints de Piper: `rhasspy/piper-checkpoints` (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Common Voice (CC0): referenciado en la model card; no se proporciona URL directa en la información disponible
- Qwen3-TTS (VoiceDesign, Apache 2.0): referenciado en la model card; no se proporciona URL directa en la información disponible
