# Firoj112/pawp-tts-300k

## Resumen

PAWP-TTS 300K es un modelo de síntesis de voz neuronal (text-to-speech) ultraligero y bilingüe inglés-nepalí desarrollado por Firoj112, publicado bajo licencia CC BY 4.0. Su rasgo distintivo es el tamaño: apenas 281.054 parámetros almacenados (328.158 materializados), lo que se traduce en 1,12 MB en FP32 y unos 280 KB en INT8. Está diseñado para inferencia en el borde (edge-AI) y para síntesis en streaming de baja latencia, sin depender de ningún modelo de lenguaje grande en el momento de la inferencia.

El modelo genera audio PCM a 24 kHz de forma extremo a extremo mediante un decodificador de forma de onda basado en ConvNeXt1D e iSTFT (n_fft=512, hop=240), que concentra el 52,6 % del presupuesto de parámetros. Soporta inglés, nepalí (estándar de Katmandú) y habla mixta inglés-nepalí, incluyendo mezcla de escrituras devanagari y latina. La arquitectura sigue el enfoque PAWP (Predictor-Acoustic-Waveform Pipeline), con predictores de duración, tono, sonoridad y energía, más una red acústica y un embedding de hablante único.

Su relevancia actual reside en demostrar que es posible una síntesis de voz inteligible y bilingüe con un coste computacional mínimo (20,96 MMAC/s), apta para dispositivos con recursos muy limitados. La model card incluye una ablación transparente entre la variante Shared (por defecto) y una variante Dense incluida en el repositorio, con resultados de evaluación independiente que conviene leer con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PAWP (predictores + red acústica + decodificador ConvNeXt1D + iSTFT), decoder-céntrica |
| Parámetros totales | 281.054 únicos almacenados / 328.158 materializados |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantización | FP32 (1,12 MB), FP16 (0,56 MB), INT8 (0,28 MB) |
| Idiomas soportados | Inglés (en), nepalí (ne), mixto inglés-nepalí (code-mixing) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

PAWP-TTS 300K es un modelo TTS no autorregresivo y sin LLM, organizado como un pipeline de predicción acústica. Consta de embeddings y condicionamiento articulatorio, un codificador, predictores de duración, tono, sonoridad y energía, una red acústica, un embedding de hablante y un decodificador neuronal de forma de onda a 24 kHz que combina ConvNeXt1D con iSTFT (n_fft=512, hop=240). La variante por defecto emplea una base compartida con K=2 (Shared), mientras que el repositorio incluye además una variante Dense sin bases compartidas.

Ambas variantes de 281K se entrenaron desde cero sobre datos limpios v3, con semilla 42, 36.000 pasos y 2,25 horas de entrenamiento en una RTX 4090. La model card no detalla el número de tokens ni la composición exacta del dataset de entrenamiento. Sí se documenta una evaluación con reconocedores ASR independientes (incluido wav2vec2-xlsr-53-espeak-cv-ft) sobre tres semillas (42, 101, 202), y se advierte que los reconocedores independientes son débiles en nepalí, por lo que las cifras absolutas en ese idioma deben tomarse como aproximadas. La innovación técnica principal es la compresión extrema manteniendo un decodificador de forma de onda neuronal de calidad aceptable.

## Capacidades

- Síntesis de voz neuronal extremo a extremo a 24 kHz con una única voz objetivo.
- Soporte bilingüe inglés-nepalí, incluyendo habla mixta con escrituras devanagari y latina.
- Generación en streaming de baja latencia, orientada a inferencia en el borde.
- Huella mínima: 280 KB en INT8, apta para dispositivos con memoria muy limitada.
- Exportación a ONNX además de safetensors.
- Predictores explícitos de duración, tono, sonoridad y energía para control prosódico.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz en dispositivos embebidos: el modelo cabe en 280 KB en INT8 y requiere unos 21 MMAC/s, por lo que puede ejecutarse en microcontroladores o SoC de gama baja para lectura de notificaciones o respuestas habladas.
- Síntesis en streaming para aplicaciones de lectura: su naturaleza decoder-céntrica y su baja latencia permiten generar audio a 24 kHz mientras se recibe el texto, útil en lectores de pantalla y apps de accesibilidad.
- Localización de contenidos para el mercado nepalí: cubre inglés, nepalí y mezcla de ambos, lo que facilita doblar o narrar contenido dirigido a audiencias bilingües de Nepal.
- Interfaces de voz sin conexión: al no depender de un LLM ni de servicios en la nube, encaja en entornos con conectividad limitada o requisitos de privacidad.
- Prototipado rápido de TTS: su tamaño (1,12 MB en FP32) permite iterar y desplegar demos en espacios de Hugging Face o en el navegador vía ONNX con coste mínimo.
- Señalización y avisos en sistemas empotrados: generación de mensajes hablados cortos en inglés o nepalí en electrodomésticos, wearables o sistemas de transporte.
- Investigación en TTS de bajo presupuesto: sirve como línea base reproducible (ablación Shared frente a Dense incluida) para estudiar compromisos entre compartición de parámetros y calidad.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto Held-Out Bilingual Evaluation Suite:

| Métrica | Valor |
|---|---|
| Nepali ASR WER | 19,71 % |
| Nepali ASR CER | 5,93 % |
| Code-Mixed ASR WER | 12,02 % |
| Code-Mixed ASR CER | 5,01 % |
| English ASR WER | 6,88 % |
| English ASR CER | 2,93 % |

Ablación interna entre variantes de 281K (datos de la model card):

| Modelo | best_val_mel | ASR EN | ASR NE | ASR Mix | PER NE / EN |
|---|---|---|---|---|---|
| Shared (por defecto) | 0,8768 | 6,88 % / 2,93 % | 19,71 % / 5,93 % | 12,02 % / 5,01 % | 6,35 % / 6,57 % |
| Dense (incluida) | 0,8778 | 6,15 % / 2,42 % | 20,21 % / 6,59 % | 18,09 % / 9,01 % | 5,53 % / 5,34 % |
| Referencia PAWP-1.5M | No disponible | 4,02 % / 1,50 % | 12,35 % / 1,75 % | 12,32 % / 5,32 % | 5,04 % / 4,02 % |

Re-puntuación independiente con tres semillas (42, 101, 202): la variante Dense supera a la Shared en error fonético en los seis pares semilla × idioma (p = 0,010); la ventaja de la Shared en code-mixing no se reprodujo a n=160. El autor recomienda la variante Dense para mejor pronunciación.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos en FP32 (1,12 MB) y unos 280 KB en INT8; el consumo real lo domina el búfer de audio y el runtime.
- GPU recomendadas: no requiere GPU dedicada; el entrenamiento se realizó en una RTX 4090 (2,25 h, 36k pasos), pero la inferencia es viable en CPU.
- Cabe holgadamente en cualquier GPU de consumo e incluso en microcontroladores y SoC embebidos.
- Opciones de despliegue: ONNX Runtime, ejecución nativa desde el repositorio de GitHub y el Space de demostración en Hugging Face.
- Latencia y throughput: coste computacional declarado de 20,96 MMAC/s; no se publican cifras de latencia ni de RTF.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Contexto / audio |
|---|---|---|---|---|
| PAWP-TTS 300K | 281.054 | en, ne, mixto | CC BY 4.0 | 24 kHz |
| PAWP-TTS 1.5M (mismo autor) | 1.490.390 | en, ne, mixto | CC BY 4.0 | 24 kHz |
| Dense-300K (variante incluida) | 281.442 | en, ne, mixto | CC BY 4.0 | 24 kHz |

No se dispone de comparación con otros modelos TTS de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Una única voz objetivo: no hay control de hablante ni clonación.
- Calidad limitada por el tamaño: el WER en nepalí (19,71 %) es notablemente superior al inglés (6,88 %), y la referencia de 1,5M del mismo autor obtiene mejores cifras.
- Los reconocedores ASR independientes son débiles en nepalí; las cifras absolutas en ese idioma son aproximadas.
- Los resultados de benchmarks están declarados por el autor y no verificados (verified: false).
- La ventaja de la variante Shared en code-mixing no se reprodujo en la evaluación ampliada; el autor recomienda la Dense para pronunciación.
- Riesgo de artefactos y prosodia monótona inherente a modelos de este tamaño; no se documentan sesgos específicos.
- Licencia CC BY 4.0: permite uso comercial con atribución, sin garantías.
- No apta para tareas de razonamiento, agentes ni procesamiento de lenguaje; es exclusivamente TTS.
- No se detalla la composición del dataset de entrenamiento ni posibles sesgos de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Firoj112/pawp-tts-300k
- Repositorio de código: https://github.com/Firojpaudel/PAWP_TTS
- Demo (Space): https://huggingface.co/spaces/Firoj112/pawp-tts-demo
- Modelo compañero 1.5M: https://huggingface.co/Firoj112/pawp-tts-1.5m
- Reconocedor fonético de referencia: https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
