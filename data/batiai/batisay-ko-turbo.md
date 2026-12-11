# batiai/batisay-ko-turbo

## Resumen

batisay-ko-turbo es un modelo de reconocimiento automático del habla (ASR) especializado en coreano, desarrollado por BatiAI como fine-tuning de OpenAI Whisper large-v3-turbo (809 millones de parámetros). Su objetivo es transcribir audio coreano en dominios exigentes —llamadas telefónicas a 8 kHz, reuniones con múltiples hablantes, clases y conversación cotidiana— ejecutándose íntegramente en local, sin enviar audio a servidores externos ni coste por minuto. Se distribuye principalmente en formato GGML/GGUF para whisper.cpp y en una variante MLX para Apple Silicon.

El modelo parte del encoder de Whisper large-v3 y conserva la arquitectura transformer encoder-decoder original de Whisper, pero se ha reentrenado con aproximadamente 4.300 horas de audio coreano seleccionado por calidad (de más de 25.000 horas disponibles), con datos de AI Hub que cubren conversación general (KsponSpeech), reuniones, clases, llamadas de centro de contacto y llamadas con ruido. La versión v1.1 (junio de 2026) corrige el sobreajuste al dominio de atención telefónica de la v1.0 y recupera precisión en llamadas largas reales.

Su relevancia actual radica en dos factores: por un lado, ofrece transcripción coreana de alta precisión en hardware de consumo (548 MB en cuantización q5_K, con un factor de tiempo real de 0,026 sobre un M4 Max, es decir, unas 38 veces más rápido que tiempo real); por otro, la licencia BatiAI Community v2 permite uso personal, interno, investigación y no comercial sin fricción, con conversión automática a Apache 2.0 cuatro años después del lanzamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo; encoder de large-v3) |
| Parámetros totales | 808.878.080 (809 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantización | q4_0 (453 MB), q5_0 (548 MB), q5_K (548 MB), q6_K (649 MB), q8_0 (834 MB), f32 (1,6 GB); MLX fp16 (1,6 GB) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | BatiAI Community v2 (conversión a Apache 2.0 a los 4 años) |
| Formato de pesos | GGML/GGUF (whisper.cpp), safetensors (MLX fp16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI en su variante large-v3-turbo: un encoder transformer que procesa espectrogramas de audio de 30 segundos y un decoder autorregresivo que genera tokens de texto, con aproximadamente 809 millones de parámetros totales. El encoder corresponde a Whisper large-v3 y el decoder es la versión reducida de la variante turbo, lo que rebaja el coste de inferencia respecto a large-v3 completo manteniendo la calidad de representación acústica.

El entrenamiento consistió en un ajuste fino en tres ciclos progresivos sobre unas 4.300 horas de audio coreano cuidadosamente seleccionado (frente a las más de 25.000 horas disponibles), con datos de AI Hub que abarcan conversación general (KsponSpeech), reuniones multihablante, clases, conversación cotidiana, llamadas de centro de contacto a 8 kHz y llamadas con ruido. Las etiquetas se depuraron eliminando anotaciones de transcripción para producir salidas limpias, y cada ciclo reintroduce KsponSpeech para evitar el olvido catastrófico del dominio general. No se documenta uso de RLHF ni DPO; se trata de aprendizaje supervisado sobre pares audio-transcripción. La v1.1 añade diversificación de datos de llamada y elimina el sobreajuste al dominio de atención telefónica de la v1.0.

## Capacidades

- Transcripción de voz a texto en coreano en múltiples dominios: llamadas telefónicas (8 kHz), reuniones con múltiples hablantes (16 kHz), clases, conversación cotidiana y audio general.
- Reconocimiento de voz en inglés como idioma secundario declarado.
- Funcionamiento totalmente offline y on-device, sin envío de audio a servidores externos.
- Ejecución en Mac, Linux, Windows, iOS y Android mediante whisper.cpp, y en Apple Silicon mediante MLX.
- Soporte de streaming en tiempo real a través de `whisper.cpp/examples/stream`.
- Mitigación de alucinaciones en pasajes largos mediante las opciones `--suppress-nst` y `--max-context 0`, que evitan repeticiones y colapsos del decoder en silencios y transiciones (recall de cifras financieras de ~83 % en llamadas de más de 60 minutos).
- No soporta tool calling, function calling, agentes, visión ni audio de entrada más allá del propio ASR.

## Casos de uso

- Transcripción de llamadas de centro de contacto: el modelo está entrenado específicamente con audio telefónico a 8 kHz y logra un CER del 5,67 % en su benchmark in-domain, por lo que puede transcribir conversaciones de atención al cliente para control de calidad, análisis de sentimiento o cumplimiento normativo sin enviar el audio a la nube.
- Actas de reuniones: con CER del 8,90 % en reuniones multihablante a 16 kHz, permite generar transcripciones de juntas que después se resumen con un LLM, manteniendo el audio dentro de la infraestructura de la organización.
- Subtitulado y documentación de clases y conferencias: la ventana de procesamiento de Whisper (segmentos de 30 s) y el modo de streaming de whisper.cpp permiten generar subtítulos casi en tiempo real en un portátil Apple Silicon.
- Asistentes de voz para aplicaciones coreanas: al ejecutarse en dispositivo con 548 MB en q5_K y requerir solo 2 GB de RAM, puede integrarse en apps móviles o de escritorio para dictado y comandos de voz sin coste por minuto.
- Anonimización y minería de conversaciones: la transcripción local facilita pipelines de búsqueda, indexación y análisis sobre grabaciones sensibles sin exponerlas a terceros.
- Investigación en ASR coreano: sirve como línea base reproducible y como punto de partida para fine-tuning adicional en dominios específicos (legal, médico, técnico) gracias a su licencia permisiva para investigación.
- Herramientas de accesibilidad: transcripción en vivo de conversaciones presenciales o llamadas para personas con discapacidad auditiva, ejecutándose en el propio dispositivo.

## Benchmarks y rendimiento

Precisión (CER, menor es mejor; N=500 por dominio, normalización estricta, medido en GPU con transformers):

| Dominio | batisay-ko-turbo | batisay-ko-base | Whisper large (referencia del autor) |
|---|---|---|---|
| Conversación cotidiana | 3,00 % | no disponible | no disponible |
| Llamada de atención (8 kHz, in-domain) | 5,67 % | no disponible | 10,00 % |
| Voz general limpia (KsponSpeech eval_clean) | 6,99 % | 7,77 % | 7,41 % |
| Voz general con ruido (KsponSpeech eval_other) | 8,33 % | 12,28 % | 8,49 % |
| Reunión multihablante (16 kHz) | 8,90 % | no disponible | 9,87 % |

Llamadas reales de larga duración (2 a 51 minutos, muestra pequeña de 5 llamadas y ~27.000 caracteres, referencia automática no humana):

| Modelo | CER en llamadas reales |
|---|---|
| batisay-ko-turbo (MLX) | 14,85 % |
| batisay-ko-turbo (ggml q5_0, distribuido) | 17,1 % |
| batisay-ko-base | 19,11 % |

Velocidad medida en Mac M4 Max sobre una llamada de 7,8 minutos:

| Formato | Tamaño | rtf | Llamada de 7,8 min | Llamada de 51 min |
|---|---|---|---|---|
| MLX fp16 | 1,6 GB | 0,017 (~58×) | 8,2 s | 0,9 min |
| ggml q5_0 | 548 MB | 0,026 (~38×) | 12,2 s | 1,3 min |
| ggml q4_0 | 453 MB | 0,028 | 13,3 s | 1,4 min |
| ggml q8_0 | 834 MB | 0,036 | 16,7 s | 1,8 min |

## Requisitos de hardware

- VRAM/RAM estimada: 1 GB o más para q4_0; 2 GB o más para q5_K, q5_0, q6_K y q8_0; 4 GB o más para f32.
- GPU recomendadas: no se especifican GPU discretas; el autor documenta ejecución en Apple Silicon (MLX y whisper.cpp con Metal) y en CPU en Mac, Linux, Windows, iOS y Android.
- Cabe en GPU de consumo: sí, con cuantizaciones q4_0 a q8_0 (453–834 MB), aunque no se publican cifras de VRAM específicas para tarjetas NVIDIA o AMD.
- Opciones de despliegue: whisper.cpp (`whisper-cli`, ejemplo `stream` para tiempo real), MLX (`mlx_whisper`), y Transformers `AutoProcessor` con la corrección de compatibilidad 4.57+.
- Latencia y throughput: rtf de 0,017 a 0,036 según formato en M4 Max (entre 28 y 58 veces tiempo real); una llamada de 212 segundos se transcribe en unos 5 segundos según la prueba interna del equipo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| batisay-ko-turbo | 809 M | segmentos de 30 s | ko, en | BatiAI Community v2 | ASR coreano multiescena, on-device |
| batisay-ko-base | no disponible | segmentos de 30 s | ko, en | Apache 2.0 | ASR coreano general, uso comercial libre |
| OpenAI Whisper large-v3-turbo | 809 M | segmentos de 30 s | multilingüe | Apache 2.0 | ASR multilingüe general |
| Whisper large-v3 | ~1.550 M | segmentos de 30 s | multilingüe | Apache 2.0 | ASR multilingüe de mayor tamaño |

Frente a Whisper large-v3-turbo original, batisay-ko-turbo mejora la precisión en coreano en dominios específicos (por ejemplo, 5,67 % frente a 10,00 % de large en llamadas in-domain, según los datos del autor), pero restringe los idiomas a coreano e inglés y añade restricciones de licencia para uso comercial a gran escala. Frente a batisay-ko-base, gana precisión en llamadas reales (14,85 % frente a 19,11 %) a costa de una licencia menos permisiva.

## Limitaciones y advertencias

- Solo soporta coreano e inglés; no es un modelo multilingüe general.
- La licencia BatiAI Community v2 permite uso personal, interno, investigación, no comercial y público sin fricción, pero exige negociación con el autor para SaaS externo, reventa o uso comercial con facturación anual superior a 1.000 millones de wones; la conversión a Apache 2.0 no ocurre hasta cuatro años después del lanzamiento.
- Riesgo de alucinación en silencios y transiciones de audio largo; el autor recomienda usar `--suppress-nst` y `--max-context 0` para evitarlo.
- La cuantización q5_0 presenta un defecto conocido: en el 7 de 200 casos de enunciados cortos (alrededor de 2 segundos) aparece un carácter latino espurio al inicio (`o`, `b.`); q5_K, q6_K y q8_0 no lo muestran, por lo que se recomienda q5_K como opción por defecto.
- Las métricas de llamadas reales (14,85 % y 17,1 % de CER) proceden de una muestra muy pequeña (5 llamadas, una de ellas de 51 minutos que representa el 72 % del total) y usan transcripción automática como referencia, no humana; deben interpretarse como comparación relativa entre versiones, no como valores absolutos.
- No se documentan sesgos específicos del modelo; al ser un fine-tuning de Whisper, puede heredar sesgos del modelo base en cuanto a acentos, edad o género.
- El rendimiento en hardware no Apple no está cuantificado en la información disponible; las cifras de velocidad publicadas corresponden a un Mac M4 Max.
- La compatibilidad con Transformers requiere la versión 4.57 o superior (hotfix del 1 de agosto de 2026).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/batiai/batisay-ko-turbo
- Variante MLX: https://huggingface.co/batiai/batisay-ko-turbo-mlx
- Variante base con licencia Apache 2.0: https://huggingface.co/batiai/batisay-ko-base
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Licencia BatiAI Community v2: https://github.com/batiai/batiai-models/blob/main/LICENSE-BATIAI-COMMUNITY.md
- Discusión sobre el defecto de q5_0: https://huggingface.co/batiai/batisay-ko-turbo/discussions/2
- Foro de discusiones del modelo: https://huggingface.co/batiai/batisay-ko-turbo/discussions
- Aplicación BatiFlow: https://flow.bati.ai
- Contacto de licencias: support@bati.ai
