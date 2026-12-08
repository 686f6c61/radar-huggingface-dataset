# Jay2500/whisper-base-ceb-lora

## Resumen

whisper-base-ceb-lora es un adaptador LoRA sobre el modelo de reconocimiento automático del habla (ASR) openai/whisper-base, especializado en habla dominada por cebuano con vocabulario mezclado de filipino e inglés. Lo desarrolla el usuario Jay2500 y se distribuye a través de Hugging Face. El problema que aborda es concreto: Whisper no dispone de un token de idioma para el cebuano, por lo que el autor reutiliza el token correspondiente al javanés para etiquetar y decodificar todas las muestras, independientemente del idioma real de cada clip.

El modelo parte del checkpoint previo del mismo autor y continúa el ajuste fino con LoRA sobre tres fuentes de datos: dos conjuntos de habla espontánea de Silencio Network (cebuano y filipino) y el subconjunto en inglés de Google FLEURS. La arquitectura subyacente es la de Whisper base, un transformer encoder-decoder con aproximadamente 72,6 millones de parámetros totales, incluyendo el adaptador LoRA. El contexto de audio que procesa es el estándar de Whisper base: ventanas de 30 segundos.

Su relevancia es acotada pero clara para investigación en ASR de lenguas filipinas: demuestra una mejora medible del error de palabra (WER) en cebuano y filipino respecto al modelo sin adaptar, con una licencia no comercial que restringe su uso a investigación. No es un modelo de propósito general ni compite con los grandes sistemas ASR multilingües, sino una pieza de nicho para un idioma escasamente cubierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base) con adaptadores LoRA |
| Parametros totales | 72.593.920 (incluye pesos del adaptador LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos (estándar de Whisper base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ceb (cebuano), fil (filipino), en (inglés) |
| Licencia | cc-by-nc-4.0 (uso no comercial) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/whisper-base: un transformer encoder-decoder entrenado originalmente para transcripción y traducción de voz. Sobre esa base se aplica un ajuste fino con LoRA (Low-Rank Adaptation), que congela los pesos originales e introduce matrices de bajo rango entrenables, lo que reduce el coste de entrenamiento y el tamaño del artefacto resultante. El repositorio ocupa 1,3 GB y los safetensors suman 72,6 millones de parámetros.

El entrenamiento combina tres fuentes: `SilencioNetwork/cebuano-speech` y `SilencioNetwork/tagalog-filipino-speech` (grabaciones espontáneas con transcripciones validadas por humanos y marcas temporales a nivel de palabra) y el subconjunto `en_us` de `google/fleurs` para conservar una cuota de inglés. Cada una de las releases de Silencio contiene 90 grabaciones y el autor genera particiones train/validación/test disjuntas por hablante a partir del split `test` publicado. Las muestras mezcladas se construyen empalmando clips de cebuano con clips de filipino o inglés en las fronteras de clip; son ejemplos sintéticos y no representan code-switching natural dentro de una misma frase, ya que no se aportó ningún conjunto real de habla mezclada.

La innovación técnica destacable es el uso de un token de idioma fijo: como Whisper carece de token para cebuano, todas las muestras (incluidas las de filipino e inglés) se etiquetan y decodifican con el token de javanés. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Transcripción de voz a texto (ASR) para habla dominada por cebuano.
- Reconocimiento de vocabulario filipino e inglés intercalado en el habla cebuana.
- Manejo de habla espontánea con transcripciones validadas y marcas temporales a nivel de palabra en los datos de entrenamiento.
- Procesamiento de audio en ventanas de 30 segundos, según el diseño de Whisper base.
- Decodificación con token de idioma fijo (javanés) para todos los idiomas soportados.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.
- No se documenta un modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Transcripción de entrevistas en cebuano: el modelo está ajustado sobre habla espontánea de Silencio Network, por lo que es adecuado para convertir grabaciones de campo o entrevistas informales en texto con un WER de referencia del 24,5 % en el conjunto de test de cebuano.
- Subtitulado de contenido audiovisual filipino: con un WER del 36,4 % en filipino, puede emplearse en flujos de preproducción de subtítulos donde se requiera una primera pasada rápida y revisión humana posterior.
- Investigación lingüística sobre code-switching: sirve como línea base para estudiar el comportamiento de Whisper con vocabulario mezclado cebuano-filipino-inglés, aunque el propio autor advierte que el conjunto mixto de test es sintético y no sustituye a datos reales.
- Análisis de llamadas de atención al cliente en Filipinas: permite transcribir conversaciones donde se alternan cebuano, filipino e inglés, aprovechando que el modelo conserva un WER del 15,8 % en inglés.
- Prototipado de asistentes de voz para lenguas filipinas: al ser un adaptador LoRA ligero sobre Whisper base, se puede integrar en pipelines de ASR existentes que ya usen Whisper, sustituyendo únicamente el adaptador.
- Evaluación comparativa de adaptaciones LoRA en ASR de bajos recursos: el modelo y sus métricas publicadas permiten reproducir experimentos de ajuste fino sobre lenguas con cobertura escasa en Whisper.

## Benchmarks y rendimiento

| Conjunto de test | WER % zero-shot | WER % LoRA |
|---|---|---|
| Cebuano | 32,0 | 24,5 |
| Filipino | 54,0 | 36,4 |
| Inglés | 15,5 | 15,8 |
| Mixto (empalmado) | 49,3 | 42,1 |

Todos los conjuntos de test se decodifican con el token fijo de javanés. El conjunto mixto cambia de idioma solo en las fronteras de clip y no sustituye a un conjunto real de code-switching. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 72,6 millones de parámetros y pesos en safetensors, el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es suficiente por tamaño; no se documentan requisitos específicos.
- Cabe en GPU consumer: sí, por el reducido número de parámetros.
- Opciones de despliegue: al ser un adaptador LoRA sobre Whisper base, puede cargarse con las librerías de Hugging Face Transformers y PEFT; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-base-ceb-lora | 72,6 M (con LoRA) | Ventanas de 30 s | ceb, fil, en | cc-by-nc-4.0 | Hugging Face |
| openai/whisper-base | 74 M aprox. | Ventanas de 30 s | Multilingüe (sin cebuano) | MIT | Hugging Face |
| openai/whisper-small | 244 M aprox. | Ventanas de 30 s | Multilingüe (sin cebuano) | MIT | Hugging Face |

La comparación se limita a la familia Whisper porque no se dispone de información sobre otros modelos especializados en cebuano en la documentación proporcionada. whisper-base-ceb-lora mejora el WER de whisper-base en cebuano y filipino según los datos del autor, pero su licencia no comercial lo diferencia de los modelos base de OpenAI, que son de uso libre.

## Limitaciones y advertencias

- Licencia cc-by-nc-4.0: prohibido el uso comercial; solo investigación y uso no comercial.
- El token de idioma es fijo (javanés) para todos los idiomas, lo que puede confundir a herramientas que infieran el idioma a partir del token decodificado.
- El conjunto de test mixto es sintético (empalme en fronteras de clip) y no refleja code-switching natural dentro de una frase.
- WER elevado en filipino (36,4 %) y en mixto (42,1 %), lo que limita su uso en producción sin revisión humana.
- El inglés apenas mejora respecto al modelo base (15,5 % a 15,8 %), por lo que el ajuste no aporta en ese idioma.
- Riesgo de alucinación y errores de transcripción inherentes a los modelos ASR, especialmente con audio ruidoso o acentos no representados en los datos.
- Los datos de entrenamiento provienen de releases con solo 90 grabaciones por conjunto, lo que limita la diversidad de hablantes y dominios.
- No se documentan sesgos específicos más allá de los derivados de la composición del dataset.
- No se documentan opciones de cuantización ni formatos alternativos de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Jay2500/whisper-base-ceb-lora
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset cebuano: https://huggingface.co/datasets/SilencioNetwork/cebuano-speech
- Dataset filipino: https://huggingface.co/datasets/SilencioNetwork/tagalog-filipino-speech
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
