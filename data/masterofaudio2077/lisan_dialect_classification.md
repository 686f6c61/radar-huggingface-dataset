# masterofaudio2077/Lisan_Dialect_Classification

## Resumen

Lisan (لسان) es un clasificador de audio especializado en la identificacion de dialectos arabes. Desarrollado por el usuario masterofaudio2077 y publicado en Hugging Face, el modelo distingue entre 19 dialectos regionales arabes y el arabe estandar moderno (MSA), es decir, 20 clases en total. Se construye mediante fine-tuning de las 12 capas superiores del encoder de CohereLabs/cohere-transcribe-arabic-07-2026, un modelo de transcripcion de audio en arabe.

El modelo aborda un problema concreto dentro del procesamiento del habla en arabe: la variacion dialectal extrema entre regiones (Golfo, Levante, Magreb, Egipto, Sudan, etc.) dificulta tareas posteriores como la transcripcion, el enrutamiento de llamadas o el analisis sociolinguistico. Lisan ofrece una unica cabecera de 20 clases que cubre simultaneamente todos los dialectos y el MSA, en lugar de requerir clasificadores separados por subconjunto de etiquetas.

Con 1.895.677.510 parametros (aproximadamente 1,9 mil millones) y un repositorio de 4,7 GB, el modelo se distribuye bajo licencia Apache 2.0 y esta pensado para integrarse en pipelines de `transformers` mediante `AutoModelForAudioClassification`. Su relevancia actual radica en que unifica la clasificacion dialectal arabe en un solo modelo con resultados competitivos frente a alternativas basadas en Whisper y HuBERT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de las 12 capas superiores de CohereLabs/cohere-transcribe-arabic-07-2026) con cabecera de clasificacion de audio |
| Parametros totales | 1.895.677.510 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de hasta 30 segundos por clip) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, dtype float32 recomendado en la model card) |
| Idiomas soportados | Arabe (ar), con 19 dialectos regionales y MSA |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Lisan parte del encoder de CohereLabs/cohere-transcribe-arabic-07-2026 y aplica fine-tuning sobre sus 12 capas superiores, anadiendo una cabecera de clasificacion de 20 clases. El checkpoint seleccionado se eligio por macro-F1 en validacion (checkpoint 19.500). El pipeline declarado es `audio-classification` y requiere `trust_remote_code=True` por el uso de codigo personalizado.

El entrenamiento utiliza los datasets ArabicSpeech/ADI17 y ArabicSpeech/ADI20. La model card reporta un conjunto de test balanceado de 20.000 clips (1.000 por dialecto, combinando test oficial y grabaciones de entrenamiento retenidas), ademas de los tests oficiales ADI17 (12.150 clips) y ADI20 (2.307 clips). No se detalla en la informacion disponible el numero de tokens de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un clasificador). La innovacion principal es el uso de un unico modelo de 20 vias que compite contra baselines que solo eligen entre sus propias etiquetas soportadas.

## Capacidades

- Clasificacion de dialectos arabes en 20 clases: ALG, BAH, EGY, IRA, JOR, KSA, KUW, LEB, LIB, MAU, MOR, MSA, OMA, PAL, QAT, SUD, SYR, TUN, UAE y YEM.
- Procesamiento de audio de hasta 30 segundos por clip, con remuestreo al sampling rate del extractor de caracteristicas.
- Identificacion de MSA frente a dialectos regionales.
- Salida de probabilidades sobre las 20 clases, lo que permite analisis de confianza y umbrales.
- No soporta tool calling, function calling, agentes ni generacion de texto: es exclusivamente un clasificador de audio.
- Capacidad multilingue limitada al arabe (no cubre otras lenguas).
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Enrutamiento de llamadas en centros de atencion al cliente: clasificar el dialecto del interlocutor para derivar la llamada a agentes con el perfil linguistico adecuado, usando clips de hasta 30 segundos.
- Preprocesado para transcripcion automatica: seleccionar el modelo de ASR o el lexico apropiado segun el dialecto detectado antes de transcribir, mejorando la precision en pipelines de speech-to-text.
- Analisis sociolinguistico y de mercado: cuantificar la distribucion dialectal en corpus de audio (encuestas, medios, redes) para estudios regionales.
- Moderacion y clasificacion de contenido en plataformas: etiquetar automaticamente audio en arabe por region para politicas de contenido o indexacion.
- Investigacion en dialectologia arabe: generar etiquetas a escala sobre grabaciones para entrenar o evaluar otros modelos.
- Verificacion de identidad y autenticacion por voz: como senal auxiliar de coherencia entre el perfil declarado y el dialecto detectado.
- Sistemas de recomendacion y personalizacion: adaptar contenido o interfaces segun la variante dialectal del usuario.

## Benchmarks y rendimiento

Resultados reportados en la model card:

| Test set | Clips | Accuracy | Macro-F1 | Weighted F1 | Cavg |
|---|---:|---:|---:|---:|---:|
| Balanced test | 20.000 | 89,03% | 88,90% | 88,90% | 0,0577 |
| Official ADI17 test | 12.150 | 89,64% | 89,79% | 89,72% | 0,0548 |
| Official ADI20 test | 2.307 | 69,53% | 87,10% | 80,84% | 0,0976 |

Comparativa cabeza a cabeza en el test oficial ADI17 (Lisan / baseline):

| Baseline | Clips | Accuracy | Weighted F1 | Macro-F1 | Cavg |
|---|---:|---:|---:|---:|---:|
| Elyadata/ADI-whisper-ADI20 | 12.150 | 89,68% / 92,40% | 89,74% / 94,25% | 89,81% / 94,25% | 0,0546 / 0,0391 |
| Elyadata/ADI-whisper-ADI17 | 12.150 | 89,79% / 95,39% | 89,70% / 95,39% | 89,76% / 95,33% | 0,0542 / 0,0246 |
| mesoj8/whisper-large-v3-arabic-dialect-30s | 12.150 | 89,88% / 85,42% | 89,78% / 85,15% | 89,85% / 85,19% | 0,0537 / 0,0769 |
| NAMAA-Space/nadi26-adi20-whisper-small | 12.150 | 89,63% / 88,87% | 89,72% / 89,20% | 89,78% / 89,22% | 0,0549 / 0,0591 |
| IbrahimAmin/hubert-arabic-spoken-dialect-classifier | 12.150 | 89,75% / 91,41% | 89,70% / 91,51% | 89,76% / 91,50% | 0,0544 / 0,0456 |

Resultados publicados de referencia (recetas propias, no directamente comparables):

| Modelo | Test set | Metrica | Score reportado |
|---|---|---|---:|
| Whisper-large | ADI17 | Weighted F1 | 95,7% |
| Whisper-large | ADI20 | Weighted F1 | 94,8% |
| Ara-BEST-RQ | ADI20 | Accuracy | 96,0% |

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 7,6 GB solo para pesos (1,9 B parametros x 4 bytes), mas overhead de activaciones y extractor.
- En float16/bfloat16: alrededor de 3,8 GB de VRAM para pesos.
- GPU recomendadas: A100, H100, L40S para despliegue por lotes; RTX 4090, RTX 3090, RTX 4080 y RTX 4070 Ti para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en float16 y 12 GB o mas en float32; modelos con 6 GB pueden requerir cuantizacion (no documentada oficialmente).
- Opciones de despliegue: `transformers` (requiere `transformers==5.26.0`, PyTorch, SciPy y SoundFile), con `trust_remote_code=True`. No se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | Contexto de audio | ADI17 (Weighted F1) | Licencia |
|---|---|---:|---|---:|---|
| Lisan (este modelo) | 1,9 B | 20 (19 dialectos + MSA) | 30 s | 89,72% | Apache 2.0 |
| Elyadata/ADI-whisper-ADI17 | No disponible | 17 | No disponible | 95,39% | No disponible |
| mesoj8/whisper-large-v3-arabic-dialect-30s | No disponible | No disponible | 30 s | 85,15% | No disponible |
| NAMAA-Space/nadi26-adi20-whisper-small | No disponible | 20 | No disponible | 89,20% | No disponible |
| IbrahimAmin/hubert-arabic-spoken-dialect-classifier | No disponible | 18 | No disponible | 91,51% | No disponible |

Lisan destaca por cubrir las 20 clases en un unico modelo con licencia Apache 2.0, aunque en ADI17 su Weighted F1 es inferior al de Elyadata/ADI-whisper-ADI17 y al HuBERT de IbrahimAmin en la comparativa cabeza a cabeza.

## Limitaciones y advertencias

- Rendimiento notablemente inferior en el test oficial ADI20 (accuracy 69,53%), especialmente en TUN (F1 76,81%) y MSA (F1 88,41%), frente a los resultados del test balanceado.
- El conjunto balanceado incluye grabaciones de entrenamiento retenidas, lo que puede inflar las metricas respecto a datos completamente nuevos.
- Riesgo de confusion entre dialectos geograficamente proximos (por ejemplo, QAT con F1 81,23% y KUW con 84,08% en el test balanceado).
- Sesgos potenciales derivados de la distribucion de los datasets ADI17 y ADI20, que no representan necesariamente todos los registros y variantes de cada dialecto.
- Limitado exclusivamente al arabe; no cubre otras lenguas ni tareas generativas.
- Requiere `transformers==5.26.0` y `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor.
- El identificador del modelo en el ejemplo de uso (`masterofaudio2077/adi20-dialect-cls`) no coincide con el ID del repositorio (`masterofaudio2077/Lisan_Dialect_Classification`), lo que puede provocar errores de carga.
- No se documentan cuantizaciones oficiales ni soporte para motores de inferencia de alto rendimiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento (ADI17, ADI20) por si imponen restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masterofaudio2077/Lisan_Dialect_Classification
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-arabic-07-2026
- Dataset ADI17: https://huggingface.co/datasets/ArabicSpeech/ADI17
- Dataset ADI20: https://huggingface.co/datasets/ArabicSpeech/ADI20
- Paper ADI-20: https://arxiv.org/abs/2511.10070
- Paper Ara-BEST-RQ: https://arxiv.org/abs/2603.21900
- Baseline Elyadata/ADI-whisper-ADI20: https://huggingface.co/Elyadata/ADI-whisper-ADI20
- Baseline Elyadata/ADI-whisper-ADI17: https://huggingface.co/Elyadata/ADI-whisper-ADI17
- Baseline mesoj8/whisper-large-v3-arabic-dialect-30s: https://huggingface.co/mesoj8/whisper-large-v3-arabic-dialect-30s
- Baseline NAMAA-Space/nadi26-adi20-whisper-small: https://huggingface.co/NAMAA-Space/nadi26-adi20-whisper-small
- Baseline IbrahimAmin/hubert-arabic-spoken-dialect-classifier: https://huggingface.co/IbrahimAmin/hubert-arabic-spoken-dialect-classifier
