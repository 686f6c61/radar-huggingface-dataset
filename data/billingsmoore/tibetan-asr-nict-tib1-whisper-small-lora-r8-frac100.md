# billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r8-frac100

## Resumen

Checkpoint de investigación para reconocimiento automático del habla (ASR) en tibetano, concretamente en el dialecto de Lhasa (བོད་སྐད). Se trata de un adaptador LoRA de rango 8 y alpha 16 montado sobre el modelo base `openai/whisper-small` de OpenAI, entrenado por Jacob Moore (usuario `billingsmoore`) sobre el 100 % del conjunto de entrenamiento de NICT-Tib1. El problema que aborda es la falta de sistemas ASR viables para lenguas de bajos recursos, una carencia especialmente acusada en tibetano, donde los modelos multilingües genéricos de Whisper rinden de forma insuficiente.

El adaptador se publica para permitir la verificación y reproducción de los resultados del estudio "Evaluating Tibetan Speech Recognition Across Dialects and Adaptation Regimes: A Multi-Granularity Analysis" (arXiv:2610.27002), que analiza la adaptación de Whisper a cinco subconjuntos dialectales y realiza una ablación de rango LoRA frente a tamaño de datos. Sobre el conjunto de test de NICT-Tib1 (1.547 enunciados) declara un CER de 0,1057, un SER de 0,1601 y un BoTok-SWER de 0,1903. La relevancia actual radica en que documenta con métricas granulares (incluida una tasa de error fonológica) cuánto se puede ganar adaptando un modelo pequeño de 244 millones de parámetros a una lengua de bajos recursos mediante PEFT, sin necesidad de reentrenar los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper small (transformer encoder-decoder de OpenAI) con adaptador LoRA (PEFT) de rango 8 y alpha 16 |
| Parametros totales | ~244 millones en el modelo base `openai/whisper-small`; el adaptador LoRA es adicional y de tamaño reducido (no disponible el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper small trabaja sobre ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | No disponible (el repo solo contiene el adaptador PEFT; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | Tibetano (`bo`), dialecto de Lhasa / Ü-Tsang |
| Licencia | Apache 2.0 (heredada de `openai/whisper-small`) |
| Formato de pesos | Safetensors (adaptador PEFT); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Whisper small: un transformer encoder-decoder entrenado originalmente por OpenAI para transcripción multilingüe, con 244 millones de parámetros. Sobre él se aplica un adaptador LoRA de rango 8 y alpha 16 mediante la librería PEFT, lo que congela los pesos originales y solo entrena las matrices de bajo rango. El adaptador se entrenó durante 4,24 épocas con una tasa de aprendizaje de 1e-3, seleccionada sobre dos hablantes de validación de NICT-Tib1. Se publican los pesos finales sin selección de checkpoint.

Los datos de entrenamiento provienen íntegramente de NICT-Tib1 (corpus de tibetano de Lhasa distribuido en OpenSLR SLR158, licencia CC BY 4.0), concretamente del 100 % del split de entrenamiento reempaquetado por el autor en `billingsmoore/nict-tib1`. El modelo forma parte de una ablación sistemática de rango LoRA (r=8, r=16, r=32, etc.) y fracción de datos (25 %, 50 %, 100 %) frente a fine-tuning completo, documentada en el preprint arXiv:2610.27002. No se reporta RLHF ni DPO; el entrenamiento es supervisado estándar sobre transcripciones.

## Capacidades

- Transcripción de voz a texto en tibetano de Lhasa (dialecto Ü-Tsang) con un único adaptador pequeño sobre Whisper small.
- Evaluación multigranular: el estudio reporta CER, SER, PER, BoTok-SWER (WER segmentado por tokens de sílaba) y BERT-SWER.
- Decodificación greedy con un máximo de 444 tokens nuevos por segmento, según el protocolo de evaluación declarado.
- Integración directa con el ecosistema Hugging Face Transformers y PEFT (carga mediante `PeftModel` y `WhisperProcessor` con `language="bo"`, `task="transcribe"`).
- No incluye capacidades de tool calling, agentes, visión, audio más allá del ASR ni razonamiento multi-paso: es un modelo estrictamente de reconocimiento de voz.
- Multilingüe únicamente en la medida en que hereda el comportamiento de Whisper small; el adaptador está especializado en `bo` y no está validado en otros idiomas.

## Casos de uso

- **Transcripción de audio en lengua tibetana para archivo y documentación**: el modelo convierte grabaciones de hablantes de Lhasa en texto tibetano, con un CER del 0,1057 sobre el test de NICT-Tib1, lo que permite digitalizar material oral con errores controlados y revisión humana posterior.
- **Evaluación comparativa de sistemas ASR para lenguas de bajos recursos**: el adaptador sirve como referencia reproducible en estudios que comparen rango LoRA, tamaño de datos o modelos base en tibetano, gracias a las métricas granulares publicadas.
- **Punto de partida para fine-tuning adicional**: investigadores pueden cargar el adaptador y continuar el entrenamiento con datos propios de otro dialecto (Amdo, Kham, Shigatse) o dominio, aprovechando que los pesos base están congelados y el adaptador ocupa pocos megabytes.
- **Subtitulado y transcripción de material educativo o divulgativo**: serviría para generar transcripciones preliminares de conferencias o clases en tibetano de Lhasa; al tratarse de un checkpoint de investigación, requiere validación previa con hablantes nativos.
- **Integración en pipelines de investigación lingüística**: la salida en texto tibetano permite alimentar análisis fonológico o sociolingüístico, especialmente útiles métricas PER y BoTok-SWER para medir errores a nivel de sílaba.
- **Prueba de concepto de asistentes de voz offline para comunidades tibetanas**: al desplegarse sobre Whisper small (244 M parámetros), el conjunto puede ejecutarse en hardware modesto, lo que permite prototipar interfaces de voz sin depender de APIs en la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test de NICT-Tib1 (1.547 enunciados, evaluación micro-promediada, decodificación greedy con máximo 444 tokens nuevos):

| Metrica | Valor |
|---|---|
| CER | 0,1057 |
| SER | 0,1601 |
| BoTok-SWER (WER segmentado) | 0,1903 |
| BERT-SWER | 0,3227 |
| PER (tasa de error fonológica) | 0,0964 |

Nota: los valores de la model card aparecen con la anotación `verified: false` en el model-index; son resultados autoinformados por el autor, no verificados independentemente. No se han proporcionado resultados de benchmarks frente a otros modelos en la información disponible.

## Requisitos de hardware

- **Tamaño en inferencia**: el modelo base es Whisper small con ~244 millones de parámetros; en fp16 ocupa aproximadamente 0,5 GB de pesos, más el pequeño adaptador LoRA.
- **GPUs recomendadas**: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en fp16; funciona sin problemas en RTX 3060, RTX 4090, A100 y H100.
- **Consumer GPU**: sí, cabe en GPUs de consumo como RTX 3050, RTX 3060 o incluso CPU con cuantización.
- **Opciones de despliegue**: Transformers + PEFT es el camino oficial; tras fusionar el adaptador con el modelo base (`merge_and_unload`), se puede exportar a GGUF o cuantizar para whisper.cpp / llama.cpp y usarse con vLLM o TGI si se necesita mayor throughput.
- **Latencia y throughput**: no disponibles; Whisper small suele transcribir audio en tiempo real o más rápido en GPU modernas, pero no se aporta medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / idiomas | Estado | Licencia |
|---|---|---|---|---|
| `billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r8-frac100` | ~244 M + LoRA r=8 | Ventanas de 30 s; tibetano (bo) | Checkpoint de investigación | Apache 2.0 |
| `openai/whisper-small` (base) | ~244 M | Ventanas de 30 s; multilingüe (~99 idiomas) | Modelo general | MIT |
| NICT-Tib1 propuesta "Whisper Small Standard" (referencia del paper original) | ~244 M | Ventanas de 30 s; tibetano (bo) | Resultado publicado en papel | No disponible |
| Otros adaptadores LoRA del mismo autor (mayor rango o menor fracción de datos) | ~244 M + LoRA | Ventanas de 30 s; tibetano (bo) | Checkpoints de ablación | Apache 2.0 |

El autor no proporciona en la información disponible resultados de estos modelos alternativos para construir una tabla de equivalencia cuantitativa; la comparación de rangos LoRA y fracciones de datos corresponde al preprint arXiv:2610.27002.

## Limitaciones y advertencias

- Es un **checkpoint de investigación, no un modelo de producción**: se publica para reproducir los resultados del estudio, no como el mejor ASR disponible en tibetano.
- **Sesgo dialectal**: entrenado exclusivamente con NICT-Tib1 (Lhasa / Ü-Tsang); el autor advierte que en otros hablantes, dialectos (Amdo, Kham) o condiciones de grabación los errores aumentan significativamente.
- **Sesgo de dominio**: el corpus NICT-Tib1 se grabó en condiciones controladas y con hablantes concretos; el rendimiento en audio real (ruido, micrófonos distintos, habla espontánea) no está validado.
- **Riesgo de alucinación en ASR**: los modelos basados en Whisper pueden generar transcripciones plausibles en silencios o segmentos ruidosos; no se ha evaluado este comportamiento.
- **Dependencia del modelo base**: el repo solo contiene el adaptador PEFT; es obligatorio descargar `openai/whisper-small` y usar el tokenizador del modelo base. Una carga incorrecta del processor produce transcripciones degradadas.
- **Idioma restringido**: aunque el adaptador hereda el comportamiento multilingüe de Whisper small, solo está validado en `bo`; no debe usarse para otros idiomas.
- **Licencia**: Apache 2.0 permite uso comercial, pero heredada de `openai/whisper-small` cuyos términos originales son MIT; verificar compatibilidad en producción. Además, el dataset NICT-Tib1 se distribuye bajo CC BY 4.0, por lo que cualquier uso debe mantener la atribución al autor del corpus.
- **Resultados no verificados**: el model-index marca las métricas con `verified: false`; no hay reproducción independiente.

## Enlaces

- Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r8-frac100
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset: https://huggingface.co/datasets/billingsmoore/nict-tib1
- Colección Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Preprint: https://arxiv.org/abs/2610.27002
- Paper IEEE Access: doi:10.1109/ACCESS.2026.3709206
- Corpus NICT-Tib1 en OpenSLR: https://www.openslr.org/158/
- DOI del corpus: https://doi.org/10.1109/O-COCOSDA202257103.2022.9997917
