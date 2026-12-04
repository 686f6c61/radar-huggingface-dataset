# erayyapagci/balbal-v2-manas

## Resumen

balbal-v2-manas es un modelo de reconocimiento automático del habla (ASR) desarrollado por erayyapagci, diseñado específicamente para turco y inglés con un enfoque en eficiencia computacional. Se trata de un fine-tuning del modelo nvidia/stt_en_fastconformer_ctc_large, al que se le han añadido dos componentes propios: un refinador en bucle de dos capas y una memoria acústica de product-key, junto con decodificación mediante un modelo de lenguaje KenLM de 6-gramas sobre piezas SentencePiece. El resultado es un sistema de 313,3 millones de parámetros que puede ejecutarse en CPU a 123 veces la velocidad de tiempo real sobre 8 hilos.

El modelo aborda el problema del reconocimiento de voz preciso en turco, un idioma con relativamente pocos recursos ASR de calidad comparado con el inglés, manteniendo además un rendimiento competitivo en inglés. Su relevancia radica en la combinación de precisión (8,20 % WER en llamadas telefónicas turcas de Mu-Bench, 4,06 % WER en FLEURS turco) con un despliegue ligero que no requiere GPU, lo que lo hace adecuado para aplicaciones en producción con restricciones de infraestructura.

La arquitectura se basa en FastConformer-CTC con 18 capas, dimensión de modelo 512, 80 canales mel y submuestreo 4x (tramas de 40 ms). El modelo se distribuye en formato ONNX y está entrenado sobre aproximadamente 7.000 horas de audio. La licencia es la balbal-community-license-1.1, una licencia propia del autor que no es de código abierto estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-CTC con refinador en bucle (2 capas Transformer, ancho 256) y memoria acústica product-key |
| Parametros totales | 313,3 M (192,0 M corresponden a la tabla de memoria) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio segmentado en trozos de 30 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | balbal-community-license-1.1 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo parte de nvidia/stt_en_fastconformer_ctc_large y se fine-tunea para turco e inglés. La arquitectura acústica es un FastConformer-CTC de 18 capas con d_model 512, 80 filtros mel y submuestreo 4x, lo que produce tramas de 40 ms. Sobre la salida del encoder se aplica un refinador en bucle de 2 capas Transformer (ancho 256) que realiza 3 pasadas, donde cada pasada toma como entrada la distribución CTC anterior. Además, se incorpora una memoria acústica product-key con 1000×1000 subclaves, 8 cabezas, top-32, dimensión de valor 192 y contexto de 3 tramas; de los 313,3 M de parámetros, 192,0 M pertenecen a esta tabla de memoria, de la que solo se leen algunas filas por trama.

El vocabulario consta de 2.048 piezas SentencePiece más el token CTC blank. La decodificación se realiza con un modelo de lenguaje KenLM de 6-gramas sobre las piezas SentencePiece. El entrenamiento utilizó aproximadamente 7.000 horas de audio, aunque la model card no detalla la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables típicamente a ASR). La salida es texto con mayúsculas, puntuación y marcas de tiempo por palabra; los números se convierten a dígitos mediante normalización inversa de texto en el código, y el audio superior a 30 s se corta en fragmentos de 30 s.

## Capacidades

- Reconocimiento automático del habla en turco e inglés con salida de texto con mayúsculas, puntuación y marcas de tiempo por palabra.
- Manejo de llamadas telefónicas en turco con precisión destacada (8,20 % WER en Mu-Bench).
- Reconocimiento de habla leída en turco (4,06 % WER en FLEURS) y en inglés (2,97 % WER en LibriSpeech clean).
- Normalización inversa de texto: los números se emiten como dígitos (desactivable con `--no-itn`).
- Procesamiento de audio largo mediante segmentación en trozos de 30 s.
- Ejecución en CPU con alto rendimiento (123× tiempo real en 8 hilos).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo puramente ASR).
- No dispone de capacidades de visión, audio generativo ni modo thinking.

## Casos de uso

- Transcripción de llamadas de atención al cliente en turco: el modelo logra un 8,20 % WER en Mu-Bench (llamadas telefónicas turcas), lo que lo hace adecuado para transcribir conversaciones de centros de contacto y alimentar sistemas de análisis de calidad o búsqueda sobre grabaciones.
- Subtitulado y transcripción de reuniones en inglés: con 13,31 % WER en AMI (reuniones) y 5,20 % WER en TED-LIUM 3, puede emplearse para generar actas o subtítulos de reuniones y charlas, aunque requiere segmentación previa en trozos de 30 s.
- Transcripción de audio de dominio público y podcasts: su rendimiento en LibriSpeech (2,97 % clean / 6,45 % other) y GigaSpeech (12,30 % WER) permite transcribir contenido hablado para indexación o accesibilidad.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse a 123× tiempo real en 8 hilos de CPU, es viable para pipelines de transcripción masiva en infraestructura sin aceleradores, reduciendo costes frente a soluciones que requieren GPU.
- Aplicaciones móviles o de borde: el formato ONNX y el bajo requisito computacional permiten integrar el modelo en aplicaciones Android (el autor menciona una app Android) para dictado o transcripción local sin conexión.
- Análisis de llamadas financieras en inglés: con 15,61 % WER en Earnings-22, puede emplearse para transcribir earnings calls y extraer información estructurada, aunque la precisión es menor que en habla leída.
- Transcripción de discursos parlamentarios o políticos: con 7,82 % WER en Vox Populi (inglés), es útil para generar transcripciones de debates y corpus políticos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Dataset | Idioma | Metrica | Valor |
|---|---|---|---|
| Mu-Bench (tr-TR phone calls) | Turco | WER | 8,20 |
| Mu-Bench (tr-TR phone calls) | Turco | sigWER | 14,89 |
| FLEURS (Turkish) | Turco | WER / CER | 4,06 / 1,21 |
| LibriSpeech (clean) | Ingles | WER | 2,97 |
| LibriSpeech (other) | Ingles | WER | 6,45 |
| AMI (Meetings test, ihm) | Ingles | WER | 13,31 |
| Earnings-22 | Ingles | WER | 15,61 |
| Vox Populi (en) | Ingles | WER | 7,82 |
| GigaSpeech | Ingles | WER | 12,30 |
| SPGI Speech | Ingles | WER | 5,73 |
| TED-LIUM 3 (release3) | Ingles | WER | 5,20 |

La model card indica un WER medio de 8,67 % en los conjuntos de test del English Open ASR Leaderboard. La velocidad en CPU es de 123× tiempo real sobre 8 hilos de un AMD Ryzen AI Max+ 395 (100 clips, batch 1).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para ejecución en CPU y se distribuye en ONNX, por lo que no requiere VRAM en su configuración principal.
- GPU recomendadas: no especificadas; al ser un modelo pequeño (313,3 M de parámetros) podría ejecutarse en GPUs de consumo como RTX 4090 o incluso inferiores, pero no se proporcionan datos de rendimiento en GPU.
- Cabe en GPU de consumo: probablemente sí por tamaño, aunque no hay datos oficiales de VRAM ni latencia en GPU.
- Opciones de despliegue: ONNX Runtime (formato distribuido), con el código del autor en GitHub (Apache 2.0) que incluye decodificación KenLM e ITN. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a ASR).
- Latencia y throughput: 123× tiempo real en 8 hilos de CPU (AMD Ryzen AI Max+ 395), batch 1, 100 clips.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Mu-Bench WER (tr) | FLEURS tr WER | Velocidad CPU | Licencia |
|---|---|---|---|---|---|---|
| balbal-v2-manas | 313 M | tr, en | 8,20 | 4,06 | 123× | balbal-community-1.1 |
| balbal-v2 (hermano) | 45 M | tr, en | No disponible | No disponible | 236× | No disponible |
| nvidia/stt_en_fastconformer_ctc_large (base) | No disponible | en | No disponible | No disponible | No disponible | No disponible |

La model card menciona un hermano menor, balbal-v2, de 45 M de parámetros y 236× tiempo real, pero no proporciona sus resultados de WER en la información disponible. No se dispone de datos comparativos con otros modelos ASR turcos de código abierto en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); no han sido validados de forma independiente.
- La licencia balbal-community-license-1.1 es una licencia propia, no estándar de código abierto; es necesario revisar sus términos para uso comercial, ya que puede imponer restricciones no especificadas en la información disponible.
- El modelo solo soporta turco e inglés; no cubre otros idiomas.
- El audio superior a 30 s se corta en fragmentos de 30 s, lo que puede degradar la coherencia en transcripciones largas y requiere post-procesado para unir segmentos.
- Riesgo de alucinación inherente a los modelos ASR: pueden generar texto plausible pero incorrecto en audio con ruido, acentos no vistos o solapamiento de hablantes.
- El rendimiento en llamadas telefónicas (8,20 % WER) y reuniones (13,31 % WER) es notablemente peor que en habla leída (2,97 % en LibriSpeech clean), por lo que en dominios ruidosos la precisión puede ser insuficiente para aplicaciones críticas.
- No se dispone de información sobre sesgos demográficos, acentos regionales turcos o variedades dialectales.
- El modelo no soporta tool calling, agentes ni razonamiento; es exclusivamente ASR.
- La memoria product-key (192 M de parámetros) se lee parcialmente por trama, pero el tamaño total del repo es de 3,9 GB, lo que puede ser relevante para despliegues con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/erayyapagci/balbal-v2-manas
- Modelo hermano balbal-v2: https://huggingface.co/erayyapagci/balbal-v2
- Página del modelo y demo: https://erayy.com/balbal/
- Página en turco: https://erayy.com/tr/balbal/
- Código (Apache 2.0): https://github.com/erayyap/balbal
- Modelo base: https://huggingface.co/nvidia/stt_en_fastconformer_ctc_large
