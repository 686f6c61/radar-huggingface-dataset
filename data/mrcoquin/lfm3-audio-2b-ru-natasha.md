# MrCoquin/LFM3-Audio-2B-ru-natasha

## Resumen

LFM3-Audio-2B-ru-natasha es un ajuste fino (fine-tune) del modelo multimodal de audio LiquidAI/LFM3-Audio-2B, publicado por el usuario MrCoquin, que le dota de una voz femenina rusa concreta (Natasha) y mejora su pronunciacion en ese idioma. El modelo base no incluye el ruso entre sus 18 idiomas de voz, por lo que este derivado corrige tanto el acento como la tasa de errores en texto ruso. Con 2.002.332.928 parametros, se distribuye en formato safetensors y se ejecuta mediante la libreria transformers con codigo propio (`trust_remote_code=True`).

El modelo resuelve un problema muy concreto: la sintesis de voz en ruso con una voz natural, con opcion de marcar el acento prosodico mediante el prefijo `+` antes de la vocal acentuada, lo que resulta util en palabras y nombres ambiguos. Esta pensado para casos de lectura de texto (TTS) y no como un modelo de proposito general.

Es relevante porque demuestra el ajuste comunitario de un modelo de audio de tipo Liquid Foundation Model (LFM3) hacia un unico idioma y timbre de voz, con una metodologia de evaluacion reproducible basada en reconocimiento automatico (GigaAM v4) y comparacion de embedding de locutor (ECAPA). La version es la primera y el propio autor advierte de un acento extranjero residual en algunas frases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm3_audio (modelo multimodal de audio Liquid, codigo personalizado) |
| Parametros totales | 2.002.332.928 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bfloat16 recomendado por el autor) |
| Idiomas soportados | ruso (ru) |
| Licencia | lfm1.0 (licencia "other" con nombre lfm1.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de LiquidAI/LFM3-Audio-2B, un modelo multimodal de audio de la familia LFM3 de LiquidAI, accesible en transformers mediante `AutoModelForMultimodalLM` y `AutoProcessor` con `trust_remote_code=True`. La generacion de audio se realiza en dos fases: el modelo produce codigos de audio (`audio_codes` y `audio_lengths`) y despues el `audio_tokenizer` (codec) del procesador los decodifica a una onda de audio a 24 kHz. Los parametros de generacion recomendados por el autor son `max_new_tokens=600`, `audio_temperature=1.0`, `audio_top_k=128`, `audio_repetition_penalty=1.1` y `audio_repetition_window=4096`.

El ajuste fino se ha realizado sobre dos conjuntos de datos: `intexcp/natasha_sova_ai` y `davidguzmanr/CSS10-Multilingual-LJSpeech`. No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset, si hubo RLHF/DPO ni sobre tecnicas de decodificacion especulativa. El autor indica que los textos de entrenamiento no incluyeron digitos ni abreviaturas, por lo que estas deben escribirse desarrolladas en palabras. Como parte del uso, se puede marcar el acento prosodico con `+` antes de la vocal acentuada, una funcionalidad que no esta documentada como habilidad del modelo base.

## Capacidades

- Sintesis de voz (text-to-speech) en ruso con una voz femenina concreta (Natasha).
- Generacion de audio a 24 kHz mediante el codec incluido en el procesador.
- Control opcional del acento prosodico mediante el prefijo `+` antes de la vocal acentuada, util en palabras ambiguas como "замок"/"замок" o "мука"/"мука".
- Interfaz de chat multirrol con mensaje de sistema que describe el estilo de voz (`Perform TTS in Russian using Natasha's voice.`).
- Lectura de frases de distintos registros: conversacion, avisos, recetas, texto de prueba (palabras rusas tipicas de pangrama).
- No se documentan capacidades de vision, tool calling, agentes, razonamiento o traduccion en la informacion disponible.

## Casos de uso

- Lectura de avisos y notificaciones en ruso: el modelo puede convertir mensajes cortos en audio con voz femenina natural, como se muestra en los ejemplos de la model card ("Чайник вскипел, можно заваривать.").
- Asistentes de voz para personas con discapacidad visual: lectura de texto ruso en voz alta, con control de acento en palabras ambiguas mediante `+`.
- Locuciones para sistemas de navegacion o transporte: frases como "Поезд отправляется с третьего пути через двенадцать минут." ilustran el uso en anuncios de estaciones y trayectos.
- Contenido de audio para aplicaciones de recetas o instrucciones paso a paso: frases como la de la model card sobre objechar la cebolla muestran la adecuacion para tutoriales de cocina.
- Accesibilidad de lectura de correos, articulos o notas: el modelo puede leer en voz alta texto ruso escrito por el usuario, con la precaucion de que los digitos y abreviaturas deben desarrollarse en palabras.
- Pruebas de sintesis expresiva en investigacion: la posibilidad de marcar acento prosodico permite estudiar y medir el control de prosodia en modelos de audio.
- Generacion de muestras de voz para prototipos de dialogos: la interfaz de chat permite generar respuestas de audio en una voz fija para demos de asistentes conversacionales.

## Benchmarks y rendimiento

El autor publica una evaluacion con 40 frases fuera del entrenamiento y de la seleccion del modelo. La transcripcion se realizo con GigaAM v4 y la similitud de voz con ECAPA (1.0 = identico). Ademas se evaluo el modelo base con el prompt `Perform TTS in Russian using a female voice.`

| Modelo | Letras erroneas | Palabras erroneas | Frases fallidas | Similitud de voz |
|---|---|---|---|---|
| LFM3-Audio-2B (ruso por prompt) | 3.4 % | 9.0 % | 0 % | 0.41 |
| LFM3-Audio-2B-ru-natasha (este modelo) | 2.3 % | 6.2 % | 0 % | 0.65 |
| La propia locutora a traves del codec | 0.7 % | 3.8 % | 0 % | 0.71 |

Una frase se considera fallida si mas del 30 % de sus letras son erroneas o si el modelo no se detiene por si solo. El autor advierte que las frases de prueba provienen de las mismas grabaciones que el conjunto de entrenamiento, por lo que otros textos pueden producir mas errores. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor recomienda cargar el modelo en `bfloat16` con `device_map="cuda"`, lo que implica aproximadamente 4 GB solo para los pesos, mas el codec de audio y la memoria de activacion; no se publica una cifra de VRAM medida.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano (2 B parametros, repo de 4.2 GB) es plausible su ejecucion en GPUs de consumo como RTX 3090 o RTX 4090, aunque el autor no lo confirma.
- Cabe en GPU de consumo: no confirmado por el autor; con 2.002.332.928 parametros en bfloat16, el peso ronda los 4 GB, pero no hay datos de pico de VRAM.
- Opciones de despliegue: transformers 5.24.1 (probado por el autor) con `AutoModelForMultimodalLM`, `AutoProcessor` y `trust_remote_code=True`. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (prueba del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Audio-2B-ru-natasha (este modelo) | 2.002.332.928 | no disponible | 2.3 % letras erroneas, similitud de voz 0.65 | lfm1.0 | Hugging Face, transformers con codigo propio |
| LiquidAI/LFM3-Audio-2B (modelo base) | no disponible en la informacion proporcionada | no disponible | 3.4 % letras erroneas, similitud de voz 0.41 en ruso | no disponible | Hugging Face |
| La locutora original via codec (referencia) | no aplica | no aplica | 0.7 % letras erroneas, similitud de voz 0.71 | no aplica | no aplica |

No se dispone de datos de otros modelos TTS en ruso en la informacion proporcionada para una comparativa adicional.

## Limitaciones y advertencias

- Primera version: el autor advierte de que algunas frases conservan un acento extranjero.
- Los digitos y abreviaturas no estaban en los textos de entrenamiento; deben escribirse en palabras.
- El acento en palabras raras y nombres propios puede ser incorrecto; puede marcarse con `+` antes de la vocal acentuada, aunque la markdown card se corta en ese punto ("Mark it with").
- Evaluacion limitada: solo 40 frases, provenientes de las mismas grabaciones que el conjunto de entrenamiento, por lo que la tasa de error en otros textos puede ser mayor.
- No hay informacion sobre sesgos, riesgo de alucinacion en sintesis de audio ni sobre usos prohibidos por la licencia.
- Licencia `lfm1.0` (etiquetada como "other"): deben revisarse las condiciones del archivo LICENSE antes de un uso comercial; no se detallan en la informacion disponible.
- La dependencia de `trust_remote_code=True` implica ejecutar codigo del autor del modelo, con el riesgo de seguridad correspondiente.
- El ambito del modelo es exclusivamente TTS en ruso; no se documentan capacidades de comprension, razonamiento ni tool calling.

## Enlaces

- [Hugging Face: MrCoquin/LFM3-Audio-2B-ru-natasha](https://huggingface.co/MrCoquin/LFM3-Audio-2B-ru-natasha)
- [Modelo base: LiquidAI/LFM3-Audio-2B](https://huggingface.co/LiquidAI/LFM3-Audio-2B)
- [Dataset intexcp/natasha_sova_ai](https://huggingface.co/datasets/intexcp/natasha_sova_ai)
- [Dataset davidguzmanr/CSS10-Multilingual-LJSpeech](https://huggingface.co/datasets/davidguzmanr/CSS10-Multilingual-LJSpeech)
- [Muestras de audio (carpeta samples del repositorio)](https://huggingface.co/MrCoquin/LFM3-Audio-2B-ru-natasha/tree/main/samples)
