# batteryphil/VAULT-PRIMAL-Tiny-Voca-4.5M

## Resumen

VAULT-PRIMAL-Tiny-Voca-4.5M es una versión cuantizada del modelo de síntesis de voz neural n4ze3m/tiny-voca, publicada por el usuario batteryphil en Hugging Face. Se trata de un TTS en inglés a 24 kHz cuyo checkpoint original en FP32 ocupa 18,15 MB y que, tras aplicar las técnicas de compresión del autor (denominadas VAULT y PRIMAL), queda reducido a 2,64 MB en 4 bits o a 1,38 MB en 2 bits, manteniendo según la model card un WER del 3,95 % idéntico al del modelo original.

El modelo base tiny-voca es una arquitectura de micro-transformer con encoder/decoder RoPE, predictores de duración y prosodia, y predictores cepstrales armónicos/de ruido. La contribución del autor no es entrenar un modelo nuevo, sino cuantizar las capas Linear, Conv1d y ConvTranspose1d con codebooks no uniformes (LUT Prime-Harmonic de 16 entradas para 4 bits) y un proceso de corrección discreta llamado PRIMAL que revierte bits individuales para reducir el error de reconstrucción.

Su relevancia práctica es la extrema compacidad: permite ejecutar un TTS neuronal completo en CPU, Apple Silicon o GPUs de consumo sin kernels personalizados, con velocidades declaradas de hasta 113,9x tiempo real. La licencia es propietaria y restrictiva (bartsch-personal-free-5pct-commercial), lo que limita seriamente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Micro-transformer con encoder/decoder RoPE, predictores de duracion/prosodia y cepstrales armonicos/ruido (modelo base tiny-voca) |
| Parametros totales | 4,5M (segun el nombre del modelo); 98,6 % de las capas elegibles cuantizadas |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit Prime-Harmonic LUT (4,50 bpw, V3_P4_0) y 2-bit con PRIMAL (2,44 bpw efectivos, V3_Q2_0) |
| Idiomas soportados | ingles (en) |
| Licencia | bartsch-personal-free-5pct-commercial (propietaria, uso comercial limitado al 5 %) |
| Formato de pesos | safetensors (bit-packed, sin pickle) |
| Frecuencia de muestreo | 24 kHz |
| Voces disponibles | F2 (femenina) y M2 (masculina) |
| Tamano del checkpoint 4-bit | 2,64 MB |
| Tamano del checkpoint 2-bit | 1,38 MB |
| Modelo base | n4ze3m/tiny-voca (FP32, 18,15 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de n4ze3m/tiny-voca: un micro-transformer con encoder y decoder basados en RoPE, complementado con predictores de duración y prosodia y con predictores cepstrales para componentes armónicas y de ruido. La model card no detalla el dataset de entrenamiento original ni si hubo fases de RLHF o DPO; esa información corresponde al modelo base y no se reproduce en esta ficha.

La innovación técnica de esta versión es el pipeline de cuantización post-entrenamiento. Se cuantizan todas las capas nn.Linear, nn.Conv1d y nn.ConvTranspose1d (98,6 % del total), manteniendo en FP16 las cabezas escalares y cepstrales de salida con menos de 4.096 parámetros. La variante 4-bit usa un codebook no uniforme de 16 entradas con escala de signo (valores de -127 a 101) y refinamiento de escala Lloyd-Max por bloques de 32. La variante 2-bit aplica además PRIMAL, un procedimiento de "shadowless" que realiza 706 flips enteros discretos para acercar la salida a la del FP32. No se emplean kernels CUDA personalizados ni archivos pickle.

## Capacidades

- Sintesis de voz neuronal en ingles a 24 kHz con dos voces predefinidas (F2 femenina y M2 masculina).
- Control de velocidad de habla mediante el parametro `speed` en la API.
- Inferencia en CPU, NVIDIA CUDA, AMD ROCm y Apple Silicon (mps) sin compilacion de kernels.
- Carga directa desde Hugging Face sin descargar el checkpoint FP32 original.
- API Python de cuatro lineas y CLI de un solo comando (`infer.py`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking ni de vision ni audio de entrada.

## Casos de uso

- Sintesis de voz en dispositivos embebidos y microcontroladores con Linux: el checkpoint de 1,38 MB cabe en memoria flash reducida y se ejecuta en CPU, lo que permite interfaces de voz offline en hardware de bajo coste.
- Lectura de notificaciones y accesibilidad en aplicaciones de escritorio: el modelo se integra como dependencia Python ligera (2,64 MB) para leer texto en voz alta sin conexion a red ni servicios externos.
- Prototipado rapido de asistentes de voz: la API de cuatro lineas permite generar audios de prueba en segundos durante el desarrollo de un producto conversacional.
- Generacion de audiolibros o podcasts de bajo volumen en ingles: el rendimiento de 113,9x tiempo real en la variante 4-bit permite procesar lotes de texto en minutos.
- Kioscos y sistemas de anuncio en comercio: la licencia permite uso comercial limitado al 5 %, suficiente para pilotos o despliegues pequenos con voz sintetica en ingles.
- Investigacion en cuantizacion extrema: sirve como referencia reproducible para comparar tecnicas de PTQ (Q4_0 uniforme frente a LUT no uniforme y correccion PRIMAL) con metricas objetivas de WER, CER y distorsion Log-Mel.
- Pruebas de regresion en pipelines de TTS: al ser determinista y muy ligero, puede usarse como caso de prueba en CI para validar que un wrapper de inferencia no rompe la salida de audio.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 12 prompts de voz retenidos (177 palabras, sin solapamiento con las 24 frases de calibracion), con ASR de ida y vuelta mediante openai/whisper-small.en y distorsion Log-Mel de 80 bandas alineada con DTW:

| Variante | Tamano | bpw efectivos | WER % | CER % | Log-Mel (dB) | Conv. espectral STFT | Velocidad (x RT) |
|---|---|---|---|---|---|---|---|
| FP32 original (n4ze3m/tiny-voca) | 18,15 MB | 32,00 | 3,95 | 3,69 | 0,000 | 0,0000 | 4,4x (en frio) |
| Q4_0 uniforme (PTQ) | 2,64 MB | 4,66 | 3,95 | 3,69 | 2,660 | 0,7328 | 57,3x |
| V3_P4_0 Prime-Harmonic | 2,64 MB | 4,66 | 3,95 | 3,69 | 3,379 | 0,6984 | 113,9x |
| V3_Q2_0 PTQ sin PRIMAL | 1,38 MB | 2,44 | 5,08 | 3,78 | 6,199 | 1,1735 | 51,4x |
| V3_Q2_0 + PRIMAL | 1,38 MB | 2,44 | 3,95 | 3,69 | 5,663 | 0,9948 | 55,5x |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores, que son metricas internas del autor y no comparaciones con otros modelos TTS.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en cualquiera de las variantes; el checkpoint 4-bit ocupa 2,64 MB en disco y el 2-bit 1,38 MB.
- GPU compatibles: cualquier GPU NVIDIA con CUDA, AMD con ROCm o Apple Silicon con MPS; tambien funciona en CPU sin GPU.
- Cabe sobradamente en GPU de consumo (RTX 3060, RTX 4090, etc.) y en placas como Raspberry Pi o similares con CPU moderna.
- Opciones de despliegue: script `infer.py` incluido y modulo `vault_tts.py` (API Python); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 113,9x tiempo real en la variante 4-bit y 55,5x en la 2-bit con PRIMAL, segun el autor; el FP32 original rinde a 4,4x en frio.
- Dependencias: torch, safetensors, soundfile, huggingface_hub, numpy y el paquete tiny-voca.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VAULT-PRIMAL-Tiny-Voca-4.5M | 4,5M | no disponible | en | bartsch-personal-free-5pct-commercial | Hugging Face (68 descargas) |
| n4ze3m/tiny-voca (FP32) | 4,5M | no disponible | en | no disponible en esta ficha | Hugging Face (modelo base) |
| Q4_0 uniforme de tiny-voca | 4,5M | no disponible | en | derivada del modelo base | Referencia de benchmark del autor |

No se dispone de datos de otros modelos TTS comparables en la informacion proporcionada; la comparativa se limita a las variantes del propio modelo base.

## Limitaciones y advertencias

- Solo sintetiza voz en ingles; no hay soporte multilingue.
- Solo dos voces predefinidas (F2 y M2); no se documenta clonacion de voz ni control fino de prosodia.
- La licencia bartsch-personal-free-5pct-commercial restringe el uso comercial al 5 %; es imprescindible revisar el archivo LICENSE antes de cualquier despliegue en produccion.
- Los benchmarks son internos del autor, con 12 prompts y ASR Whisper-small.en; no hay validacion independiente ni comparacion con otros TTS.
- El WER del 3,95 % iguala al FP32 segun el autor, pero la distorsion Log-Mel de la variante 2-bit (5,663 dB) es notablemente mayor que la del FP32, lo que puede traducirse en artefactos espectrales no capturados por el WER.
- El modelo tiene 68 descargas y 0 likes en el momento de la ficha; la adopcion y el mantenimiento son muy limitados.
- No se documentan sesgos del modelo base ni riesgos de alucinacion en el sentido de generacion de texto; el riesgo principal es la produccion de audio inteligible pero con prosodia o timbre degradados en la variante 2-bit.
- No se especifica la longitud maxima de texto de entrada ni el contexto; textos largos pueden requerir troceado manual.
- El repo tiene un tamano declarado de 0,0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o que el conteo de Hugging Face no refleja el contenido real; conviene verificar la descarga antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/batteryphil/VAULT-PRIMAL-Tiny-Voca-4.5M
- Modelo base: https://huggingface.co/n4ze3m/tiny-voca
- Muestras de audio: https://huggingface.co/batteryphil/VAULT-PRIMAL-Tiny-Voca-4.5M/tree/main/samples
- Licencia: https://huggingface.co/batteryphil/VAULT-PRIMAL-Tiny-Voca-4.5M/blob/main/LICENSE
