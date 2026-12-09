# espnet/owsm_v4_clean_esp2_s2t_owsm_v4_base_102M

## Resumen

OWSM v4 base (102M) es un modelo de reconocimiento y traducción de voz desarrollado por el equipo de ESPnet (un proyecto de investigación académica centrado en herramientas de procesamiento de habla de código abierto, con contribuciones de universidades como CMU, Johns Hopkins y NTT). Este repositorio concreto empaqueta el checkpoint publicado de OWSM v4 base dentro del sistema `esp2_s2t` de ESPnet3, que unifica tareas de reconocimiento automático de voz (ASR) y traducción de voz (ST) en un único modelo con prompt de tarea. Resuelve el problema de disponer de un sistema de voz-a-texto multilingüe y multitarea con un tamaño reducido (102M de parámetros) que puede ejecutarse en hardware modesto.

El modelo emplea una arquitectura encoder-decoder de tipo Branchformer (encoder E-Branchformer con 6 bloques y decoder Transformer con 6 bloques), con 384 dimensiones de modelo, 6 cabezas de atención y una ventana de entrada de 30 segundos. Acepta audio de 16 kHz mono y puede procesar secuencias superiores a 30 segundos. La relevancia actual reside en su integración con ESPnet3 y su formato de prompt flexible, que permite fijar el idioma de origen y la tarea (ASR o traducción a un idioma destino) mediante argumentos explícitos.

Es importante señalar que este repositorio no contiene pesos propios: únicamente aloja configuraciones y descarga los pesos, el config y el modelo SentencePiece desde `espnet/owsm_v4_base_102M` al cargar el modelo. El autor indica explícitamente que se trata del checkpoint publicado de OWSM v4, no de un modelo entrenado con la receta `owsm_v4_clean`, y que será reemplazado cuando exista uno entrenado con esa receta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder E-Branchformer (encoder) + Transformer (decoder) |
| Parametros totales | 102M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrada de audio de 30 s (admite audio más largo que 30 s según la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Multilingüe (idioma fijado mediante el argumento `language`, por ejemplo `eng`); lista completa no disponible |
| Licencia | no disponible |
| Formato de pesos | Pesos descargados desde `espnet/owsm_v4_base_102M` (formato no especificado); SentencePiece para tokenización |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura OWSM v4 base: un encoder E-Branchformer con `output_size` de 384, 6 cabezas de atención, 6 bloques, CGMLP con 1536 unidades lineales y kernel convolucional de 31, más un decoder Transformer con 6 bloques y 1536 unidades lineales. La entrada de audio se procesa con un frontend de 128 mel bins, `n_fft` de 512, ventana de 400 y hop de 160, con normalización global mean-variance y aumentación SpecAugment (freq mask y time mask). El entrenamiento usa una pérdida combinada con `ctc_weight` de 0.3, optimizador AdamW con learning rate 0.001 y un scheduler piecewise linear warmup.

Según la model card, este checkpoint fue entrenado con la receta `egs2/owsm_v4` sobre el conjunto completo de datos OWSM v4, no con la receta `owsm_v4_clean` que aparece en la configuración del repositorio. La configuración de entrenamiento incluida corresponde a la receta y no se usó para entrenar este checkpoint. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica destacable es el empaquetado en el sistema `esp2_s2t` de ESPnet3, que unifica ASR y traducción de voz bajo un mismo prompt con argumentos `language` y `task`.

## Capacidades

- Reconocimiento automático de voz (ASR) en múltiples idiomas, con el idioma de origen fijado mediante el argumento `language`.
- Traducción de voz (ST) a un idioma destino mediante el argumento `task` con formato `st_<lang>`.
- Procesamiento de audio de 16 kHz mono, incluyendo grabaciones de más de 30 segundos.
- Generación de transcripciones con marcas de tiempo opcionales (símbolos de tiempo como `<0.00>` y `<30.00>` en el preprocesador).
- Soporte de prompt multitarea dentro del sistema `esp2_s2t` de ESPnet3.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del habla.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo acepta audio de más de 30 segundos y puede transcribir conversaciones completas fijando el idioma de origen, lo que lo hace adecuado para actas automáticas y subtitulado.
- Subtitulado de vídeo en varios idiomas: usando la tarea ASR con el idioma correspondiente se obtienen transcripciones que pueden alinearse con marcas de tiempo para generar subtítulos.
- Traducción de voz a texto para contenidos multilingües: con `task` en formato `st_<lang>` se traduce directamente el habla a otro idioma, útil para doblaje o localización de pódcast.
- Investigación en procesamiento de habla: al ser un checkpoint de referencia de OWSM v4 base integrado en ESPnet3, sirve como línea base reproducible para experimentos de ASR y ST en entornos académicos.
- Prototipado de asistentes de voz: su tamaño de 102M permite desplegarlo en entornos con recursos limitados para validar pipelines de voz a texto antes de escalar a modelos mayores.
- Transcripción de audio en centros de contacto: permite convertir llamadas grabadas en texto para análisis de calidad y búsqueda, fijando el idioma de cada mercado.
- Evaluación comparativa de recetas de ESPnet: al estar empaquetado con la receta `owsm_v4_clean`, facilita comparar el checkpoint publicado con futuros modelos entrenados con esa receta.

## Benchmarks y rendimiento

Resultados publicados en la model card (el conjunto de evaluación no se especifica con detalle; los valores corresponden a las métricas CER, TER y WER):

| Dataset | CER | TER | WER |
|---|---|---|---|
| test_clean | 1.45 | 4.75 | 3.8 |
| test_other | 3.96 | 11.03 | 8.96 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de voz y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 102M de parámetros, los pesos en fp32 ocupan aproximadamente 0,4 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también puede ejecutarse en CPU para cargas moderadas.
- Cabe en GPU de consumo: sí, con amplio margen.
- Opciones de despliegue: el modelo está pensado para el sistema `esp2_s2t` de ESPnet3 mediante `espnet3.publication.InferenceModel`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OWSM v4 base (este repositorio) | 102M | 30 s (admite más) | ASR y ST multilingüe | no disponible | Hugging Face (ESPnet) |
| Whisper small (referencia) | 244M | 30 s | ASR y traducción a inglés | MIT (según OpenAI) | Hugging Face |
| Whisper base (referencia) | 74M | 30 s | ASR y traducción a inglés | MIT (según OpenAI) | Hugging Face |

La comparativa con Whisper se ofrece como referencia de categoría; los datos de Whisper no provienen de la información proporcionada en esta ficha y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- El repositorio no contiene pesos propios: depende de la descarga de `espnet/owsm_v4_base_102M`, por lo que requiere conexión y disponibilidad de ese repositorio.
- El checkpoint no fue entrenado con la receta `owsm_v4_clean`; la configuración de entrenamiento incluida no corresponde al entrenamiento real del modelo.
- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del checkpoint original antes de usarlo en producción.
- La lista completa de idiomas soportados no está disponible; solo se documenta el uso del argumento `language` con ejemplo `eng`.
- No se documentan sesgos conocidos ni tasas de alucinación, aunque como todo sistema ASR puede producir transcripciones erróneas en audio con ruido o acentos no representados en el entrenamiento.
- Requiere el sistema `esp2_s2t` de ESPnet3, disponible a través de la PR #6846 de ESPnet, lo que puede suponer una dependencia de una versión concreta del framework.
- El audio debe ser de 16 kHz y mono; otras frecuencias o canales requieren preprocesado previo.
- No se dispone de información sobre cuantizaciones ni formatos alternativos de pesos para despliegue ligero.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/espnet/owsm_v4_clean_esp2_s2t_owsm_v4_base_102M
- Checkpoint original: https://huggingface.co/espnet/owsm_v4_base_102M
- PR de ESPnet con el sistema esp2_s2t: https://github.com/espnet/espnet/pull/6846
- Repositorio ESPnet: https://github.com/espnet/espnet
