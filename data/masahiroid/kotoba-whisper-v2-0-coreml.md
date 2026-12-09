# masahiroid/kotoba-whisper-v2.0-coreml

## Resumen

kotoba-whisper-v2.0-coreml es una conversion no oficial del modelo de reconocimiento automatico del habla kotoba-tech/kotoba-whisper-v2.0 al formato Core ML, empaquetada para su ejecucion directa en dispositivos iOS y macOS. El modelo original, desarrollado por Kotoba Technologies, parte de la arquitectura Whisper de OpenAI y esta especializado en transcripcion de japones, aunque conserva capacidad para ingles. Esta version Core ML la publica el usuario masahiroid y su proposito es permitir inferencia local en el Neural Engine de Apple sin depender de Python ni de frameworks de servidor.

La relevancia de esta ficha radica en que traslada un modelo ASR de 1.8 GB de repositorio a un formato ejecutable en dispositivos de consumo, con el encoder en fp16 de aproximadamente 1.2 GB y dos variantes de decoder de unos 227 MB cada una (longitud de secuencia 64 y 128). El decoder tiene solo 2 capas, lo que permite prescindir de cache KV y recalcular la secuencia completa en cada paso manteniendo velocidades practicas.

Se trata de una conversion de comunidad, no de un lanzamiento oficial de Kotoba Technologies, con licencia Apache 2.0 heredada del modelo base y auditoria de seguridad documentada mediante model-audit-lite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), decoder de 2 capas sin cache KV |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio (mel spectrogram de 128x3000); secuencia de decodificacion de 64 o 128 tokens |
| Tipos de cuantizacion | fp16 (unica precision publicada) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage) |
| Tamano del repositorio | 1.8 GB |
| Entrada de audio | 16 kHz mono, mel spectrogram de 128 dimensiones y 3000 frames |
| Salida | Texto transcrito con decodificacion greedy |

## Arquitectura y entrenamiento

El modelo sigue el diseno clasico de Whisper: un encoder que transforma el espectrograma mel en representaciones ocultas y un decoder autorregresivo que genera texto token a token. La particularidad de esta conversion es que el decoder consta unicamente de 2 capas, lo que hace viable ejecutar el modelo sin cache KV: en cada paso se vuelve a alimentar la secuencia completa de tokens generados, rellenando la cola con el token de fin de secuencia (50257) hasta alcanzar la longitud fija del fichero (64 o 128). Esta decision de diseno simplifica el grafo Core ML y favorece la ejecucion en el Neural Engine de Apple.

La generacion requiere un prefijo forzado de tokens especiales que especifica idioma, tarea y ausencia de marcas de tiempo: [50258, 50266, 50360, 50364]. La decodificacion es greedy pura (argmax sobre los logits), sin muestreo ni beam search. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO; esos detalles corresponden a la model card del modelo original de Kotoba Technologies y no se incluyen en la informacion disponible.

## Capacidades

- Transcripcion de voz a texto en japones, con soporte secundario de ingles.
- Procesamiento de fragmentos de audio de hasta 30 segundos por inferencia (ventana fija del encoder).
- Decodificacion greedy determinista, con dos variantes de decoder para utterances cortas (64 tokens) o mas largas (128 tokens).
- Ejecucion local en iOS y macOS mediante Core ML, aprovechando el Neural Engine.
- Prefijo forzado de idioma y tarea, lo que permite fijar explicitamente el idioma de transcripcion.
- No soporta tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento extendido.
- No dispone de marcas de tiempo en la salida (el prefijo fuerza el token de no timestamps).

## Casos de uso

- Transcripcion de notas de voz en apps iOS: el modelo se integra como .mlpackage en una app nativa y transcribe grabaciones de hasta 30 segundos en local, sin enviar audio a servidores y con ello sin coste de API ni problemas de privacidad.
- Subtitulado de reuniones y entrevistas en japones: procesando el audio en ventanas de 30 segundos y encadenando resultados, se obtienen transcripciones para actas o busquedas posteriores en dispositivos macOS.
- Asistentes de voz offline para macOS: la inferencia en el Neural Engine permite dictado en tiempo real dentro de aplicaciones de escritorio sin dependencia de red.
- Accesibilidad para personas con discapacidad auditiva: transcripcion en directo de conversaciones presenciales en japones desde un iPhone, mostrando el texto en pantalla.
- Preprocesado de corpus de audio japones: conversion masiva de archivos de audio a texto en un Mac para tareas de etiquetado, analisis de sentimiento o indexacion de contenido.
- Prototipado rapido de pipelines ASR en entornos Apple: al estar en Core ML, se puede validar el comportamiento del modelo antes de desplegar la version PyTorch del modelo base en produccion, comparando salidas token a token (el autor confirma coincidencia exacta con model.generate()).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta una validacion de equivalencia funcional: la secuencia de tokens generada por el procedimiento Core ML coincide exactamente con la producida por model.generate() de PyTorch cuando se aplica correctamente el prefijo forzado. No se aportan cifras de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM o memoria unificada estimada: en torno a 1.4-1.5 GB para encoder (1.2 GB) mas decoder (227 MB) en fp16, con overhead adicional del runtime Core ML.
- Dispositivos objetivo: iPhone y iPad con Neural Engine (serie A12 en adelante en la practica), asi como Mac con chip Apple Silicon.
- No esta pensado para GPU NVIDIA ni para ejecucion en servidores x86; el formato .mlpackage es exclusivo del ecosistema Apple.
- Opciones de despliegue: Core ML directamente, o a traves de frameworks Apple como Vision, Speech o llamadas desde Swift/Objective-C. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica que el diseno sin cache KV "sigue funcionando a velocidad practica" en el Neural Engine.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kotoba-whisper-v2.0-coreml | no disponible (repo 1.8 GB) | 30 s | ja, en | Apache 2.0 | Core ML |
| kotoba-tech/kotoba-whisper-v2.0 (original) | no disponible | 30 s | ja, en | Apache 2.0 | PyTorch / safetensors |
| OpenAI Whisper large-v3 | 1550 M | 30 s | multilingue (99 idiomas) | MIT | PyTorch, GGUF, Core ML (conversiones de comunidad) |
| OpenAI Whisper small | 244 M | 30 s | multilingue | MIT | PyTorch, GGUF, Core ML |

La comparativa con el modelo original es la mas directa: misma arquitectura y mismos pesos, pero distinto runtime y precision (fp16 en Core ML frente a fp32/fp16 en PyTorch). Frente a Whisper large-v3, kotoba-whisper ofrece especializacion en japones a costa de cobertura linguistica mucho menor.

## Limitaciones y advertencias

- Conversion no oficial: no cuenta con el respaldo de Kotoba Technologies; posibles errores de conversion no estan cubiertos por el equipo original.
- Ventana de audio fija de 30 segundos: audios mas largos requieren segmentacion manual y concatenacion de resultados.
- Sin cache KV: cada paso de decodificacion recalcula la secuencia completa, lo que limita el throughput en utterances largas frente a implementaciones con cache.
- Longitud de salida acotada a 64 o 128 tokens segun el fichero de decoder elegido; transcripciones mas largas exigen trocear la entrada.
- Decodificacion greedy sin beam search: menor calidad potencial en audio ruidoso o con acentos marcados.
- Cobertura linguistica limitada a japones e ingles; no es un modelo multilingue general.
- Riesgo de alucinacion inherente a los modelos Whisper en segmentos de silencio o ruido, con posibilidad de generar texto no presente en el audio.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al ser una conversion de pesos, hereda los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias (transformers, Core ML) en el producto final.
- Solo ejecutable en hardware Apple; no hay ruta de despliegue en servidores Linux o GPU NVIDIA con este formato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/kotoba-whisper-v2.0-coreml
- Modelo base original: https://huggingface.co/kotoba-tech/kotoba-whisper-v2.0
- README en japones: https://huggingface.co/masahiroid/kotoba-whisper-v2.0-coreml/blob/main/README.ja.md
- Documento de seguridad: https://huggingface.co/masahiroid/kotoba-whisper-v2.0-coreml/blob/main/SECURITY.md
- Herramienta de auditoria model-audit-lite: https://github.com/masahiroid/model-audit-lite
