# AndersdoesTech/visk-danglish-turbo

## Resumen

Visk Danglish Turbo es un modelo de reconocimiento automático del habla (ASR) basado en `openai/whisper-large-v3-turbo` (809 millones de parámetros), afinado por AndersdoesTech para transcribir danés y "danglish": habla en danés con términos, nombres de producto y frases completas en inglés intercaladas. Es el modelo por defecto de Visk, una aplicación de dictado para macOS e iPhone, y su propósito es resolver un problema concreto de los sistemas ASR genéricos: la degradación severa cuando el hablante alterna entre dos idiomas dentro de la misma frase.

El modelo se distribuye en tres formatos: `model.safetensors` en fp16 para transformers, y dos cuantizaciones GGML para whisper.cpp (q8_0 de 874 MB y q5_0 de 574 MB). Mantiene la licencia MIT del modelo base y soporta danés, inglés y la mezcla de ambos en una misma oración. Su relevancia actual radica en que demuestra que un ajuste fino dirigido con datos sintéticos y etiquetado por ensamblado de profesores puede reducir el WER a la mitad en dominios de code-switching sin sacrificar el rendimiento en conjuntos estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | 875.266.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | fp16 (safetensors), GGML q8_0, GGML q5_0 |
| Idiomas soportados | danés (da), inglés (en), y code-switching da-en |
| Licencia | MIT |
| Formato de pesos | safetensors, GGML (whisper.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder para ASR con 809 millones de parámetros. El ajuste fino se realizó en tres rondas. La ronda 1 utilizó 60 horas de datos: danés (CoRal conversación y lectura en voz alta, VoxPopuli, Nota), inglés (Common Voice, VoxPopuli, Earnings-22), pódcasts daneses etiquetados por un ensamblado de Whisper large-v3, Hviske y Edda, y danglish sintético y cosido generado con Chatterbox y Edge TTS. Se aplicó LoRA, se fusionó en el modelo base y se promedió con el base mediante WiSE-FT con peso 0,85 para preservar la capacidad general.

La ronda 2 añadió 17 horas de los clips de pódcast con mayor desacuerdo entre profesores, es decir, los casos más difíciles de code-switching. Además, se entrenó un LoRA pequeño sobre habla susurrada, fusionado a 0,75, para que el modelo funcione también con voz susurrada. Los conjuntos de evaluación (pódcasts del benchmark, splits de test de Common Voice y FLEURS) se mantuvieron fuera del entrenamiento, con auditoría de solapamiento de clips, hablantes y texto. Hay una ronda 3 de unas 700 horas en entrenamiento que sustituirá a esta versión solo si mejora en la mitad no tocada del benchmark.

## Capacidades

- Transcripción de voz a texto en danés e inglés, incluyendo code-switching dentro de la misma frase.
- Reconocimiento de términos técnicos, nombres de producto y jerga cuando se proporciona un prompt inicial.
- Funcionamiento con voz susurrada gracias al LoRA específico fusionado.
- Compatible con el pipeline `automatic-speech-recognition` de transformers y con `whisper-cli` de whisper.cpp.
- Soporte de decodificación greedy (beam 1, usado por Visk) y beam 5 (ligeramente más preciso).
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Dictado en aplicaciones de escritorio y móvil: es el modelo por defecto de Visk para macOS e iPhone, pensado para un hablante cercano al micrófono; el runtime trocea grabaciones largas.
- Transcripción de pódcasts técnicos y de negocios en danés: el benchmark de 461 clips de cuatro pódcasts muestra un WER del 2,51 %, adecuado para generar transcripciones de calidad publicable.
- Reuniones de equipos daneses con terminología inglesa: al fijar el idioma en `da`, los términos en inglés se mantienen en inglés, lo que evita traducciones no deseadas.
- Subtitulado y actas de clases o charlas: el prompt inicial con nombres y jerga mejora el reconocimiento de entidades específicas del dominio.
- Integración en pipelines de CI/CD de audio: los binarios GGML permiten ejecutar la transcripción en servidores sin GPU mediante whisper.cpp.
- Aplicaciones de accesibilidad con voz susurrada: el LoRA de susurro permite transcribir habla de bajo volumen en entornos donde no se puede hablar en voz alta.
- Evaluación de calidad ASR en entornos multilingües: sirve como referencia para medir code-switching en danés-inglés frente a Whisper large-v3 y large-v3-turbo.

## Benchmarks y rendimiento

Pódcasts daneses reales (461 clips, referencias consensuadas por 8 sistemas, beam 5, idioma `da`):

| Modelo | Términos y nombres correctos | WER |
|---|---:|---:|
| Visk Danglish Turbo | 70,1 % | 2,51 % |
| Visk Danglish Large | 65,4 % | 2,80 % |
| Whisper large-v3 | 54,7 % | 5,08 % |
| Whisper large-v3-turbo | 53,8 % | 5,75 % |
| Hviske v6 | 51,0 % | 4,83 % |
| Hviske v5.3 | 43,8 % | 8,44 % |
| Edda v0.2 large | 36,5 % | 7,02 % |
| Edda v0.2 | 33,9 % | 6,79 % |

Conjuntos estándar (WER en %, menor es mejor; beam 5, idioma `da`):

| Conjunto | Visk Turbo | Whisper large-v3-turbo | Whisper large-v3 | Hviske v6 | Edda v0.2 large |
|---|---:|---:|---:|---:|---:|
| FLEURS danés (200 clips) | 6,37 | 11,63 | 9,88 | 6,37 | 6,42 |
| Common Voice 17 danés (200) | 3,75 | 13,16 | 10,39 | 3,92 | 2,83 |
| Hard Danglish (140) | 5,57 | 19,32 | 22,40 | 31,58 | 41,21 |
| FLEURS inglés (150) | 7,18 | 15,64 | 70,45 | 29,34 | 79,36 |

Hard Danglish es un conjunto propio de frases con code-switching denso. En FLEURS inglés el idioma sigue fijado en `da`, como haría una app de dictado danesa; large-v3 y Edda traducen el habla inglesa al danés.

## Requisitos de hardware

- VRAM estimada: unos 1,7 GB en fp16 para los 875 millones de parámetros; aproximadamente 0,9 GB con GGML q8_0 y 0,6 GB con q5_0.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 4090, A100, H100 y también en GPUs consumer modestas.
- Cabe en GPU consumer: sí, en tarjetas de gama baja y media con 2-4 GB de VRAM; en CPU mediante whisper.cpp.
- Opciones de despliegue: transformers (`pipeline`), whisper.cpp (`whisper-cli`), y cualquier runtime compatible con GGML.
- Latencia y throughput: no disponible; el autor indica que Visk decodifica con beam 1 y que beam 5 es ligeramente más preciso, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER pódcasts daneses | WER Hard Danglish | Licencia |
|---|---:|---|---:|---:|---|
| Visk Danglish Turbo | 875 M | da, en, da-en | 2,51 % | 5,57 % | MIT |
| Whisper large-v3-turbo | 809 M | multilingüe | 5,75 % | 19,32 % | MIT |
| Whisper large-v3 | 1,55 B | multilingüe | 5,08 % | 22,40 % | MIT |
| Hviske v6 | no disponible | danés | 4,83 % | 31,58 % | no disponible |
| Edda v0.2 large | no disponible | danés | 7,02 % | 41,21 % | no disponible |

## Limitaciones y advertencias

- Diseñado para dictado: un solo hablante y cercano al micrófono; las grabaciones largas las trocea el runtime.
- Probado principalmente con pódcasts y habla leída; acentos fuertes, audio de campo lejano y salas ruidosas están menos cubiertos.
- Las etiquetas de los pódcasts provienen de modelos profesores, por lo que algunos de sus errores se heredan.
- En FLEURS inglés, con el idioma fijado en `da`, el modelo transcribe correctamente el inglés; si se necesita traducción, hay que usar otro modo.
- La licencia MIT permite uso comercial sin restricciones adicionales, igual que el modelo base.
- Es la ronda 2; la ronda 3 (unas 700 horas) está en entrenamiento y podría sustituirla si mejora en la mitad no tocada del benchmark.
- No hay datos de latencia ni throughput publicados, lo que dificulta estimar costes en producción.

## Enlaces

- Hugging Face: https://huggingface.co/AndersdoesTech/visk-danglish-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio de código y evaluación: https://github.com/TheAndersMadsen/visk
- Aplicación Visk: https://github.com/TheAndersMadsen/visk
