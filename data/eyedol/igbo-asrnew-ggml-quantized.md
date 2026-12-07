# EYEDOL/Igbo-ASRNEW-ggml-quantized

## Resumen

Igbo-ASRNEW-ggml-quantized es un conjunto de conversiones al formato GGML de EYEDOL/Igbo-ASRNEW, un modelo de reconocimiento automatico del habla (ASR) afinado a partir de openai/whisper-small para transcribir igbo, una lengua del grupo nigerocongoles hablada principalmente en el sureste de Nigeria. El autor del repositorio, EYEDOL, no entrena un modelo nuevo: toma los pesos afinados y los convierte y cuantiza para su uso con whisper.cpp, lo que permite ejecutar la transcripcion en CPU y en hardware modesto.

El interes practico esta en la cuantizacion: se ofrecen seis variantes que van de F16 (487,6 MB) a q4_0 (145,5 MB), de modo que el modelo cabe en dispositivos con poca memoria y sin GPU dedicada. El modelo base parte de la arquitectura Whisper small, con unos 244 millones de parametros y una ventana de audio de 30 segundos por inferencia.

Es relevante ahora porque el igbo esta infrarrepresentado en los sistemas ASR comerciales: Whisper no dispone de token de idioma para igbo, y este repositorio documenta explicitamente esa limitacion y la forma de sortearla con `-l auto`. La licencia Apache 2.0 facilita su integracion en productos y pipelines de investigacion. No se han publicado resultados de evaluacion de las variantes cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) small, afinado |
| Parametros totales | no disponible en la informacion proporcionada (whisper-small: ~244 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por inferencia (Whisper) |
| Tipos de cuantizacion | F16, q8_0, q5_1, q5_0, q4_1, q4_0 |
| Idiomas soportados | igbo (entrenamiento especifico); sin token de idioma propio en Whisper |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML (.bin) para whisper.cpp |
| Modelo base | EYEDOL/Igbo-ASRNEW (fine-tune de openai/whisper-small) |
| Tamano del repo | 1,4 GB |
| Libreria | ggml / whisper.cpp |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de OpenAI Whisper en su variante small: un transformer encoder-decoder con atencion completa que procesa espectrogramas Mel de audio y genera tokens de texto de forma autorregresiva. Whisper se entreno originalmente con supervision debil sobre un corpus multilingue a gran escala; el fine-tune EYEDOL/Igbo-ASRNEW especializa esos pesos para igbo, aunque la model card no detalla el volumen de datos de audio, la composicion del dataset ni si hubo etapas de RLHF o ajuste con DPO.

La innovacion tecnica de este repositorio es la conversion y cuantizacion a GGML para whisper.cpp. Se generan seis ficheros: F16 (487,6 MB), q8_0 (264,5 MB), q5_1 (190,1 MB), q5_0 (175,2 MB), q4_1 (160,3 MB) y q4_0 (145,5 MB). El autor indica que no se realizo evaluacion tras la cuantizacion, por lo que no hay garantia documentada de que las variantes de 4 y 5 bits mantengan la calidad del modelo original.

## Capacidades

- Transcripcion de voz a texto en igbo a partir de ficheros de audio.
- Ejecucion en CPU mediante whisper.cpp, sin necesidad de GPU.
- Seleccion de variante segun el presupuesto de memoria (de 145,5 MB a 487,6 MB).
- Deteccion automatica de idioma con `-l auto`, necesaria porque Whisper no tiene token de idioma para igbo.
- Integracion en pipelines de linea de comandos mediante `whisper-cli`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo ASR puro.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Transcripcion de entrevistas y material oral en igbo: se ejecuta `whisper-cli` con la variante q8_0 sobre ficheros wav y se obtiene texto para analisis cualitativo o archivo documental.
- Subtitulado de video en igbo: el modelo procesa segmentos de 30 segundos y permite generar subtitulos en un pipeline de postproduccion sin GPU.
- Digitalizacion de archivos de audio comunitarios: la variante q4_0 (145,5 MB) cabe en portatiles y equipos de bajo consumo, lo que facilita el trabajo de campo en zonas con hardware limitado.
- Investigacion linguistica: permite construir corpus escritos de igbo a partir de grabaciones para estudios morfologicos o lexicos.
- Prototipado de asistentes de voz en igbo: sirve como componente ASR en una cadena de reconocimiento mas traduccion o sintesis, con coste de infraestructura minimo.
- Despliegue en dispositivos embebidos o Raspberry Pi: las variantes q4 permiten inferencia en CPU en entornos sin acelerador, util para kioscos o terminales de servicio.
- Evaluacion comparativa de cuantizaciones: al ofrecer seis niveles del mismo modelo, permite medir la degradacion de WER segun la cuantizacion en un conjunto propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo no fue evaluado tras la conversion y cuantizacion.

## Requisitos de hardware

- VRAM: no aplica en el caso general; whisper.cpp ejecuta en CPU. En GPU, el fichero F16 (487,6 MB) requiere menos de 1 GB de memoria libre; q4_0 ronda los 150 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria sirve para las variantes cuantizadas; no se requiere A100 ni H100.
- Cabe en GPU de consumo: si, en cualquier RTX, GTX o iGPU con memoria suficiente, y tambien en CPU.
- Opciones de despliegue: whisper.cpp (whisper-cli), bindings de whisper.cpp para Python, Node u otros lenguajes; no es compatible con vLLM ni TGI, que estan orientados a modelos de texto generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la variante elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Igbo-ASRNEW-ggml-quantized | ~244 M (whisper-small) | 30 s | igbo | Apache 2.0 | GGML |
| openai/whisper-small | ~244 M | 30 s | multilingue (sin igbo) | Apache 2.0 | PyTorch, safetensors |
| EYEDOL/Igbo-ASRNEW | ~244 M | 30 s | igbo | Apache 2.0 | safetensors |
| openai/whisper-base | ~74 M | 30 s | multilingue | Apache 2.0 | PyTorch, safetensors |

La ventaja frente a whisper-small original es la especializacion en igbo y la disponibilidad de pesos GGML listos para CPU; la desventaja es la ausencia de evaluacion publicada y la falta de soporte nativo del token de idioma.

## Limitaciones y advertencias

- Sin evaluacion: el autor no reporta WER ni ninguna metrica, por lo que se desconoce la calidad real de las variantes cuantizadas.
- Idioma sin token en Whisper: es obligatorio usar `-l auto` o el codigo de idioma empleado en el entrenamiento; forzar otro token puede degradar la transcripcion.
- Ventana de audio de 30 segundos: audios mas largos deben segmentarse, con riesgo de cortes en fronteras de frase.
- Riesgo de alucinacion: como todo modelo Whisper, puede generar texto plausible en tramos de silencio o ruido.
- Sesgos: no documentados; el rendimiento puede variar segun dialecto, acento y calidad de grabacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de Whisper original.
- Sin soporte de GPU mediante frameworks de alto nivel: el despliegue esta limitado al ecosistema whisper.cpp.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EYEDOL/Igbo-ASRNEW-ggml-quantized
- Modelo base: https://huggingface.co/EYEDOL/Igbo-ASRNEW
- Whisper small original: https://huggingface.co/openai/whisper-small
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
