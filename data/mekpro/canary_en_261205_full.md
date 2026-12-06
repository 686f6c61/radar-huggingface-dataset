# mekpro/canary_en_261205_full

## Resumen
mekpro/canary_en_261205_full es un ajuste fino (fine-tune) completo de una época del modelo de reconocimiento automatico del habla nvidia/canary-180m-flash, publicado por el usuario mekpro en Hugging Face. El modelo parte de la arquitectura Canary de NVIDIA, un sistema encoder-decoder de tipo Conformer orientado a transcripcion de audio a texto, y se ha reentrenado sobre un corpus propio de gran volumen denominado stt_granary_fixed_261211_2500k, con 2.519.156 muestras y 12.372,79 horas de audio.

El interes de esta ficha es doble. Por un lado, documenta un caso de reentrenamiento de un modelo ASR pequeno (180M de parametros) sobre un dataset masivo, con una progresion de evaluacion publicada checkpoint a checkpoint sobre el conjunto mekpro/voxpopuli-en-eval. Por otro, muestra mejoras medibles frente al modelo base: el WER normalizado (PnC-norm) baja del 5,971 % al 4,021 % ya en el primer checkpoint y se mantiene en torno al 4,1-4,3 % a lo largo del entrenamiento, mientras que el CER normalizado cae del 3,012 % a aproximadamente el 1,9 %.

Se trata de un modelo especializado exclusivamente en ingles, con licencia CC-BY-4.0 y formato de pesos NeMo (.nemo), pensado para su uso con la libreria NVIDIA NeMo. Su tamano reducido lo hace atractivo para despliegues con requisitos moderados de VRAM, aunque la informacion publicada no detalla aspectos como la longitud maxima de audio soportada ni el esquema completo de decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder Conformer (familia Canary de NVIDIA), con atencion SDPA en encoder y decoder |
| Parametros totales | 180M (heredados del modelo base nvidia/canary-180m-flash) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no se especifica la duracion maxima de audio ni la ventana de contexto) |
| Tipos de cuantizacion | No disponible (la model card solo menciona entrenamiento en BF16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo (.nemo); el repositorio ocupa 1,5 GB |
| Libreria | NVIDIA NeMo |
| Modelo base | nvidia/canary-180m-flash |
| Dataset de entrenamiento | stt_granary_fixed_261211_2500k (2.519.156 muestras, 12.372,79 horas) |
| Epocas | 1 |
| Hardware de entrenamiento | 1x NVIDIA A100-SXM4-40GB |

## Arquitectura y entrenamiento
El modelo conserva la arquitectura del Canary-180M de NVIDIA: un encoder Conformer que procesa las características acusticas y un decoder autorregresivo que genera la transcripcion. Durante el ajuste fino se aplico lo que el autor denomina un stack de kernels optimizado (2,95x), que incluye Conformer SDPA en BF16, Decoder SDPA, una implementacion en Triton de cross-entropy suavizada fusionada (Fused Smoothed Cross-Entropy) y AdamW fusionado. Esta combinacion permite entrenar sobre una unica A100 de 40 GB con lotes de duracion efectiva de 2400 segundos por paso.

El entrenamiento consistio en una sola epoca sobre los 504 shards del dataset stt_granary_fixed_261211_2500k, con batch_duration de 1200 s y grad_accum de 2, optimizador AdamW (fused=True), learning rate de 1e-4 con warmup de 500 pasos y decaimiento coseno hasta 1e-6, weight_decay de 0,1, grad_clip de 1,0 y precision mixta bf16. Se publican diez checkpoints intermedios (chunk_01 a chunk_10) ademas del modelo final, lo que permite trazar la evolucion del rendimiento a lo largo de 19.324 pasos de optimizacion. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo esperable en un modelo ASR.

## Capacidades
- Reconocimiento automatico del habla (ASR) en ingles: transcripcion de audio a texto.
- Generacion de transcripciones con y sin puntuacion y capitalizacion (la evaluacion distingue entre PnC y NoPnC).
- Procesamiento de audio de duracion variable segun la configuracion de NeMo (no se especifica el limite exacto).
- Integracion con el ecosistema NVIDIA NeMo para entrenamiento, evaluacion e inferencia.
- No se documentan capacidades de traduccion, diarizacion, deteccion de idioma, tool calling ni razonamiento multi-paso; es un modelo puramente ASR.

## Casos de uso
- Transcripcion de reuniones y notas de voz: el modelo puede convertir grabaciones en ingles en texto con puntuacion, adecuado para actas automaticas y resumenes posteriores; su tamano de 180M permite ejecutarlo en hardware modesto.
- Subtitulado automatizado de contenido audiovisual en ingles: la salida con puntuacion y capitalizacion (PnC) reduce el postprocesado necesario para generar subtitulos legibles.
- Analisis de grabaciones de centros de llamadas: con 12.372 horas de datos de entrenamiento, el modelo esta preparado para dominios conversacionales variados; puede alimentar pipelines de analitica de voz.
- Investigacion en ASR: los diez checkpoints publicados permiten estudiar la evolucion del entrenamiento y comparar estrategias de ajuste fino sobre Canary-180M.
- Prototipado rapido en aplicaciones de voz: al ser un modelo pequeno y con licencia permisiva, sirve para validar productos de transcripcion antes de invertir en modelos mayores.
- Evaluacion comparativa de datasets: el autor publica la progresion sobre mekpro/voxpopuli-en-eval, lo que facilita reproducir y contrastar resultados en ese conjunto.
- Despliegue en entornos con GPU de gama media: la huella reducida del modelo (repositorio de 1,5 GB) encaja en servicios con presupuesto de memoria limitado.

## Benchmarks y rendimiento
Los unicos datos publicados corresponden a la evaluacion sobre mekpro/voxpopuli-en-eval (625 muestras, 1,95 h), con metricas CER y WER en cuatro variantes. Se muestran el modelo base y los checkpoints finales:

| Checkpoint | Paso opt. | PnC-raw CER | PnC-raw WER | PnC-norm CER | PnC-norm WER | NoPnC CER | NoPnC WER |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline (nvidia/canary-180m-flash) | 0 | 3,932 % | 10,066 % | 3,012 % | 5,971 % | 2,772 % | 5,660 % |
| chunk_01_of_10 (250k) | 1918 | 3,089 % | 9,974 % | 1,814 % | 4,021 % | 1,669 % | 3,831 % |
| chunk_05_of_10 (1250k) | 9589 | 3,191 % | 10,266 % | 1,881 % | 4,165 % | 1,709 % | 3,923 % |
| chunk_10_of_10 (2519k) | 19324 | 3,233 % | 10,295 % | 1,938 % | 4,262 % | 1,840 % | 4,153 % |

La mejora mas acusada se produce en el primer checkpoint (paso 1918): el WER normalizado cae del 5,971 % al 4,021 % y el CER normalizado del 3,012 % al 1,814 %. A partir de ahi el rendimiento se estabiliza e incluso retrocede ligeramente, lo que sugiere que el modelo converge muy pronto y que el resto de la epoca no aporta ganancias en este conjunto. No se han publicado resultados en otros benchmarks (por ejemplo, LibriSpeech, Common Voice u otros dominios) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: al tratarse de un modelo de 180M de parametros, en BF16 requiere aproximadamente 0,4 GB solo para los pesos; con overhead de activaciones y buffers de NeMo, el consumo realista se situa en el rango de 1-2 GB en GPU.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM es suficiente; se ha validado el entrenamiento en una A100-SXM4-40GB, pero la inferencia no requiere ese hardware.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien en GPUs de portatiles con memoria suficiente.
- Opciones de despliegue: la via natural es NVIDIA NeMo (transcribe, ASRModel); no se documentan exportaciones a otros runtimes como vLLM, llama.cpp, Ollama o TGI, que ademas no estan orientados a modelos ASR de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Contexto / audio | Notas |
|---|---|---|---|---|---|
| mekpro/canary_en_261205_full | 180M | Ingles | CC-BY-4.0 | No disponible | Fine-tune de Canary-180M-flash; WER norm. 4,262 % en voxpopuli-en-eval |
| nvidia/canary-180m-flash | 180M | Ingles (y otros segun version) | CC-BY-4.0 | No disponible | Modelo base; WER norm. 5,971 % en el mismo conjunto |
| Whisper small (OpenAI) | ~244M | Multilingue | MIT | Ventana de 30 s | Referencia ASR multilingue ampliamente desplegada; no comparable directamente en este benchmark |
| Whisper base (OpenAI) | ~74M | Multilingue | MIT | Ventana de 30 s | Alternativa de menor tamano; sin datos comparables en el conjunto del autor |

La comparacion directa con Whisper no puede hacerse con numeros porque el autor solo publica resultados sobre su propio conjunto de evaluacion. Frente al modelo base de NVIDIA, la mejora en WER normalizado es de aproximadamente 1,7 puntos porcentuales en el mejor checkpoint.

## Limitaciones y advertencias
- Solo soporta ingles; no se ha entrenado ni evaluado para otros idiomas.
- El rendimiento se ha medido unicamente en mekpro/voxpopuli-en-eval (625 muestras); no hay evidencia publicada sobre otros dominios, acentos o condiciones acusticas.
- El modelo converge en el primer checkpoint y el rendimiento no mejora (incluso empeora ligeramente) con el resto del entrenamiento; el checkpoint final no es el mejor en WER normalizado.
- Riesgo de alucinacion y errores en audio con ruido, solapamiento de hablantes o vocabulario especializado, comun en modelos ASR de este tamano.
- No se documentan sesgos demograficos ni linguisticos; al ser un fine-tune sobre un corpus no descrito en detalle, la composicion del dataset es opaca.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base de NVIDIA y del dataset de origen.
- Formato .nemo ligado al ecosistema NeMo; la portabilidad a otros frameworks no esta documentada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- No se especifican la duracion maxima de audio, el esquema de decodificacion ni los tipos de cuantizacion disponibles.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mekpro/canary_en_261205_full
- Modelo base: https://huggingface.co/nvidia/canary-180m-flash
- Conjunto de evaluacion: https://huggingface.co/mekpro/voxpopuli-en-eval
- Libreria NVIDIA NeMo: https://github.com/NVIDIA/NeMo
