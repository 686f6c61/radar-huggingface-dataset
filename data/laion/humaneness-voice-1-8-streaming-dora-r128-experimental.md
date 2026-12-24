# laion/Humaneness-Voice-1.8-Streaming-DoRA-r128-Experimental

## Resumen

Humaneness Voice 1.8 Streaming DoRA r128 Experimental es un adaptador DoRA experimental de rango 128 publicado por LAION que convierte el modelo de síntesis de voz Humaneness Voice Large 1.7 GP-DPO-6k (4.130 millones de parámetros, familia MOSS-TTS-Local) en un motor de TTS en streaming por entrada de texto incremental. El adaptador tiene 267 millones de parámetros y pesa 1,02 GB, y permite alimentar fragmentos de texto de 1 a 4 palabras a medida que un LLM los genera, emitiendo audio causal a 12,5 Hz (80 ms por trama) con 12 codebooks decodificados a 48 kHz, sin necesidad de redimensionar el vocabulario del modelo base.

La propuesta resuelve el cuello de botella de latencia de los modelos TTS expresivos, que normalmente esperan a que el LLM termine una frase completa antes de sintetizar. El modelo reporta entre 95 y 130 ms hasta el primer fotograma de audio, clonación de voz zero-shot con referencias de 5 a 15 s, indicaciones de interpretación en línea, control exacto de duración y guía sin clasificador bidireccional (CFG) en streaming, con soporte para inglés, alemán, francés, español y neerlandés.

Publicado como vista previa de investigación experimental y no apta aún para producción, resulta relevante porque demuestra que es posible añadir streaming intercalado de texto y audio a un TTS expresivo existente solo con un adaptador de bajo rango, sin reentrenar el modelo base ni modificar su arquitectura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador DoRA (r=128, α=256) sobre transformer autorregresivo de código de audio (MOSS-TTS-Local / Humaneness Voice) |
| Parámetros totales | Modelo base de 4.130 millones; adaptador de 267 millones (1,02 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; la caché KV es creciente y acumula fragmentos de texto incremental |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en), alemán (de), francés (fr), español (es), neerlandés (nl) |
| Licencia | CC BY 2.0 (Creative Commons Attribution 2.0 Generic) |
| Formato de pesos | safetensors (adapter.safetensors); 1,1 GB de repositorio |

## Arquitectura y entrenamiento

El adaptador DoRA de rango 128 y α=256 se aplica como ajuste de bajo rango sobre Laion/Humaneness-Voice-Large-1.7-GP-DPO-6k, un modelo de 4.130 millones de parámetros de la familia MOSS-TTS-Local. La innovación clave es el flujo incremental texto-entrada / audio-salida dentro de una única caché KV creciente: en lugar de procesar el guion completo, se envían fragmentos de texto cortos como los que produce un LLM, y el modelo emite de forma causal tramas de audio de 12,5 Hz con 12 codebooks, decodificadas a 48 kHz mediante el tokenizador MOSS-Audio-Tokenizer-v2 de OpenMOSS. Los marcadores de control del streaming (TEXT_START, TEXT_END_TAG, WAIT y TEXT_FINAL) se mapean sobre cuatro slots de token especial nativos de Qwen3 sin utilizar (151648, 151649, 151662 y 151661), lo que mantiene el 100 % de compatibilidad arquitectónica con el modelo base y evita redimensionar el vocabulario.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el adaptador (aunque la nomenclatura del modelo base indica GP-DPO-6k). Sí se indica que soporta guía sin clasificador bidireccional en streaming (CFG=2.0) y una configuración de decodificación de referencia con temperatura 0,72, top_p 0,90 y stop_thresh 0,42. Los ejemplos publicados corresponden a hablantes de test no vistos y se comparan frente a la grabación real (ground truth) redecodificada por el códec MOSS de 48 kHz.

## Capacidades

- Síntesis de voz en streaming con entrada incremental de texto de 1 a 4 palabras o frases cortas, con latencia de 95 a 130 ms hasta el primer fotograma de audio.
- Salida de audio causal a 12,5 Hz (tramas de 80 ms) con 12 codebooks decodificados a 48 kHz.
- Clonación de voz zero-shot a partir de referencias de 5 a 15 s.
- Indicaciones de interpretación en línea, como (softly, hesitant).
- Sonidos vocales no léxicos, como (soft chuckle) o (sharp gasp).
- Pausas explícitas con control temporal, por ejemplo [0.40 seconds pause].
- Control opcional de duración exacta, con objetivos como (2.10 seconds duration).
- Cuatro estilos de prompting GENERAL: prosa descriptiva de director, etiquetas de voz compactas, descripciones acústicas o modo omitido.
- Guía sin clasificador bidireccional (CFG=2.0) integrada en el streaming.
- Soporte multilingüe en inglés, alemán, francés, español y neerlandés.
- Control limpio del corte de generación al final de cada fragmento sin ver texto futuro.

## Casos de uso

- Agentes de voz conversacionales de baja latencia: el modelo consume los tokens del LLM y emite audio por fragmentos con 95–130 ms hasta el primer fotograma, lo que reduce la latencia percibida en asistentes en tiempo real.
- Atención al cliente automatizada: permite gestionar turnos conversacionales continuos manteniendo identidad de voz mediante clonación zero-shot con referencias de 5 a 15 s, y ajustar la interpretación del agente (tono calmado, duda) mediante indicaciones en línea.
- Narración expresiva de contenidos largos: gracias al control de duración exacta y a las pausas explícitas, se puede ajustar la locución a guiones con marcas de tiempo para audiolibros, podcasts o videos.
- Doblaje multilingüe: un mismo hablante puede generarse en inglés, alemán, francés, español y neerlandés con su timbre clonado, útil para localizar contenido en cinco mercados sin nuevos registros.
- Personajes de videojuegos y experiencias interactivas: las indicaciones de actuación y los sonidos vocales permiten generar respuestas expresivas en tiempo real a partir de la salida de un LLM de diálogo.
- Accesibilidad y lectura de texto dinámico: la entrada incremental hace viable la lectura en voz alta de texto generado frase a frase, como notificaciones o refuerzos de accesibilidad en interfaces.
- Prototipado de investigación en TTS en streaming: como vista previa experimental, sirve de banco de pruebas para medir deriva de ritmo entre fragmentos y sobre-generación en condiciones controladas antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (WER u otros) en la información disponible. La model card menciona que el espacio interactivo laion/humaneness-voice-1.8-streaming-demo incluye benchmarks de WER, pero no se aportan cifras concretas. Los únicos datos de evaluación disponibles son comparativas de duración en tres muestras en inglés:

| Muestra | Modo | Duración objetivo | Duración generada | Fragmentos |
|---|---|---|---|---|
| EN 1 (miedo) | Cabecera de director original, dur=ON | 27,92 s | 30,56 s | 19 |
| EN 2 (ira fría) | Etiquetas de voz compactas, dur=OFF | 23,04 s | 26,00 s | 14 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo base tiene 4.130 millones de parámetros y el adaptador suma 267 millones (1,02 GB), por lo que cabría esperar una huella superior a los 8 GB en punto flotante de 16 bits, pero no hay cifras oficiales.
- GPU recomendadas: no disponible. Por tamaño del modelo, GPU de centro de datos como A100 o H100 y GPU de consumo de gama alta como RTX 4090 serían las opciones razonables, aunque no se especifica compatibilidad oficial.
- Encaje en GPU de consumo: no disponible; no se confirma ningún modelo concreto.
- Opciones de despliegue: el adaptador se fusiona sobre laion/Humaneness-Voice-Large-1.7-GP-DPO-6k mediante adapter.safetensors; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el pipeline declarado es text-to-speech.
- Latencia y rendimiento: latencia hasta el primer fotograma de audio de 95 a 130 ms según la model card; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Streaming incremental | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|---|
| Humaneness Voice 1.8 Streaming DoRA r128 (este modelo) | 4.130 M base + 267 M adaptador | Caché KV creciente | Sí, por fragmentos de texto de 1–4 palabras | en, de, fr, es, nl | CC BY 2.0 | Experimental |
| Humaneness Voice Large 1.7 GP-DPO-6k | 4.130 M | No disponible | No (offline) | No disponible | No disponible | Base estable |
| MOSS-TTS-Local (familia base) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |
| Otros TTS expresivos offline | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento frente a otros TTS expresivos en la información proporcionada.

## Limitaciones y advertencias

- Estado experimental y no producción: la model card indica explícitamente que es una vista previa de investigación y que puede presentar deriva de ritmo en los límites entre fragmentos.
- Sobre-generación: puede generar más audio del previsto, especialmente sin CFG o en casos límite.
- Dependencias de licencia y modelos: requiere el modelo base laion/Humaneness-Voice-Large-1.7-GP-DPO-6k y el tokenizador de audio OpenMOSS-Team/MOSS-Audio-Tokenizer-v2, con sus propias condiciones.
- Licencia CC BY 2.0: permite uso comercial con atribución, pero la model card no documenta restricciones adicionales ni avisos de sesgos.
- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se documenta, aunque en TTS se traduce en posibles artefactos, vocalizaciones inesperadas o desviaciones prosódicas.
- Idiomas: cobertura declarada de cinco idiomas; no se indican evaluaciones por idioma ni acentos.
- Producción: no se recomienda desplegar en producción sin validar el control de duración y la estabilidad del ritmo en los casos de uso propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-DoRA-r128-Experimental
- Modelo base: https://huggingface.co/laion/Humaneness-Voice-Large-1.7-GP-DPO-6k
- Modelo base subyacente: https://huggingface.co/laion/Humaneness-Voice-Large-1.7
- Tokenizador de audio (48 kHz): https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-v2
- Demo interactiva y benchmarks de WER: https://huggingface.co/spaces/laion/humaneness-voice-1.8-streaming-demo
- Manual de prompting (1.7): https://laion-humaneness-voice-large-1-7-prompting-manual.static.hf.space/
