# AndersdoesTech/visk-danglish-turbo

## Resumen

Visk Danglish Turbo es un modelo de reconocimiento automático del habla (ASR) desarrollado por AndersdoesTech, consistente en un fine-tuning de `openai/whisper-large-v3-turbo` especializado en danés y en "danglish": habla en danés con términos, nombres de producto y frases completas en inglés intercaladas. El modelo resuelve un problema concreto de los sistemas ASR multilingües, que tienden a transcribir mal o traducir el inglés embebido en una conversación en danés cuando se fija el idioma en `da`. Es el modelo por defecto de Visk, una aplicación de dictado para macOS e iPhone.

El modelo parte de la arquitectura Whisper (transformer encoder-decoder con encoder convolucional), con 809 millones de parámetros en el modelo base y 875.266.560 parámetros totales en los pesos publicados. Se distribuye en formato `safetensors` (fp16) para transformers y en dos cuantizaciones GGML para whisper.cpp (q8_0 de 874 MB y q5_0 de 574 MB). La licencia es MIT, igual que la del modelo base, lo que facilita su uso comercial.

Su relevancia radica en el rendimiento medido sobre un conjunto propio de podcasts daneses reales: 2,51 % de WER y 70,1 % de acierto en términos y nombres, frente al 5,75 % de WER y 53,8 % del Whisper large-v3-turbo original. Además, el autor publica evaluaciones comparativas con otros modelos daneses (Hviske, Edda) en FLEURS, Common Voice y un set propio de code-switching denso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder con encoder convolucional) |
| Parametros totales | 875.266.560 (809 M en el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper; el runtime trocea grabaciones largas) |
| Tipos de cuantizacion | fp16 (safetensors), GGML q8_0 (874 MB), GGML q5_0 (574 MB) |
| Idiomas soportados | danés (da) e inglés (en), incluido code-switching en la misma frase |
| Licencia | MIT |
| Formato de pesos | safetensors, GGML (whisper.cpp) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `openai/whisper-large-v3-turbo`, que mantiene la arquitectura estándar de Whisper: encoder convolucional seguido de transformer encoder-decoder, con ventana de audio de 30 segundos y decodificación autorregresiva. El entrenamiento se organizó en tres fases. La ronda 1 usó 60 horas de datos: danés de CoRal (conversación y lectura en voz alta), VoxPopuli y Nota; inglés de Common Voice, VoxPopuli y Earnings-22; podcasts daneses etiquetados por un ensamble de Whisper large-v3, Hviske y Edda; y danglish sintético y cosido generado con Chatterbox y Edge TTS. Se aplicó LoRA, se fusionó en el modelo base y se promedió con el base mediante WiSE-FT con factor 0,85 para preservar la capacidad general. La ronda 2 añadió 17 horas de los clips de podcast con mayor desacuerdo entre los modelos maestros. Finalmente, se entrenó un LoRA pequeño sobre habla susurrada, fusionado con factor 0,75, para que el modelo funcione también con voz susurrada.

El autor indica que los podcasts de evaluación y los splits de test de Common Voice y FLEURS quedaron fuera del entrenamiento, y que los manifiestos se auditaron para detectar solapamientos de clip, hablante y texto con cada conjunto de evaluación. Existe una ronda 3 (unas 700 horas, entrenada en diciembre de 2026) que no se publicó porque, aunque mejoraba en danés conversacional, empeoraba en términos danglish, danés leído y habla susurrada.

## Capacidades

- Transcripción de voz a texto en danés, inglés y mezcla de ambos en la misma frase (code-switching).
- Reconocimiento de términos técnicos, nombres de producto y nombres propios en inglés dentro de habla danesa.
- Funcionamiento con habla susurrada gracias al LoRA específico fusionado.
- Soporte de prompting con vocabulario esperado (`--prompt` en whisper.cpp), útil para nombres propios de una reunión.
- Decodificación con beam search (beam 5 recomendado) y ventana completa de 30 segundos.
- Compatible con `transformers` (pipeline `automatic-speech-recognition`) y con `whisper.cpp` / `whisper-cli`.
- No dispone de tool calling, capacidades de agente, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Dictado en macOS e iPhone: es el modelo por defecto de la aplicación Visk, pensada para dictar texto en danés con términos ingleses frecuentes (nombres de herramientas, productos, siglas). Su entrenamiento en habla cercana al micrófono y de un solo hablante encaja con este escenario.
- Transcripción de reuniones técnicas en Dinamarca: el modelo mantiene el inglés embebido en frases danesas sin traducirlo, y admite un prompt con los nombres de los participantes o proyectos para mejorar el acierto en términos.
- Subtitulado de podcasts de tecnología y negocios: el benchmark del autor se basa en 461 clips de podcasts reales, donde obtiene 2,51 % de WER y 70,1 % de acierto en términos, muy por encima de Whisper large-v3-turbo (5,75 % y 53,8 %).
- Procesamiento de notas de voz en aplicaciones danesas: el modelo funciona con habla susurrada, lo que permite transcribir grabaciones hechas en voz baja sin cambiar de modelo.
- Integración en pipelines de ASR en producción: al ser MIT y estar disponible en GGML, se puede desplegar en servidores con whisper.cpp o en el backend de una app móvil, con cuantizaciones q8_0 (874 MB) y q5_0 (574 MB) para reducir huella de memoria.
- Evaluación de code-switching en investigación: el set propio "Hard Danglish" (140 clips) y los resultados publicados sirven como referencia para medir sistemas ASR en entornos bilingües danés-inglés.
- Transcripción de contenido educativo o corporativo danés con terminología inglesa: cursos, formaciones internas o charlas donde se mezclan ambos idiomas.

## Benchmarks y rendimiento

**Podcasts daneses reales** (461 clips de cuatro podcasts de tecnología y negocios, fuera de entrenamiento; beam 5, idioma fijado en danés):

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

**Conjuntos de test estándar** (WER en %, menor es mejor; beam 5, idioma fijado en danés):

| Set | Visk Turbo | Whisper large-v3-turbo | Whisper large-v3 | Hviske v6 | Edda v0.2 large |
|---|---:|---:|---:|---:|---:|
| FLEURS danés (200 clips) | 6,37 | 11,63 | 9,88 | 6,37 | 6,42 |
| Common Voice 17 danés (200) | 3,75 | 13,16 | 10,39 | 3,92 | 2,83 |
| Hard Danglish (140) | 5,57 | 19,32 | 22,40 | 31,58 | 41,21 |
| FLEURS inglés (150) | 7,18 | 15,64 | 70,45 | 29,34 | 79,36 |

Notas del autor: Hard Danglish es un conjunto propio de frases con code-switching denso. En FLEURS inglés el idioma se mantiene fijado en danés (como haría una app de dictado danesa), y por eso Whisper large-v3 y Edda traducen el inglés al danés, lo que dispara su WER.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia, el repo ocupa 3,2 GB en safetensors fp16; las cuantizaciones GGML ocupan 874 MB (q8_0) y 574 MB (q5_0).
- GPU recomendadas: no disponible. El modelo base Whisper large-v3-turbo se ejecuta habitualmente en GPU consumer y profesional; el autor no publica recomendaciones concretas.
- Cabe en GPU consumer: sí, en principio, dado el tamaño de las cuantizaciones GGML (574-874 MB) y el peso fp16 de 3,2 GB en el repo; el autor no detalla modelos concretos de GPU.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), `whisper.cpp` / `whisper-cli`, y el servidor de iPhone de Visk mencionado en la model card.
- Latencia y throughput: no disponible. El autor menciona que la decodificación greedy es más rápida pero menos precisa (3,28 % frente a 2,75 % de WER en el benchmark de podcasts), y que reducir `audio_ctx` para clips cortos empeoró el error en danés conversacional del 6,6 % al 10,3 % en su servidor de iPhone.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER podcasts daneses | WER Hard Danglish | Licencia |
|---|---|---|---|---|---|
| Visk Danglish Turbo | 875 M (809 M base) | da, en (code-switching) | 2,51 % | 5,57 % | MIT |
| Whisper large-v3-turbo | 809 M | multilingüe | 5,75 % | 19,32 % | MIT |
| Whisper large-v3 | no disponible | multilingüe | 5,08 % | 22,40 % | MIT |
| Hviske v6 | no disponible | danés | 4,83 % | 31,58 % | no disponible |
| Edda v0.2 large | no disponible | danés | 7,02 % | 41,21 % | no disponible |

El modelo supera a todos los comparados en el benchmark de podcasts daneses y en Hard Danglish. En Common Voice 17 danés, Edda v0.2 large obtiene mejor WER (2,83 % frente a 3,75 %), y en FLEURS danés empata con Hviske v6 (6,37 %). La ventaja principal de Visk Danglish Turbo es el code-switching y la preservación de términos ingleses.

## Limitaciones y advertencias

- Diseñado para dictado: un solo hablante y cerca del micrófono; las grabaciones largas se trocean en el runtime.
- Evaluado principalmente en podcasts y habla leída; acentos fuertes, audio de campo lejano y salas ruidosas están menos cubiertos.
- Las etiquetas de los podcasts provienen de modelos maestros, por lo que algunos de sus errores se heredan.
- En FLEURS inglés el idioma se fija en danés; si se necesita transcripción en inglés puro, conviene ajustar el parámetro de idioma.
- No se recomienda reducir `audio_ctx` en whisper.cpp para clips cortos: el autor reporta un empeoramiento del 6,6 % al 10,3 % de error en danés conversacional en su servidor de iPhone.
- La decodificación greedy es más rápida pero menos precisa (3,28 % frente a 2,75 % de WER en el benchmark de podcasts).
- Un prompt con una lista fija de términos técnicos generales no ayudó en danés y empeoró el inglés con acento; los prompts deben ser específicos de la grabación.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas.
- El modelo tiene 27 descargas y 0 likes en el Hub en el momento de la consulta; la comunidad y el soporte son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/AndersdoesTech/visk-danglish-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio Visk (código y evaluación): https://github.com/TheAndersMadsen/visk
- Resultados detallados (incluida la ronda 3 no publicada): https://github.com/TheAndersMadsen/visk/blob/main/docs/RESULTS.md#round-3
