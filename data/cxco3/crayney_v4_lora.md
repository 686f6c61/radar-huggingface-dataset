# CXCO3/crayney_v4_lora

## Resumen

Crayney v4 LoRA es un adaptador LoRA de bajo rango publicado por el usuario CXCO3 sobre el modelo japonés de síntesis de voz Irodori-TTS v4.1-Small de Aratako. Su propósito es fijar una voz concreta —masculina-neutra, algo aguda y suave— de forma consistente sin necesidad de audio de referencia, algo que el modelo base no garantiza (sin referencia, genera una voz distinta en cada inferencia). El adaptador añade además control de 20 emociones mediante descripciones textuales en japonés y emojis al inicio de la frase.

Técnicamente es un adaptador PEFT de rango 16 (alpha 32) que ocupa unos 0,1 GB en el repositorio, entrenado sobre 3.724 clips sintéticos (aproximadamente 3,8 horas) generados íntegramente con el propio modelo base, sin grabaciones de personas reales. El modelo está etiquetado como text-to-speech y solo soporta japonés.

Su relevancia es acotada pero clara para el nicho de TTS japonés emocional: demuestra un flujo de trabajo de destilación de voz por LoRA sobre datos sintéticos, con evaluación mediante ASR (Qwen3-ASR) y similitud de hablante (WavLM), y una licencia MIT que permite uso comercial sin restricciones de atribución más allá de la propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Irodori-TTS v4.1-Small; rango 16, alpha 32, módulos `diffusion_attn` |
| Parametros totales | No disponible para el adaptador; el modelo base es "Small" (tamaño exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización del base no se documenta) |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT) |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-to-speech |
| Modelo base | Aratako/Irodori-TTS-v4.1-Small |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Irodori-TTS v4.1-Small, un modelo de texto a voz con componentes de difusión (los módulos objetivo del LoRA son `diffusion_attn`). El LoRA se entrenó con rango 16, alpha 32, durante 4.000 pasos con un tamaño de lote efectivo de 32. No se documenta en la información disponible la arquitectura interna completa del modelo base (backbone, codec de audio, número de parámetros ni longitud de contexto).

El conjunto de entrenamiento es completamente sintético: 20 emociones × 100 frases × 2 tomas = 4.000 clips generados con Irodori-TTS v4.1-Small, filtrados mediante reconocimiento automático del habla (Qwen3-ASR) para verificar la inteligibilidad y mediante similitud de voz (WavLM) para seleccionar las muestras más cercanas a la voz de referencia. Quedaron 3.724 clips de entrenamiento (unas 3,8 horas) y 76 de evaluación. La voz de referencia es a su vez una síntesis generada por el autor con el modelo base, de modo que no hay datos de hablantes reales en el proceso.

En la evaluación con 40 frases y sin audio de referencia, el adaptador obtiene 38/40 de aceptación por ASR y una similitud de 0,895 respecto a la voz de referencia, frente a 0,887 del modelo base con referencia. Es decir, el LoRA iguala o supera ligeramente la consistencia de voz del base, pero sin necesidad de aportar un clip de referencia en cada inferencia.

## Capacidades

- Síntesis de voz en japonés con una voz fija y consistente sin audio de referencia.
- Control de 20 emociones mediante una descripción textual de la forma de hablar y un emoji al inicio de la frase: neutral, joy, fun, angry, sulk, sad, cry, surprise, fear, shy, tease, proud, worry, plead, sleepy, whisper, panic, relief, tender y shout.
- Diseño de voz por caption: el autor recomienda mantener el patrón "descripción de la voz + forma de hablar" que se usó en el entrenamiento.
- Inferencia tanto por línea de comandos (`infer.py`) como mediante interfaz Gradio (`gradio_app_voicedesign.py`).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de texto a voz.
- No hay soporte multilingüe: solo japonés.
- El modelo base introduce una marca de agua de audio (silentcipher) en la salida.

## Casos de uso

- Doblaje y locución de contenido japonés: el adaptador permite generar una voz estable para un personaje concreto a lo largo de múltiples clips sin tener que aportar un audio de referencia en cada generación, algo útil en series, videos o audiolibros.
- Videojuegos y novelas visuales: los 20 estados emocionales cubren reacciones típicas de personajes (alegría, llanto, susurro, grito, timidez), y el control por caption permite guionizar las emociones desde el propio texto del diálogo.
- Audiolibros y narración emocional: la ventana de contexto y la longitud no están documentadas, pero para frases o párrafos cortos el modelo permite modular el tono según el pasaje mediante la descripción de habla.
- Asistentes de voz con personalidad fija: al no requerir referencia, simplifica el despliegue de un asistente con una voz consistente en producción, siempre que el público objetivo sea japonófono.
- Evaluación e investigación en TTS emocional: el repositorio documenta el pipeline completo (síntesis, filtrado por ASR y WavLM) y sirve como referencia reproducible para experimentos de LoRA sobre modelos de voz.
- Prototipado rápido de personajes: la interfaz Gradio y el bajo peso del adaptador (0,1 GB) permiten iterar sobre diseños de voz en local antes de comprometerse con una voz definitiva.
- Generación de datos sintéticos de voz: el propio modelo base se usó para generar el dataset de entrenamiento; el adaptador puede emplearse de forma análoga para producir corpus etiquetados por emoción.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| Aceptacion por ASR (40 frases, sin referencia) | 38/40 | No disponible para el base en las mismas condiciones |
| Similitud de voz con la referencia (WavLM) | 0,895 | 0,887 (modelo base con audio de referencia) |

No se han publicado resultados de benchmarks estándar (MOS, WER, MMLU, etc.) en la información disponible. Las únicas métricas reportadas son las de la evaluación interna descrita arriba.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; el modelo base se descarga automáticamente en la primera ejecución y su tamaño exacto no está documentado.
- El repositorio de inferencia soporta NVIDIA (extra `cu128`), AMD en Linux (extra `rocm`) y CPU (extra `cpu`), por lo que puede ejecutarse sin GPU, aunque la latencia en CPU no está documentada.
- No se especifican VRAM mínima ni GPU recomendadas; al tratarse de un modelo etiquetado como "Small", es plausible que quepa en GPU de consumo, pero no hay datos confirmados en la información disponible.
- Opciones de despliegue documentadas: scripts `infer.py` y `gradio_app_voicedesign.py` del repositorio Irodori-TTS, con gestión de dependencias mediante `uv`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Importante: el código actual de Irodori-TTS (actualizado a v5 el 8 de diciembre de 2026) no carga modelos v4.1 ni este LoRA; hay que hacer `git checkout` al commit `f01c08cd`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|---|
| Crayney v4 LoRA (este) | LoRA sobre Irodori-TTS v4.1-Small | Japonés | Adaptador de 0,1 GB; base no disponible | No disponible | MIT | Voz fija sin referencia, 20 emociones, datos 100 % sintéticos |
| Irodori-TTS v4.1-Small | TTS base | Japonés | No disponible | No disponible | MIT | Sin referencia genera voz distinta en cada inferencia; similitud 0,887 con referencia |
| Irodori-TTS v5 (código actual) | TTS base | Japonés | No disponible | No disponible | No disponible | Rama main del repositorio; incompatible con este LoRA |

No se dispone de datos de otros modelos comparables (por ejemplo, otros TTS japoneses con control emocional) en la información proporcionada.

## Limitaciones y advertencias

- La intensidad de la emoción varía según la frase y la semilla; el autor recomienda regenerar con otra semilla si el resultado no convence.
- En frases muy cortas compuestas solo por interjecciones, o en emociones intensas como llanto o grito, la voz puede alejarse del timbre de referencia.
- Solo japonés; no hay soporte multilingüe.
- El modelo base inserta una marca de agua de audio (silentcipher) en la salida, lo que puede afectar a usos que requieran audio limpio.
- Riesgo de uso indebido: el autor prohíbe explícitamente su uso para suplantar a personas reales, para fraude, difamación o discriminación, y para presentar el audio generado como declaraciones de personas reales. Estas prohibiciones son una declaración del autor, no una cláusula adicional de la licencia MIT.
- El entrenamiento es completamente sintético, por lo que los sesgos del modelo base (no documentados) se heredan; no hay evaluación de sesgos publicada.
- Incompatibilidad de versiones: el código actual del repositorio (v5) no carga este adaptador; es necesario fijar el commit `f01c08cd`.
- No hay datos sobre longitud máxima de texto de entrada, latencia ni requisitos de VRAM.
- El adaptador tiene 26 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de robustez en producción.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/CXCO3/crayney_v4_lora
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Código de inferencia: https://github.com/Aratako/Irodori-TTS (usar el commit `f01c08cd` para v4.1)
