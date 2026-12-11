# INGMUYLEANG/sota-khmer-asr

## Resumen

Sota (សោតៈ) Khmer ASR es un modelo de reconocimiento automático del habla (ASR) especializado en jemer (khmer), desarrollado por el usuario INGMUYLEANG y publicado en Hugging Face bajo el identificador `INGMUYLEANG/sota-khmer-asr`. El modelo emplea una arquitectura Conformer con decodificación CTC, exportada a formato ONNX y cuantizada a int8, lo que lo orienta a inferencia en dispositivo (on-device) con un tamaño de repositorio de solo 0,7 GB. Resuelve el problema de la transcripción de voz en jemer, un idioma de bajos recursos con escasa cobertura en sistemas ASR comerciales.

El modelo declara resultados de 3,33 % de CER en un conjunto de test propio retenido (12,0 h, 6.513 clips, 16 hablantes no vistos) y 7,81 % de CER en el test de FLEURS en jemer, ambos con beam search de tamaño 5 sobre la variante v4b. Estos resultados, no verificados de forma independiente, lo sitúan como una referencia relevante para ASR en jemer. El acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face.

La relevancia actual del modelo radica en su combinación de especialización lingüística, compacidad (formato ONNX int8) y orientación a despliegue local, lo que facilita su integración en aplicaciones de transcripción en tiempo real sin depender de infraestructura en la nube. Soporta jemer e inglés como idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con decodificacion CTC |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (exportacion ONNX cuantizada) |
| Idiomas soportados | jemer (km), ingles (en) |
| Licencia | sota-preview (otra, acceso restringido) |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura Conformer, que combina bloques de atencion por auto-atencion con convoluciones para capturar dependencias locales y globales en la señal de audio, y utiliza decodificacion CTC (Connectionist Temporal Classification) para el alineamiento secuencia a secuencia sin necesidad de alineamientos forzados. La exportacion a ONNX con cuantizacion int8 indica un proceso de optimizacion orientado a inferencia de baja latencia en CPU y dispositivos de borde.

No se dispone de informacion detallada sobre el numero de tokens de audio de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en ASR). El modelo hace referencia a un dataset propio (`muyleanging/Sota-ASR-Khmer-Data-Preview`) y a dos articulos en arXiv (2509.24650 y 2205.12446), presumiblemente relacionados con la metodologia y con la arquitectura Conformer respectivamente. La innovacion destacable es la combinacion de especializacion en un idioma de bajos recursos con un pipeline de cuantizacion int8 que reduce el peso del modelo a 0,7 GB.

## Capacidades

- Reconocimiento automático del habla en jemer con decodificacion CTC y beam search (beam 5 en los resultados declarados).
- Transcripcion de audio con soporte declarado tambien para ingles.
- Inferencia on-device gracias al formato ONNX int8 y al reducido tamaño del repositorio.
- Procesamiento de audio de duracion variable segun el pipeline ASR estandar (segmentacion no especificada).
- No se declara soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo generativo de proposito general).
- No se declaran capacidades de vision, audio generativo ni modo thinking.

## Casos de uso

- Transcripcion de reuniones y entrevistas en jemer: el modelo puede convertir grabaciones de voz en texto para actas y subtitulos, aprovechando su CER declarado del 3,33 % en hablantes no vistos del conjunto de test propio.
- Subtitulado automatico de contenido audiovisual en jemer: integrable en pipelines de postproduccion para generar subtitulos en formato SRT a partir de la pista de audio.
- Aplicaciones moviles de dictado en jemer: el formato ONNX int8 y el tamaño de 0,7 GB permiten ejecucion local en dispositivos sin conexion, preservando la privacidad del audio.
- Atencion al cliente por voz en jemer: transcripcion de llamadas para su analisis posterior o para alimentar sistemas de respuesta, con soporte de ingles para escenarios bilingues.
- Digitalizacion de archivos orales y patrimonio cultural: transcripcion masiva de grabaciones historicas o etnograficas en jemer para su indexacion y busqueda.
- Investigacion linguistica y creacion de corpus: generacion de transcripciones a escala para estudios foneticos y para ampliar datasets de jemer de bajos recursos.
- Accesibilidad: conversion de voz a texto en jemer para personas con discapacidad auditiva en entornos locales sin dependencia de la nube.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Valor | Configuracion |
|---|---|---|---|
| Sota held-out test (12,0 h, 6.513 clips, 16 hablantes no vistos) | CER | 3,33 % | beam 5, v4b |
| FLEURS Khmer test | CER | 7,81 % | beam 5, v4b |

No se han publicado en la informacion disponible resultados de WER, comparativas con otros modelos ni metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,7 GB en formato ONNX int8, por lo que la huella en memoria es reducida y compatible con CPU.
- GPU recomendadas: no especificadas por el autor; por el tamaño del modelo, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, asi como en Apple Silicon mediante Core ML u ONNX Runtime.
- Cabe en GPU de consumo: si, previsiblemente, dado el tamaño int8 del modelo.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), integracion en aplicaciones moviles y de borde; no se declara soporte explicito para vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo ASR CTC).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | CER jemer | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sota Khmer ASR | Conformer + CTC (ONNX int8) | no disponible | no disponible | 3,33 % (test propio), 7,81 % (FLEURS) | sota-preview (gated) | Hugging Face, acceso restringido |
| Whisper (OpenAI) | Transformer encoder-decoder | 39M-1,55B segun variante | 30 s de audio | no disponible en la informacion | MIT | Abierta |
| Wav2Vec2 / MMS (Meta) | Transformer + CTC | 300M aprox. | no disponible | no disponible en la informacion | MIT / CC-BY-NC segun variante | Abierta |

No se dispone de datos comparativos de CER en jemer para los modelos alternativos en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Resultados de benchmarks declarados por el autor y marcados como no verificados; no deben tomarse como referencia independiente.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el uso automatizado.
- Licencia `sota-preview` de tipo "other": es imprescindible revisar los terminos exactos antes de cualquier uso comercial; no se garantiza permiso de uso en produccion.
- Especializacion estrecha en jemer; el soporte de ingles esta declarado pero no se aportan metricas para ese idioma.
- Riesgo de errores en audio con ruido, acentos regionales no representados en el conjunto de test o solapamiento de hablantes; el conjunto de evaluacion cubre 16 hablantes no vistos, una muestra limitada.
- Posible degradacion por la cuantizacion int8 respecto al modelo en precision completa; no se publican metricas comparativas entre variantes.
- No es un modelo generativo: no admite instrucciones, tool calling ni tareas fuera de ASR.
- No se documentan sesgos especificos ni composicion del dataset de entrenamiento, lo que dificulta evaluar su representatividad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/INGMUYLEANG/sota-khmer-asr
- Dataset declarado: https://huggingface.co/datasets/muyleanging/Sota-ASR-Khmer-Data-Preview
- Articulo arXiv 2509.24650: https://arxiv.org/abs/2509.24650
- Articulo arXiv 2205.12446: https://arxiv.org/abs/2205.12446
