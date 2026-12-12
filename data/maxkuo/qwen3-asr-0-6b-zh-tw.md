# Maxkuo/Qwen3-ASR-0.6B-zh-TW

## Resumen

Qwen3-ASR-0.6B-zh-TW es un ajuste fino del modelo de reconocimiento automatico del habla Qwen3-ASR-0.6B de Alibaba Qwen, especializado en mandarin de Taiwan y en habla con alternancia de codigo mandarin-ingles. Lo publica el usuario Maxkuo en Hugging Face bajo licencia Apache 2.0. El problema que aborda es la baja precision de los modelos ASR genericos en acentos y variantes regionales del chino: el mandarin taiwanes, el uso de caracteres tradicionales y la mezcla de terminos en ingles dentro de una misma frase.

La receta es un LoRA de rango 64 entrenado sobre el decodificador de texto y el codificador de audio, y posteriormente fusionado en los pesos base con escalas distintas por capas. El resultado es un modelo con la misma arquitectura, tamano e interfaz de inferencia que el original, por lo que funciona como reemplazo directo en vLLM o en el runtime qwen-asr. El checkpoint pesa 938 millones de parametros (1,9 GB en BF16, un unico archivo safetensors).

Su relevancia practica esta en que mejora de forma medible al modelo base en Common Voice 19 zh-TW (−1,23 puntos de CER), en clases universitarias con terminologia inglesa (−3,86), en el parlamento taiwanes (−0,23) y en el corpus de code-switching ASCEND (−2,46), manteniendo el rendimiento del modelo base en mandarin continental, reuniones y audio en ingles, algo que otros ajustes equivalentes no consiguen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR multimodal basada en Qwen3-ASR (codificador de audio + decodificador de texto transformer); ajuste LoRA fusionado |
| Parametros totales | 938.008.576 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; cuantizacion online fp8 verificada con vLLM; otras cuantizaciones no disponibles |
| Idiomas soportados | zh (mandarin, con salida en caracteres tradicionales), en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, archivo unico de 1.876.091.784 bytes, SHA-256 `7addcffd451c3761eabc8633b0b3dc0d9f5504120e3330e885642a60a8eb3acc`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-ASR-0.6B: un codificador de audio con atencion por ventanas de 8 segundos (que se aplica correctamente solo con FlashAttention) conectado a un decodificador de texto de 28 capas que genera la transcripcion de forma autoregresiva. Sobre esta base se entreno un LoRA de rango 64 y alpha 128 aplicado a las proyecciones q/k/v/o y gate/up/down del decodificador, y a q/k/v/out y fc1/fc2 del codificador, con tasa de aprendizaje 0,1x en el codificador, lr 1e-4, schedule coseno, 3 % de warmup, 32 utterances por paso, bf16 y 2 epocas.

Los datos de entrenamiento suman unas 69 horas: 28 h de Common Voice 19 zh-TW, 11 h de NTUML2021, 10 h de ASCEND (train y validacion) y 20 frases grabadas de TaiMECS, mas datos de replay para evitar el olvido catastrofico (12 h de ventanas y segmentos de AISHELL-4, 5 h de Common Voice zh-CN y 3 h de Common Voice ingles). Las transcripciones se convirtieron a caracteres tradicionales y se conservan las muletillas tal como se pronuncian; la mitad de los enunciados incluyen una pista de vocabulario en el prompt. La innovacion tecnica principal es la fusion escalada: el codificador se fusiona a escala 1,0 y el decodificador a escalas 0,6 / 0,1 / 0,4 por tercios de sus 28 capas, de modo que la ganancia de acento se concentra en el codificador y se limita el olvido en el decodificador. Se anadio ademas un termino de verosimilitud negativa de n-gramas y una perdida extra de fin de secuencia para evitar bucles de repeticion.

## Capacidades

- Transcripcion de voz a texto en mandarin de Taiwan con salida en caracteres tradicionales.
- Reconocimiento de habla con alternancia de codigo mandarin-ingles dentro de la misma frase.
- Transcripcion de discurso espontaneo con muletillas y pausas, preservandolas en la salida.
- Uso de pistas de vocabulario en el prompt para mantener terminos de contexto (nombres propios, terminologia tecnica).
- Reconocimiento de audio en ingles, incluido ingles leido por hablantes nativos de mandarin.
- Mantiene la precision del modelo base en mandarin continental y en audio de reuniones multiparticipe.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Subtitulado de clases universitarias: el modelo reduce el CER de 9,66 a 5,79 en las clases de NTUML2021, donde los profesores mezclan mandarin taiwanes con terminos tecnicos en ingles; se usaria como motor ASR del pipeline de subtitulos con pistas de vocabulario por asignatura.
- Transcripcion de sesiones parlamentarias: en el corpus IVOD baja el CER de 7,01 a 6,77 (solo sustituciones y omisiones), adecuado para generar actas y buscadores sobre el archivo legislativo taiwanes.
- Atencion al cliente en call centers de Taiwan: soporta habla espontanea con muletillas y code-switching, y al ser un reemplazo directo de Qwen3-ASR-0.6B se puede desplegar con el mismo servicio vLLM ya existente.
- Generacion de subtitulos para creadores de contenido: el ajuste mejora el CER de 5,78 a 4,55 en Common Voice 19 zh-TW, el escenario tipico de audio limpio de podcast y video.
- Analisis de reuniones corporativas: mantiene el CER de reuniones en 24,37 (frente a 24,68 del base) sin los bucles de repeticion que sufren otros ajustes en audio de reunion en ingles, por lo que sirve para diarizacion y minutas.
- Investigacion en ASR multilingue: al publicar intervalos de confianza por bootstrap y las recetas de fusion, es una referencia reproducible para estudiar el equilibrio entre adaptacion de acento y olvido catastrofico.
- Transcripcion de entrevistas con hablantes bilingues: el corpus ASCEND (CER 9,34 frente a 11,79 del base) cubre precisamente el habla con mezcla de lenguas frecuente en entornos profesionales de Taiwan.

## Benchmarks y rendimiento

Tasas de error en porcentaje (CER para chino, WER para ingles); menor es mejor. Inferencia con vLLM, cuantizacion online fp8 y decodificacion greedy.

| Conjunto de prueba | Enunciados | Qwen3-ASR-0.6B | Este modelo | Diferencia (IC 95 %) |
|---|---|---|---|---|
| Common Voice 19 zh-TW test | 5.013 | 5,78 | 4,55 | −1,23 (−1,46 a −1,02) |
| NTUML2021 (mandarin TW + terminos en ingles) | 2.000 | 9,66 | 5,79 | −3,86 (−4,34 a −3,39) |
| Legislative Yuan IVOD (sustituciones + omisiones) | 947 | 7,01 | 6,77 | −0,23 (−0,38 a −0,09) |
| ASCEND test (code-switching) | 439 | 11,79 | 9,34 | −2,46 (−3,49 a −1,57) |
| GigaSpeechBench mandarin, 12 dominios | 5.222 | 4,89 | 4,90 | +0,01 (−0,07 a +0,09) |
| Reuniones, 4 sesiones (CER medio) | — | 24,68 | 24,37 | — |
| Frases en ingles, media de 3 conjuntos | 2.513 | 18,48 | 17,48 | −1,00 (−1,73 a −0,31) |

Comparacion con TEA-ASR-1.1-mini (mismo tamano, tambien ajuste de Qwen3-ASR-0.6B para mandarin de Taiwan), ambos en fp8:

| Conjunto de prueba | TEA-ASR-1.1-mini | Este modelo | Diferencia (IC 95 %) |
|---|---|---|---|
| Common Voice 19 zh-TW | 5,51 | 4,55 | −0,96 (−1,19 a −0,74) |
| NTUML2021 | 8,72 | 5,79 | −2,93 (−5,83 a −1,31) |
| IVOD (sustituciones + omisiones) | 8,97 | 6,77 | −2,19 (−2,86 a −1,60) |
| ASCEND | 11,38 | 9,34 | −2,05 (−2,97 a −1,24) |
| GigaSpeechBench mandarin | 6,09 | 4,90 | −1,19 (−1,55 a −0,90) |
| Reuniones, CER medio | 31,46 | 24,37 | — |
| Frases en ingles, media | 22,06 | 17,48 | — |

## Requisitos de hardware

- VRAM para inferencia: el checkpoint BF16 ocupa 1,9 GB, por lo que la inferencia en BF16 requiere del orden de 4-6 GB de VRAM incluyendo cache de activaciones; con cuantizacion fp8 baja a unos 1-2 GB de pesos.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 con margen amplio; tambien en GPUs de 8 GB en BF16.
- GPU de datacenter recomendadas para alto throughput: A100, H100, L40S.
- Despliegue: vLLM (con soporte de Qwen3-ASR, tal como se uso en los benchmarks) y el runtime qwen-asr; el autor no documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modelo es un reemplazo directo del base, por lo que el rendimiento del servidor es el mismo que con Qwen3-ASR-0.6B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER Common Voice 19 zh-TW | CER ASCEND | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-zh-TW (este) | 938 M | no disponible | 4,55 | 9,34 | Apache 2.0 | Hugging Face |
| Qwen3-ASR-0.6B (base) | 938 M | no disponible | 5,78 | 11,79 | Apache 2.0 | Hugging Face |
| TEA-ASR-1.1-mini | mismo tamano (no disponible exacto) | no disponible | 5,51 | 11,38 | no disponible | Hugging Face |

Frente a TEA-ASR-1.1-mini, este modelo gana en todos los conjuntos comparados y evita la regresion del competidor en reuniones (+6,9 puntos respecto al base) y sus bucles de repeticion en audio de reunion en ingles.

## Limitaciones y advertencias

- El ajuste esta centrado en mandarin de Taiwan y code-switching; en mandarin continental y en reuniones el rendimiento es practicamente identico al base (GigaSpeechBench: +0,01), sin mejora.
- El CER en reuniones multiparticipe sigue siendo alto (24,37), lo que limita su uso directo en ese dominio sin diarizacion o segmentacion previa.
- Las transcripciones conservan muletillas y pausas tal como se pronuncian; si el producto necesita texto limpio, hace falta un postprocesado.
- La salida se normaliza a caracteres tradicionales, lo que puede requerir conversion a simplificado para consumidores de China continental.
- Riesgo de alucinacion y de bucles de repeticion mitigado con perdida de n-gramas y fin de secuencia, pero no eliminado; conviene monitorizar la longitud de salida en produccion.
- No se documentan sesgos especificos por genero, edad o acento dentro del mandarin taiwanes; el conjunto de entrenamiento (69 h) es limitado y puede penalizar acentos minoritarios de Taiwan.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-ASR-0.6B debe verificarse por separado en cuanto a sus terminos.
- El autor documenta errores en el script oficial de ajuste fino de Qwen3-ASR (mascara de respuesta con batch mayor que 1, acumulacion de gradiente no escalada y ventanas de atencion del codificador sin FlashAttention); quien reentrene debe corregirlos para reproducir los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Modelo comparable TEA-ASR-1.1-mini: https://huggingface.co/JacobLinCool/TEA-ASR-1.1-mini
- Dataset Common Voice 19 zh-TW: https://huggingface.co/datasets/JacobLinCool/common_voice_19_0_zh-TW
- Dataset ML2021 ASR: https://huggingface.co/datasets/ky552/ML2021_ASR_ST
- Dataset ASCEND: https://huggingface.co/datasets/CAiRE/ASCEND
- Dataset TaiMECS: https://huggingface.co/datasets/JacobLinCool/TaiMECS
- Dataset Common Voice 16 zh-CN: https://huggingface.co/datasets/urarik/common_voice_16-zh-CN
- Dataset Taiwan Tongues ASR: https://huggingface.co/datasets/adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-en-sample
