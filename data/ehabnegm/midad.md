# ehabnegm/Midad

## Resumen

Midad (مِداد) es un modelo de reconocimiento automático del habla (ASR) especializado en arabe egipciano (arz), desarrollado por Ehab Negm. Se construye sobre la arquitectura FastConformer (variante Large) de NVIDIA con un decodificador CTC, partiendo del encoder preentrenado `nvidia/stt_ar_fastconformer_hybrid_large_pc_v1.0` y reentrenando con una nueva cabeza para el dialecto egipciano.

Con 115,6 millones de parametros y un export ONNX int8 de 138 MB, el modelo esta disenado para transcripcion totalmente offline en entornos con recursos limitados. Su relevancia radica en que supera a Whisper-large-v3 en arabe egipciano (18,6 % de WER frente a 21,9 % en el conjunto de desarrollo) con 13 veces menos parametros, lo que lo hace viable en CPU y en GPUs de consumo.

La licencia CC-BY-4.0 permite uso comercial con atribucion, y el modelo se distribuye en formato NeMo (`.nemo`) y ONNX (fp32 e int8), facilitando su integracion en pipelines sin dependencia de frameworks pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (Large) encoder + CTC decoder |
| Parametros totales | 115,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio procesada por frames de 25 ms con hop de 10 ms) |
| Tipos de cuantizacion | fp32 (ONNX, 483 MB) e int8 dinamico (ONNX, 138 MB) |
| Idiomas soportados | arabe egipciano (arz); arabe estandar parcialmente |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo (`.nemo`), ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

Midad emplea un encoder FastConformer Large de NVIDIA con decodificador CTC. El encoder se inicializa (warm-start) desde `nvidia/stt_ar_fastconformer_hybrid_large_pc_v1.0` y se reentrena sobre arabe egipciano con una cabeza nueva. El tokenizador es SentencePiece con vocabulario de 1024 tokens, entrenado sobre texto egipciano. La entrada de audio es mono a 16 kHz (el audio a 8 kHz se reescala). La decodificacion es CTC greedy sin modelo de lenguaje externo.

El entrenamiento utilizo aproximadamente 500 horas de arabe egipciano filtrado por calidad: habla conversacional y telefonica, podcasts, habla de formato largo, habla leida y corpus publicos egipcios. Las transcripciones de referencia fueron generadas automaticamente por sistemas ASR mas potentes y posteriormente filtradas (descartando segmentos de baja confianza o desalineados), por lo que existe cierto ruido en las etiquetas. No se menciona uso de RLHF ni DPO.

## Capacidades

- Transcripcion de voz a texto en arabe egipciano (arz) en modo offline.
- Decodificacion CTC greedy sin dependencia de modelo de lenguaje externo.
- Exportacion ONNX con inferencia sin NeMo (script `onnx_infer.py` incluido).
- Procesamiento por lotes (batch) en GPU y en CPU multihilo.
- Salida en texto arabe normalizado (sin puntuacion ni mayusculas).
- No soporta tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Dictado y notas por voz offline: el modelo transcribe audio egipciano en tiempo real o por lotes sin conexion, adecuado para aplicaciones de productividad en dispositivos sin acceso a la nube.
- Generacion de subtitulos: con 18,6 % de WER en habla conversacional egipciana, puede generar subtitulos automaticos para contenido en dialecto egipciano donde Whisper comete mas errores.
- Interfaces de voz para aplicaciones locales: al ocupar 138 MB en int8 y funcionar en CPU a 53x tiempo real, es viable en dispositivos embebidos o portatiles para comandos y dictado.
- Primer paso rapido en pipelines ASR mayores: actua como reconocedor de primera pasada que alimenta un sistema de rescoring o un modelo de lenguaje para refinar la salida.
- Transcripcion de grabaciones telefonicas egipcianas: entrenado con habla telefonica, aunque el autor advierte que el WER aumenta en audio telefonico de banda estrecha con ruido.
- Analisis de podcasts y contenido largo en arabe egipciano: procesa horas de audio en segundos en GPU (1 hora en 3,5 s en una RTX 4070 Ti SUPER con batching).
- Investigacion en ASR dialectal: punto de partida reproducible para fine-tuning en otros dialectos arabes o para estudiar tecnicas de cuantizacion en modelos CTC.

## Benchmarks y rendimiento

| Conjunto de prueba | Midad WER | Whisper-large-v3 WER | Midad CER | Whisper-large-v3 CER |
|---|---|---|---|---|
| Arabe egipciano, dev (298 utt, 2,0 h) | 18,6 % | 21,9 % | 5,6 % | 7,7 % |
| Arabe egipciano, test (298 utt, 1,5 h) | 23,0 % | 24,8 % | 7,5 % | 9,1 % |

| Export | Tamano | WER dev / test | CER dev / test | Velocidad CPU (8 hilos) |
|---|---|---|---|---|
| `midad.onnx` (fp32) | 483 MB | 18,6 % / 23,0 % | 5,6 % / 7,5 % | 67x tiempo real |
| `midad.int8.onnx` (int8 dinamico) | 138 MB | 19,1 % / 23,8 % | 5,8 % / 7,7 % | 53x tiempo real |

Los conjuntos dev y test son disjuntos por hablante respecto al entrenamiento y no se usaron para seleccionar el checkpoint. La normalizacion de texto es identica para ambos sistemas (plegado de alef/ya/ta-marbuta, eliminacion de diacriticos y puntuacion). La salida cruda de Midad ya coincide con la forma normalizada; la de Whisper obtiene 43-45 % de WER antes de normalizar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 115,6 M de parametros, la inferencia en fp32 requiere aproximadamente 0,5 GB de memoria, y en int8 alrededor de 0,15 GB, mas el overhead del runtime.
- GPU recomendadas: el autor reporta 5,4 horas de audio egipcio procesadas en 19,2 s en una RTX 4070 Ti SUPER con batching (aproximadamente 1 hora de habla en 3,5 s).
- CPU: aproximadamente 1 hora de audio en 54 s con ONNX fp32 a 8 hilos y un archivo cada vez; 67x tiempo real en fp32 y 53x en int8.
- Cabe en cualquier GPU de consumo e incluso en CPU; el export int8 de 138 MB es adecuado para dispositivos con poco almacenamiento.
- Opciones de despliegue: NeMo (`EncDecCTCModelBPE.restore_from`), ONNX Runtime con el script `onnx_infer.py` incluido. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR CTC).
- Latencia y throughput: los datos anteriores (3,5 s por hora de audio en GPU; 54 s por hora en CPU) son las unicas cifras proporcionadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | WER egipciano (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Midad | 115,6 M | Audio 16 kHz mono, frames 25 ms | 18,6 % | CC-BY-4.0 | Hugging Face (NeMo + ONNX) |
| Whisper-large-v3 | ~1.550 M | Audio 16 kHz, ventana 30 s | 21,9 % | MIT (segun el modelo original de OpenAI; no confirmado en la informacion proporcionada) | Hugging Face / OpenAI |
| `nvidia/stt_ar_fastconformer_hybrid_large_pc_v1.0` | no disponible | Audio 16 kHz | no disponible | CC-BY-4.0 | Hugging Face (NeMo) |

Midad ofrece 13 veces menos parametros que Whisper-large-v3 con mejor WER y CER en arabe egipciano, y un export int8 de 138 MB que sigue superando a Whisper en ambos conjuntos. Frente a su modelo base de NVIDIA, Midad anade especializacion en dialecto egipciano y exportacion ONNX, aunque no se publican cifras comparativas directas con el base.

## Limitaciones y advertencias

- Disenado para arabe egipciano; el cambio de codigo a ingles o arabe estandar solo se maneja parcialmente y la precision cae en otros dialectos.
- Los numeros y las entidades nombradas son los errores mas frecuentes, heredados de las etiquetas generadas automaticamente.
- No produce puntuacion ni mayusculas; la salida es texto arabe normalizado.
- El WER aumenta en audio telefonico de banda estrecha con ruido y en enunciados muy cortos; se recomienda evaluar con audio propio antes de confiar en el modelo.
- Las etiquetas de entrenamiento no son oro humano, por lo que persiste ruido en las referencias.
- No apto para decisiones de alto riesgo sin revision humana.
- Licencia CC-BY-4.0: uso comercial permitido con atribucion; heredada del encoder base de NVIDIA.
- El modelo no memoriza el audio de entrenamiento (18,3 % de WER en una muestra de entrenamiento, similar a datos reservados), pero no se han publicado analisis de sesgos adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/ehabnegm/Midad
- Modelo base: https://huggingface.co/nvidia/stt_ar_fastconformer_hybrid_large_pc_v1.0
- Repositorio NeMo (NVIDIA): https://github.com/NVIDIA/NeMo
