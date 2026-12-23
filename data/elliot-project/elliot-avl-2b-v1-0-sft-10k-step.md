# elliot-project/elliot-avl-2b-v1.0-sft-10k-step

## Resumen

ElliotAVL 2B (`elliot-avl-2b-v1.0-sft-10k-step`) es un modelo multimodal any-to-any desarrollado por elliot-project que extiende el checkpoint vision-language `elliot-vl-2b-v1.2-sft-25k-step` (Qwen3.5-2B + SigLIP2-SO400M) con un front-end de audio de doble torre compuesto por CLAP2 y Parakeet. El modelo acepta audio, imagen, vídeo y texto como entrada y produce texto como salida, cubriendo comprensión de audio general, análisis musical, clasificación de escenas acústicas y reconocimiento de voz en 29 idiomas europeos.

La innovación principal es la fusión temporal alineada de dos encoders de audio especializados: CLAP2 (`laion/clap2-large-audioxl-s1B`, 166,5M parámetros, 32 kHz) para sonido ambiental y música, y Parakeet-TDT-0.6B-v3 (`nvidia/parakeet-tdt-0.6b-v3`, 689M parámetros, 16 kHz) para resolución fonética del habla. Ambos se proyectan mediante un `DualAudioProjector` de 18,9M parámetros sobre una rejilla temporal determinista de 12,5 Hz (80 ms por frame). El backbone de lenguaje y visión permanece 100% congelado durante el entrenamiento de audio, lo que garantiza ausencia de regresión en capacidades de imagen, vídeo y texto.

El modelo acumula 10.320 pasos de entrenamiento (28,58B tokens empaquetados de audio-texto) sobre 535,1M de ítems de audio, música, sonido ambiental y habla europea decontaminados. Se distribuye con licencia Apache 2.0 y un total de 3,18B parámetros cargados (2,31B del backbone congelado más 0,87B de la rama de audio entrenable).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal any-to-any: Qwen3.5-2B (LLM) + SigLIP2-SO400M NaViT (visión) + CLAPNaFlex-v3-L (audio general/música) + Parakeet-TDT-0.6B-v3 FastConformer (habla) + DualAudioProjector |
| Parametros totales | 3,18B cargados (2,31B backbone visión-lenguaje congelado + 0,87B rama de audio entrenable) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el LLM; clips de audio entrenados hasta 120 s (1.500 tokens de audio a 12,5 Hz) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 29 idiomas europeos: bg, bs, cs, da, de, el, en, es, et, fi, fr, ga, hr, hu, it, lt, lv, mt, nb, nl, pl, pt, ro, ru, sk, sl, sr, sv, uk |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, código personalizado) |

## Arquitectura y entrenamiento

El modelo combina cuatro componentes principales. El backbone visión-lenguaje es `elliot-vl-2b-v1.2-sft-25k-step`, formado por Qwen3.5-2B y SigLIP2-SO400M NaViT, que permanece congelado y bit a bit idéntico durante todo el entrenamiento de audio. La rama de audio añade dos torres: CLAPNaFlex-v3-L (24 capas, 1.024 dimensiones, 166,5M parámetros, BF16), que opera a 32 kHz mono con espectrogramas log-Mel de 128 bins y patchifica columnas de 160 ms en 8 parches de 16×16; y Parakeet-TDT-0.6B-v3 FastConformer (24 capas de atención global, 1.024 dimensiones, 689M parámetros, FP32 estricto), que remuestrea a 16 kHz y aplica tres convoluciones de submuestreo con stride 2 para obtener un paso de salida de 80 ms.

La fusión se realiza sobre una rejilla temporal compartida de 12,5 Hz (80 ms por frame). Cada columna de 160 ms de CLAP2 se divide en dos slots consecutivos de 4.096 dimensiones (mitad inferior y superior del espectro Mel) que se alinean exactamente con los frames pares e impares de Parakeet. El `DualAudioProjector` (18,9M parámetros, inicialización a cero) aplica LayerNorm sin parámetros y un MLP GELU de dos capas por torre, sumando ambas representaciones en un espacio de 2.048 dimensiones del LLM. Parakeet se mantiene en FP32 estricto (la conversión a BF16 degradaba la similitud coseno de frames a 0,914) y sus 24 capas BatchNorm1d quedan bloqueadas en modo `eval()` con estadísticas preentrenadas durante el entrenamiento.

El entrenamiento acumula 10.320 pasos (570 en Stage 1 y 9.750 en Stage 2a/2b) sobre 28,58B tokens empaquetados de audio-texto, con 535,1M de ítems de audio, música, sonido ambiental y habla europea de 29 idiomas. No se especifican en la información disponible detalles sobre RLHF, DPO ni composición exacta del dataset.

## Capacidades

- Generación de texto a partir de entradas multimodales (audio, imagen, vídeo y texto).
- Comprensión de audio general: sonidos ambientales, escenas acústicas y música.
- Reconocimiento de voz en 29 idiomas europeos con resolución fonética de 80 ms.
- Comprensión de imagen y vídeo heredada del backbone SigLIP2 + Qwen3.5-2B congelado.
- Análisis musical (timbre, estructura, contenido musical).
- Clasificación de escenas acústicas.
- Procesamiento any-to-any con salida exclusivamente textual.
- Capacidad multilingüe limitada a los 29 idiomas europeos listados.
- No se especifica en la información disponible soporte de tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Transcripción y comprensión de reuniones multilingües: el modelo puede procesar clips de hasta 120 s con 1.500 tokens de audio a 12,5 Hz, cubriendo 29 idiomas europeos con resolución fonética de 80 ms gracias a la torre Parakeet.
- Análisis de contenido audiovisual para plataformas de medios: combinando la torre CLAP2 (música y sonido ambiental) con la torre Parakeet (habla), el modelo puede describir escenas acústicas completas de vídeo, detectar música de fondo y transcribir diálogos en una sola pasada.
- Moderación de contenido en audio: clasificación de escenas acústicas y detección de sonidos ambientales en llamadas o grabaciones, aprovechando la cobertura de 29 idiomas europeos para mercados regulados de la UE.
- Accesibilidad y subtitulado automático: generación de descripciones textuales de contenido audiovisual para personas con discapacidad auditiva, integrando transcripción de habla y etiquetado de sonidos ambientales.
- Asistentes de voz con contexto visual: un asistente que recibe una imagen y una consulta hablada puede responder combinando la rama de visión congelada (SigLIP2) y la rama de audio (Parakeet + CLAP2) sin regresión en ninguna modalidad.
- Análisis de calidad de audio en producción: evaluación de grabaciones musicales o podcasts mediante la torre CLAP2, identificando timbre, estructura y contenido musical junto con la transcripción del habla.
- Investigación en modelos omni: el diseño de fusión temporal alineada a 12,5 Hz con backbone congelado sirve como referencia reproducible para experimentos de extensión modal sin regresión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 7,4 GB en disco, lo que corresponde a pesos en BF16/FP32 de los 3,18B parámetros cargados.
- VRAM estimada para inferencia en BF16: aproximadamente 6-7 GB para los pesos más overhead de activaciones; no se dispone de cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs consumer de gama alta (RTX 4090, 24 GB) y en GPUs de datacenter (A100, H100).
- No se especifican opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) en la información disponible; el modelo usa la librería transformers con código personalizado.
- Latencia y throughput: no disponibles.
- Nota: Parakeet requiere FP32 estricto, lo que incrementa el uso de memoria de esa torre respecto a un despliegue puramente BF16.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, el modelo se apoya en componentes conocidos del ecosistema: Qwen3.5-2B como LLM, SigLIP2-SO400M como encoder visual, CLAP2 (LAION-Audio-XL) como encoder de audio general y Parakeet-TDT-0.6B-v3 como encoder de habla. No se han encontrado comparativas publicadas con otros modelos any-to-any de tamaño similar en la información disponible.

## Limitaciones y advertencias

- La cobertura de idiomas se limita a 29 idiomas europeos; no se garantiza rendimiento fuera de ese conjunto.
- El backbone visión-lenguaje está congelado, por lo que las capacidades de imagen, vídeo y texto son exactamente las del checkpoint base `elliot-vl-2b-v1.2-sft-25k-step`, sin mejoras derivadas del entrenamiento de audio.
- Los clips de audio se entrenaron hasta 120 s (1.500 tokens); no se especifica el comportamiento más allá de esa duración.
- Parakeet debe ejecutarse en FP32 estricto; forzar BF16 degrada la representación fonética (similitud coseno de frames de 0,914 según la model card).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria publicada.
- No hay benchmarks publicados que permitan verificar el rendimiento real en tareas de audio, visión o texto.
- Riesgo de alucinación inherente a modelos generativos; no se documentan evaluaciones de fidelidad.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base (Qwen3.5-2B, SigLIP2, CLAP2, Parakeet) tienen sus propias licencias que deben verificarse por separado.
- El modelo requiere código personalizado (`custom_code`) en transformers, lo que puede complicar el despliegue en entornos estándar.

## Enlaces

- Hugging Face: https://huggingface.co/elliot-project/elliot-avl-2b-v1.0-sft-10k-step
- Modelo base visión-lenguaje: https://huggingface.co/elliot-mllm/elliot-vl-2b-v1.2-sft-25k-step
- Encoder de audio general: https://huggingface.co/laion/clap2-large-audioxl-s1B
- Encoder de habla: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web realizada.
