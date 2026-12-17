# acuens/FireRedVAD-GGUF

## Resumen

FireRedVAD-GGUF es una coleccion de conversiones a formato GGUF de la familia FireRedVAD de FireRedTeam, un detector de actividad de voz (VAD) y de eventos de audio basado en arquitectura DFSMN (Deep Feedforward Sequential Memory Networks) con aproximadamente 0,6 millones de parametros. El repositorio, publicado por el usuario acuens, empaqueta tres variantes: VAD no streaming, deteccion de eventos de audio en tres clases (voz, canto y musica) y VAD en modo streaming.

El modelo resuelve la deteccion de voz y eventos de audio en entornos con recursos muy limitados, ejecutandose de forma completamente offline mediante el motor `acuens/infer`, escrito en C99 puro con menos de 240 KB, sin dependencias de terceros y con soporte para CPU AVX2/NEON y Vulkan 1.1. Su relevancia radica en que permite integrar VAD en pipelines de audio (ASR, diarizacion, deteccion de silencios) con un consumo de memoria minimo y sin necesidad de frameworks de aprendizaje profundo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFSMN (Deep Feedforward Sequential Memory Network) |
| Parametros totales | ~0,6 M (589.091 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por tramas; no aplica contexto de texto) |
| Tipos de cuantizacion | F32 (unico formato publicado en este repo) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La familia FireRedVAD emplea redes DFSMN, un tipo de red feedforward con memoria secuencial que modela dependencias temporales en el audio sin necesidad de mecanismos de atencion. El repositorio incluye tres variantes: VAD no streaming (`firered-vad-f32.gguf`, 2,25 MiB), deteccion de eventos de audio en tres clases (`firered-aed-f32.gguf`, 2,25 MiB) y VAD en streaming (`firered-stream-vad-f32.gguf`, 2,17 MiB).

No se han publicado en la informacion disponible detalles sobre el dataset de entrenamiento, el numero de tokens o tramas de audio utilizadas, ni sobre si se aplicaron tecnicas de ajuste fino como RLHF o DPO. La conversion a GGUF se realizo directamente desde el modelo original de FireRedTeam sin modificar los pesos, solo con empaquetado y alineacion de metadatos.

## Capacidades

- Deteccion de actividad de voz (VAD) en audio, en modo no streaming y streaming.
- Deteccion de eventos de audio en tres clases: voz, canto y musica.
- Inferencia offline sin dependencias de terceros mediante el motor `acuens/infer`.
- Ejecucion en CPU con aceleracion AVX2/NEON y en GPU mediante Vulkan 1.1 compute.
- Cero asignaciones de heap en la ruta critica (hot path), adecuado para sistemas embebidos.
- Salida en JSON mediante la CLI `acuens-infer vad`.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni capacidades multilingues de texto.

## Casos de uso

- Segmentacion previa a ASR: el modelo detecta tramos con voz para recortar silencios antes de pasar el audio a un sistema de reconocimiento automatico del habla, reduciendo el coste computacional y mejorando la precision en entornos ruidosos.
- Deteccion de voz en dispositivos embebidos: con menos de 240 KB de motor en C99 puro y cero asignaciones en el hot path, puede integrarse en firmware de routers, camaras o microcontroladores con AVX2/NEON para activacion por voz.
- Filtrado de audio en pipelines de grabacion: la variante AED de tres clases permite separar voz, canto y musica para clasificar automaticamente contenido en plataformas de medios o archivos de podcast.
- VAD en streaming para llamadas en tiempo real: la variante `firered-stream-vad-f32.gguf` procesa audio de forma continua, adecuada para telefonía VoIP, transcripcion en directo o asistentes de voz.
- Diarizacion y analisis de reuniones: el VAD sirve como primer paso para segmentar intervenciones antes de aplicar modelos de speaker diarization, reduciendo el numero de segmentos a procesar.
- Monitorizacion de calidad de audio en produccion: el modelo puede ejecutarse en servidores CPU sin GPU para detectar silencios prolongados o ausencia de voz en emisiones y alertar en tiempo real.
- Procesamiento por lotes de archivos de audio: con un rendimiento de RTFx ~300x en CPU AVX2, es viable procesar horas de audio en segundos para indexacion o archivado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Diferencia maxima de probabilidad por trama vs referencia PyTorch/NumPy | <= 2,26e-6 |
| Concordancia de umbral | 100,00% en mas de 15.658 tramas |
| Tiempo de ejecucion (316 s de audio) | ~1,05 s en CPU AVX2 (RTFx ~300x) |
| Tiempo de ejecucion (316 s de audio) | ~1,18 s en Vulkan 1.1 |
| Asignaciones en hot path | 0 |

No se han publicado resultados de benchmarks estandar (como MMLU, HumanEval o GSM8K) en la informacion disponible, ya que se trata de un modelo de audio y no de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; los pesos en F32 ocupan aproximadamente 2,25 MiB por variante, por lo que el modelo cabe en memoria de cualquier GPU o CPU moderna.
- GPU recomendadas: no requiere GPU; funciona en CPU con AVX2/NEON. En GPU, cualquier dispositivo compatible con Vulkan 1.1 compute es suficiente.
- Cabe en cualquier GPU consumer (RTX 4090, GTX 1060, integradas) y en CPU de gama baja.
- Opciones de despliegue: motor `acuens/infer` (C99 puro), CLI `acuens-infer vad`. No se mencionan soportes para vLLM, llama.cpp, Ollama o TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: ~1,05 s para 316 s de audio en CPU AVX2 (RTFx ~300x); ~1,18 s en Vulkan.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos VAD (como Silero VAD o WebRTC VAD) en la informacion proporcionada. A modo orientativo, la familia FireRedVAD destaca por su tamano reducido (~0,6 M de parametros) y su empaquetado en GGUF con motor C99 sin dependencias, pero no se han publicado comparaciones directas de precision o latencia frente a alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| FireRedVAD-GGUF | ~0,6 M | no aplica (audio) | Apache 2.0 | GGUF |
| Alternativas VAD | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo ni sobre su comportamiento en idiomas o acentos concretos.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de falsos positivos o negativos en la deteccion de voz en condiciones de ruido extremo; no se han publicado curvas ROC ni tasas de error.
- Limitaciones de contexto o idioma: al ser un modelo de audio, no tiene contexto de texto ni soporte multilingue en el sentido de LLM; su rendimiento puede variar segun el idioma y el tipo de audio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda conservar la atribucion a FireRedTeam y revisar los terminos del modelo base.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia; conviene verificar los checksums SHA-256 y validar el comportamiento en el caso de uso concreto antes de desplegarlo.
- Solo se publican pesos en F32; no hay versiones cuantizadas (Q8, Q4, etc.) en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/acuens/FireRedVAD-GGUF
- Modelo base: https://huggingface.co/FireRedTeam/FireRedVAD
- Motor de inferencia: https://github.com/acuens/infer
- Sitio web: https://acuens.dev/
