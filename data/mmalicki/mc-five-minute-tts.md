# mmalicki/mc-five-minute-tts

## Resumen

mc-five-minute-tts es un proyecto de investigacion publicado por mmalicki en Hugging Face que explora el entrenamiento few-shot de un sistema text-to-speech (TTS) en polaco a partir de muy pocos datos apareados: cada ejecucion de entrenamiento utiliza entre 93 y 102 enunciados que suman 298,52–299,64 segundos de audio, es decir, aproximadamente cinco minutos de grabaciones. El modelo combina un predictor de duraciones (BiParaGRU) con un decodificador congelado (Kanade/FiLM/FARGAN) y un runtime de reconocimiento externo (TinyASR) para tareas auxiliares de fonemizado y evaluacion.

El objetivo del experimento es medir hasta que punto la inicializacion de embeddings foneticos y las estrategias de seleccion de datos afectan a la inteligibilidad, la precision de duraciones y la generacion de contenido acustico en un regimen de datos extremadamente limitado. Se comparan siete condiciones (A–G) con 49.416 parametros entrenables cada una; la condicion B (inicializacion articulatoria, muestreo aleatorio) reduce el CER de 39,55 % a 28,39 % y el WER de 56,67 % a 45,00 % frente a la condicion A en 32 frases adicionales.

El impacto practico es acotado pero util como referencia tecnica: el repositorio no incluye pesos descargables (tamano 0,0 GB), no declara licencia y la documentacion indica que la evaluacion mide HPO y datos extremadamente reducidos, no calidad de produccion ni generalizacion de hablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor de duraciones BiParaGRU con embeddings foneticos y predictor residual congelado (162x39, Ridge opcional) + decodificador externo congelado Kanade con FiLM full128 y FARGAN |
| Parametros totales | 49.416 parametros entrenables por modelo (+6.318 coeficientes Ridge en condiciones C y D) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo text-to-speech opera por enunciado; los enunciados de entrenamiento tienen 1,6–5,2 s) |
| Tipos de cuantizacion | No disponible; el codigo de inferencia CPU usa checkpoints `.pt` en float nativo |
| Idiomas soportados | Polaco (`pl`) |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch `.pt` (no se ofrecen safetensors ni GGUF en el repo; repo de 0,0 GB) |

## Arquitectura y entrenamiento

La arquitectura es un predictor de duraciones basado en una BiGRU sobre embeddings foneticos (tabla binaria de 32 columnas escalada en la inicializacion articulatoria), acoplado a un predictor residual congelado de 162x39 entrenado con Ridge (penalizacion 5) que se aplica a mezclas suaves de telefonos actuales y adyacentes; sus objetivos combinan etiquetas one-hot de digitos escaladas y valores pre-FSQ. La sintesis de audio utiliza MFA para cadenas de telefonos, un vector de condicionamiento g1 fijo, FiLM full128 y el vocoder FARGAN. No se emplean pesos preentrenados de texto-a-token ni un fonemizador entrenado por separado.

El entrenamiento usa entre 93 y 102 enunciados por semilla (semillas 73, 74 y 75), con duraciones totales de 298,52–299,64 s, excluyendo los transcripciones de desarrollo. La seleccion greedy examina un pool aleatorio de 1.800 transcripciones candidatas con pronunciaciones MFA y prioriza telefonos y pares adyacentes infrarrepresentados por segundo; el esquema aleatorio no necesita tanta metainformacion. Las condiciones A–E ejecutan 1.000 actualizaciones con batch 16, AdamW y scheduler OneCycle; el checkpoint temprano repite los primeros 250 pasos. Las condiciones F y G solo ejecutan 250 pasos. La comparacion temprana se anadio tras observar un aumento de la perdida de validacion.

## Capacidades

- Generacion de voz sintetica en polaco mediante text-to-speech a partir de secuencias de telefonos MFA y duraciones predichas.
- Prediccion de duraciones por telefono (MAE medido en milisegundos contra alineamientos MFA).
- Aprendizaje few-shot condicionado por inicializacion articulatoria de embeddings foneticos.
- Inferencia en CPU via `predict_five.py` para sintetizar identificadores de contenido Kanade a partir de una secuencia de telefonos retenida (`--phones`).
- No soporta vision, audio de entrada (ASR propio esta delegado en TinyASR externo), ni tool calling o agentes.
- No hay modo de razonamiento ni etiquetas think; el modelo es un componente de TTS puramente predictivo.
- Capacidades multilingues limitadas al polaco.

## Casos de uso

- Sintesis de voz en polaco en entornos de investigacion: el modelo permite generar audio a partir de telefonos MFA y duraciones predichas, util para prototipar vocoders FARGAN o pipelines Kanade sin depender de modelos TTS grandes.
- Estudio de inicializacion articulatoria en few-shot: comparar condiciones A–G sobre el mismo decodificador congelado permite aislar el efecto de la tabla binaria de telefonos en el CER y el WER de las transcripciones TinyASR.
- Seleccion activa de datos de entrenamiento: el script greedy sobre 1.800 transcripciones candidatas sirve como referencia para metodologias de cobertura fonetica por segundo en datasets de voz polaca.
- Evaluacion reproducible de TTS: la secuencia de scripts (five.py, fiveearly.py, shuffle.py, asr5.py, fiveeval.py, evalshuffle.py, padding.py, fivesummary.py, fresh.py, fivereport.py, diagnostics.py) permite replicar el experimento completo con PyTorch 2.8, CUDA y Triton en Linux.
- Diagnostico de terminos no vistos: el analisis de sustituciones y eliminaciones sobre palabras ausentes del entrenamiento ayuda a medir generalizacion lexica en TTS con pocos datos.
- Docencia y formacion en TTS: el tamano de 49.416 parametros y la inferencia CPU permiten ejecutar demos y explicar el papel del predictor de duraciones, la inicializacion y el decodificador congelado.

## Benchmarks y rendimiento

Resultados publicados en el repositorio (frases adicionales, 32 frases en `fresh.json`, evaluacion a paso 250; CER con espacios tras minusculas y sin puntuacion, WER):

| Metrica | Condicion A | Condicion B | Tokens Kanade reales con el mismo decodificador |
|---|---|---|---|
| CER medio | 39,55 % | 28,39 % | 7,76 % |
| WER medio | 56,67 % | 45,00 % | 20,42 % |

| Metrica adicional | Valor |
|---|---|
| Pares frase-semilla con transcripcion vacia | 23 en baseline, 12 en challenger (sobre 96 pares) |
| CER agrupado en 68 pares con ambas transcripciones presentes | 17,56 % (A) frente a 14,48 % (B); subconjunto no primario |
| Comparacion frente a tokens Kanade reales | 7,76 % CER / 20,42 % WER (techo de referencia del decodificador) |

No se han publicado resultados estandar de MMLU, HumanEval o GSM8K, dado que el modelo no es de lenguaje general. Los datos por semilla se encuentran en `summary.json`, `freshmetrics.json` y `diagnostics.json`.

## Requisitos de hardware

- Inferencia en CPU: `python predict_five.py B73early.pt output.npy --example 0`; el checkpoint contiene el vocabulario bajo `v` y no requiere GPU.
- GPU: no disponible recomendacion especifica; el entrenamiento documentado asume Linux, PyTorch 2.8, CUDA y Triton.
- Cabe en cualquier GPU consumer si se usa GPU, pero no se aportan cifras de VRAM; como referencia, 49.416 parametros entrenables por modelo ocupan una fraccion minima de memoria.
- Opciones de despliegue: script `predict_five.py` en CPU; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Dependencias externas: decoder desde `mmalicki/kanade-fargan-film-128-pca64` (puede requerir acceso), runtime TinyASR externo, Opus 1.6.1 y Node 24 para el pipeline de evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| mc-five-minute-tts | 49.416 entrenables + 6.318 Ridge (condiciones C/D) | No disponible (frases de 1,6–5,2 s) | No disponible | Repo de 0,0 GB; no incluye pesos | Few-shot TTS en polaco con embeddings articulatorios y decodificador Kanade congelado |
| MC Speech (czyzi0/the-mc-speech-dataset) | No disponible | No disponible | No disponible | Dataset en Hugging Face | Dataset fuente de voz polaca del que se deriva mc-speech-kanade |
| Kanade/FARGAN (mmalicki/kanade-fargan-film-128-pca64) | No disponible | No disponible | No disponible | Acceso potencialmente restringido | Decodificador congelado utilizado por este modelo |
| TinyASR (runtime externo) | No disponible | No disponible | No disponible | No incluido en el repo | Reconocimiento automatico usado para puntuar inteligibilidad |

No hay datos publicados de comparacion con otros sistemas TTS polacos (por ejemplo, modelos comerciales o TTS neuronales genericos); la unica referencia cuantitativa es la de tokens Kanade reales con el mismo decodificador (7,76 % CER / 20,42 % WER).

## Limitaciones y advertencias

- No se ha medido generalizacion de hablante; el documento indica explicitamente "No speaker generalization was measured".
- Los datos de evaluacion son 24 frases de desarrollo para TinyASR y 32 frases nuevas; la muestra es pequena y los intervalos se estiman con bootstrap emparejado sobre tres semillas.
- El CER incluye errores de ASR y de deteccion de voz, por lo que es solo un proxy de inteligibilidad; 23 de 96 pares baseline y 12 de 96 challenger produjeron transcripciones vacias.
- Los resultados del subconjunto de 68 pares con ambas transcripciones presentes estan sesgados por exito de reconocimiento y no son el resultado primario.
- Se observo perdida de validacion creciente, motivo por el que se introdujo la comparacion temprana a paso 250.
- Diferencias numericas menores entre ejecuciones repetidas.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- La seleccion greedy requiere metainformacion adicional (pronunciaciones MFA y duraciones conocidas) que la estrategia aleatoria no necesita.
- El runtime TinyASR y el decodificador externo no vienen incluidos en el repositorio; la reproduccion necesita descargas y acceso potencialmente restringido a `mmalicki/kanade-fargan-film-128-pca64`.
- Idioma restringido a polaco; el audio de los demos es sintetico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmalicki/mc-five-minute-tts
- Dataset MC Speech Kanade: https://huggingface.co/datasets/mmalicki/mc-speech-kanade
- Dataset original MC Speech (czyzi0): https://huggingface.co/datasets/czyzi0/the-mc-speech-dataset
- Decodificador auxiliar: https://huggingface.co/mmalicki/kanade-fargan-film-128-pca64
