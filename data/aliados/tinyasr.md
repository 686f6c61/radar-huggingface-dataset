# Aliados/TinyASR

## Resumen
TinyASR es un sistema de reconocimiento automático del habla (ASR) publicado por Telegram y distribuido en este repositorio como espejo por el usuario Aliados. Se trata de un conjunto de 16 paquetes de idioma cuantizados en INT4, empaquetados en archivos `.tzf`, junto con el modelo Silero VAD en formato ONNX para detección de actividad de voz. Cubre 39 idiomas, incluyendo los principales europeos, asiático-orientales y varios de Asia meridional.

El modelo se distribuye como runtime cuantizado en INT4, lo que reduce el espacio en disco y permite ejecución local en CPU o GPU sin necesidad de infraestructura de servidor dedicada. La librería `tinyasr` y el código fuente están disponibles en GitHub, y los pesos derivan de los modelos originales de Telegram sin modificar (solo descomprimidos).

Su relevancia actual radica en ofrecer una alternativa open source bajo Apache 2.0 para transcripción multilingüe de bajo coste computacional, entrenada principalmente sobre YODAS v3 (audio de YouTube con licencia Creative Commons), lo que facilita su uso en aplicaciones de subtitulado, transcripción y pipelines de voz sin dependencias de servicios comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio se distribuye como runtime cuantizado, no se detalla la topología interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 |
| Idiomas soportados | 39: af, ar, az, bg, bs, cs, da, de, el, en, es, et, fi, fr, hi, hr, hu, is, it, ja, ko, lt, lv, mk, mr, nl, no, pl, pt, ro, ru, sk, sl, sq, sr, sv, tr, uk, ur, vi |
| Licencia | Apache 2.0 (modelos y librería); Silero VAD bajo MIT; corpus YODAS v3 bajo CC BY 3.0 |
| Formato de pesos | `.tzf` (paquetes de idioma cuantizados INT4, descomprimidos de `.tzf.gz`); `silero_vad.onnx` en ONNX |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo (no se especifica si es un transformer, conformer, híbrido u otra topología). El repositorio distribuye únicamente los artefactos de inferencia cuantizados a INT4 en archivos `.tzf`, organizados por grupos de idiomas: por ejemplo, `en-es-it-pt.tzf`, `fr-de.tzf`, `nl-sv-no-da-is-af.tzf`, `en-ru-uk.tzf`, `pl-cs-sk.tzf`, `bg-sr-hr-bs-sl-mk.tzf`, `hu-fi-et.tzf`, `lt-lv.tzf`, `tr-az.tzf`, `ro-sq.tzf`, `hi-mr-ur.tzf`, y paquetes individuales para árabe, griego, japonés, coreano y vietnamita.

Los modelos fueron entrenados principalmente sobre YODAS v3 (ESPnet), un corpus de audio de YouTube con licencia Creative Commons. No se indica en la información disponible si hubo etapas de RLHF, DPO ni detalles sobre el número de tokens o composición exacta del dataset de entrenamiento. Se incluye además el modelo Silero VAD (ONNX) para segmentación de voz, que la librería TinyASR utiliza como componente de preprocesado.

## Capacidades
- Reconocimiento automático del habla (ASR) multilingüe en 39 idiomas.
- Transcripción de audio en tiempo real o por lotes mediante la librería `tinyasr`.
- Detección de actividad de voz (VAD) mediante Silero VAD para segmentar audio antes de la transcripción.
- Ejecución local con pesos cuantizados en INT4, pensada para entornos con recursos limitados.
- Carga selectiva de paquetes de idioma: solo se carga el `.tzf` correspondiente a los idiomas necesarios.
- Soporte de inferencia en CPU y GPU a través del runtime `tinyasr` (no se especifica backend concreto).
- No se indica soporte de tool calling, agentes, visión, audio generation ni modo de razonamiento.

## Casos de uso
- Subtitulado automático de vídeos en YouTube: el modelo puede transcribir audio de creadores en cualquiera de los 39 idiomas soportados cargando únicamente el paquete `.tzf` correspondiente, lo que reduce el uso de memoria y disco en servidores de procesado por lotes.
- Transcripción de reuniones y llamadas: combinando Silero VAD para segmentar intervenciones y TinyASR para transcribir cada segmento, se puede construir un pipeline de actas automáticas en local sin enviar audio a servicios externos.
- Atención al cliente con voz: integrado en un sistema de telefonía o VoIP, el modelo transcribe en tiempo real las intervenciones del usuario en español, inglés, francés o alemán para alimentar un chatbot o un sistema de ticketing.
- Accesibilidad y subtítulos en directo: despliegue en dispositivos edge o mini-PC para generar subtítulos en tiempo real de charlas o eventos multilingües, aprovechando la cuantización INT4 para reducir requisitos de hardware.
- Indexación y búsqueda de archivos de audio: transcripción masiva de archivos de audio de una organización para construir un índice de búsqueda textual sobre el contenido hablado, cargando los paquetes de idioma relevantes según el corpus.
- Investigación lingüística y corpus: generación de transcripciones automáticas de grabaciones en lenguas menos representadas (por ejemplo, albanés, macedonio, urdu o letón) para estudios comparativos o creación de datasets etiquetados.
- Pipelines de voz para asistentes embebidos: uso del modelo como componente ASR en asistentes de voz locales (Raspberry Pi, mini-PC) donde no es viable ejecutar modelos de varios gigabytes en FP16.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER, MMLU ni comparativas cuantitativas con otros sistemas ASR.

## Requisitos de hardware
- VRAM/RAM estimada: no disponible de forma explícita. El repositorio completo ocupa 12,1 GB, pero la carga es selectiva por paquete `.tzf`; cada paquete de idioma es una fracción del total, por lo que la huella en memoria en inferencia es considerablemente menor que el tamaño del repositorio.
- GPU recomendadas: no disponibles en la información proporcionada. Al estar cuantizado en INT4 y pensado para ejecución local, es plausible su uso en GPUs de gama media (RTX 3060/4060 o superiores) y en CPU, pero el autor no publica requisitos mínimos.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; la cuantización INT4 sugiere compatibilidad con hardware modesto, pero no se detalla.
- Opciones de despliegue: librería `tinyasr` (runtime propio, disponible en github.com/dkaraush/tinyasr). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje sino un sistema ASR con formato propietario `.tzf`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| TinyASR (este) | no disponible | no disponible | 39 | Apache 2.0 | `.tzf` INT4 + ONNX VAD | Runtime propio `tinyasr`; entrenado sobre YODAS v3 |
| Whisper (OpenAI) | 39M a 1,55B según variante | 30 s por ventana | ~99 | MIT | safetensors, GGUF, ONNX | Ecosistema amplio (whisper.cpp, faster-whisper) |
| Silero STT | no disponible | no disponible | limitado | MIT/CC | ONNX | Enfoque en bajo consumo |
| Vosk | no disponible | streaming | ~20 | Apache 2.0 | propio | Enfoque en streaming offline |

La comparativa cuantitativa de rendimiento (WER) no está disponible en la información proporcionada. Las alternativas se listan por categoría (ASR open source multilingüe) sin datos de rendimiento comparativo verificables.

## Limitaciones y advertencias
- No se publican métricas de calidad (WER) ni benchmarks, por lo que no es posible evaluar su precisión frente a alternativas como Whisper sin pruebas propias.
- La arquitectura y el número de parámetros no están documentados en el repositorio; esto dificulta estimar requisitos de hardware y comportamiento en producción.
- El formato `.tzf` es específico de la librería `tinyasr`; no es directamente compatible con ecosistemas estándar (transformers, whisper.cpp, ONNX Runtime) sin conversión.
- La cobertura de idiomas varía: algunos paquetes agrupan varios idiomas (por ejemplo, `bg-sr-hr-bs-sl-mk.tzf`) y otros son individuales, lo que puede implicar calidad heterogénea entre lenguas.
- Sesgos conocidos: no documentados. Al entrenarse sobre YouTube (YODAS v3), es esperable sesgo hacia dominios y acentos presentes en esa fuente, aunque el autor no lo advierte explícitamente.
- Riesgo de alucinación en ASR: no documentado; en modelos ASR es habitual en segmentos con ruido, música o silencios largos, por lo que se recomienda combinar con VAD (Silero) y validación posterior.
- Licencia Apache 2.0 permite uso comercial del modelo y la librería, pero el corpus de entrenamiento YODAS v3 está bajo CC BY 3.0 y requiere atribución; Silero VAD está bajo MIT con su propio aviso de copyright.
- El repositorio es un espejo no oficial (autor Aliados) de los modelos originales de Telegram; para producción conviene verificar contra el repositorio upstream `TelegramMessenger/TinyASR`.
- El commit de referencia (`c2e03f26442ab2e4b9e14c3919a85eede2f86d84`) fija la versión de los artefactos, pero no hay garantía de actualizaciones por parte del espejo.

## Enlaces
- Hugging Face (este espejo): https://huggingface.co/Aliados/TinyASR
- Repositorio upstream en Hugging Face: https://huggingface.co/TelegramMessenger/TinyASR
- Código fuente: https://github.com/dkaraush/tinyasr (commit `c2e03f26442ab2e4b9e14c3919a85eede2f86d84`)
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Silero VAD: https://github.com/snakers4/silero-vad
- Licencia CC BY 3.0 (YODAS): https://creativecommons.org/licenses/by/3.0/
