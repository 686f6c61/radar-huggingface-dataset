# masterofaudio2077/Lisan_v2_Dialect_Classification

## Resumen

Lisan v2 (لسان) es un modelo de clasificación de dialectos árabes a partir de audio, desarrollado por el usuario masterofaudio2077. Se trata de un fine-tuning del codificador del modelo CohereLabs/cohere-transcribe-2.0-nano, adaptado para la tarea de identificación de dialecto (audio-classification) sobre 19 dialectos regionales árabes más el árabe estándar moderno (MSA), lo que suma 20 etiquetas de salida.

El modelo aborda el problema de la identificación automática de dialecto en habla árabe, una tarea relevante para sistemas de transcripción, enrutamiento lingüístico y análisis sociolingüístico, dado que el árabe presenta una variación dialectal muy marcada que degrada el rendimiento de los sistemas ASR genéricos. Se apoya en los conjuntos de datos ADI17 y ADI20 (ArabicSpeech) y reporta resultados de macro-F1 en torno al 92-93 % en sus pruebas balanceadas.

La relevancia actual del modelo reside en su enfoque de clasificación de 20 vías con métricas publicadas (exactitud, macro-F1, weighted F1 y Cavg según pesos NIST LRE) y comparaciones cara a cara con alternativas basadas en Whisper y HuBERT. El checkpoint seleccionado fue el paso 26.500 según macro-F1 de validación. El repositorio ocupa 1,4 GB y se distribuye con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (codificador de CohereLabs/cohere-transcribe-2.0-nano, fine-tuning para clasificación) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | árabe (ar), con 19 dialectos regionales más MSA |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere custom_code) |

## Arquitectura y entrenamiento

El modelo parte del codificador de CohereLabs/cohere-transcribe-2.0-nano y se fine-tunea como clasificador de audio con 20 salidas (19 dialectos más MSA). La model card no detalla el número de tokens de audio de entrenamiento ni la composición exacta del dataset, aunque sí indica que se emplearon los corpus ArabicSpeech/ADI17 y ArabicSpeech/ADI20. El checkpoint final se seleccionó por macro-F1 de validación en el paso 26.500.

Entre los detalles técnicos documentados figuran el uso de decisiones duras de dialecto para el cálculo de Cavg con los pesos de coste promedio de NIST LRE, y una evaluación que mantiene las 20 salidas en todos los benchmarks promediando macro-F1 y Cavg sobre los dialectos presentes en las referencias. No se documentan innovaciones como decodificación especulativa ni atención lineal; el modelo es un clasificador de audio estándar derivado de un encoder preentrenado.

## Capacidades

- Clasificación de dialecto árabe a partir de audio en 20 categorías: ALG, BAH, EGY, IRA, JOR, KSA, KUW, LEB, LIB, MAU, MOR, MSA, OMA, PAL, QAT, SUD, SYR, TUN, UAE y YEM.
- Identificación de árabe estándar moderno (MSA) frente a variedades regionales.
- Salida de 20 etiquetas por clip, lo que permite análisis de distribución de probabilidad entre dialectos.
- Procesamiento de audio de entrada mediante el pipeline de audio-classification de transformers.
- Soporte multilingüe limitado al árabe y sus variedades dialectales.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio generativo; es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de ASR por dialecto: clasificar el audio entrante antes de pasarlo a un modelo de reconocimiento de habla específico del dialecto, mejorando la precisión de transcripción en sistemas que atienden múltiples variedades árabes.
- Análisis sociolingüístico de corpus: etiquetar automáticamente grabaciones por dialecto para estudios de variación lingüística, con métricas de F1 por dialecto ya publicadas que permiten estimar el sesgo por clase.
- Moderación y análisis de contenido en plataformas: identificar la variedad dialectal de audio subido por usuarios para aplicar políticas o modelos de comprensión adaptados a cada región.
- Investigación en identificación de idioma/dialecto (LID): servir como baseline reproducible con métricas Cavg compatibles con el protocolo NIST LRE en experimentos académicos.
- Preprocesado en pipelines de subtitulado: segmentar y etiquetar audio por dialecto antes de la traducción o el subtitulado, de modo que se seleccione el modelo de traducción adecuado.
- Control de calidad de datasets de voz: detectar discrepancias entre la etiqueta declarada y el dialecto real de una grabación para limpiar corpus de entrenamiento.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Test | Clips | Accuracy | Macro-F1 | Weighted F1 | Cavg |
|---|---:|---:|---:|---:|---:|
| Balanced test | 20.000 | 92,22 % | 92,02 % | 92,02 % | 0,0409 |
| Official ADI17 test | 12.150 | 91,56 % | 91,34 % | 91,36 % | 0,0451 |
| Official ADI20 test | 2.307 | 89,55 % | 93,06 % | 93,85 % | 0,0553 |

Comparativa en el test oficial ADI17 (macro-F1):

| Puesto | Modelo | Clips | Salidas | Accuracy | Macro-F1 | Cavg |
|---:|---|---:|---:|---:|---:|---:|
| 1 | Elyadata/ADI-whisper-ADI17 | 12.150 | 17 | 95,39 % | 95,33 % | 0,0246 |
| 2 | Elyadata/ADI-whisper-ADI20 | 12.150 | 20 | 92,40 % | 94,25 % | 0,0391 |
| 3 | IbrahimAmin/hubert-arabic-spoken-dialect-classifier | 12.150 | 18 | 91,41 % | 91,50 % | 0,0456 |
| 4 | Lisan v2 | 12.150 | 20 | 91,56 % | 91,34 % | 0,0451 |
| 5 | Lisan v1 | 12.150 | 20 | 89,64 % | 89,79 % | 0,0548 |

Comparativa en el test oficial ADI20 (macro-F1):

| Puesto | Modelo | Clips | Salidas | Accuracy | Macro-F1 | Cavg |
|---:|---|---:|---:|---:|---:|---:|
| 1 | Lisan v2 | 2.307 | 20 | 89,55 % | 93,06 % | 0,0553 |
| 2 | Elyadata/ADI-whisper-ADI20 | 2.307 | 20 | 91,72 % | 90,32 % | 0,0647 |
| 3 | Lisan v1 | 2.307 | 20 | 69,53 % | 87,10 % | 0,0976 |
| 4 | NAMAA-Space/nadi26-adi20-whisper-small | 2.307 | 20 | 74,30 % | 79,38 % | 0,1404 |

F1 por dialecto destacado (balanced test): BAH 96,49 %, MAU 95,96 %, MOR 95,85 %, SUD 95,61 %, YEM 95,21 %, frente a los más bajos JOR 72,29 %, EGY 88,47 % y QAT 88,61 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 1,4 GB, lo que sugiere que el modelo completo cabe en GPU de consumo, pero el autor no publica mediciones.
- GPU recomendadas: no disponible. Por el tamaño del artefacto, una GPU de consumo con al menos 4-8 GB de VRAM sería suficiente en la práctica, aunque no hay confirmación del autor.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repo, sin datos oficiales.
- Opciones de despliegue: transformers (requiere `trust_remote_code` por el tag custom_code); no se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un clasificador de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Salidas | Macro-F1 ADI17 | Macro-F1 ADI20 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Lisan v2 | cohere-transcribe-2.0-nano | 20 | 91,34 % | 93,06 % | Apache 2.0 | Hugging Face |
| Elyadata/ADI-whisper-ADI17 | Whisper | 17 | 95,33 % | — | no disponible | Hugging Face |
| Elyadata/ADI-whisper-ADI20 | Whisper | 20 | 94,25 % | 90,32 % | no disponible | Hugging Face |
| NAMAA-Space/nadi26-adi20-whisper-small | Whisper small | 20 | 89,22 % | 79,38 % | no disponible | Hugging Face |
| IbrahimAmin/hubert-arabic-spoken-dialect-classifier | HuBERT | 18 | 91,50 % | — | no disponible | Hugging Face |

## Limitaciones y advertencias

- Rendimiento desigual por dialecto: JOR cae a 72,29 % de F1 en el balanced test y 65,56 % en ADI17, muy por debajo de la media; EGY y QAT también quedan rezagados.
- El test oficial ADI20 solo contiene BAH, MSA y TUN, por lo que las métricas de ese conjunto no cubren los 20 dialectos y no deben interpretarse como rendimiento global.
- Los resultados provienen del propio autor y de su ejecución de entrenamiento; no hay validación independiente publicada.
- Riesgo de confusión entre dialectos próximos geográficamente y entre MSA y variedades formales; la matriz de confusión está disponible pero no se ha auditado externamente.
- Es un clasificador cerrado a 20 etiquetas: no detecta dialectos fuera de esa lista ni idiomas distintos del árabe.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base (cohere-transcribe-2.0-nano) debe verificarse por separado para confirmar compatibilidad.
- Requiere `trust_remote_code` por el uso de código personalizado, lo que implica revisar el código antes de desplegar en producción.
- Sin datos publicados sobre latencia, cuantización ni robustez ante ruido, canales telefónicos o audio de baja calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masterofaudio2077/Lisan_v2_Dialect_Classification
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Lisan v1: https://huggingface.co/masterofaudio2077/Lisan_Dialect_Classification
- Baseline Elyadata ADI-whisper-ADI17: https://huggingface.co/Elyadata/ADI-whisper-ADI17
- Baseline Elyadata ADI-whisper-ADI20: https://huggingface.co/Elyadata/ADI-whisper-ADI20
- Baseline HuBERT: https://huggingface.co/IbrahimAmin/hubert-arabic-spoken-dialect-classifier
- Baseline NAMAA-Space: https://huggingface.co/NAMAA-Space/nadi26-adi20-whisper-small
- Dataset ADI17: https://huggingface.co/datasets/ArabicSpeech/ADI17
- Dataset ADI20: https://huggingface.co/datasets/ArabicSpeech/ADI20
- Paper referenciado (arxiv:2511.10070): https://arxiv.org/abs/2511.10070
- Paper referenciado (arxiv:2603.21900): https://arxiv.org/abs/2603.21900
