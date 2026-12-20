# ArifiLabs/AP-BWE-GGUF

## Resumen

AP-BWE-GGUF es la conversión a formato GGUF del modelo AP-BWE (Audio Processing Bandwidth Extension), un extensor de ancho de banda de voz desarrollado originalmente por Ye-Xin Lu et al. (repositorio yxlu-0102/AP-BWE, licencia MIT) y empaquetado por ArifiLabs para su uso con el runtime nativo llama-voice.cpp. El modelo resuelve un problema concreto de procesado de audio: restaurar voz de banda estrecha (8, 16 o 24 kHz) a 48 kHz de ancho completo mediante una arquitectura dual-path ConvNeXt v2 que modela de forma separada amplitud y fase.

El paquete incluye tres checkpoints emparejados por tasa de muestreo de entrada (8k→48k, 16k→48k y 24k→48k), cada uno en un GGUF Q8_0 de 33,8 MiB, ejecutables en C++20 puro sobre ggml-vulkan. Según el autor, alcanza entre 26x y 34x tiempo real con una correlación de 0,9998, y soporta tanto TTS mono como audio estéreo con canales independientes. Es relevante ahora porque permite integrar superresolución de voz determinista (sin ruido de difusión) en pipelines locales sin dependencias de Python, algo útil para TTS, VoIP y grabaciones telefónicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-path ConvNeXt v2 (amplitud + fase), extensión de ancho de banda |
| Parametros totales | No disponible (el autor indica que el recuento de parámetros no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de audio-to-audio, no de lenguaje) |
| Tipos de cuantizacion | Q8_0 (único formato publicado en el repo) |
| Idiomas soportados | No disponible (modelo independiente del idioma; opera sobre señal de voz) |
| Licencia | MIT (pesos upstream); runtime y conversores bajo MITNC-1.0 (MIT + No Claude) |
| Formato de pesos | GGUF |
| Frecuencias de entrada | 8 kHz, 16 kHz y 24 kHz (checkpoints separados) |
| Frecuencia de salida | 48 kHz |
| Tamano por checkpoint | 33,8 MiB (Q8_0) |
| Canales | Mono y estéreo con canales independientes |

## Arquitectura y entrenamiento

AP-BWE emplea una arquitectura dual-path basada en ConvNeXt v2 que procesa de forma separada la amplitud y la fase de la señal, lo que permite extender el ancho de banda sin introducir el ruido característico de los modelos generativos de difusión. El autor describe el resultado como una restauración limpia de voz de banda estrecha a 48 kHz. El repo distribuye tres checkpoints entrenados específicamente para cada tasa de entrada (8k→48k, 16k→48k, 24k→48k), de modo que el modelo no tiene que generalizar entre tasas de muestreo distintas.

No se dispone de información sobre el número de tokens o horas de audio de entrenamiento, la composición del dataset, ni sobre si se aplicó algún tipo de ajuste fino con RLHF/DPO (no aplicable en un modelo de audio). La innovación técnica destacable es la conversión a ggml/GGUF con un runtime C++20 propio (llama-voice.cpp) que ejecuta la inferencia sobre ggml-vulkan, logrando según el autor entre 26x y 34x tiempo real con correlación 0,9998 respecto a la salida de referencia. El autor advierte explícitamente de que el checkpoint debe emparejarse con la tasa de muestreo de la fuente: usar el de 16k sobre audio de 24 kHz produce un exceso de dureza en la banda de 8-12 kHz.

## Capacidades

- Extensión de ancho de banda de voz de 8, 16 o 24 kHz a 48 kHz.
- Restauración determinista sin ruido de difusión (el autor lo contrapone a modelos generativos tipo Overtone-GGUF, que añaden un "brillo" generativo).
- Procesado de audio mono para TTS y estéreo con canales independientes.
- Ejecución en C++20 puro sobre ggml-vulkan, sin dependencias de Python.
- CLI de dos comandos (`llama-voice-cli --download` y `--ap-bwe`) para descarga e inferencia.
- Checksums SHA-256 publicados para los tres ficheros GGUF.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de lenguaje: es un modelo puramente audio-to-audio.

## Casos de uso

- Post-procesado de TTS local: motores como Kokoro, OmniVoice, Qwen3-TTS, Breeze-TTS-2 o Reverb-TTS generan audio a 24 kHz; el checkpoint `ap-bwe-24k-48k-q8_0.gguf` lo eleva a 48 kHz para publicación o reproducción en equipos de audio, manteniendo el timbre sin el ruido de modelos de difusión.
- Mejora de audio de videollamadas y micrófonos: con el checkpoint de 16 kHz se puede restaurar la señal capturada por micrófonos de banda estrecha antes de enviarla a un codificador o a un sistema de STT, mejorando la inteligibilidad percibida.
- Restauración de grabaciones telefónicas y VoIP: el checkpoint de 8 kHz está pensado para audio de telefonía, radio o VoIP; se usaría como paso previo a transcripción o archivado para recuperar contenido en la banda 4-24 kHz.
- Enriquecimiento de datasets de voz para entrenamiento: al elevar grabaciones de 8/16 kHz a 48 kHz de forma determinista, se pueden homogeneizar datasets heterogéneos antes de entrenar modelos de ASR o TTS.
- Integración en pipelines de broadcast o podcasting: el soporte estéreo con canales independientes permite procesar entrevistas o grabaciones de dos canales sin mezclar la información espacial.
- Despliegue en entornos sin Python: al ejecutarse en C++20 con ggml-vulkan, encaja en aplicaciones de escritorio, plugins o servicios embebidos donde no se quiere arrastrar un stack Python/PyTorch.
- Procesado por lotes en tiempo real: los 26x-34x de tiempo real permiten procesar horas de audio en minutos en una GPU de consumo, útil para limpieza masiva de archivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MOS, PESQ, STOI, etc.) en la información disponible. El autor sí reporta dos métricas propias:

| Metrica | Valor reportado por el autor |
|---|---|
| Velocidad de inferencia | 26x a 34x tiempo real (ggml-vulkan, C++20) |
| Correlación con referencia | 0,9998 |

No se dispone de comparaciones numéricas con otros modelos de extensión de ancho de banda.

## Requisitos de hardware

- VRAM estimada: muy baja; cada checkpoint ocupa 33,8 MiB en Q8_0, por lo que cabe holgadamente en cualquier GPU con unos pocos cientos de MiB libres (incluido el overhead de ggml-vulkan).
- GPU recomendadas: cualquier GPU compatible con Vulkan; el autor no publica una lista concreta. Por el tamaño del modelo, tarjetas de consumo como RTX 3060, RTX 4060 o RTX 4090 son suficientes; también cabría en iGPU con soporte Vulkan.
- Cabe en GPU de consumo: sí, con margen amplio.
- Opciones de despliegue: llama-voice-cli (runtime C++20/ggml-vulkan de ArifiLabs); no se mencionan vLLM, llama.cpp, Ollama ni TGI (el formato GGUF es propio de este runtime de voz, no del ecosistema llama.cpp estándar).
- Latencia y throughput: 26x-34x tiempo real según el autor; la latencia absoluta por chunk no está publicada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| AP-BWE-GGUF (este) | Extensor de ancho de banda determinista | 33,8 MiB por checkpoint (Q8_0) | 48 kHz | MIT (pesos) / MITNC-1.0 (runtime) | 26-34x RT, sin ruido de difusión, runtime C++20 |
| Overtone-GGUF (ArifiLabs) | Extensor generativo | No disponible | No disponible | No disponible | El autor lo describe como alternativa con "brillo" generativo para voces de cine |
| AP-BWE original (yxlu-0102) | Extensor de ancho de banda | Pesos PyTorch (tamaño no disponible) | 48 kHz | MIT | Implementación de referencia en Python; AP-BWE-GGUF es su conversión a GGUF |

No se dispone de datos de benchmarks que permitan comparar rendimiento objetivo entre estas alternativas.

## Limitaciones y advertencias

- Riesgo de artefactos por desemparejamiento de tasa: usar el checkpoint de 16k sobre audio de 24 kHz produce dureza excesiva en 8-12 kHz, según advierte el autor.
- Modelo puramente audio-to-audio: no procesa texto, no tiene capacidades de lenguaje, razonamiento ni tool calling.
- Sesgos: no se documentan sesgos específicos, pero al ser un modelo entrenado sobre voz, su comportamiento en voces no humanas, música o señales no vocales no está garantizado.
- Alucinación: al ser determinista y no generativo por difusión, el riesgo de "inventar" contenido es bajo, pero puede introducir artefactos espectrales en señales fuera de dominio.
- Licencia: los pesos son MIT, pero el runtime, conversores y documentación de ArifiLabs están bajo MITNC-1.0 (MIT + No Claude), que excluye a Anthropic/Claude del scraping, entrenamiento o uso del trabajo de Arifi Labs. Equipos con escáneres de compliance que marquen `LicenseRef-MITNC-1.0` deben contactar con el autor para confirmación por escrito.
- Recuento de parámetros no verificado por el autor; no se debe inferir el tamaño del modelo a partir de él.
- Solo se publica cuantización Q8_0; no hay versiones Q4/Q5 ni FP16 en el repo.
- El repo ocupa 0,1 GB en total, coherente con los tres GGUF de 33,8 MiB más assets.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/AP-BWE-GGUF
- Repositorio upstream (AP-BWE original): https://github.com/yxlu-0102/AP-BWE
- Runtime nativo C++20: https://github.com/ArifiLabs/llama-voice.cpp
- Licencia del runtime: https://github.com/ArifiLabs/llama-voice.cpp/blob/main/LICENSE
- Colección completa de Voice GGUFs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
