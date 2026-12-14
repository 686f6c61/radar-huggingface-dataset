# batiai/batisay-ko-turbo

## Resumen
batisay-ko-turbo es un modelo de reconocimiento automático del habla (ASR) en coreano, desarrollado por batiai como ajuste fino de OpenAI Whisper large-v3-turbo (809 M de parámetros). Está especializado en audio telefónico (8 kHz), reuniones multiparlante, clases y conversación cotidiana, y se distribuye en formato GGML/GGUF para ejecución local con whisper.cpp, además de una variante MLX para Apple Silicon.

El modelo resuelve el problema de la transcripción de voz en coreano sin enviar audio a servidores externos y sin coste por minuto, con un rendimiento en tiempo real muy alto: según la model card, transcribe una llamada de 51 minutos en aproximadamente 1 minuto en un Mac M4 Max (rtf 0,017 en MLX fp16, unas 58 veces más rápido que el tiempo real). Su relevancia actual radica en que cubre un nicho poco atendido —ASR coreano de dominio telefónico y de reuniones— con pesos cuantizados de apenas 548 MB en q5_K, ejecutables en hardware de consumo.

La versión actual es v1.1 (junio de 2026), que corrige la precisión en llamadas largas reales respecto a la versión base y mantiene el rendimiento multidominio de v1.0. La licencia es BatiAI Community v2, con uso libre para fines personales, internos, de investigación y no comerciales, y condiciones negociadas para SaaS externo o uso comercial de gran volumen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo; encoder de Whisper large-v3) |
| Parámetros totales | 808.878.080 (~809 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantización | q4_0, q5_0, q5_K, q6_K, q8_0, f32 (GGML); fp16 en MLX |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | BatiAI Community v2 (conversión automática a Apache 2.0 a los 4 años del lanzamiento) |
| Formato de pesos | GGML/GGUF (.bin), safetensors, MLX |

## Arquitectura y entrenamiento
El modelo parte de OpenAI Whisper large-v3-turbo, un transformer encoder-decoder de 809 M de parámetros cuyo encoder procede de Whisper large-v3 y cuyo decoder está reducido a 4 capas. batiai realizó un ajuste fino en coreano con un ciclo de entrenamiento progresivo en 3 fases sobre aproximadamente 4.300 horas de audio seleccionado por calidad de un pool disponible de más de 25.000 horas, con datos de AI Hub que cubren habla general (KsponSpeech), reuniones, clases, conversación cotidiana, llamadas de centro de atención al cliente a 8 kHz y llamadas con ruido.

Las etiquetas de transcripción se limpiaron eliminando anotaciones para producir salidas limpias, y en cada ciclo se reintrodujo KsponSpeech para evitar el olvido catastrófico de los dominios previos. La versión v1.1 diversificó los datos telefónicos y redujo el sobreajuste al dominio de atención al cliente, recuperando precisión en llamadas largas reales. No se menciona en la información disponible el uso de RLHF ni DPO.

## Capacidades
- Reconocimiento automático del habla en coreano en múltiples dominios: llamadas telefónicas (8 kHz), reuniones multiparlante (16 kHz), clases, conversación cotidiana y habla general.
- Transcripción de audio largo: la model card reporta llamadas de hasta 51 minutos con buen rendimiento.
- Salida limpia sin anotaciones de transcripción.
- Soporte de streaming mediante el ejemplo `stream` de whisper.cpp.
- Ejecución totalmente local y offline en macOS, Linux, Windows, iOS y Android (whisper.cpp) y en Apple Silicon (MLX).
- Detección y transcripción de inglés (etiqueta `en`), aunque el foco principal es coreano.
- No dispone de tool calling, capacidades de agente, visión ni audio generativo: es un modelo ASR puro.

## Casos de uso
- Transcripción de llamadas de centro de atención al cliente: el modelo está entrenado específicamente con audio telefónico a 8 kHz y obtiene un CER del 5,67 % en el benchmark interno de dominio; permite generar transcripciones locales sin enviar grabaciones a terceros.
- Actas automáticas de reuniones: con un CER del 8,90 % en audio multiparlante a 16 kHz, se integra en pipelines que transcriben reuniones y alimentan un resumidor posterior, como hace la aplicación BatiFlow.
- Subtitulado y transcripción de clases y conferencias: el modelo cubre el dominio de clases y conferencias dentro de su entrenamiento multidominio, con cuantizaciones de 548 MB que caben en cualquier portátil.
- Análisis de calidad y cumplimiento en grabaciones largas: la opción `--suppress-nst --max-context 0` de whisper.cpp evita repeticiones y colapsos del decoder en silencios y transiciones, lo que permite transcribir llamadas de más de 60 minutos con una recall de cifras financieras de aproximadamente el 83 % según la model card.
- Aplicaciones móviles y de escritorio offline: los binarios GGML funcionan en iOS y Android mediante whisper.cpp, lo que habilita dictado y notas de voz sin conexión.
- Investigación en ASR coreano: al ser un ajuste fino documentado de Whisper large-v3-turbo con benchmarks por dominio, sirve como línea base reproducible para experimentos de reconocimiento de habla en coreano.
- Integración en flujos de atención al cliente en tiempo real: con un rtf de 0,026 en ggml q5_0 (unas 38 veces más rápido que el tiempo real en un M4 Max), es viable la transcripción casi en directo de llamadas entrantes.

## Benchmarks y rendimiento
Resultados de CER (tasa de error de caracteres, menor es mejor) publicados en la model card, con N=500 por dominio y normalización estricta:

| Dominio | turbo | base | large |
|---|---|---|---|
| Conversación cotidiana | 3,00 % | — | — |
| Llamada de atención (8 kHz, in-domain) | 5,67 % | — | 10,00 % |
| Habla general (limpia, KsponSpeech eval_clean) | 6,99 % | 7,77 % | 7,41 % |
| Habla general (con ruido, KsponSpeech eval_other) | 8,33 % | 12,28 % | 8,49 % |
| Reunión (multiparlante, 16 kHz) | 8,90 % | — | 9,87 % |

Llamadas largas reales (muestra pequeña de 5 llamadas de 2 a 51 minutos, unas 27.000 caracteres, con transcripción de referencia automática):

| Modelo | CER en llamadas reales |
|---|---|
| batisay-ko-turbo (MLX) | 14,85 % |
| batisay-ko-turbo (ggml q5_0, distribución) | 17,1 % |
| batisay-ko-base | 19,11 % |

Velocidad en Mac M4 Max sobre una llamada de 7,8 minutos:

| Formato | Tamaño | rtf | Llamada de 7,8 min | Llamada de 51 min |
|---|---|---|---|---|
| MLX fp16 | 1,6 GB | 0,017 (~58×) | 8,2 s | 0,9 min |
| ggml q5_0 | 548 MB | 0,026 (~38×) | 12,2 s | 1,3 min |
| ggml q4_0 | 453 MB | 0,028 | 13,3 s | 1,4 min |
| ggml q8_0 | 834 MB | 0,036 | 16,7 s | 1,8 min |

## Requisitos de hardware
- VRAM/RAM estimada según cuantización: q4_0 453 MB (1 GB+ de RAM recomendada), q5_0 y q5_K 548 MB (2 GB+), q6_K 649 MB (2 GB+), q8_0 834 MB (2 GB+), f32 1,6 GB (4 GB+).
- Cabe en GPU de consumo: sí, en cualquier GPU con 2 GB o más de VRAM; también funciona en CPU y en Apple Silicon vía Metal o MLX.
- GPU recomendadas: no se especifican GPU concretas en la información disponible; las mediciones publicadas son en Apple M4 Max (Metal/MLX) y en GPU con transformers para los benchmarks de CER.
- Opciones de despliegue: whisper.cpp (Mac, Linux, Windows, iOS, Android), MLX (Apple Silicon), transformers con AutoProcessor (compatible a partir de la versión 4.57), y la aplicación BatiFlow.
- Latencia y throughput: rtf de 0,017 en MLX fp16 y 0,026 en ggml q5_0 en M4 Max, equivalentes a entre 38 y 58 veces el tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | CER en llamadas reales | Formato |
|---|---|---|---|---|---|
| batisay-ko-turbo (este modelo) | 809 M | ko, en | BatiAI Community v2 | 14,85 % (MLX) / 17,1 % (ggml) | GGML, MLX, safetensors |
| batisay-ko-base | No disponible | ko, en | Apache 2.0 | 19,11 % | GGML, MLX |
| Whisper large-v3-turbo (base) | 809 M | multilingüe | MIT (según el modelo base de OpenAI; no confirmado en la información disponible) | No disponible | safetensors |
| batisay-ko-nano | 0,45 B (Cohere Transcribe 2 Nano) | ko, en | No disponible | No disponible (la model card indica que en clips cortos es similar y en llamadas largas turbo va algo por delante) | No disponible |

## Limitaciones y advertencias
- Sesgos: el entrenamiento se centra en coreano con datos de AI Hub; el rendimiento en otros dialectos, acentos o jerga no representados en esos datos no está documentado.
- Alucinación: en transcripciones largas, whisper.cpp puede producir repeticiones en silencios y transiciones; la model card recomienda `--suppress-nst --max-context 0` para mitigarlo.
- Artefactos en cuantización: la versión q5_0 añade caracteres latinos sueltos ("o", "b.") al inicio de enunciados cortos de unos 2 segundos (7 de 200 casos); q5_K, q6_K y q8_0 no presentan ese problema, por lo que se recomienda q5_K.
- Idiomas: solo coreano e inglés; no es un modelo multilingüe general.
- Licencia: BatiAI Community v2 permite uso personal, interno, de investigación, no comercial y público sin condiciones, pero el SaaS externo, la reventa y el uso comercial con ingresos anuales superiores a 1.000 millones de wones requieren negociación con support@bati.ai; la conversión automática a Apache 2.0 llega a los 4 años del lanzamiento.
- Evaluación: los benchmarks de llamadas reales se basan en una muestra pequeña (5 llamadas) y con transcripción de referencia automática, no humana; la propia model card advierte de que son indicadores de comparación relativa entre versiones, no valores absolutos.
- Compatibilidad: transformers requiere la versión 4.57 o superior por un hotfix de compatibilidad de AutoProcessor.

## Enlaces
- Hugging Face: https://huggingface.co/batiai/batisay-ko-turbo
- Variante MLX: https://huggingface.co/batiai/batisay-ko-turbo-mlx
- Variante base con licencia Apache 2.0: https://huggingface.co/batiai/batisay-ko-base
- Variante nano: https://huggingface.co/batiai/batisay-ko-nano
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Licencia BatiAI Community v2: https://github.com/batiai/batiai-models/blob/main/LICENSE-BATIAI-COMMUNITY.md
- Discusión sobre q5_0 y q5_K: https://huggingface.co/batiai/batisay-ko-turbo/discussions/2
- Discusiones del modelo: https://huggingface.co/batiai/batisay-ko-turbo/discussions
