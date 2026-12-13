# iNdioNicarao/Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX es un pack de inferencia en formato ONNX Runtime derivado del modelo de sintesis de voz Qwen3-TTS-12Hz-1.7B-CustomVoice, desarrollado originalmente por el equipo Qwen de Alibaba. Lo publica el usuario iNdioNicarao bajo la etiqueta QWEN TTS Studio y su funcion es ofrecer sintesis de voz offline en CPU con bajo consumo de memoria, sin dependencia de PyTorch en tiempo de ejecucion. Resuelve el problema de desplegar un modelo TTS de 1.700 millones de parametros en equipos sin GPU dedicada, manteniendo la calidad de audio del modelo original.

El pack incluye los pesos cuantizados a Q8 mediante `MatMulNBits` (block_size=128, accuracy_level=4), el decoder de audio en FP32 y las tablas de embeddings en BF16 mapeadas en memoria. El resultado son aproximadamente 2,87 GB en 30 ficheros, frente a los 4,52 GB del modelo original en FP32. Soporta instrucciones de estilo y actuacion en lenguaje natural, y esta orientado a Windows x64 y Windows ARM64 (Snapdragon).

La relevancia actual radica en que permite ejecutar un TTS multilingue de calidad en portatiles y equipos de sobremesa convencionales, con un factor de tiempo real (RTF) de 2,35x y un pico de RAM de 2,58 GiB, lo que lo hace viable para aplicaciones de escritorio, asistentes locales y pipelines de generacion de audio por lotes sin infraestructura GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer TTS con Talker de 28 capas, Code Predictor de 5 capas y decoder de audio a 12 Hz |
| Parametros totales | 1.700 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8 MatMulNBits (block_size=128, accuracy_level=4); decoder en FP32; embeddings en BF16 |
| Idiomas soportados | en, zh, es, fr, de, it, ja, ko, pt, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx`), tablas `.npy` en BF16, tokenizer JSON/BPE |

## Arquitectura y entrenamiento

El modelo base es un sistema TTS con una arquitectura en dos etapas: un componente Talker de 28 capas que genera tokens de codec a 12 Hz y un Code Predictor de 5 capas que refina la prediccion, seguido de un decoder de audio que reconstruye la forma de onda PCM a 24 kHz. La version ONNX preserva el `codec_head` en FP32 para mantener la fidelidad del codec y la deteccion de fin de secuencia (EOS), mientras que el resto de matrices se cuantizan a Q8. Los 15 cabezales del Code Predictor se exportan como operaciones planas independientes para eliminar la sobrecarga de subgrafos `If` en ONNX Runtime.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La model card del pack ONNX no detalla el proceso de entrenamiento del modelo original; unicamente describe el proceso de conversion y cuantizacion. La tokenizacion se realiza sin PyTorch mediante la libreria Rust `tokenizers`, lo que reduce dependencias en produccion.

## Capacidades

- Sintesis de voz multilingue en diez idiomas: ingles, chino, espanol, frances, aleman, italiano, japones, coreano, portugues y ruso.
- Control de estilo y actuacion mediante instrucciones en lenguaje natural (emocion, ritmo, tono).
- Generacion de audio PCM a 24 kHz con decoder de longitud dinamica.
- Inferencia offline en CPU sin PyTorch, usando ONNX Runtime.
- Compatibilidad con Windows x64 y Windows ARM64 (Snapdragon).
- Tokenizacion integrada mediante Rust `tokenizers`, sin dependencia de Python para el preprocesado.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Audiolibros y narracion automatizada: el control de estilo por instrucciones permite ajustar tono y emocion por parrafo, y el bajo consumo de RAM (2,58 GiB) posibilita generar horas de audio en un portatil sin GPU.
- Asistentes de voz locales: al ejecutarse en CPU con ONNX Runtime, se puede integrar en aplicaciones de escritorio que requieran privacidad total, sin enviar texto a servicios en la nube.
- Doctaje y accesibilidad: conversion de documentos a voz en diez idiomas para lectores de pantalla y herramientas de accesibilidad, con latencia RTF de 2,35x adecuada para uso interactivo.
- Localizacion de contenido multimedia: generacion de pistas de voz en espanol, frances, aleman, italiano, portugues o ruso para videos y cursos, manteniendo coherencia de estilo entre clips.
- Pruebas de integracion continua de audio: el pack ONNX permite incluir sintesis de voz en pipelines de CI sin GPU, verificando la salida con metricas WER (0,00% en las pruebas del autor).
- Prototipado de interfaces conversacionales: desarrollo de demos de asistentes y chatbots con voz en equipos de desarrollo estandar, sin necesidad de aprovisionar instancias con GPU.
- Generacion por lotes en servidores de CPU: el RTF de 2,35x y el uso de memoria contenido permiten procesar colas de sintesis en maquinas virtuales sin acelerador.

## Benchmarks y rendimiento

Datos verificados por el autor en CPU x64 con `onnxruntime` y `whisper-large-v3-turbo` para el calculo de WER:

| Metrica | PyTorch FP32 CPU | ONNX Q8 (MatMulNBits) | Mejora |
|---|---|---|---|
| Tamano de descarga | 4,52 GB | 2,87 GB | 36% menor |
| RTF medio (7 clips, EN/RU/ES/FR/ZH + actuacion) | 6,98x | 2,35x | 2,97x mas rapido |
| Pico de RAM (working set) | 11.403 MiB (11,14 GiB) | 2.641 MiB (2,58 GiB) | 4,32x menos RAM |
| WER (whisper-large-v3-turbo) | 0,00% (0/80) | 0,00% (0/80) | +0,00 pp |
| Degeneracion / artefactos | 0/7 | 0/7 | Limpio |

No se han publicado resultados de benchmarks estandar de TTS (MOS, CMOS, SIM) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica, el pack esta disenado para inferencia en CPU. El pico de RAM medido es de 2.641 MiB (2,58 GiB).
- GPU recomendadas: no aplica; el pack es especifico para CPU. Para GPU habria que usar el modelo original en PyTorch.
- Cabe en cualquier equipo consumer con al menos 3 GB de RAM libre; validado en Windows x64 y Windows ARM64 (Snapdragon).
- Opciones de despliegue: ONNX Runtime (runtime principal), con tokenizer Rust `tokenizers`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al tratarse de un modelo TTS y no de un LLM.
- Latencia y throughput: RTF medio de 2,35x en CPU x64, es decir, se necesita aproximadamente 2,35 segundos de computo por cada segundo de audio generado. El rendimiento en ARM64 no se detalla en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX | 1,7B | no disponible | 10 | Apache 2.0 | ONNX Q8 | TTS CPU offline |
| Qwen3-TTS-12Hz-1.7B-CustomVoice (original) | 1,7B | no disponible | 10 | Apache 2.0 | PyTorch safetensors | TTS GPU/CPU |
| Alternativas TTS open source de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de otros modelos TTS comparables en la informacion proporcionada; la comparativa se limita al modelo original frente a su version ONNX cuantizada.

## Limitaciones y advertencias

- El pack esta optimizado exclusivamente para CPU; no se ha validado para ejecucion en GPU mediante ONNX Runtime con providers CUDA o TensorRT.
- La cuantizacion Q8 puede introducir diferencias sutiles en prosodia o timbre respecto al modelo FP32, aunque el autor reporta WER identico y ausencia de artefactos en 7 clips de prueba.
- No se documentan sesgos linguisticos ni de hablante; al ser un modelo TTS, existe riesgo de reproducir sesgos de prosodia o acento presentes en los datos de entrenamiento originales.
- Riesgo de alucinacion o degeneracion en entradas muy largas o con caracteres fuera del vocabulario; el autor solo valida 7 clips y no se especifican limites de longitud de texto.
- La licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribucion al equipo Qwen de Alibaba y al empaquetador iNdioNicarao.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.
- No se dispone de informacion sobre el contexto maximo de texto de entrada ni sobre el comportamiento en idiomas distintos de los diez declarados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
