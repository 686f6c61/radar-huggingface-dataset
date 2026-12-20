# freyavoice/miskal-tr

## Resumen

Miskal-tr (también publicado como Freya STT Nano) es un modelo de reconocimiento automático del habla (ASR) para turco, desarrollado por freyavoice, diseñado específicamente para ejecutarse en CPU y en dispositivos con recursos muy limitados. Con apenas 5,9 MB de pesos (7,7 MB en la variante con modelo de lenguaje integrado), el modelo transcribe voz turca localmente sin necesidad de GPU, lo que lo hace adecuado para aplicaciones de privacidad estricta y despliegues en entornos sin aceleración hardware.

La relevancia actual del modelo radica en su relación tamaño/rendimiento: sobre el conjunto de test FLEURS Turkish (743 grabaciones, 329 frases distintas), la variante con LM alcanza un 5,43 % de WER y un 1,62 % de CER en las transcripciones originales, cifras competitivas frente a modelos de 28-72 MB como oayk Zipformer, Duyu-small o MihuAI 66M v2. El modelo se distribuye con un runtime Rust propio (paquete `miskal` 0.3.0) y un script de carga local que gestiona el tokenizador turco y los ajustes de decodificación.

La licencia es la Freya Community License 1.0, una licencia "other" específica del autor cuyos términos comerciales deben revisarse antes de usar el modelo en producción. El modelo se publicó el 20 de diciembre de 2026 y, en el momento de la consulta, no registraba descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR neuronal con encoder CTC y decodificación por haz; no se detalla la topología exacta (probablemente Conformer o similar) |
| Parametros totales | No disponible (los pesos ocupan 5,9 MB en int8 para miskal-tr y 7,7 MB para miskal-tr-lm) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (kernels int8 del motor Rust); no se mencionan otras |
| Idiomas soportados | Turco (tr) |
| Licencia | Freya Community License 1.0 (license: other) |
| Formato de pesos | No disponible en la información proporcionada; el runtime es Rust y el paquete Python `miskal` 0.3.0 carga los ficheros descargados del repo |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un modelo ASR con encoder y decodificación CTC. El proceso de decodificación descrito en la model card indica que se normaliza la entrada a −20 dBFS de RMS, se ejecutan ocho bucles de encoder en tres desplazamientos de entrada (0, 27 y 53 ms), se combinan los candidatos de un haz de ocho y se re-puntúan con un peso CTC de 0,2. La variante `miskal-tr-lm` incorpora un modelo de lenguaje propio que reduce el WER de 6,55 % a 5,43 % y el CER de 1,85 % a 1,62 % sobre FLEURS Turkish original.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO (poco habituales en ASR). Tampoco se documenta ninguna innovación técnica destacable más allá del runtime Rust int8 y la estrategia de multi-offset con re-puntuación por haz.

## Capacidades

- Reconocimiento automático del habla en turco, con salida en texto minúscula, números escritos como palabras y sin puntuación.
- Ejecución local en CPU sin GPU, con huella de memoria muy reducida (30-45 MB de RSS en las mediciones del autor).
- Dos variantes: `miskal-tr` (5,9 MB) para máxima ligereza y `miskal-tr-lm` (7,7 MB) con modelo de lenguaje integrado para menor tasa de error.
- Funcionamiento offline tras la descarga: el audio no sale de la máquina.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada más allá de la transcripción, ni capacidades multilingües (solo turco).
- No se documenta modo "thinking" ni etiquetas think.

## Casos de uso

- Transcripción local de notas de voz en aplicaciones de mensajería: al ejecutarse en CPU con 5,9 MB de pesos, puede integrarse en clientes de escritorio o móviles sin enviar audio a la nube, cumpliendo requisitos de privacidad.
- Subtitulado offline de grabaciones en turco: el modelo procesa audio WAV localmente y devuelve texto plano que puede post-procesarse para añadir puntuación y mayúsculas.
- Asistentes de voz embebidos en dispositivos IoT o Raspberry Pi: la huella de 30-45 MB de RSS y la ausencia de requisitos de GPU permiten desplegarlo en hardware de bajo coste.
- Transcripción de llamadas de atención al cliente en entornos con requisitos de soberanía de datos: el procesamiento íntegramente local evita el envío de conversaciones a servicios externos.
- Indexación y búsqueda de archivos de audio turcos: la salida en minúsculas y sin puntuación es adecuada para alimentar índices de texto normalizado.
- Pipeline de accesibilidad para contenido audiovisual turco: generación de transcripciones para personas con discapacidad auditiva en entornos sin conectividad.
- Evaluación comparativa de ASR en turco: el modelo sirve como baseline ligero en experimentos académicos o de ingeniería.

## Benchmarks y rendimiento

Resultados sobre FLEURS Turkish test split (743 grabaciones, 329 frases distintas). Cada celda muestra WER / CER en porcentaje; menor es mejor.

| Modelo | Build CPU | Total MB | WER / CER original | WER / CER corregido |
|---|---|---:|---:|---:|
| miskal-tr | Rust int8 | 5,9 | 6,55 / 1,85 | 5,71 / 1,49 |
| miskal-tr-lm | Rust int8 + LM | 7,7 | 5,43 / 1,62 | 4,60 / 1,27 |
| oayk Zipformer | ONNX int8, greedy | 28,6 | 5,91 / 1,76 | 5,02 / 1,40 |
| Duyu-small | ONNX 4-bit | 33,5 | 6,96 / 1,96 | 6,17 / 1,63 |
| UfakZeka Kulak | ONNX int8 TDT | 43,0 | 6,61 / 1,89 | 5,83 / 1,58 |
| MihuAI 66M v2 | ONNX int8 | 71,3 | 5,26 / 1,62 | 4,47 / 1,28 |
| MihuAI STT v1 | ONNX int8 | 72,8 | 8,17 / 2,46 | 7,33 / 2,11 |
| balbal-v2 | Fast ONNX + KenLM | 588,0 | 5,28 / 1,55 | 4,44 / 1,20 |
| balbal-v2-manas | Memory-efficient ONNX + KenLM | 918,1 | 4,07 / 1,21 | 3,21 / 0,85 |

Otras evaluaciones reportadas por el autor:

- Evaluación por lotes separada: `miskal-tr-lm` obtiene 5,44 % WER / 1,62 % CER en originales y 4,61 % / 1,27 % en corregidos.
- Mu-Bench Turkish: `miskal-tr-lm` obtiene 10,59 % WER y 20,45 % significant WER tras formateo de números, usando el juez GPT-4.1 del benchmark. El modelo base no fue evaluado en este benchmark.
- Rendimiento en AMD Ryzen AI Max+ 395: `miskal-tr-lm` decodificó cinco clips de FLEURS (55,6 s totales) en 0,90 s con un hilo de CPU y 0,44 s con tres hilos; pico de RSS de 30 MB y 45 MB respectivamente, excluyendo la carga del modelo.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para ejecutarse en CPU.
- Memoria RAM: 30-45 MB de RSS en pico durante la inferencia (según mediciones del autor en Ryzen AI Max+ 395).
- GPU recomendadas: no aplica; no se documenta soporte GPU.
- Cabe en cualquier CPU consumer moderna, incluidos dispositivos embebidos y Raspberry Pi (no se especifican requisitos mínimos de CPU).
- Opciones de despliegue: paquete Python `miskal==0.3.0` con `huggingface_hub>=1.0` para descarga; runtime Rust propio; script `transcribe.py` incluido en el repo para carga local. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo ASR de este tipo).
- Latencia y throughput: 55,6 s de audio decodificados en 0,90 s con un hilo y 0,44 s con tres hilos en Ryzen AI Max+ 395 (excluyendo carga del modelo).

## Comparativa con modelos similares

| Modelo | Tamaño (MB) | WER FLEURS original | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| miskal-tr | 5,9 | 6,55 % | Freya Community License 1.0 | Hugging Face |
| miskal-tr-lm | 7,7 | 5,43 % | Freya Community License 1.0 | Hugging Face |
| oayk Zipformer | 28,6 | 5,91 % | No disponible en la información | Hugging Face |
| Duyu-small | 33,5 | 6,96 % | No disponible en la información | Hugging Face |
| MihuAI 66M v2 | 71,3 | 5,26 % | No disponible en la información | Hugging Face |
| balbal-v2 | 588,0 | 5,28 % | No disponible en la información | Hugging Face |

La ventaja diferencial de miskal-tr es el tamaño: 5,9-7,7 MB frente a 28,6-918,1 MB de las alternativas, con un WER competitivo (5,43 % en la variante con LM) que supera a oayk Zipformer y Duyu-small y queda ligeramente por detrás de MihuAI 66M v2 y balbal-v2. La comparación de licencias de las alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La salida es texto en minúsculas, con números escritos como palabras y sin puntuación; las aplicaciones que necesiten dígitos, mayúsculas o límites de frase deben añadir un paso de formateo.
- Solo soporta turco; no se documentan capacidades multilingües.
- El checkpoint base se seleccionó usando resultados del test de FLEURS, por lo que su puntuación puede ser optimista en grabaciones nuevas.
- La evaluación en Mu-Bench Turkish solo se realizó sobre `miskal-tr-lm`, no sobre el modelo base.
- La licencia Freya Community License 1.0 es una licencia "other" del autor; sus términos para uso comercial no están detallados en la información proporcionada y deben revisarse en el fichero LICENSE del repo antes de desplegar en producción.
- No se documentan sesgos conocidos ni tasas de alucinación específicas.
- El modelo está pensado para CPU y no documenta soporte GPU ni integración con servidores de inferencia estándar (vLLM, TGI, llama.cpp).
- El repo no registraba descargas en el momento de la consulta, lo que puede indicar un ecosistema limitado y menor soporte comunitario.
- Los tamaños reportados excluyen tokenizadores, librerías de runtime y memoria de trabajo; el consumo real será mayor que las cifras de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/freyavoice/miskal-tr
- Modelo en inglés: https://huggingface.co/freyavoice/miskal-en
- Runtime Miskal (GitHub): https://github.com/freyavoiceai/miskal
- Paquete Miskal en PyPI: https://pypi.org/project/miskal/0.3.0/
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset FLEURS-TR fixed v1: https://huggingface.co/datasets/erayyapagci/fleurs-tr-fixed
- Normalizador balbal: https://github.com/erayyap/balbal
- oayk Zipformer: https://huggingface.co/oayk/zipformer-asr-turkish-v1
- Duyu-small: https://huggingface.co/KaanAydinli/Duyu-small
- UfakZeka Kulak: https://huggingface.co/ufakai/ufakzeka-kulak
- MihuAI 66M v2: https://huggingface.co/mihuai/turkish-stt-66m-v2
- MihuAI STT v1: https://huggingface.co/mihuai/turkish-stt
- balbal-v2: https://huggingface.co/erayyapagci/balbal-v2
- balbal-v2-manas: https://huggingface.co/erayyapagci/balbal-v2-manas
