# iblislin/whisper-turbo-zhtw-preview-adapter

## Resumen

`whisper-turbo-zhtw-preview-adapter` es un par de adaptadores LoRA sobre el encoder de Whisper, desarrollados por iblislin, que habilitan la transcripción en streaming (previsualización en tiempo real) para el modelo base `iblislin/whisper-turbo-zhtw-ggml` en sus versiones r7.1 y r6. No es un modelo autónomo: cada fichero GGUF (unos 47 MB) solo carga sobre su ronda correspondiente del modelo base, verificado mediante huella, y requiere el fork de whisper.cpp mantenido en el proyecto WhisperNib para las operaciones block-causal.

Su relevancia radica en que permite mostrar texto mientras el usuario habla, algo que Whisper estándar no ofrece por su naturaleza de atención bidireccional. El adaptador se activa durante la grabación y se desactiva al soltar la tecla, momento en que el modelo base recalcula la transcripción completa, de modo que el texto final es idéntico al del modelo sin adaptador. Está orientado específicamente a mandarín de Taiwán (zh-TW) con mezcla chino-inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) con LoRA en el encoder; operación block-causal para streaming |
| Parametros totales | 23,6 M parámetros del adaptador LoRA (fp16); el modelo base no se detalla en la información disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio propia de Whisper; no se especifica) |
| Tipos de cuantizacion | El adaptador se distribuye en GGUF; el modelo base admite ggml f16 y q8_0 |
| Idiomas soportados | zh (mandarín de Taiwán, zh-TW), en (mezcla chino-inglés) |
| Licencia | Apache-2.0 (con aviso de copyright MIT de OpenAI para `openai/whisper-large-v3-turbo`) |
| Formato de pesos | GGUF (adaptador); modelo base en ggml f16 / q8_0 |

## Arquitectura y entrenamiento

El adaptador aplica LoRA únicamente al encoder de Whisper (rank 32, alpha 64, sobre las proyecciones q, k, v, out, fc1 y fc2), con el decoder congelado. El objetivo es convertir la atención del encoder en block-causal para que pueda emitir texto incremental durante la grabación. La pérdida combina entropía cruzada, destilación de conocimiento desde el mismo encoder sin LoRA con acceso al audio completo, y una distancia sobre las salidas del encoder. Durante el entrenamiento se muestrea aleatoriamente el tamaño de bloque, con un 20 % de lotes usando el rango completo.

Se entrenaron 72.681 filas de voz real (Common Voice 17.0 zh-TW, Common Voice 25.0 zh-TW con etiquetas generadas por modelo, y NTUML2021), sin voz sintética ni ruido de fondo, excluyendo las grabaciones del propio mantenedor. Ambos adaptadores (r6 y r7.1) comparten datos, receta y presupuesto: una V100, unas 2 horas, 1.210 y 1.232 pasos respectivamente, entrenamiento único y una sola semilla.

## Capacidades

- Reconocimiento automático de voz (ASR) en mandarín de Taiwán y mezcla chino-inglés.
- Previsualización en streaming: muestra texto mientras se graba, con operación block-causal en el encoder.
- Transcripción final exacta: al desactivar el adaptador, el modelo base recalcula y el resultado es idéntico al offline (verificado en 300 segmentos de Common Voice y 50 de dictado).
- Integración con WhisperNib 0.4.0 y su fork de whisper.cpp mediante el flag `--stream-adapter`.
- No soporta tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Dictado en tiempo real en aplicaciones de escritorio: el adaptador permite ver el texto aparecer mientras se habla en WhisperNib 0.4.0, mejorando la experiencia frente a la transcripción diferida.
- Subtitulado en vivo de conversaciones en mandarín de Taiwán: la previsualización block-causal ofrece texto incremental con latencia baja, adecuado para reuniones o clases.
- Asistentes de voz con confirmación visual: el usuario ve la transcripción provisional durante la locución y el texto final se consolida al terminar, reduciendo errores percibidos.
- Evaluación de calidad de ASR en streaming: sirve como referencia para medir el impacto de la atención causal frente al modelo offline en conjuntos como Common Voice zh-TW.
- Integración en pipelines de whisper-server: mediante `--stream-adapter` se puede desplegar un servidor que exponga transcripción incremental para aplicaciones web.
- Investigación sobre adaptación LoRA para ASR en streaming: el par de adaptadores y su metodología de destilación son un caso reproducible de conversión de un encoder bidireccional a causal.

## Benchmarks y rendimiento

CER (%) del último texto emitido en streaming, tras OpenCC `s2twp` y contando solo letras y dígitos. Intervalos de confianza al 95 % por bootstrap pareado (10.000 iteraciones); la diferencia está en puntos porcentuales.

| Evaluación (segmentos) | r7.1 offline | r7.1 preview | Diferencia | r6 offline | r6 preview | Diferencia |
|---|---|---|---|---|---|---|
| Dictado del mantenedor (50, privado) | 3,59 | 4,19 | +0,60 [−0,29, +1,71] | 3,91 | 3,87 | −0,03 [−1,52, +1,36] |
| Common Voice 17 zh-TW test (300) | 5,08 | 5,25 | +0,17 [−0,48, +0,79] | 5,33 | 5,33 | +0,00 [−0,59, +0,62] |
| formosaspeech (primeros 20, ≤30 s) | 9,61 | 10,35 | +0,73 [+0,00, +1,66] | 8,54 | 10,81 | +2,27 [+0,82, +3,88] |
| Common Voice concatenado largo (43) | 6,95 | 5,88 | −1,06 [−2,25, +0,00] | 7,12 | 6,11 | −1,02 [−2,14, +0,09] |

Las diferencias entre ambos adaptadores no son significativas (los cuatro intervalos incluyen 0).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador ocupa unos 47 MB en disco y 23,6 M parámetros en fp16, por lo que la VRAM depende casi por completo del modelo base Whisper large-v3-turbo (r6/r7.1) en ggml f16 o q8_0.
- GPU recomendadas: el entrenamiento se realizó en una V100; para inferencia con el modelo base se recomienda al menos una GPU con suficiente VRAM para Whisper large-v3-turbo en q8_0 (no se especifica cifra).
- GPU de consumo: no se confirma compatibilidad con GPU de consumo; depende del modelo base y de la cuantización elegida.
- Despliegue: whisper-server del fork de WhisperNib con `--stream-adapter`; no es compatible con whisper.cpp estándar, faster-whisper ni transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| whisper-turbo-zhtw-preview-adapter | LoRA encoder para streaming sobre Whisper | No disponible | Apache-2.0 | Hugging Face (iblislin) |
| Whisper large-v3-turbo (OpenAI) | Modelo ASR completo | Ventana estándar de Whisper | MIT | Hugging Face / OpenAI |
| whisper-turbo-zhtw (r6 / r7.1) | Modelo base ASR zh-TW | Ventana estándar de Whisper | Apache-2.0 | Hugging Face (iblislin) |

No se dispone de datos comparativos de rendimiento frente a otros adaptadores de streaming en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona con su ronda correspondiente del modelo base (r7.1 o r6) y el cargador rechaza otros modelos por huella.
- Requiere el fork de whisper.cpp de WhisperNib; whisper.cpp estándar, faster-whisper y transformers no pueden cargarlo.
- El texto de previsualización se modifica durante la grabación y no debe tratarse como resultado final.
- Evaluado solo en mandarín de Taiwán y mezcla chino-inglés; otros idiomas no se han evaluado.
- El conjunto de dictado de 50 segmentos proviene de un único hablante (el mantenedor).
- En formosaspeech el preview de r6 empeora 2,27 puntos de CER de forma significativa; el de r7.1 está en el límite (+0,73).
- Licencias de datos de entrenamiento con incertidumbre: las etiquetas de Common Voice 25 zh-TW son salidas de modelo y los términos de esa publicación y de NTUML2021 no pudieron confirmarse completamente (ver `docs/train-data-licences.md`).
- Los datos de entrenamiento del modelo base r6/r7.1 incluyen grabaciones del mantenedor, a diferencia de los adaptadores.
- Riesgo de alucinación y sesgos propios de Whisper no cuantificados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/iblislin/whisper-turbo-zhtw-preview-adapter
- Modelo base: https://huggingface.co/iblislin/whisper-turbo-zhtw-ggml
- Repositorio WhisperNib: https://github.com/iblislin/whisper-nib
- Instrucciones de compilación del fork de whisper.cpp: https://github.com/iblislin/whisper-nib/blob/main/packaging/whisper.cpp/README.md
- Licencias de datos de entrenamiento: https://github.com/iblislin/whisper-nib/blob/main/docs/train-data-licences.md
- Issues (solicitudes de retirada de datos): https://github.com/iblislin/whisper-nib/issues
