# amekhrishvili/gigaam-v4-onnx

## Resumen

GigaAM-v4 ONNX es una exportación a ONNX Runtime del modelo de reconocimiento automático del habla GigaAM-v4, desarrollado originalmente por el equipo GigaAM de Sber (Salute Developers) y empaquetado por el usuario amekhrishvili (con enlaces a ai-babai) para su ejecución en CPU. El modelo realiza transcripción de voz a texto en ruso (ru) e inglés (en) y ofrece tres variantes funcionales: CTC offline para texto formateado, RNN-T offline para texto formateado y crudo, y RNN-T en streaming con 640 ms de contexto futuro.

El repositorio distribuye los pesos en cuatro precisiones (FP32, FP16 storage, INT8 e INT4), con INT8 como opción por defecto en los directorios del paquete. El repo ocupa 7,0 GB e incluye, además de los grafos ONNX, vocabularios, tokenizadores (modelo BPE para `e2e` y `raw`), manifiestos y scripts cliente en Python. Se trata de un modelo derivado (`base_model: ai-sage/GigaAM-v4`) con licencia MIT.

La relevancia actual es baja en cuanto a tracción (0 descargas y 0 likes al día de la ficha), pero el interés técnico es alto para quien necesite ASR offline en CPU sin GPU, con opciones de cuantización agresiva (INT4/INT8) y un camino experimental hacia Apple Silicon mediante Core ML nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para ASR (encoder + decodificador), variantes CTC y RNN-T (transducer); detalles internos no disponibles en la información proporcionada |
| Parametros totales | no disponible (el repo pesa 7,0 GB incluyendo múltiples precisiones y recetas) |
| Parametros activos | no disponible |
| Longitud de contexto | SECUENCIA: offline CTC admite una única utterance de hasta 30 segundos; offline RNN-T y streaming RNN-T con ventana de 640 ms y contexto futuro de 640 ms; Core ML CTC limitado a ~16 segundos y a 1.600 frames mel |
| Tipos de cuantizacion | FP32, FP16 (storage con cast a FP32 en CPU), INT8 (por defecto), INT4 |
| Idiomas soportados | ru, en |
| Licencia | MIT |
| Formato de pesos | ONNX (onnxruntime); paquetes experimentales empaquetados como Core ML (`mil-fp16`) |
| Libreria | onnxruntime |
| Modelo base | ai-sage/GigaAM-v4 |
| Tamano del repo | 7,0 GB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo original GigaAM-v4, del que esta es una exportación ONNX, es un sistema ASR para ruso e inglés del equipo GigaAM (Salute Developers). La información disponible en la model card indica la presencia de dos cabezas o variantes: CTC y RNN-T (transducer), con modos offline y streaming. La variante streaming de RNN-T mantiene 640 ms de chunk y los dos cabezas de salida en el preview de Core ML. No se han proporcionado en la información disponible detalles sobre tipo de encoder (conformer, transducer, etc.), número de capas, dimensiones internas ni datos del corpus de entrenamiento.

En cuanto al entrenamiento y la postformación, la model card no documenta número de tokens, composición del dataset, ni si se empleó RLHF/DPO u otras técnicas de alineación. Lo que sí se documenta es la ingeniería de exportación: el paquete `rnnt` incluye un `v4_rnnt_mel.npz`, un grafo `v4_rnnt_advance.onnx` (avance de decodificación por CPU) y dos tokenizadores (`e2e` y `raw`) que permiten alternar entre texto formateado y crudo. El paquete FP16 almacena tensores selectos en FP16 y los convierte a FP32 en inferencia CPU para mantener compatibilidad. El preview experimental de Core ML para Apple Silicon añade un encoder FP16 ejecutado en GPU/ANE y deja las features mel y el grafo `advance` en CPU.

## Capacidades

- Transcripción de voz a texto offline de una sola utterance (hasta 30 segundos en CTC, hasta ~16 segundos y 1.600 frames mel en el preview Core ML CTC).
- Decodificación streaming RNN-T con salida parcial y final, con 640 ms de contexto futuro.
- Dos formatos de salida en RNN-T: texto formateado (`e2e`) y texto crudo (`raw`), mediante tokenizadores distintos.
- Reconocimiento en ruso y en inglés (idiomas etiquetados ru y en).
- Ejecución íntegra en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Cuantización configurable a INT4 e INT8 para reducir huella de memoria y latencia en hardware modesto.
- Compatibilidad con el frontend Sherpa NeMo CTC (`--sherpa`) y con el loader `transcribe-rs`.
- Inferencia offline mediante clientes Python incluidos en el repositorio.
- Preview experimental de Core ML nativo en Apple Silicon (encoder FP16 en Core ML, features mel y grafo `advance` en CPU).
- No se documentan en la información disponible capacidades de detección de hablantes, palabras clave, puntuación implícita, traducción, diálogo ni vista/audio multimodal.

## Casos de uso

- Transcripción offline de notas de voz en servidores CPU: el modo CTC permite procesar ficheros WAV de hasta 30 segundos con el paquete `ctc-e2e` y la versión cuantizada INT8, reduciendo costes frente a ASR basado en GPU.
- Subtitulado y transcripción en tiempo real de reuniones: el streaming RNN-T con 640 ms de contexto futuro permite emitir texto parcial y final en aplicaciones de videollamada o captura en vivo.
- Etiquetado masivo de archivos de audio en pipelines de datos: el modo offline RNN-T con el tokenizador `raw` es adecuado para generar transcripciones sin formateo que después se normalizan o se alinean con metadatos.
- Atención al cliente en ruso: el soporte nativo de ruso y los tokens de formato `e2e` simplifican la transcripción de llamadas grabadas para analítica de calidad y búsqueda.
- Aplicaciones de escritorio y móviles con requisitos de privacidad: los grafos ONNX cuantizados a INT4/INT8 y la ejecución en CPU permiten procesar audio localmente sin enviar datos a la nube.
- Integración en pipelines de transcripción con Sherpa ONNX: el modelo ofrece un frontend CTC compatible y un preview Sherpa para Core ML que permiten reutilizar infraestructura de decodificación existente.
- Subtitulado en portátiles Apple Silicon: el preview experimental de Core ML acelera el encoder en el Mac y deja las features mel y el grafo `advance` en CPU, útil para prototipos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio está etiquetado con la métrica `wer`, pero la model card no incluye cifras concretas de WER para los distintos paquetes ni comparativas con modelos similares.

## Requisitos de hardware

- Inferencia en CPU: el diseño está pensado para ONNX Runtime en CPU; INT8 es la precisión por defecto de los directorios del paquete y existe INT4 para minimizar huella.
- GPU: no se requiere GPU; no se documenta soporte de aceleradores CUDA/TensorRT en la información disponible.
- Apple Silicon: preview experimental con Core ML FP16 para el encoder; el resto de etapas permanece en CPU. La compilación del paquete se realiza en el Mac de destino.
- VRAM estimada: no disponible de forma explícita; el repo pesa 7,0 GB con las cuatro precisiones y las recetas, por lo que el peso descargado de un paquete concreto es inferior a esa cifra.
- Despliegue: clientes Python de ONNX Runtime incluidos en el repo; Sherpa ONNX (frontend CTC NeMo y preview Sherpa para Core ML); el cliente CTC puede usar el loader `transcribe-rs`.
- Latencia y throughput: no se publican cifras concretas en la información disponible. El streaming mantiene 640 ms de contexto futuro y el Core ML CTC limita las utterances a ~16 s.
- Dependencias relevantes: se exige Python 3.12 y FFmpeg para los clientes offline; el cliente de streaming acepta WAV mono de 16 kHz y su setup instala el código fuente de GigaAM desde Git.
- Reproducibilidad: se recomienda fijar `revision` a un SHA completo; se citan `huggingface_hub==1.3.5`, `hf-xet==1.8.0`, `typer-slim==0.21.1` y `click==8.2.1`. El setup de macOS de referencia usó Python 3.12.11 y FFmpeg 8.1.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni alternativas comparables en la información disponible. La ficha solo recoge las etiquetas y enlaces del autor.

| Modelo | Parametros | Contexto / streaming | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM-v4 ONNX (este) | no disponible | offline hasta 30 s (CTC); streaming 640 ms (RNN-T) | ru, en | MIT | Hugging Face (repo amekhrishvili/gigaam-v4-onnx) |
| GigaAM-v4 original (ai-sage) | no disponible | según el modelo base | ru, en | MIT (etiqueta de este repo; verificar en el repo base) | Hugging Face (ai-sage/GigaAM-v4) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados: solo ruso e inglés; no se documenta soporte de otros idiomas.
- Límite de duración: las utterances offline están acotadas a 30 segundos en CTC, ~16 segundos y 1.600 frames mel en el preview Core ML CTC, lo que obliga a segmentar audio largo en el cliente.
- Detalles de entrenamiento ausentes: no se publican datos del corpus, sesgos conocidos ni tasas de alucinación; conviene evaluar el WER en el dominio objetivo antes de producción.
- Tracción y mantenimiento: 0 descargas y 0 likes; el repo es un paquete derivado no oficial del modelo base, sin garantía de mantenimiento ni versionado semántico del `main`.
- Reproducibilidad: el ejemplo usa `revision=main`; para resultados estables hay que fijar un SHA completo.
- Preview Core ML: experimental, limitado a Apple Silicon y a las recetas indicadas; depende de una versión fijada de Sherpa ONNX.
- Requisitos de entorno: Python 3.12 y FFmpeg para clientes offline; el cliente de streaming requiere un WAV mono de 16 kHz e instala el código fuente de GigaAM desde Git, lo que introduce una dependencia de red y de build.
- Licencia MIT: permite uso comercial, pero conviene verificar las atribuciones y los términos del modelo base `ai-sage/GigaAM-v4` y de las dependencias de Sherpa ONNX.
- Tamaño del repo: 7,0 GB con todas las precisiones; quien deba desplegar en entornos con poco almacenamiento deberá descargar únicamente el paquete que necesite.

## Enlaces

- Hugging Face: https://huggingface.co/amekhrishvili/gigaam-v4-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Código fuente original: https://github.com/salute-developers/GigaAM
- Proyecto y clientes de inferencia: https://github.com/ai-babai/gigaam-onnx
- Checks de plataforma: https://github.com/ai-babai/gigaam-onnx/blob/main/benchmarks/compatibility/precision-platforms.md
- Sherpa ONNX (preview fijado): https://github.com/ai-babai/sherpa-onnx
- Repo upstream en Hugging Face (referenciado en la model card): https://huggingface.co/ai-babai/gigaam-v4-onnx
