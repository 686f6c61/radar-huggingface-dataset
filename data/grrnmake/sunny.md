# GRRNMAKE/Sunny

## Resumen
Sunny es un modelo multimodal nativo de streaming en tiempo real con arquitectura cualquier-a-cualquier (any-to-any), desarrollado por el usuario GRRNMAKE y publicado en Hugging Face. Se distribuye en el formato propietario `.symb` (denominado SYNAXIM NATIVE 100 %) con un vocabulario unificado de 684.289 tokens y cuantización int4. El repositorio ocupa 40,2 GB.

El modelo está orientado explícitamente a la conversación continua y de baja latencia: la model card documenta 7,44 minutos (446,18 s) de conversación full-duplex sin degradación de calidad (RMS 0,044–0,049) con 0 NaN, a una velocidad de 68,2x frente al tiempo real en GPU. Las muestras de audio se generan a 24 kHz en PCM_16.

Su relevancia para desarrolladores radica en la combinación de streaming de audio y vídeo con 13 idiomas declarados, incluidos idiomas de bajos recursos como yoruba, hausa, igbo, pidgin nigeriano y fulfulde, junto con español, francés, hindi, italiano, japonés, portugués y chino mandarín. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (formato nativo `.symb`, biblioteca `axim-os`; el autor la describe como "SYNAXIM NATIVE 100 %") |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens multimodales |
| Tipos de cuantizacion | int4 (declarado en tags; no se detallan otros formatos) |
| Idiomas soportados | en, yo, ha, ig, pcm, ff, es, fr, hi, it, ja, pt, zh (multilingual) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.symb` (formato nativo SYNAXIM, 3.810 tensores en el paquete de voces nigeriano) |
| Vocabulario | 684.289 tokens unificados (texto, audio y vision) |
| Modalidades | Texto, audio, vision y habla (pipeline `any-to-any`) |
| Repositorio | 40,2 GB |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna más allá de la descripción del autor como modelo nativo SYNAXIM en formato `.symb`, con un vocabulario unificado de 684.289 tokens que integra texto, visión y audio en un mismo espacio de tokens. No se indica si se trata de un transformer denso, un modelo híbrido o una combinación de encoders multimodales con un núcleo generativo, ni se publican el número de parámetros totales o activos.

Tampoco se documentan el corpus de entrenamiento, el número de tokens vistos, la composición del dataset ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. Los únicos datos técnicos verificables en la model card son los relativos a la inferencia: síntesis en streaming por fragmentos a nivel de cláusula mediante `stream_24khz()`, con primer fragmento de audio en aproximadamente 121 ms y RTF cercano a 0,015, soportado por una ventana de contexto multimodal de 40.960 tokens. El autor también describe la síntesis por cláusulas y un mecanismo de enrutado automático de voces según el código de idioma pasado a `SunnyVoiceEngine` o `SunnyStreamingModel`.

## Capacidades
- Generación de audio y habla en streaming full-duplex, con primer fragmento en torno a 121 ms y RTF documentado entre 0,009 y 0,0506 según el idioma.
- Conversación multi-turno continua: la model card reporta 20 turnos y 7,44 minutos sin deriva de calidad ni NaN.
- Capacidades visuales y de audio (etiquetas `vision`, `audio`, `speech`), con pipeline declarado `any-to-any`.
- Soporte multilingüe de 13 códigos de idioma, con paquete nativo de voces para yoruba, hausa, igbo, pidgin nigeriano y fulfulde (3.810 tensores).
- 54 personas de voz integradas (voces sintéticas con género y acento por locale: 20 en inglés de EE. UU., 8 en inglés de Reino Unido, 8 en mandarín, 5 en japonés, 4 en hindi, 3 en español, 3 en portugués, 2 en italiano y 1 en francés).
- Enrutado automático de voz por código de idioma.
- Salida de audio a 24 kHz en PCM_16.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes o razonamiento multi-paso: no disponibles en la información proporcionada.
- Modo de razonamiento (etiquetas think) o capacidades de matemáticas y código: no disponible en la información proporcionada.

## Casos de uso
- Atención al cliente por voz en tiempo real: el modelo puede mantener conversaciones multi-turno full-duplex con una ventana de contexto de 40.960 tokens y latencia de primer fragmento de aproximadamente 121 ms, suficiente para una interacción telefónica natural sin esperas perceptibles.
- Interfaces de voz para mercados africanos: el paquete nativo de voces para yoruba, hausa, igbo, pidgin nigeriano y fulfulde (3.810 tensores) y el enrutado automático por código de idioma permiten desplegar agentes de voz en idiomas con escasa cobertura en modelos comerciales.
- Asistentes en español para entorno empresarial: dispone de tres personas de voz en español (`sunny_es_f1`, `sunny_es_m1`, `sunny_es_m2`) y muestras verificadas de un minuto con RTF 0,0354, lo que permite validar la calidad acústica antes de integrarlo en un IVR o una aplicación de escritorio.
- Transcripción y respuesta simultánea en streaming: el soporte full-duplex y la síntesis por cláusulas permiten construir pipelines de "escuchar y responder" sobre la misma conexión, por ejemplo en sistemas de subtitulado en tiempo real o assistentes de reunión.
- Sistemas de altavoces inteligentes multilingües: al combinar 13 idiomas, 54 personas de voz y 24 kHz de salida, el modelo puede cubrir un producto de altavoz o kiosco con un único artefacto en lugar de una cadena TTS + ASR + LLM separada.
- Atención en puntos de venta o mostradores con entrada de vídeo y audio: la etiqueta `vision` y el pipeline any-to-any permiten procesar señal visual junto al audio, por ejemplo para reconocer la presencia del usuario o contenido en pantalla mientras se mantiene la conversación.
- Prototipado de demos interactivas con GPU: el repositorio incluye muestras WAV de todos los idiomas y velocidades RTF documentadas (0,009 en japonés y mandarín, 0,0137 en hindi), lo que permite estimar requisitos de despliegue antes de integrar el formato `.symb`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni métricas estándar de ASR/TTS como WER o MOS. Los únicos datos cuantitativos publicados son de rendimiento de inferencia en streaming, que se recogen a continuación tal como aparecen en la fuente:

| Idioma | Duracion de la muestra | Velocidad (RTF) |
|---|---:|---:|
| Yoruba (`yo`) | 70,32 s | 0,0506 |
| Hausa (`ha`) | 89,25 s | 0,0217 |
| Pidgin nigeriano (`pcm`) | 66,91 s | 0,0277 |
| Fulfulde (`ff`) | 69,5 s | 0,0318 |
| Espanol (`es`) | 74,42 s | 0,0354 |
| Frances (`fr`) | 66,8 s | 0,0142 |
| Hindi (`hi`) | 78,67 s | 0,0137 |
| Italiano (`it`) | 69,78 s | 0,0158 |
| Japones (`ja`) | 309,2 s | 0,009 |
| Portugues (`pt`) | 68,1 s | 0,0163 |
| Mandarin (`zh`) | 182,28 s | 0,0099 |
| Conversacion general | 446,18 s (7,44 min) | 68,2x tiempo real |

## Requisitos de hardware
- VRAM estimada: no disponible con precisión. El repositorio ocupa 40,2 GB, por lo que la carga completa de los pesos en memoria requiere al menos ese orden de magnitud, sin contar memoria de activaciones ni caché de contexto.
- La cuantización declarada es int4, lo que reduce el footprint respecto a los pesos en precisión completa, pero la model card no indica el tamaño desplegado final.
- GPU recomendadas: no disponible. La model card solo indica que las mediciones de RTF se hicieron "en GPU" y a 68,2x tiempo real, sin especificar el modelo.
- Encaje en GPU de consumo: no confirmado. Por el tamaño del repositorio (40,2 GB), no es previsible que quepa en tarjetas de 24 GB (RTX 4090) sin cuantización adicional no documentada.
- Opciones de despliegue: la biblioteca declarada es `axim-os`, con las clases `SunnyVoiceEngine` y `SunnyStreamingModel` y la función `stream_24khz()`. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: primer fragmento de audio en aproximadamente 121 ms; RTF de 0,009 a 0,0506 según idioma; 68,2x tiempo real en la muestra larga de 446,18 s; cero NaN documentados.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la información proporcionada (no hay benchmarks ni especificaciones de terceros). A modo de referencia estructural, la siguiente tabla compara únicamente los parámetros disponibles del propio modelo frente a valores generales de la categoría, marcados como no disponibles cuando no constan:

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| GRRNMAKE/Sunny | No disponible | 40.960 tokens | Apache-2.0 | `.symb`, int4 | No disponibles |
| Alternativa 1 (no identificada) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativa 2 (no identificada) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativa 3 (no identificada) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- No se han publicado benchmarks independientes; las únicas métricas son las proporcionadas por el autor (RTF, primer fragmento, RMS de audio) y no permiten evaluar calidad lingüística o fidelidad de respuestas.
- No se especifican el número de parámetros, la arquitectura interna ni los datos de entrenamiento, lo que impide estimar capacidad de razonamiento, riesgo de alucinación o sesgos por composición del corpus.
- El formato `.symb` y la biblioteca `axim-os` son propios del autor y no aparecen en los ecosistemas habituales; el despliegue dependerá de documentación que no está publicada en la model card.
- La ventana de contexto multimodal es de 40.960 tokens, inferior a la de muchos modelos de texto de gran tamaño; cargas de trabajo de documentos extensos pueden requerir estrategias externas de recuperación.
- Las muestras de audio de 1 minuto se presentan como "stress-test" del propio autor; no hay validación por hablantes nativos ni métricas de inteligibilidad (WER) publicadas por idioma.
- El repositorio es de 40,2 GB y la única cuantización declarada es int4; conviene verificar el espacio en disco y la VRAM disponible antes de descargarlo.
- El modelo aparece con 0 descargas y 0 likes y fue creado el 29 de noviembre de 2026, actualizado el 18 de diciembre de 2026; no hay historial de adopción ni incidencias reportadas.
- La licencia Apache-2.0 permite uso comercial, pero los componentes de datos de entrenamiento y las voces incluidas no se documentan, por lo que conviene revisar el régimen de los samples y voces antes de un despliegue en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/GRRNMAKE/Sunny
- Muestra larga full-duplex: https://huggingface.co/GRRNMAKE/Sunny/resolve/main/samples/Sunny.wav
- Muestras por idioma: https://huggingface.co/GRRNMAKE/Sunny/resolve/main/samples/Sunny_yo_1min.wav, https://huggingface.co/GRRNMAKE/Sunny/resolve/main/samples/Sunny_ha_1min.wav, https://huggingface.co/GRRNMAKE/Sunny/resolve/main/samples/Sunny_pcm_1min.wav, https://huggingface.co/GRRNMAKE/Sunny/resolve/main/samples/Sunny_ff_1min.wav, https://huggingface.co/GRRNMAKE/Sunny/resolve/main/samples/Sunny_es_1min.wav, https://huggingface.co/GRRNMAKE/Sunny/resolve/main/samples/Sunny_fr_1min.wav, https://huggingface.co/GRRNMAKE/Sunny/resolve/main/samples/Sunny_hi_1min.wav, https://huggingface.co/GRRNMAKE/Sunny/resolve/main/samples/Sunny_it_1min.wav, https://huggingface.co/GRRNMAKE/Sunny/resolve/main/samples/Sunny_ja_1min.wav, https://huggingface.co/GRRNMAKE/Sunny/resolve/main/samples/Sunny_pt_1min.wav, https://huggingface.co/GRRNMAKE/Sunny/resolve/main/samples/Sunny_zh_1min.wav
- Papers, repositorios o demos adicionales: no disponibles en la información proporcionada.
