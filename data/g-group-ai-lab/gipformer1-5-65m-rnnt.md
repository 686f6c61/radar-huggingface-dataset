# g-group-ai-lab/gipformer1.5-65M-rnnt

## Resumen

Gipformer 1.5 65M RNNT es un modelo de reconocimiento automático del habla (ASR) en vietnamita desarrollado por G Group AI Lab, basado en la arquitectura Zipformer Transducer con decodificación RNNT (recurrent neural network transducer). Con aproximadamente 65-68 millones de parámetros, el modelo está diseñado específicamente para despliegue en dispositivos edge y sistemas embebidos, ofreciendo inferencia offline con baja latencia y sin dependencia de servicios en la nube.

El modelo destaca por su eficiencia paramétrica: con una fracción del tamaño de alternativas como PhoWhisper-small (244M) o Whisper-medium (769M), obtiene resultados competitivos e incluso superiores en varios benchmarks de vietnamita, especialmente en dominios técnicos, financieros, educativos, administrativos y médicos. Su especialización en audio telefónico de baja calidad y en los tres acentos regionales principales de Vietnam (norte, centro y sur) lo hace particularmente adecuado para aplicaciones de call center y transcripción de conversaciones reales.

La distribución se realiza en formato ONNX cuantizado a int8, lo que reduce el espacio en disco (repo de 0,6 GB) y facilita la ejecución en CPU, móviles y hardware embebido mediante onnxruntime. La licencia CC-BY-NC-4.0 restringe el uso comercial sin autorización adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer Transducer (RNN-T) |
| Parametros totales | 65M (etiquetado como 65M en el ID; la tabla comparativa del autor referencia 68M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (cuantizado) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | ONNX (onnxruntime) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Zipformer Transducer, una variante del RNN-Transducer que combina un codificador Zipformer (una familia de encoders tipo U-Net con downsampling y upsampling de secuencias) con un predictor y una red conjunta para la decodificación RNNT. Esta arquitectura está optimizada para eficiencia computacional y para streaming, lo que explica su idoneidad para dispositivos con recursos limitados.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO (poco habituales en ASR). El autor sí documenta que el modelo se evalúa en un conjunto amplio de benchmarks que cubren dominios telefónicos (con acentos norte, centro y sur) y dominios públicos como tecnología, educación, finanzas, administración pública, medicina, además de corpus como VIVOS, Common Voice, VLSP-T1, Fleurs y ViMD. La cuantización a int8 y el formato ONNX indican un enfoque explícito hacia el despliegue en producción en entornos edge.

## Capacidades

- Reconocimiento automático del habla en vietnamita, incluyendo los tres acentos regionales principales (norte, centro y sur).
- Transcripción robusta en audio telefónico de baja calidad y con hablantes difíciles de entender.
- Especialización en dominios técnicos, financieros, educativos, administrativos y médicos.
- Ejecución offline en dispositivo (edge AI), con privacidad de datos integrada al no requerir servicios en la nube.
- Inferencia rápida en CPU, móviles y sistemas embebidos gracias a la cuantización int8 y al tamaño reducido.
- Compatibilidad con onnxruntime como runtime de inferencia.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio generativo ni modo thinking; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de call centers: el modelo está entrenado y evaluado específicamente en audio telefónico de baja calidad con acentos regionales, lo que permite transcribir conversaciones de atención al cliente con WER notablemente inferior al de modelos genéricos como PhoWhisper en los conjuntos tele-hard-north, tele-hard-middle y tele-hard-south.
- Subtitulado offline en aplicaciones móviles: con 65M de parámetros y cuantización int8, el modelo cabe en dispositivos móviles y permite generar subtítulos en vietnamita sin conexión, procesando el audio localmente.
- Asistentes de voz embebidos: la baja latencia y el reducido consumo de recursos lo hacen adecuado para integrarse en dispositivos IoT, altavoces inteligentes o sistemas de automoción que requieran reconocimiento de voz en vietnamita.
- Transcripción de contenido financiero y técnico: los benchmarks vi-asr-finance y vi-asr-tech muestran los mejores WER de la comparativa, por lo que es útil para transcribir comentarios de bolsa, tutoriales de software o reseñas de electrónica.
- Documentación médica dictada: en VietMed y MultiMED obtiene los mejores resultados de la tabla, lo que lo hace apropiado para dictado clínico y transcripción de conversaciones médicas.
- Gestión de procedimientos administrativos: el benchmark vi-asr-pubadmin (WER 14,82, el mejor de la comparativa) respalda su uso en sistemas de atención ciudadana y transcripción de trámites.
- Pipelines de análisis de audio a gran escala: al ejecutarse en ONNX Runtime, puede desplegarse en contenedores o servicios backend para procesar lotes de audio en vietnamita con coste computacional bajo.

## Benchmarks y rendimiento

Resultados de WER (%) publicados por el autor. Menor es mejor; en negrita, el mejor de cada columna según la tabla original.

| Modelo | Params | tele-medium | tele-hard-north | tele-hard-middle | tele-hard-south | vi-asr-tech | vi-asr-edu | vi-asr-finance | vi-asr-pubadmin | vivos | Common-Voice | vlsp-t1 | VietMed | MultiMED | LSVSC | Fleurs | ViMD |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| vinai/PhoWhisper-small | 244M | 33.96 | 55.88 | 65.41 | 62.35 | 56.81 | 51.87 | 47.36 | 41.46 | 6.23 | 11.55 | 15.99 | 25.50 | 26.02 | 11.23 | 16.11 | 14.09 |
| vinai/PhoWhisper-medium | 769M | 26.46 | 51.20 | 59.04 | 55.39 | 47.93 | 43.00 | 41.60 | 34.81 | 4.93 | 8.37 | 14.06 | 24.90 | 24.76 | 10.25 | 14.44 | 11.34 |
| vinai/PhoWhisper-large | 1.5B | 26.82 | 50.39 | 59.44 | 56.70 | 42.94 | 44.99 | 40.54 | 33.78 | 4.73 | 8.60 | 13.70 | 24.37 | 24.47 | 10.08 | 12.62 | 11.18 |
| Qualcomm-AI-Research/PhoASR-whisper-small | 244M | 30.73 | 50.30 | 56.66 | 54.12 | 44.35 | 41.65 | — | 35.99 | 5.87 | 9.73 | 14.60 | 23.10 | 22.78 | 7.59 | 13.97 | 9.75 |
| nvidia/parakeet-ctc-0.6b-Vietnamese | 600M | 31.82 | 55.33 | 61.65 | 56.70 | 48.69 | 45.86 | 43.16 | 38.84 | 7.76 | 11.40 | 17.00 | 23.53 | 23.79 | 10.46 | 16.11 | 12.95 |
| khanhld/chunkformer-large-vie | 110M | 27.60 | 46.30 | 51.91 | 49.09 | 39.81 | 37.20 | 34.31 | 29.30 | 4.18 | 6.94 | 14.09 | 19.59 | 22.60 | 8.85 | 14.17 | 11.77 |
| nguyenvulebinh/wav2vec2-base-vi | 95M | 23.71 | 40.49 | 48.90 | 46.33 | 59.86 | 53.06 | 49.66 | 39.82 | 6.60 | 12.61 | 13.14 | 22.96 | 23.03 | 9.89 | 20.09 | 11.42 |
| zipformer-rnnt | 68M | 20.30 | 42.21 | 49.01 | 47.86 | 36.81 | 30.26 | 29.13 | 18.62 | 6.92 | 11.48 | 14.54 | 21.90 | 22.05 | 10.23 | 14.76 | 10.15 |
| Qwen/Qwen3-ASR-1.7B | 1.7B | 26.34 | 46.80 | 59.85 | 51.84 | 27.95 | 29.93 | 34.09 | 31.83 | 7.17 | 10.76 | 16.29 | 20.21 | 20.11 | 9.64 | 10.13 | 11.16 |
| Qwen/Qwen3-ASR-0.6B | 600M | 32.29 | 48.57 | 61.88 | 55.43 | 37.52 | 36.97 | 38.31 | 38.65 | 10.23 | 16.68 | 18.62 | 22.51 | 22.65 | 10.96 | 13.11 | 14.37 |
| hynt/Zipformer-30M-RNNT-6000h | 30M | 19.53 | 38.13 | 44.73 | 41.58 | 29.77 | 25.91 | 25.86 | 17.92 | 4.55 | 4.16 | 11.78 | 19.91 | 19.88 | 9.04 | 13.03 | 7.18 |
| g-group-ai-lab/gipformer-68M-rnnt | 68M | 15.53 | 25.10 | 32.27 | 32.62 | 36.59 | 29.81 | 29.67 | 20.09 | 4.12 | 6.63 | 13.39 | 19.41 | 19.35 | 8.96 | 12.92 | 7.17 |
| g-group-ai-lab/gipformer1.5-68M-rnnt | 68M | 15.44 | 26.24 | 33.31 | 32.48 | 27.49 | 23.32 | 22.34 | 14.82 | 4.25 | 6.45 | 13.37 | 19.23 | 19.17 | 8.97 | 12.65 | 7.00 |

Nota: el ID del repositorio indica 65M de parámetros, mientras que la tabla comparativa del autor etiqueta esta variante como 68M. La normalización aplicada antes de calcular WER incluye minúsculas, eliminación de puntuación y conversión de números a forma hablada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 65M de parámetros y cuantización int8, el modelo ocupa del orden de decenas de MB en memoria, muy por debajo de 1 GB.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU y dispositivos edge. Puede ejecutarse en cualquier GPU moderna mediante ONNX Runtime, aunque su diseño no requiere aceleración GPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en CPUs de gama baja y dispositivos móviles.
- Opciones de despliegue: ONNX Runtime (onnxruntime), con soporte para CPU, móviles y sistemas embebidos. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI (son runtimes orientados a LLM, no a ASR).
- Latencia y throughput: no se han publicado cifras concretas de latencia o throughput en la información disponible. El autor afirma que permite inferencia "ultra-rápida" en móviles y sistemas embebidos, pero sin datos numéricos.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Rendimiento (WER medio en benchmarks clave) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gipformer1.5-65M-rnnt | 65M (68M en tabla) | no disponible | Mejor en tele-medium (15,44), vi-asr-tech (27,49), vi-asr-edu (23,32), vi-asr-finance (22,34), vi-asr-pubadmin (14,82), VietMed (19,23), MultiMED (19,17), ViMD (7,00) | cc-by-nc-4.0 | Hugging Face (ONNX) |
| hynt/Zipformer-30M-RNNT-6000h | 30M | no disponible | Mejor en Common-Voice (4,16) y vlsp-t1 (11,78); competitivo en tele y ViMD (7,18) | no disponible en la información | Hugging Face |
| vinai/PhoWhisper-small | 244M | no disponible | Peor en la mayoría de dominios; WER 33,96 en tele-medium y 56,81 en vi-asr-tech | no disponible en la información | Hugging Face |
| Qwen/Qwen3-ASR-0.6B | 600M | no disponible | WER 32,29 en tele-medium y 37,52 en vi-asr-tech; inferior en dominios técnicos y administrativos | no disponible en la información | Hugging Face |

El modelo de G Group AI Lab ofrece el mejor equilibrio tamaño/rendimiento de la comparativa en la mayoría de dominios evaluados, con la salvedad de que hynt/Zipformer-30M-RNNT-6000h obtiene mejores resultados en Common-Voice y vlsp-t1 con la mitad de parámetros.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohíbe el uso comercial sin autorización expresa; cualquier aplicación en producción con fines lucrativos requiere negociar una licencia alternativa con el autor.
- Solo soporta vietnamita; no es multilingüe y no debe usarse para otros idiomas.
- No se han publicado detalles sobre sesgos del modelo, composición del dataset de entrenamiento ni posibles disparidades entre acentos o géneros.
- Riesgo de alucinación inherente a los modelos ASR: en audio ruidoso o con hablantes difíciles, puede generar transcripciones incorrectas o inventar palabras; los WER en tele-hard-middle (33,31) y tele-hard-north (26,24) siguen siendo elevados en términos absolutos.
- La cuantización int8 puede introducir una ligera degradación de precisión respecto a la versión en punto flotante, aunque el autor no publica la comparación.
- No se documenta la longitud máxima de audio soportada ni el comportamiento en streaming; debe validarse antes de usarlo en producciones con audio largo.
- No es un modelo de propósito general: no soporta generación de texto, razonamiento, código ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/g-group-ai-lab/gipformer1.5-65M-rnnt
- Código fuente: https://github.com/ggroup-ai-lab/gipformer
- Demo: https://huggingface.co/spaces/g-group-ai-lab/gipformer-demo
- Dataset vi-asr-tech-test: https://huggingface.co/datasets/g-group-ai-lab/vi-asr-tech-test
- Dataset vi-asr-edu-test: https://huggingface.co/datasets/g-group-ai-lab/vi-asr-edu-test
- Dataset vi-asr-finance-test: https://huggingface.co/datasets/g-group-ai-lab/vi-asr-finance-test
- Dataset vi-asr-pubadmin-test: https://huggingface.co/datasets/g-group-ai-lab/vi-asr-pubadmin-test
