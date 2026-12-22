# almugabo/gemma4-e2b-3b-kinyarwanda-cpt-asr-v1

## Resumen

`almugabo/gemma4-e2b-3b-kinyarwanda-cpt-asr-v1` es un modelo experimental de reconocimiento automático del habla (ASR) para kinyarwanda, desarrollado por el usuario `almugabo` a partir de `google/gemma-4-E2B`. El modelo transcribe audio en kinyarwanda y devuelve texto con puntuación y mayúsculas correctas, una capacidad poco habitual en sistemas ASR para lenguas de bajos recursos.

Su principal innovación es la reducción del vocabulario original (de 262k a 64k tokens adaptados al kinyarwanda) seguida de un preentrenamiento continuo (CPT) en esa lengua, lo que da lugar al modelo base `almugabo/gemma4-e2b-3b-kinyarwanda-cpt-v1`. Sobre esa base se realizó un ajuste fino con 1.393 horas de audio kinyarwanda del dataset `almugabo/kinyarwanda_asr_clean_v1`.

El resultado es un modelo de 3,04B parámetros (frente a los 5,12B de la variante sin reducción de vocabulario), un 40,6% más pequeño en disco (6,05 GB en BF16), entre 1,3 y 1,5 veces más rápido en decodificación y con menor WER en todos los conjuntos de prueba evaluados. Acepta hasta 30 segundos de audio mono a 16 kHz y está pensado para experimentación, no como sistema de producción validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, image-text-to-text) adaptado a ASR |
| Parametros totales | 3.024.578.115 (~3,04B); ~1,99B efectivos en texto |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de audio limitada a 30 s) |
| Tipos de cuantizacion | BF16 (referencia); 4-bit vía Unsloth |
| Idiomas soportados | kinyarwanda (rw) |
| Licencia | gemma (Gemma 4 License) |
| Formato de pesos | safetensors |
| Pipeline | automatic-speech-recognition |
| Tamano del repositorio | 6,0 GB |
| Modelo base | almugabo/gemma4-e2b-3b-kinyarwanda-cpt-v1 |
| Libreria | transformers (>= 5.18, con soporte Gemma 4) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B`, un modelo multimodal de la familia Gemma 4 con capacidad de procesar imagen y texto. El autor aplicó dos modificaciones secuenciales. Primero, redujo el vocabulario de 262k a 64k tokens adaptados al kinyarwanda y realizó un preentrenamiento continuo (CPT) en esa lengua, generando el modelo base `almugabo/gemma4-e2b-3b-kinyarwanda-cpt-v1` con 3,04B parámetros totales y ~1,99B efectivos en texto. Segundo, ajustó finamente ese modelo base sobre 1.393 horas de audio kinyarwanda del dataset `almugabo/kinyarwanda_asr_clean_v1`, siguiendo la misma receta empleada en el modelo anterior `almugabo/gemma-4-E2B-kinyarwanda-asr` (que partía de `google/gemma-4-E2B-it` sin reducción de vocabulario).

La reducción de vocabulario tiene un efecto directo en la eficiencia: reduce un 41,1% el número de tokens por palabra, lo que se traduce en una decodificación entre 1,3 y 1,5 veces más rápida (196–286× tiempo real en GPU con batching, según el autor en una RTX 4090). El modelo se entrenó con un prompt fijo de transcripción y una configuración de decodificación greedy con `repetition_penalty=1.05` y `eos_token_id=[1, 16]` (etiquetas de fin de turno). El autor indica que las próximas iteraciones experimentarán con CPT mediante LoRA de alto rango o ajuste completo, y con y sin reducción de vocabulario.

## Capacidades

- Reconocimiento automático del habla en kinyarwanda con salida de texto puntuado y con mayúsculas.
- Procesamiento de audio de hasta 30 segundos por clip (16 kHz, mono).
- Transcripción por lotes (batching) mediante `AutoProcessor` con padding a la izquierda.
- Capacidad multimodal heredada de Gemma 4 (image-text-to-text), aunque el ajuste fino se orienta a ASR.
- Soporte de decodificación greedy con penalización de repetición configurada.
- Ejecución en GPU (BF16 o 4-bit) y en CPU (`device_map="cpu"`).
- No se documentan capacidades de tool calling, agentes, visión específica tras el ajuste ni razonamiento multi-paso.

## Casos de uso

- Transcripción de audio kinyarwanda en entornos de investigación: el modelo permite generar transcripciones puntuadas y con mayúsculas de clips de hasta 30 segundos, útil para construir o ampliar corpus de habla kinyarwanda con anotación automática.
- Subtitulado y transcripción de contenido audiovisual en kinyarwanda: dividiendo grabaciones largas en fragmentos de 15–28 segundos con detección de actividad de voz (por ejemplo, Silero VAD), se pueden transcribir programas de radio, entrevistas o vídeos en lotes.
- Evaluación comparativa de técnicas de adaptación lingüística: al existir una variante previa sin reducción de vocabulario (`gemma-4-E2B-kinyarwanda-asr`), el modelo sirve como referencia para medir el impacto del CPT y la reducción de vocabulario en lenguas de bajos recursos.
- Prototipado de asistentes de voz en kinyarwanda: la salida puntuada y con mayúsculas facilita su integración en pipelines de procesamiento de lenguaje natural posteriores (resumen, traducción, búsqueda) sin necesidad de postprocesado de puntuación.
- Investigación sobre eficiencia de vocabulario en modelos multilingües: el modelo documenta una reducción del 40,6% en tamaño en disco y un 41,1% menos de tokens por palabra, lo que lo convierte en un caso de estudio reproducible para técnicas de compactación de vocabulario.
- Despliegue en hardware limitado para experimentación: la variante cuantizada a 4-bit con Unsloth reduce el consumo de memoria y, según el autor, supera al modelo anterior en BF16 completo en los tres conjuntos de prueba, lo que permite probar ASR kinyarwanda en GPUs de consumo.
- Generación de datos de entrenamiento para otros sistemas: las transcripciones automáticas pueden servir como pseudoetiquetas para entrenar o evaluar modelos ASR adicionales en kinyarwanda.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de prueba `almugabo/kinyarwanda_asr_clean_v1`:

| Conjunto de prueba | WER normalizado (%) | CER normalizado (%) | WER con puntuacion y mayusculas (%) |
|---|---|---|---|
| Digital Umuganda (balanceado por dominios) | 8,65 | 2,43 | 15,78 |
| Digital Umuganda (600 clips) | 7,57 | 2,03 | 14,70 |
| Common Voice (2.000 clips) | 20,52 | 8,35 | 24,86 |

Comparación con el modelo anterior `almugabo/gemma-4-E2B-kinyarwanda-asr` (5,12B parámetros, vocabulario de 262k, BF16):

| Metrica | Modelo anterior | Este modelo | Mejora relativa |
|---|---|---|---|
| WER Common Voice | 24,1% | 20,5% | −14,7% |
| WER Digital Umuganda balanceado | 9,3% | 8,7% | −7,1% |
| WER Digital Umuganda 600 | 8,3% | 7,6% | −8,6% |
| Tamano en disco (BF16) | 10,25 GB | 6,05 GB | −40,6% |
| Velocidad de decodificacion | referencia | 1,3–1,5× | 196–286× tiempo real (RTX 4090) |

El autor indica ademas que la variante 4-bit con Unsloth (8,8% DU / 21,3% CV) supera al modelo anterior en BF16 completo en los tres conjuntos de prueba.

## Requisitos de hardware

- VRAM estimada: ~6 GB en BF16 para los pesos (3,04B parámetros); la variante 4-bit de Unsloth reduce el consumo aproximadamente a la mitad, aunque el autor no especifica la cifra exacta.
- GPU recomendadas: el autor reporta pruebas en RTX 4090 con batching (196–286× tiempo real); no se documentan pruebas en A100, H100 ni otras GPU de centro de datos.
- GPU de consumo: cabe en GPUs de consumo con al menos 8 GB de VRAM en BF16 y en GPUs con 6–8 GB usando cuantización 4-bit; el autor no detalla modelos concretos.
- CPU: soportado mediante `device_map="cpu"`, sin cifras de latencia publicadas.
- Opciones de despliegue: `transformers` (>= 5.18) con `AutoModelForMultimodalLM` y `AutoProcessor`; Unsloth para cuantización 4-bit en GPU NVIDIA. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 196–286× tiempo real en GPU con batching (RTX 4090), según el autor; sin datos para CPU ni para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | WER DU balanceado | WER Common Voice | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `almugabo/gemma4-e2b-3b-kinyarwanda-cpt-asr-v1` (este) | 3,04B | 64k | 8,65% | 20,52% | gemma | Hugging Face |
| `almugabo/gemma-4-E2B-kinyarwanda-asr` | 5,12B | 262k | 9,3% | 24,1% | gemma | Hugging Face |
| `almugabo/gemma4-e2b-3b-kinyarwanda-cpt-v1` (base, sin ajuste ASR) | 3,04B | 64k | no disponible | no disponible | gemma | Hugging Face |

No se dispone de datos de otros modelos ASR para kinyarwanda en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo describe como experimental; no hay validación independiente de los resultados (los benchmarks figuran como no verificados).
- Dependencia del prompt: el modelo solo fue entrenado con un prompt concreto ("Transcribe this Kinyarwanda audio with correct punctuation and capitalization."); otros prompts pueden degradar la calidad.
- Límite de audio: el codificador acepta como máximo 30 segundos por clip; grabaciones más largas deben dividirse en fragmentos de 15–28 segundos (por ejemplo, con Silero VAD).
- Un solo idioma: soporta únicamente kinyarwanda; no hay evaluación multilingüe.
- WER elevado en Common Voice: 20,52% normalizado y 24,86% con puntuación y mayúsculas, lo que indica menor robustez ante hablantes no vistos y audio menos controlado.
- Licencia Gemma 4: el uso comercial está sujeto a los términos de la Gemma 4 License (enlace en la model card); es necesario revisar sus restricciones antes de un despliegue comercial.
- Riesgo de alucinación en ASR: como todo modelo generativo, puede producir transcripciones plausibles pero incorrectas, especialmente con audio ruidoso o acentos no representados en el entrenamiento.
- Sesgos: no se documentan análisis de sesgo por acento, género, edad o dominio; el conjunto de entrenamiento (1.393 horas de un único dataset) puede no representar toda la variación dialectal del kinyarwanda.
- Configuración de generación: es importante mantener `generation_config.json` intacto (greedy, `repetition_penalty=1.05`, `eos_token_id=[1, 16]`) para que la generación termine correctamente en la etiqueta de fin de turno.
- Sin soporte documentado de motores de inferencia habituales en producción (vLLM, TGI, llama.cpp); solo se documenta `transformers` y Unsloth.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/almugabo/gemma4-e2b-3b-kinyarwanda-cpt-asr-v1
- Modelo base (CPT kinyarwanda): https://huggingface.co/almugabo/gemma4-e2b-3b-kinyarwanda-cpt-v1
- Modelo anterior sin reduccion de vocabulario: https://huggingface.co/almugabo/gemma-4-E2B-kinyarwanda-asr
- Dataset de entrenamiento: https://huggingface.co/datasets/almugabo/kinyarwanda_asr_clean_v1
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Silero VAD (deteccion de actividad de voz): https://github.com/snakers4/silero-vad
- Unsloth: https://github.com/unsloth
