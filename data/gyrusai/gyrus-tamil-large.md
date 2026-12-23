# GyrusAI/gyrus-tamil-large

## Resumen

gyrus-tamil-large es un modelo de reconocimiento automático del habla (ASR) para tamil, desarrollado por GyrusAI mediante ajuste fino de openai/whisper-large-v3. Se trata de un modelo encoder-decoder transformer de 1.556 millones de parametros con 32 capas de encoder y 32 de decoder, derivado de la arquitectura Whisper large-v3, al que se han anadido 10.000 tokens especificos de tamil al vocabulario original (61.866 entradas totales).

El problema que resuelve es la baja eficiencia y precision de Whisper en tamil: el tokenizador original escribe aproximadamente un caracter por token (unos 8 tokens por palabra), mientras que con los tokens anadidos necesita unos 2 tokens por palabra, lo que reduce unas 4 veces los pasos de decodificacion y permite tratar palabras y sufijos tamil como unidades completas. Segun los datos del autor, el ajuste reduce el WER en FLEURS (tamil) del 44,27 % de Whisper large-v3 original al 15,32 % en modo "best" con normalizacion tamil.

El repositorio incluye el modelo, los modelos de lenguaje n-grama usados en el modo de decodificacion mas preciso y un script `infer.py` para ejecutar ambos modos. El autor advierte explicitamente de que no debe usarse `pipeline()` ni `model.generate()` estandar, porque los ids de los tokens tamil anadidos quedan por encima de los ids de timestamps de Whisper y la decodificacion estandar de transformers trunca el texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer), 32 capas de encoder / 32 de decoder |
| Parametros totales | 1.556.290.560 (1,55 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (mediciones del autor en FP32) |
| Idiomas soportados | tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Vocabulario | 61.866 tokens (10.000 tokens tamil anadidos) |
| Modelo base | openai/whisper-large-v3 (fine-tune) |
| Tamano del repositorio | 9,2 GB |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3, un transformer encoder-decoder con 32 capas en cada bloque, y le anade 10.000 tokens tamil al vocabulario, pasando a 61.866 entradas. Este cambio de tokenizacion es la innovacion tecnica principal: frente a la tokenizacion original de Whisper, que fragmenta el tamil a nivel de caracter (unos 8 tokens por palabra), el vocabulario ampliado requiere alrededor de 2 tokens por palabra, lo que reduce aproximadamente 4 veces el numero de pasos del decoder y permite representar palabras y sufijos completos como unidades.

El ajuste fino se realizo sobre datos tamil y el autor indica que los conjuntos de test (FLEURS y Common Voice) nunca se usaron para entrenamiento y que todos los ajustes de decodificacion se eligieron en conjuntos de desarrollo separados. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El repositorio incluye modelos de lenguaje n-grama empleados en el modo de decodificacion "best": beam search de amplitud 8, fusion de LM a nivel de token y rescoring con LM.

## Capacidades

- Reconocimiento automatico del habla en tamil (transcripcion de audio a texto).
- Dos modos de decodificacion: greedy (busqueda voraz) y "best" (beam search 8 + fusion de LM a nivel de token + rescoring con LM).
- Tokenizacion optimizada para tamil con 10.000 tokens adicionales, que reduce el numero de pasos del decoder.
- Normalizacion de texto tamil propia ("Gyrus Tamil normaliser") para la evaluacion.
- No se documentan en la informacion disponible capacidades de traduccion, identificacion de idioma, deteccion de marcas temporales ni tool calling.
- El modelo esta especializado exclusivamente en tamil; no se indica soporte multilingue.

## Casos de uso

- Transcripcion de audio en tamil para subtitulado y accesibilidad: el modelo convierte grabaciones en tamil a texto con un WER del 15,32 % en FLEURS, adecuado para generar subtitulos de videos o contenido divulgativo con revision humana posterior.
- Atencion al cliente en tamil: transcripcion de llamadas o mensajes de voz de usuarios tamil para alimentar sistemas de gestion de tickets o analitica de conversaciones, aprovechando el modo "best" cuando la precision prima sobre la latencia.
- Actas y notas de reuniones en tamil: el script `infer.py` permite procesar grabaciones completas por lotes (batch 16 en modo greedy) para generar transcripciones de reuniones o entrevistas.
- Investigacion linguistica y creacion de corpus: el modelo sirve para transcribir grabaciones de campo en tamil y construir corpus etiquetados, con la normalizacion tamil del autor para evaluar calidad.
- Integracion en pipelines de ASR en produccion: al ser un fine-tune de Whisper con licencia Apache 2.0 y pesos safetensors compatibles con transformers, puede desplegarse en infraestructura propia sin restricciones de licencia comercial, siempre usando `infer.py` en lugar de `pipeline()`.
- Evaluacion comparativa de ASR en tamil: los resultados publicados en FLEURS y Common Voice con dos normalizadores distintos permiten usarlo como referencia o linea base para modelos tamil propios.
- Transcripcion de contenido audiovisual tamil a gran escala: con mediciones de velocidad en una RTX 3090 (el modo greedy procesa audio a multiples de tiempo real), es viable transcribir horas de audio en hardware consumer.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (WER / CER en %, con normalizacion de texto tamil de Gyrus; menor es mejor; medidos en FP32 en una RTX 3090):

| Modelo | Decodificacion | FLEURS (tamil test, 582 clips) | Common Voice (tamil test, 500 clips) |
|---|---|---|---|
| Whisper large-v3 (original, referencia) | greedy | 44,27 / 10,56 | 49,72 / 11,26 |
| gyrus-tamil-large | greedy | 16,07 / 3,34 | 23,50 / 3,95 |
| gyrus-tamil-large | best | 15,32 / 3,17 | 22,89 / 3,79 |
| gyrus-tamil-large-turbo | greedy | 18,37 / 4,27 | 26,52 / 4,69 |
| gyrus-tamil-large-turbo | best | 17,04 / 4,11 | 25,12 / 4,33 |
| gyrus-tamil-medium | greedy | 17,83 / 4,33 | 24,34 / 4,00 |
| gyrus-tamil-medium | best | 16,36 / 3,66 | 24,34 / 4,10 |

Mismos resultados puntuados con el normalizador de Whisper (`BasicTextNormalizer`), para comparar con resultados publicados de esa forma:

| Modelo | Decodificacion | FLEURS (tamil test) | Common Voice (tamil test) |
|---|---|---|---|
| Whisper large-v3 (original, referencia) | greedy | 18,31 / 10,47 | 17,93 / 9,59 |
| gyrus-tamil-large | greedy | 7,28 / 5,03 | 6,61 / 3,78 |
| gyrus-tamil-large | best | 7,00 / 4,88 | 6,47 / 3,71 |
| gyrus-tamil-large-turbo | greedy | 8,57 / 6,02 | 7,89 / 4,38 |
| gyrus-tamil-large-turbo | best | 8,18 / 5,88 | 7,33 / 4,19 |
| gyrus-tamil-medium | greedy | 8,43 / 6,04 | 7,13 / 3,96 |
| gyrus-tamil-medium | best | 7,56 / 5,35 | 7,13 / 4,06 |

Nota del autor: el normalizador de Whisper elimina los signos vocalicos tamil y el pulli (்) y divide palabras en ellos, por lo que esos numeros son mucho menores y solo deben compararse con otros resultados que usen ese mismo normalizador. Los datos de velocidad completos estan en RESULTS.md del repositorio (medidos en una RTX 3090 en FP32, en multiples de tiempo real, con batch 16 en greedy y batch 6 en best).

## Requisitos de hardware

- VRAM estimada: no se proporciona una cifra explicita; con 1,55 B de parametros en FP32 el modelo requiere aproximadamente 6,2 GB solo para pesos, mas memoria para activaciones y decodificacion por lotes. En FP16/BF16 serian unos 3,1 GB de pesos.
- GPU recomendadas: el autor midio en una RTX 3090; por tamano, el modelo cabe en GPUs consumer de gama alta con 12-24 GB de VRAM (RTX 3090, RTX 4090) y tambien en A100, H100 o L40S para despliegue con lotes mayores.
- Cabe en GPU consumer: si, en tarjetas con suficiente VRAM (el autor lo ejecuto en una RTX 3090 en FP32).
- Opciones de despliegue: transformers con el script `infer.py` incluido en el repositorio (obligatorio, porque `pipeline()` y `model.generate()` estandar truncan el texto con este tokenizador ampliado). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor publica mediciones en multiples de tiempo real en RESULTS.md (por ejemplo, "100x" significa que 1 hora de audio se transcribe en unos 36 segundos), con batch 16 en modo greedy y batch 6 en modo best; los valores concretos para este modelo no aparecen completos en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS tamil (normalizador Whisper) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gyrus-tamil-large | 1,55 B | audio 30 s (Whisper) | 7,00 (best) / 7,28 (greedy) | Apache 2.0 | Hugging Face (GyrusAI) |
| gyrus-tamil-large-turbo | no disponible | audio 30 s (Whisper) | 8,18 (best) / 8,57 (greedy) | Apache 2.0 | Hugging Face (GyrusAI) |
| gyrus-tamil-medium | no disponible (base Whisper medium) | audio 30 s (Whisper) | 7,56 (best) / 8,43 (greedy) | Apache 2.0 | Hugging Face (GyrusAI) |
| Whisper large-v3 (original) | 1,55 B | audio 30 s (Whisper) | 18,31 (greedy) | Apache 2.0 | Hugging Face (openai) |

Dentro de la familia Gyrus, gyrus-tamil-large es la variante mas precisa; gyrus-tamil-large-turbo es la mas rapida y gyrus-tamil-medium esta basada en Whisper medium. Frente a Whisper large-v3 original, el ajuste reduce el WER a menos de la mitad en FLEURS con el normalizador de Whisper (18,31 a 7,00) y de forma aun mas marcada con la normalizacion tamil (44,27 a 15,32).

## Limitaciones y advertencias

- Solo soporta tamil; no hay evidencia de capacidades multilingues en la informacion disponible.
- Riesgo de alucinacion: como todo modelo basado en Whisper, puede generar texto plausible en segmentos de audio ambiguos o con ruido; no se documentan mitigaciones especificas.
- La decodificacion estandar de transformers (`pipeline()`, `model.generate()`) trunca el texto porque los ids de los tokens tamil anadidos quedan por encima de los ids de timestamps de Whisper; es obligatorio usar `infer.py`.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (campo `verified: false` en el model-index).
- El normalizador de Whisper elimina signos vocalicos tamil y el pulli, por lo que los WER con ese normalizador no son comparables con los de la normalizacion tamil propia; hay que prestar atencion a que normalizador se usa al comparar cifras.
- No se detallan sesgos conocidos, composicion del dataset de entrenamiento ni datos de calibracion en dominios especificos (acentos, ruido, audio telefonico).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de la licencia del modelo base (openai/whisper-large-v3, tambien Apache 2.0).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GyrusAI/gyrus-tamil-large
- Variante turbo: https://huggingface.co/GyrusAI/gyrus-tamil-large-turbo
- Variante medium: https://huggingface.co/GyrusAI/gyrus-tamil-medium
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Repositorio de OpenAI Whisper: https://github.com/openai/whisper
- Paper de Whisper (arXiv:2212.04356): https://arxiv.org/abs/2212.04356
- Resultados completos (RESULTS.md): incluido en el repositorio del modelo en Hugging Face
