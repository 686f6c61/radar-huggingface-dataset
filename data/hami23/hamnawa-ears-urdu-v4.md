# Hami23/hamnawa-ears-urdu-v4

## Resumen

Hamnawa Ears v4 es un ajuste fino de openai/whisper-large-v3-turbo especializado en reconocimiento de voz en urdu de Pakistán, incluyendo cambios de código urdu-inglés. Lo desarrolla Hami23 como componente de reconocimiento de voz del asistente por voz paquistaní Hamnawa (ہمنوا). El modelo aborda dos problemas concretos del Whisper original: la tendencia a transcribir sonidos no verbales (tos, risas, ruido de fondo) y un error de palabra elevado en urdu conversacional.

La innovación principal es doble. Por un lado, se ha entrenado para predecir silencio, de modo que con el ajuste de decodificación incluido en el repositorio devuelve cadena vacía en el 99,8% de sonidos humanos no verbales y en el 92,9% de sonidos ambientales cotidianos. Por otro, reduce el WER en FLEURS ur_pk del 21,95% del modelo base al 16,18%, y en urdu conversacional plano del 24,87% al 15,13%.

Arquitectónicamente es un transformer encoder-decoder de tipo Whisper con 808.878.080 parámetros, licencia CC BY-SA 4.0 y pesos en safetensors. El contexto de audio es el propio de Whisper large-v3-turbo (ventanas de 30 segundos). Es relevante ahora porque demuestra que el ajuste fino específico con control explícito de silencio resuelve un fallo de producción habitual en asistentes de voz, sin necesidad de un detector de actividad vocal externo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 s (estándar Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; inferencia BF16/FP16 documentada) |
| Idiomas soportados | urdu (ur), con cambios de código urdu-inglés |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3-turbo, un transformer encoder-decoder con atención estándar para transcripción de audio. No se especifica en la información disponible el número exacto de tokens de audio ni la composición detallada del dataset de ajuste fino, aunque la model card cita google/fleurs, ASLP-lab/UrduSpeech y abidanoaman/unified-urdu-speech-asr como conjuntos de datos. Tampoco se documenta si hubo RLHF o DPO; el ajuste parece ser supervisado sobre pares audio-transcripción, con especial énfasis en ejemplos de silencio y sonidos no verbales.

La innovación técnica destacable es el entrenamiento para predecir el token de fin de texto como primer token (capacidad de "permitir silencio"), combinado con el ajuste `begin_suppress_tokens: [220]` en el `generation_config.json` del repositorio. La model card subraya que ninguna de las dos piezas funciona por separado: el Whisper original no se beneficia de permitir silencio porque no ha sido entrenado para predecirlo, y el ajuste fino por sí solo no basta porque el decodificador por defecto prohíbe una salida vacía. El resultado es un modelo que devuelve `""` ante clips sin habla, manteniendo transcripciones idénticas en los 300 clips de conversación del benchmark.

## Capacidades

- Transcripción de voz en urdu de Pakistán, incluyendo habla leída y conversacional.
- Manejo de cambios de código urdu-inglés, con convención de escritura de palabras inglesas en alfabeto latino.
- Supresión de salida ante sonidos no verbales: tos, risas, suspiros, estornudos, olfateos y carraspeos.
- Supresión de salida ante ruido ambiental cotidiano y ruido sintético (blanco, rosa, marrón, zumbido, ventilador, clics, respiración, silencio digital).
- Decodificación greedy estándar con `language="urdu"`, `task="transcribe"`, BF16 y `max_new_tokens=440`.
- Sin soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidades de visión, audio generativo ni modo de pensamiento.
- Capacidad multilingüe limitada al urdu y al cambio de código con inglés.

## Casos de uso

- Asistentes de voz en urdu: el modelo devuelve cadena vacía ante ruidos domésticos, evitando que el asistente responda a una tos o al ruido de un ventilador. Es el caso de uso original del proyecto Hamnawa.
- Transcripción de reuniones y conversaciones informales: el WER del 15,13% en urdu conversacional plano (frente al 24,87% del modelo base) lo hace adecuado para actas y subtítulos de habla espontánea.
- Subtitulado de contenido audiovisual paquistaní: la supresión de sonidos no verbales evita subtítulos espurios en pausas, música de fondo o efectos.
- Atención al cliente telefónica: la ventana de 30 segundos por segmento y la robustez ante ruido ambiental permiten procesar llamadas grabadas sin un detector de actividad vocal previo.
- Investigación lingüística sobre urdu: la convención de escritura de términos ingleses en alfabeto latino facilita el análisis de corpus con cambio de código.
- Pipelines de transcripción por lotes: al no requerir VAD externo, simplifica la arquitectura de procesamiento de grandes volúmenes de audio.
- Integración en dispositivos con GPU modesta: con 808 millones de parámetros, es viable en GPUs de consumo para inferencia en FP16.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente). Decodificación greedy, BF16, sin VAD, métricas a nivel de corpus tras normalización de texto urdu. Entre corchetes, intervalos de confianza bootstrap del 95%.

FLEURS ur_pk (test, 299 enunciados):

| Modelo | WER | CER |
|---|---|---|
| whisper-large-v3-turbo (stock) | 21,95% [20,64; 23,33] | 7,66% [7,14; 8,22] |
| Hamnawa Ears v4 | 16,18% [15,10; 17,27] | 5,46% [5,03; 5,91] |

Diferencia pareada: −5,77 puntos de WER, IC 95% [−6,63; −4,94], reducción relativa del 26% (1.859 → 1.370 errores de palabra sobre 8.468 palabras de referencia).

UrduSpeech (test, 300 clips: 174 en urdu plano, 126 con cambio de código):

| Subconjunto | WER stock | WER v4 |
|---|---|---|
| Urdu plano, excluyendo clips con bucle (172) | 24,87% | 15,13% |
| Cambio de código, excluyendo clips con bucle (108) | 44,04% | 18,81% |
| Todos los 300 clips, incluyendo bucles | 82,07% | 16,81% |
| Clips con bucle de repetición (límite de 440 tokens) | 20 / 300 | 0 / 300 |

Sonidos no verbales (porcentaje de clips con salida de texto; menor es mejor):

| Conjunto de prueba | Stock | Stock + permitir silencio | v4 | v4 + permitir silencio |
|---|---|---|---|---|
| VocalSound (1.200 clips) | 99,75% | 99,75% | 93,58% | 0,17% |
| ESC-50 (2.000 clips) | 99,90% | 99,90% | 88,65% | 7,15% |
| Ruido sintético (320 clips) | 100% | 100% | 99,38% | 0,00% |

Desglose de fallos de v4 con permitir silencio en ESC-50: sonidos animales 19,0%, ruido urbano 13,2%, sonidos humanos 2,8%, naturales 0,8%, domésticos 0,0%.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,6-2 GB de pesos, más overhead de activaciones y del pipeline; en la práctica cabe en GPUs con 4-6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; A100, H100 o RTX 4090 para procesamiento por lotes de alto rendimiento.
- Cabe en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, entre otras.
- Opciones de despliegue: pipeline de transformers (documentado en la model card), vLLM no aplica a Whisper de forma estándar; llama.cpp y Ollama no soportan Whisper de forma nativa; TGI no disponible para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | WER FLEURS ur_pk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hamnawa Ears v4 | 808,9 M | 30 s | 16,18% | CC BY-SA 4.0 | Hugging Face |
| openai/whisper-large-v3-turbo | 809 M | 30 s | 21,95% | MIT (según modelo base) | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | 30 s | no disponible en la información | MIT | Hugging Face |

La comparativa se limita al modelo base y a la variante large-v3 de la familia Whisper, ya que no se han proporcionado datos de otros ajustes finos para urdu.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- La model card advierte de una "in-domain caveat": los números de FLEURS y UrduSpeech deben citarse con cautela.
- El modelo sigue fallando en sonidos no verbales de ESC-50, especialmente sonidos animales (19,0%) y ruido urbano (13,2%), donde suele emitir interjecciones repetidas como "اوہ اوہ اوہ".
- Los fallos raros en VocalSound pueden ser frases fluidas (2 de 1.200 clips), lo que supone un riesgo de alucinación en entornos ruidosos.
- La comparación en cambio de código está inflada por la convención de escritura: las referencias usan alfabeto latino para palabras inglesas y el Whisper original suele escribirlas en alfabeto urdu.
- El modelo solo soporta urdu y cambio de código con inglés; no está pensado para otros idiomas.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a compartir las obras derivadas bajo la misma licencia y a atribuir.
- No se documentan sesgos específicos de género, dialecto o registro; el urdu de Pakistán puede no cubrir variantes de la diáspora.
- No hay soporte de tool calling ni de agentes; su uso en pipelines debe limitarse a transcripción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hami23/hamnawa-ears-urdu-v4
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset UrduSpeech: https://huggingface.co/datasets/ASLP-lab/UrduSpeech
- Dataset unified-urdu-speech-asr: https://huggingface.co/datasets/abidanoaman/unified-urdu-speech-asr
- Paper arXiv 2505.12969: https://arxiv.org/abs/2505.12969
- Paper arXiv 2501.11378: https://arxiv.org/abs/2501.11378
