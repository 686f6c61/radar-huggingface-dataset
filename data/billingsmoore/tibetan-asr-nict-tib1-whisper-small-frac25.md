# billingsmoore/tibetan-asr-nict-tib1-whisper-small-frac25

## Resumen

`tibetan-asr-nict-tib1-whisper-small-frac25` es un punto de control de investigación para reconocimiento automático del habla (ASR) en tibetano de Lhasa (བོད་སྐད), desarrollado por Jacob Moore en el marco de un estudio de evaluación y benchmarking. Se obtiene mediante ajuste fino completo (*full fine-tune*) de `openai/whisper-small` sobre el 25 % de los datos de entrenamiento de NICT-Tib1, un corpus de habla del dialecto de Lhasa distribuido en OpenSLR SLR158.

El modelo tiene como objetivo medir y hacer reproducible el rendimiento del ASR tibetano en un escenario de datos limitados, dentro de un estudio más amplio que analiza cinco subconjuntos dialectales (Amdo, Kham, Lhasa y Shigatse) y un *ablation* de rango LoRA frente a cantidad de datos. Con 241,7 millones de parámetros y una ventana de contexto de audio de 30 segundos (heredada de la arquitectura Whisper Small), muestra la viabilidad de adaptar un modelo multilingüe preentrenado a una lengua de bajos recursos.

Es relevante para investigadores que trabajan en lenguas de bajos recursos y en evaluación ASR, ya que el autor advierte explícitamente que se trata de un *research checkpoint, not a production model*, publicado para que los resultados del estudio puedan verificarse. El conjunto de métricas publicadas va más allá del WER tradicional e incluye CER, SER, BoTok-SWER y PER.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (encoder-decoder transformer para speech-to-text, base `openai/whisper-small`) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible explícitamente; Whisper Small procesa ventanas de audio de 30 s |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bo (tibetano, dialecto de Lhasa) |
| Licencia | Apache-2.0 (heredada de `openai/whisper-small`) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (todos los parámetros) de `openai/whisper-small`, la variante de 241 M de parámetros de la familia Whisper, con arquitectura encoder-decoder transformer diseñada originalmente para ASR multilingüe. No se introduce ninguna innovación arquitectónica propia; el interés del checkpoint reside en el régimen de adaptación y en la evaluación.

El entrenamiento se realizó sobre un submuestreo del 25 % de NICT-Tib1 (tibetano de Lhasa), con una tasa de aprendizaje de 1,25e-5 y un presupuesto de épocas fijado en 4,24 épocas independientemente de la fracción de datos. Se publican los pesos finales sin selección de *checkpoint*. La decodificación usada en la evaluación es *greedy* con un máximo de 444 tokens nuevos. El ruido de datos incluye el corpus NICT-Tib1 (Soky, Gong y Li, O-COCOSDA 2022), licenciado bajo CC BY 4.0 y redistribuido en el split `billingsmoore/nict-tib1`.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) para tibetano de Lhasa.
- Transcripción de audio de hasta 30 segundos por ventana (limitación heredada de Whisper Small).
- Decodificación teacher-forced o greedy con prompt de idioma (`language="bo"`, `task="transcribe"`).
- Soporte en el ecosistema `transformers` mediante `WhisperForConditionalGeneration` y `WhisperProcessor`.
- Evaluación con métricas a múltiples granularidades: CER, SER, BoTok-SWER, BERT-SWER y PER.
- No dispone de *tool calling*, modo *thinking*, visión ni audio beyond ASR.
- No incluye un procesador empaquetado: el autor indica que debe cargarse desde `openai/whisper-small`.

## Casos de uso

- **Reproducción de resultados de investigación**: cargar el checkpoint y evaluarlo sobre `billingsmoore/nict-tib1` (split test) para verificar las métricas publicadas (CER 0,2166; SER 0,3539) y comparar regímenes de adaptación.
- **Punto de partida para ajuste fino adicional**: usar los pesos como inicialización en nuevos conjuntos de datos tibetanos o de otros dialectos (Amdo, Kham, Shigatse) antes de aplicar LoRA o *full fine-tune*.
- **Ablation de datos en ASR de bajos recursos**: comparar este checkpoint (25 % de datos, full fine-tune) frente a variantes LoRA del mismo estudio para cuantificar el impacto del régimen de adaptación y la fracción de datos.
- **Evaluación de métricas avanzadas**: emplear el checkpoint como base para validar métricas como BoTok-SWER o PER reportadas por el autor, especialmente en trabajos que critiquen el uso exclusivo de WER/CER en lenguas sin segmentación clara.
- **Demostración de transcripción de tibetano en prototipos de investigación**: integrarlo en un cuaderno o servicio interno de demostración con `transformers` para transcribir grabaciones de Lhasa y estudiar tasas de error reales.
- **Generación de corpus sintéticos de referencia**: transcribir audio tibetano no etiquetado para obtener borradores que luego se revisen manualmente, siempre con advertencia sobre la tasa de error esperada.
- **Estudios de sensibilidad a condiciones de grabación**: comparar el CER/SER en distintos micrófonos o ruidos para caracterizar cómo se degrada el modelo fuera del test oficial.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card y en la tabla de evaluación, sobre el split test de NICT-Tib1 (1.547 enunciados, micro-promediado, decodificación greedy, máximo 444 tokens nuevos):

| Metrica | Valor |
|---|---|
| CER | 0,2166 |
| SER | 0,3539 |
| BoTok-SWER (Segmented WER) | 0,4564 |
| BERT-SWER | 0,6040 |
| PER (Phonological Error Rate) | 0,1808 |

Estos resultados no han sido verificados externamente (`verified: false` en el `model-index`). El autor no publica comparativas numéricas con otros checkpoints dentro de esta model card; las comparaciones se remiten al preprint arXiv:2610.27002 y al artículo IEEE Access asociado.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada. Para un modelo de 241,7 M de parámetros, una estimación orientativa en FP16 ronda los ~0,5 GB de pesos más buffers de activación; no se indica un valor concreto.
- **GPU recomendadas**: no especificadas por el autor. Dada la escala del modelo, cualquier GPU consumer reciente (por ejemplo RTX 3060 o superior) debería poder ejecutarlo en FP16; no hay datos oficiales.
- **Consumer GPU**: no disponible como dato oficial; por tamaño, encaja en GPUs consumer, pero no hay confirmación del autor.
- **Opciones de despliegue**: la model card muestra carga mediante `transformers` (`WhisperProcessor` + `WhisperForConditionalGeneration`). No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | CER (NICT-Tib1 test) |
|---|---|---|---|---|---|
| tibetan-asr-nict-tib1-whisper-small-frac25 | 241,7 M | ventana Whisper de 30 s | bo | Apache-2.0 | 0,2166 (declarado) |
| openai/whisper-small (base) | 241,7 M | ventana Whisper de 30 s | multilingüe | Apache-2.0 | no disponible en esta ficha |
| Otras variantes de la colección Tibetan ASR de billingsmoore (LoRA, otros dialectos) | variable | ventana Whisper de 30 s | bo / dialectos tibetanos | no disponible en esta ficha | no disponible en esta ficha |

No se dispone de comparativas numéricas con modelos alternativos publicadas en la model card; el autor remite a las publicaciones arXiv:2610.27002 e IEEE Access 2026 para la comparación completa.

## Limitaciones y advertencias

- **Modelo de investigación, no de producción**: el autor lo declara explícitamente; no debe usarse como un ASR tibetano de referencia sin evaluación previa en datos propios.
- **Riesgo elevado de errores fuera del test oficial**: se esperan más errores en otros hablantes, dialectos (Amdo, Kham, Shigatse) o condiciones de grabación distintas.
- **Ausencia de procesador empaquetado**: el checkpoint no incluye *feature extractor* ni *tokenizer*; hay que cargarlos desde `openai/whisper-small`, lo que puede provocar errores si se intenta cargar con el pipeline estándar sin especificar el procesador.
- **Sesgos**: no se documentan análisis específicos de sesgo por género, edad o tipo de hablante en la información disponible.
- **Contexto de audio**: limitado por la arquitectura Whisper a ventanas de 30 s; no hay gestión nativa de audio largo.
- **Idioma**: solo tibetano de Lhasa (`bo`); no se garantiza cobertura multilingüe fuera de las capacidades genéricas de `whisper-small`.
- **Métricas no verificadas**: el `model-index` marca todas las métricas como `verified: false`.
- **Licencia**: Apache-2.0, con atribución necesaria al dataset NICT-Tib1 (CC BY 4.0) y a los artículos citados.
- **Reproducibilidad**: el presupuesto de épocas se fijó en 4,24 y los pesos finales se publican sin selección de checkpoint; pequeñas diferencias de datos u orden pueden afectar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-frac25
- Dataset NICT-Tib1 (split usado): https://huggingface.co/datasets/billingsmoore/nict-tib1
- Modelo base: https://huggingface.co/openai/whisper-small
- Colección Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Preprint arXiv: https://arxiv.org/abs/2610.27002
- Artículo IEEE Access: doi:10.1109/ACCESS.2026.3709206
- Corpus original NICT-Tib1 en OpenSLR: https://www.openslr.org/158/
- DOI del corpus O-COCOSDA 2022: https://doi.org/10.1109/O-COCOSDA202257103.2022.9997917
