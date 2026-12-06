# Ahmed03Ayman/arabic-e2e-transformer-asr

## Resumen

El modelo `arabic-e2e-transformer-asr` es una implementación en PyTorch de un sistema de reconocimiento automático del habla (ASR) extremo a extremo para árabe, basada en la arquitectura conjunta CTC-Attention descrita por Hussein, Watanabe y Ali (2022). Lo publica el usuario Ahmed03Ayman en Hugging Face bajo licencia MIT, y está entrenado sobre el corpus Mozilla Common Voice 18 en árabe. Con aproximadamente 11 millones de parámetros, es un modelo compacto orientado a transcripción de voz en un único idioma.

El sistema combina un encoder-decoder Transformer con una cabeza CTC y decodificación por shallow fusion con modelos de lenguaje árabes (un LM neuronal y un LM de n-gramas). El autor reporta un WER de en torno al 59,15 % sobre Common Voice, una cifra que sitúa al modelo en un rango de uso experimental o de investigación más que de producción. El repositorio ocupa unos 0,1 GB e incluye checkpoint promediado, modelos de lenguaje, estadísticas CMVN y tokenizador SentencePiece.

Su relevancia es limitada pero concreta: sirve como referencia reproducible de la arquitectura CTC-Attention aplicada al árabe, con todos los artefactos necesarios para inferencia y evaluación. No obstante, el WER reportado es alto y el modelo no cuenta con descargas ni validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con cabeza CTC conjunta (CTC-Attention) |
| Parametros totales | ~11 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo sigue el esquema conjunto CTC-Attention propuesto por Hussein, Watanabe y Ali (2022): un encoder Transformer procesa las características acústicas y alimenta simultáneamente una cabeza CTC y un decoder autorregresivo con atención. En inferencia se emplea shallow fusion, combinando las probabilidades del decoder acústico con un modelo de lenguaje neuronal (`lm_best.pt`) y un modelo de n-gramas (`ngram_lm.pt`) para mejorar la fluidez y corregir errores de transcripción.

El entrenamiento se realizó sobre Mozilla Common Voice 18 en árabe. La model card no detalla el número de horas, la composición exacta del dataset, ni si se aplicaron técnicas de aumento de datos, regularización o ajuste fino adicional. El repositorio incluye estadísticas CMVN globales (`data/cmvn.json`) y un tokenizador SentencePiece (`data/tokenizer/`), lo que indica un preprocesado estándar de características acústicas normalizadas y tokenización subword. No se menciona el uso de RLHF ni de DPO, algo esperable en un modelo ASR.

## Capacidades

- Reconocimiento automático del habla en árabe (transcripción de audio a texto).
- Decodificación CTC y decodificación con atención en un mismo modelo.
- Shallow fusion con modelos de lenguaje árabes (neuronal y n-gramas) para mejorar la salida.
- Tokenización subword mediante SentencePiece.
- No soporta tool calling ni function calling.
- No está orientado a agentes ni a razonamiento multi-paso.
- Monolingüe: únicamente árabe.
- No dispone de modo thinking, visión ni audio más allá de la entrada ASR.

## Casos de uso

- Transcripción de audio en árabe para investigación: permite reproducir y evaluar la arquitectura CTC-Attention sobre Common Voice 18 con los artefactos incluidos, útil como línea base académica.
- Experimentos de shallow fusion: el repositorio incluye LM neuronal y de n-gramas, lo que facilita estudiar el impacto de cada componente en el WER.
- Prototipado de subtitulado en árabe: para entornos controlados donde un WER del ~59 % sea aceptable como punto de partida y se combine con corrección posterior.
- Generación de datasets pseudo-etiquetados: transcripciones aproximadas que luego se revisan manualmente para ampliar corpus de entrenamiento.
- Docencia y formación: ejemplo didáctico completo de pipeline ASR (CMVN, SentencePiece, CTC, atención y LM fusion) en PyTorch.
- Comparación de tokenizadores y normalización acústica: al incluir CMVN y tokenizer, sirve para analizar su efecto en el rendimiento del sistema.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Mozilla Common Voice 18 (arabe) | ~59,15 % WER | Cifra reportada por el autor en la model card |

No se han publicado en la información disponible resultados en otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, en torno a 1 GB o menos, dado el tamaño de ~11 M de parámetros y los LM auxiliares.
- GPU recomendadas: cualquier GPU moderna; una RTX 3060 o superior es más que suficiente. No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer e incluso en CPU para inferencia en tiempo no real.
- Opciones de despliegue: PyTorch nativo (los pesos son `.pt`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a LLM y no a este tipo de checkpoint ASR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arabic-e2e-transformer-asr | ~11 M | no disponible | ~59,15 % WER (CV18 ar) | MIT | Hugging Face |
| Alternativas ASR arabes (p. ej. Whisper de OpenAI) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa numérica rigurosa con modelos ASR alternativos para árabe.

## Limitaciones y advertencias

- WER elevado (~59,15 %), lo que limita seriamente su uso en producción sin postprocesado o corrección humana.
- Monolingüe: solo árabe; no cubre otras lenguas ni code-switching.
- Entrenado únicamente sobre Common Voice 18, con posible sesgo hacia el dominio y las condiciones de grabación de ese corpus (audio de voluntarios, ruido variable).
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos no representados o vocabulario técnico.
- No se documentan limitaciones de longitud de audio ni de contexto.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de Common Voice para los datos subyacentes.
- Sin descargas ni validación de la comunidad; el modelo no ha sido auditado externamente.
- Requiere cargar varios artefactos (checkpoint, LM neuronal, LM de n-gramas, CMVN, tokenizer) para reproducir el pipeline completo.

## Enlaces

- Hugging Face: https://huggingface.co/Ahmed03Ayman/arabic-e2e-transformer-asr
- Referencia citada en la model card: Hussein, Watanabe y Ali (2022), artículo sobre ASR conjunto CTC-Attention (no se proporciona URL en la información disponible).
