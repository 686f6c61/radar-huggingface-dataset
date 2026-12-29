# chung223/SenseVoiceSmall-zh-TW-CodeSwitch

## Resumen

SenseVoiceSmall-zh-TW-CodeSwitch es un ajuste fino (fine-tune) de SenseVoiceSmall, el modelo de reconocimiento automático del habla de FunASR/FunAudioLLM (Alibaba Tongyi Lab), especializado en mandarín de Taiwán con alternancia de código (code-switching) entre chino e inglés. Lo publica el usuario chung223 en Hugging Face y está pensado para dictado cercano al micrófono, donde el hablante introduce términos en inglés como "commit", "iPad" o "Google Drive" dentro de frases en chino.

La versión 2 (29 de diciembre de 2026) amplía la anterior con nombres propios taiwaneses (topónimos, empresas, instituciones y comida) y añade 20 horas de grabaciones de reuniones públicas (AISHELL-4 y AliMeeting) para reducir la pérdida de palabras en habla lejana. Se distribuye en tres formatos: FunASR/PyTorch en semiprecisión, sherpa-onnx int8 (Windows, Linux, Android) y Core ML int8 (iPhone y Mac).

Es relevante porque resuelve un problema concreto del ecosistema taiwanés de ASR: el modelo base maneja mal los términos en inglés incrustados en mandarín, y este ajuste reduce la tasa de error de caracteres/palabras de forma sustancial en varios conjuntos de evaluación, manteniendo la compatibilidad directa con el pipeline de sherpa-onnx y Core ML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SenseVoiceSmall (encoder Transformer/ASR de FunASR), ajustado por fine-tune completo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio efectiva no documentada; la model card indica que en Core ML se corrigió el cálculo de características más allá de ~5 segundos) |
| Tipos de cuantizacion | FP16 (PyTorch), INT8 (sherpa-onnx y Core ML) |
| Idiomas soportados | zh, en (evaluado en mandarín de Taiwán; el modelo base cubre también cantonés, japonés y coreano, pero no fueron evaluados en este fine-tune) |
| Licencia | funasr-model-license (FunASR Model License v1.1) |
| Formato de pesos | PyTorch (`model.pt`), ONNX (`sherpa-onnx/model.int8.onnx`), Core ML (`coreml/`) |

## Arquitectura y entrenamiento

El modelo parte de SenseVoiceSmall, el modelo ASR no autorregresivo de FunASR/FunAudioLLM, y se ajusta con fine-tune completo. La versión 1 se entrenó sobre aproximadamente 46 horas de audio durante 2 épocas, con una composición de datos que combina: Common Voice zh-TW (CC0), ASCEND (diálogos espontáneos chino-inglés, CC BY-SA 4.0, ~8,8 horas de entrenamiento), el subconjunto de code-switching de YODAS (CC BY 3.0, filtrado comparando con subtítulos mediante Breeze-ASR-25) y unas 3.000 frases sintéticas generadas con BreezyVoice (Apache-2.0) con muestras de hablantes de Common Voice.

La versión 2 continúa el entrenamiento desde la versión 1 durante 5.000 pasos adicionales con aproximadamente 73 horas de material: se añaden 20 horas de reuniones públicas (AISHELL-4, 12 horas; AliMeeting, 5 horas de campo lejano y 3 de campo cercano, ambos CC BY-SA 4.0) y frases con nombres propios taiwaneses (1.576 frases sintéticas con BreezyVoice que cubren 896 nombres sacados de Wikidata, datos abiertos gubernamentales de municipios y una lista elaborada a mano de marcas, instituciones y comida, más ~2,4 horas de frases reales de Common Voice que contienen esos nombres). Al terminar, los parámetros nuevos se promedian al 50 % con los de la versión 1. No se emplearon grabaciones privadas.

## Capacidades

- Reconocimiento automático del habla en mandarín de Taiwán con alternancia de código chino-inglés.
- Dictado cercano al micrófono con términos técnicos y cotidianos en inglés (commit, iPad, Google Drive, etc.).
- Mejora en nombres propios taiwaneses (topónimos, empresas, instituciones, comida) respecto al modelo base.
- Salida en chino simplificado y sin puntuación (igual que el modelo base); la conversión a tradicional requiere OpenCC `s2twp` y la puntuación debe añadirse aparte.
- Modo sin inversión de texto normalizado (`use_itn=False`/woitn) obligatorio: el ajuste solo se entrenó en ese modo.
- Compatibilidad directa con sherpa-onnx (sustitución directa del modelo int8 oficial) y con Core ML/FluidAudio (misma disposición de archivos que `FluidInference/sensevoice-small-coreml`).
- No soporta tool calling, agentes, visión ni audio generativo (es un modelo ASR puro).

## Casos de uso

- Dictado de notas para desarrolladores: transcripción de frases como "espera, antes del commit ejecuta el test" en entornos de desarrollo, aprovechando el ajuste específico en términos técnicos en inglés.
- Integración en aplicaciones Windows, Linux o Android mediante sherpa-onnx: sustitución directa del modelo int8 oficial de SenseVoice para obtener mejor precisión en code-switching sin cambiar el pipeline.
- Aplicaciones iOS y macOS con Core ML: el preprocesador corregido permite transcripciones coherentes con FunASR en segmentos de 1 a 20 segundos, adecuado para apps de dictado en dispositivo.
- Transcripción de entrevistas o notas de voz cercanas al micrófono en mandarín de Taiwán, convirtiendo la salida a caracteres tradicionales con OpenCC `s2twp` y añadiendo puntuación posteriormente.
- Procesamiento de contenido audiovisual taiwanés (YouTube, pódcast cercanos al micrófono) con mezcla chino-inglés, como el subconjunto YODAS evaluado.
- Base para nuevos ajustes finos: al distribuirse en FunASR/PyTorch con `config.yaml`, `am.mvn` y tokenizador BPE, se puede continuar el entrenamiento con datos propios.

## Benchmarks y rendimiento

| Prueba | SenseVoiceSmall original | Versión 1 | Versión 2 |
|---|---|---|---|
| Lectura A (45 frases chino-inglés, 1 hablante) | 7,7 %; inglés 34/44 | 4,9 %; 37/44 | 4,6 %; 38/44 |
| Lectura B (100 frases, 1 hablante, grabación real) | 6,0 %; inglés 72/92 | 3,3 %; 84/92 | 3,1 %; 83/92 |
| Common Voice zh-TW (1.000 frases) | 8,05 % | 5,66 % | 5,37 % |
| ASCEND (test) | 13,58 % | 10,90 % | 10,73 % |
| YODAS chino-inglés (YouTube, 245 frases) | 40,7 % | 24,8 % | 24,4 % |
| AISHELL-4 (reunión, 400 frases) | 12,35 % | 13,95 % | 12,23 % |
| AliMeeting campo lejano (reunión, 400 frases) | 7,50 % | 8,22 % | 7,32 % |
| Diálogo lejano multipartícipe (48 frases internas, reloj) | 34,9 % (98 % de palabras emitidas) | 49,3 % (60 %) | 44,6 % (66 %) |
| Nombres propios taiwaneses (1.113 frases sintéticas) | 42,7 % exactos | 44,8 % | 49,2 % (23 % en nombres vistos en entrenamiento frente a 14 %) |

Todas las medidas se obtuvieron en un mismo Mac, con FunASR en CPU y `language="zh"`. Las métricas son tasa de error de caracteres en chino y tasa de error de palabras en inglés, previa conversión a simplificado. Los tres formatos (PyTorch, ONNX int8, Core ML int8) se verificaron con la lectura A obteniendo 38/44 palabras en inglés correctas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el repositorio ocupa 1,9 GB y la versión PyTorch es semiprecisión, mientras que ONNX y Core ML son int8.
- GPU recomendadas: no documentadas; la evaluación publicada se realizó en CPU (Mac) con FunASR.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño del repo debería ser viable en tarjetas con varios GB de VRAM en cuantizaciones int8, pero no hay datos publicados.
- Opciones de despliegue: FunASR (Python/PyTorch, CPU o GPU), sherpa-onnx (Windows, Linux, Android), Core ML/FluidAudio (iPhone, Mac).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Rendimiento en zh-TW | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseVoiceSmall (original, FunAudioLLM) | no disponible | no disponible | Mejor en habla lejana y reuniones (AISHELL-4 12,35 %, AliMeeting 7,50 %, diálogo lejano 34,9 %) | FunASR Model License | Hugging Face / ModelScope |
| SenseVoiceSmall-zh-TW-CodeSwitch v2 | no disponible | no disponible | Mejor en dictado cercano y code-switching (Lectura A 4,6 %, YODAS 24,4 %, nombres propios 49,2 %) | FunASR Model License | Hugging Face (21 descargas) |
| Breeze-ASR-25 (MediaTek Research) | no disponible | no disponible | Usado como filtro de datos; cifras comparativas directas no disponibles | no disponible en la información | Hugging Face |

La comparativa detallada con otros modelos ASR específicos para mandarín taiwanés no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Habla lejana y reuniones multipartícipe: la versión 2 sigue perdiendo muchas palabras respecto al original (44,6 % CER con 66 % de palabras emitidas); el autor recomienda usar el modelo original para grabaciones de reuniones.
- Nombres propios: solo alrededor del 20 % de los nombres vistos en entrenamiento se escriben correctamente en frases nuevas; no se entrenó con nombres de persona por riesgo de degradar otros aciertos. Deben tratarse con diccionarios personalizados en la aplicación.
- Solo se entrenó para `zh` y sin inversión de texto normalizado; cantonés, japonés y coreano no se evaluaron y pueden rendir peor que el original.
- Palabras inglesas poco frecuentes siguen confundiéndose (sprint, TestFlight, Docker, widget, invoice, Notion).
- Evaluación con muy pocos hablantes; no hay medición completa de otros acentos o micrófonos, y las pruebas internas usan voz sintética de macOS, que difiere de voz humana real.
- Salida en simplificado y sin puntuación; se requiere conversión posterior (OpenCC `s2twp`) y puntuación externa.
- Licencia FunASR Model License v1.1: al usar, modificar o distribuir hay que atribuir el origen y mantener el nombre SenseVoiceSmall. No es un modelo publicado ni respaldado por Alibaba, MediaTek ni los autores de los conjuntos de datos.
- Riesgo de errores de transcripción que propaguen contenido incorrecto en aplicaciones de producción sin revisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/chung223/SenseVoiceSmall-zh-TW-CodeSwitch
- Modelo base SenseVoiceSmall: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Licencia FunASR: https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
- Paper FunAudioLLM: https://arxiv.org/abs/2407.04051
- Common Voice zh-TW: https://huggingface.co/datasets/JacobLinCool/common_voice_19_0_zh-TW
- ASCEND: https://huggingface.co/datasets/CAiRE/ASCEND
- YODAS code-switch: https://huggingface.co/datasets/georgechang8/code_switch_yodas_zh
- YODAS: https://huggingface.co/datasets/espnet/yodas
- Breeze-ASR-25: https://huggingface.co/MediaTek-Research/Breeze-ASR-25
- BreezyVoice: https://huggingface.co/MediaTek-Research/BreezyVoice
- FluidInference/sensevoice-small-coreml: https://huggingface.co/FluidInference/sensevoice-small-coreml
- AISHELL-4: https://www.openslr.org/111/
- AliMeeting: https://www.openslr.org/119/
- Common Voice: https://commonvoice.mozilla.org/
