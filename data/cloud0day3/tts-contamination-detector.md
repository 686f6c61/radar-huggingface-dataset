# cloud0day3/tts-contamination-detector

## Resumen

tts-contamination-detector es un clasificador binario de audio disenado especificamente para detectar locucion sintetica (generada por sistemas TTS) dentro de corpus de voz extraidos de la web. Lo desarrolla el autor identificado como cloud0day3 y se publica bajo licencia Apache 2.0. El problema que aborda es la contaminacion de datasets de entrenamiento: los corpus de habla raspados de YouTube y plataformas similares contienen una fraccion creciente de audio narrado por TTS (explicadores, listas, lectura de articulos, promociones), y entrenar un modelo TTS sobre ese material hace que aprenda los artefactos y la voz de otro sistema. El modelo puntua clips para decidir, a nivel de video o de voz, si deben descartarse.

Tecnicamente no es un transformer entrenado de cero, sino una cabeza logistica lineal sobre caracteristicas congeladas de HuBERT-Large. El encoder es facebook/hubert-large-ll60k (revision ff022d09) y la cabeza pesa 197 kB, con 49.153 parametros declarados en el safetensors. La innovacion no esta en la arquitectura sino en el protocolo de decision: agrega las probabilidades de varios clips de un mismo video ponderando por duracion, con un umbral de 0,32 y un minimo de 3 clips puntuados.

Es relevante ahora porque cuantifica un fenomeno poco medido: segun el autor, el 20,05% de las 21.206 horas puntuadas de Emilia-YODAS English quedan marcadas, y una comprobacion de escucha a ciegas etiqueto como TTS los 25 clips que el oyente pudo juzgar. Para cualquiera que construya corpus de voz a partir de fuentes web, ofrece un filtro reproducible con un script autonomo (`detector.py`) que replica bit a bit el pipeline original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT-Large congelado (encoder) + regresion logistica lineal sobre caracteristicas pooled |
| Parametros totales | 49.153 (cabeza); el encoder HuBERT-Large es congelado y se descarga aparte |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 10 s por clip (recorte central) |
| Tipos de cuantizacion | no disponible (pesos de cabeza en safetensors, float16/float32) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (cabeza); requiere transformers para el encoder HuBERT |

## Arquitectura y entrenamiento

El pipeline tiene tres etapas. El front end convierte a mono promediando canales, recorta silencios iniciales y finales por debajo de 40 dB respecto al frame mas fuerte (conservando 0,1 s antes y 0,2 s despues del habla), se queda con los 10 s centrales y remuestrea a 16 kHz con `scipy.signal.resample_poly` y un FIR Kaiser. El encoder es HuBERT-Large en float32 (TF32 en CUDA) con normalizacion por enunciado y mascara de atencion; se extraen los estados ocultos 1, 3, 6, 9, 12, 15, 18 y 24, y por capa se calcula la media y la desviacion tipica de frames, lo que produce 16.384 numeros por clip. La cabeza aplica `logit = clip(w · x + b, −12, 12)` sobre esas caracteristicas, con media y escala plegadas (0 y 1) sobre las caracteristicas crudas.

El entrenamiento uso exclusivamente audio con licencia permisiva, con una fila de linaje por clip (254.685 filas en total). Las fuentes citadas son espnet/yodas2, MLCommons/peoples_speech, mythicinfinity/libritts_r y VCTK 0.92 (Edinburgh DataShare). El autor declara explicitamente que no se uso audio de proveedores comerciales (ElevenLabs, Google, OpenAI ni otras APIs) ni grabaciones privadas. No se mencionan fases de RLHF ni DPO, lo cual es coherente con un clasificador supervisado. La innovacion practica es la decision agregada por video: media ponderada por duracion (con duraciones con suelo de 0,1 s) sobre al menos 3 clips, en lugar de veredictos por clip.

## Capacidades

- Clasificacion binaria de audio como sintetico o real, con salida de logit por clip y probabilidad calibrada.
- Decision agregada a nivel de video o de voz combinando varios clips con ponderacion por duracion.
- Deteccion de locucion TTS en corpus de habla en ingles extraidos de la web.
- Integracion en pipelines de curacion de datasets: el script `detector.py` es autonomo y solo depende de numpy, scipy, soundfile, torch y transformers.
- Reproducibilidad verificada: `equivalence.json` documenta coincidencia bit a bit con el pipeline original en 334 clips de 24 videos completos (front end, caracteristicas pooled y logits).
- Manejo robusto de clips invalidos: devuelve NaN si un clip no se puede leer o dura menos de 0,25 s.
- No soporta tool calling, agentes, vision, audio de entrada distinto de voz ni razonamiento multi-paso; es un clasificador, no un modelo generativo.

## Casos de uso

- Curacion de corpus TTS a escala web: puntuar todos los clips de un video de YouTube y descartar el video completo si la media ponderada supera 0,32, evitando que el modelo entrenado aprenda la voz de otro sistema.
- Auditoria de datasets existentes: reejecutar el filtro sobre un corpus ya descargado (por ejemplo Emilia-YODAS) para medir que fraccion de horas es sintetica antes de reentrenar.
- Construccion de conjuntos de voz "limpios" para clonacion o TTS: filtrar por voz y no solo por video, de modo que se conserven solo hablantes con material genuino.
- Control de calidad en pipelines de datos de habla: insertar el detector como etapa previa al alineamiento forzado o al etiquetado, reduciendo falsos positivos en transcripcion automatica.
- Investigacion sobre contaminacion de datos: el modelo y el calculo de horas puntuadas son reproducibles, lo que permite replicar el hallazgo del 20,05% en otros subconjuntos de Emilia u otros corpus.
- Filtrado previo en la creacion de datasets de evaluacion: descartar clips sinteticos que sesgarian benchmarks de ASR o de calidad de voz.
- Verificacion de procedencia en lotes de audio narrado: marcar explicadores o listas generadas por TTS antes de incorporarlas a un catalogo de contenido.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son los del model-index. No se han publicado otros resultados de benchmarks en la informacion disponible.

| Metrica | Dataset | Valor |
|---|---|---|
| Porcentaje de horas puntuadas marcadas a umbral 0,32 | Emilia-YODAS English (21.206 horas puntuadas) | 20,05% |
| Comprobacion de escucha a ciegas (clips juzgables marcados como TTS) | Emilia-YODAS English | 25 de 25 (intervalo 95%: 86,7–100%) |
| Equivalencia con el pipeline (diferencia maxima en logits) | 334 clips de 24 videos | 0,018 logits (media 0,0011) |

## Requisitos de hardware

- VRAM estimada: la cabeza es trivial (197 kB); el coste real es el encoder HuBERT-Large, aproximadamente 1,2 GB en float32, mas activaciones segun el tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para lotes pequenos; A100 o H100 para procesar corpus grandes con alto throughput.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares; tambien funciona en CPU, con un desplazamiento de logits de aproximadamente 0,01.
- Opciones de despliegue: el script `detector.py` con PyTorch y transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada. El procesamiento es por lotes de clips de 10 s y el encoder puede ejecutarse en TF32 en CUDA.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables de deteccion de contaminacion TTS en corpus de voz. Como referencia estructural, el encoder base es facebook/hubert-large-ll60k, pero es un modelo de representacion de habla, no un detector.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| tts-contamination-detector | 49.153 (cabeza) + HuBERT-Large congelado | ventana de 10 s por clip | Deteccion de voz sintetica a nivel de video | apache-2.0 |
| facebook/hubert-large-ll60k | no disponible | no aplica | Representacion de habla auto-supervisada | no disponible |
| Alternativas de deteccion de deepfake/TTS | no disponible | no disponible | Deteccion por clip | no disponible |

## Limitaciones y advertencias

- No es un detector de deepfake, fraude ni forense: no fue construido ni probado para veredictos por clip individual, audio adversarial ni para decidir si la grabacion de una persona concreta es genuina.
- La decision debe tomarse por video o por voz agregando varios clips; un unico clip con probabilidad alta no constituye una conclusion valida.
- Solo soporta ingles; su comportamiento en otros idiomas no esta documentado.
- El umbral por defecto (0,32) y el minimo de 3 clips son constantes del pipeline; cambiarlos altera la tasa de marcado y no hay curvas ROC publicadas.
- Riesgo de falsos positivos en voces sintetizadas de forma muy natural o en audio con procesamiento agresivo; el autor no reporta tasas de error por clase.
- No se uso audio de proveedores comerciales en el entrenamiento, lo que puede limitar la deteccion de voces de esos sistemas concretos.
- Dependencia estricta del remuestreador: usar torchaudio o soxr en lugar de `scipy.signal.resample_poly` con el FIR Kaiser del pipeline hace que las caracteristicas no coincidan.
- En CPU los logits se desplazan aproximadamente 0,01; en CUDA con TF32 la variacion por composicion de lote y tipo de GPU llega a 0,018 logits.
- La licencia Apache 2.0 permite uso comercial, pero el encoder base HuBERT-Large tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cloud0day3/tts-contamination-detector
- Paper Spero-1, seccion 4.2: https://arxiv.org/abs/2612.08475
- Reproduccion del calculo de horas puntuadas: https://huggingface.co/datasets/cloud0day3/emilia-yodas-tts-contamination#reproduce
- BibTeX del paper: https://spero.audio/research/spero-1/citation.bib
- Modelo base HuBERT-Large: https://huggingface.co/facebook/hubert-large-ll60k
- Dataset Emilia: https://huggingface.co/datasets/amphion/Emilia-Dataset
- Dataset espnet/yodas2: https://huggingface.co/datasets/espnet/yodas2
- Dataset MLCommons/peoples_speech: https://huggingface.co/datasets/MLCommons/peoples_speech
- Dataset mythicinfinity/libritts_r: https://huggingface.co/datasets/mythicinfinity/libritts_r
