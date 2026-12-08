# DimQ1/Qwen3-TTS-0.6B-CV-ONNX

## Resumen

Qwen3-TTS-0.6B-CV-ONNX es una distribucion ONNX del modelo de sintesis de voz Qwen3-TTS-12Hz-0.6B-CustomVoice, publicado por el usuario DimQ1. No se trata de un modelo entrenado desde cero, sino de una conversion y cuantizacion del checkpoint original del equipo Qwen, empaquetada para el motor de streaming .NET `qwen3-tts-onnx` sobre ONNX Runtime 1.32. El repositorio incluye tanto el modelo generador (talker) como el decodificador de codec a 12 Hz, con variantes de precision especificas para CPU, CUDA y WebGPU.

El modelo resuelve el problema de desplegar TTS de calidad en entornos donde no se dispone de PyTorch o donde se necesita inferencia en streaming con baja latencia: ofrece variantes int8 y GPTQ de 6 bits, embeddings en fp16 y grafos estaticos optimizados para captura de CUDA graphs y WebGPU. Con 0,6 mil millones de parametros y salida de audio a 12 Hz de codec, esta pensado para sintesis de voz en tiempo real en hardware modesto.

Es relevante porque democratiza el uso de un TTS moderno en GPUs de consumo (se reportan pruebas en una GTX 1660 Ti) y en CPU nativa con AVX2, manteniendo la licencia Apache 2.0 del modelo original. El repo ocupa 5,0 GB e incluye multiples carpetas de precision, voces predefinidas y ficheros de tokenizer y configuracion de runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basada en transformer con codec de audio a 12 Hz (talker + code predictor + decodificador de codec); grafos exportados a ONNX |
| Parametros totales | 0,6 mil millones (0.6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (MatMulNBits) para CUDA y WebGPU; GPTQ 6 bits con act-order y `down_proj` de capa 2 en 8 bits para CPU; embeddings fp16; activaciones int8 en CPU |
| Idiomas soportados | en, ru, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos), embeddings en `.f16.bin`, configuracion `qwen3_tts_onnx.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3-TTS-12Hz-0.6B-CustomVoice, un sistema de sintesis de voz que combina un generador (talker) con un predictor de codec y un decodificador de codec a 12 Hz. Esta distribucion no entrena el modelo: convierte los pesos originales a ONNX y aplica cuantizacion diferenciada por backend. Para CPU se usa un talker int8 con bloques de 16 y un code predictor GPTQ de 6 bits con act-order; para CUDA se emplean MatMulNBits int8 con computo fp16 y grafos explicitos (`talker_explicit.onnx`, `cp_frame_explicit.onnx`) que ejecutan la atencion sin GroupQueryAttention para permitir captura de CUDA graphs; para WebGPU se usa int8 con computo fp32 y un grafo estatico (`cp_frame_static.onnx`) para captura de grafo.

El decodificador de codec se distribuye como un modulo de streaming con variantes `codec_pre`, `codec_post_stream` con estado, y versiones con Snake fusionado y Winograd. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO, ya que la model card remite a las model cards originales de Qwen para esos detalles. La innovacion tecnica destacable es el empaquetado multi-backend con grafos optimizados para captura de grafos en CUDA y WebGPU, orientado a inferencia de baja latencia en streaming.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles, ruso y chino.
- Generacion de audio en streaming con baja latencia de primera respuesta.
- Voces predefinidas y voces mixtas construidas a partir de hablantes integrados (`warm_female`, `deep_male`, `ryan_plus`, entre otras).
- Ejecucion en CPU nativa con AVX2, en CUDA y en WebGPU mediante ONNX Runtime.
- Compatibilidad con el motor .NET `qwen3-tts-onnx` para integracion en aplicaciones de escritorio y servicios.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada; el modelo es exclusivamente TTS.

## Casos de uso

- Lectura por voz en aplicaciones de escritorio .NET: el motor `qwen3-tts-onnx` permite integrar sintesis en streaming directamente en apps Windows, usando la variante CPU q6 sin dependencias de PyTorch.
- Asistentes conversacionales en tiempo real: con una primera respuesta de audio de 122-134 ms en CUDA int8-fp16, el modelo es adecuado para turnos de voz de baja latencia en ingles y ruso.
- Generacion de narracion para contenido multimedia: las voces mixtas predefinidas permiten producir locuciones en tres idiomas con un unico modelo y sin entrenamiento adicional.
- Accesibilidad y lectores de pantalla: la variante CPU con RTF de 1,21 puede ejecutarse en portatiles sin GPU dedicada (probado en i7-10750H) para leer texto en tiempo casi real.
- Despliegue en navegador mediante WebGPU: la variante int8 con RTF de 0,64 y primera respuesta de 297 ms permite TTS en cliente sin servidor dedicado.
- Prototipado e investigacion en TTS: el repositorio incluye todas las precisiones y el codec, lo que facilita comparar calidad (CER/WER) y velocidad entre backends antes de fijar una configuracion de produccion.

## Benchmarks y rendimiento

Datos reportados por el autor con la puerta de calidad Parakeet ASR (6 frases EN/RU x 2 semillas, referencia fp32: CER 1,35 %, WER 2,65 %), sobre GTX 1660 Ti / i7-10750H:

| Configuracion | Stream RTF | Primera respuesta de audio | CER | WER |
|---|---|---|---|---|
| CUDA int8-fp16 | 0,28 | 122-134 ms | 0,48 % | 0,76 % |
| WebGPU int8 | 0,64 | 297 ms | 0,00 % | 0,00 % |
| CPU q6 | 1,21 | 483 ms | 0,63 % | 1,52 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al no ser un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo completo ocupa 5,0 GB, pero cada carpeta de precision se carga por separado y la variante int8-fp16 en CUDA esta pensada para GPUs de consumo.
- GPU probadas por el autor: GTX 1660 Ti (6 GB) con CUDA int8-fp16.
- CPU: i7-10750H con AVX2 para la variante q6.
- Cabe en GPU de consumo: si, segun las pruebas reportadas en GTX 1660 Ti; no se especifican otras GPUs.
- Opciones de despliegue: ONNX Runtime 1.32 con backends CPU, CUDA y WebGPU; motor .NET `qwen3-tts-onnx`; descarga via `hf download`.
- Latencia y throughput: RTF de 0,28 (CUDA), 0,64 (WebGPU) y 1,21 (CPU); primera respuesta de 122-134 ms, 297 ms y 483 ms respectivamente.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni especificaciones de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo original Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice, del que esta distribucion es una conversion ONNX cuantizada con la misma licencia Apache 2.0; no se han publicado comparativas con otros TTS en la model card.

## Limitaciones y advertencias

- Solo soporta ingles, ruso y chino; no se documenta castellano.
- El modelo es exclusivamente TTS: no acepta audio de entrada ni realiza otras tareas.
- Los benchmarks de calidad se basan en 6 frases EN/RU con la puerta Parakeet ASR; la cobertura es limitada y no incluye chino.
- Los resultados de CER/WER son relativos a una referencia fp32 y no a audio humano, por lo que no miden naturalidad percibida.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser TTS, el riesgo principal es la pronunciacion incorrecta o artefactos de audio, no la generacion de texto falso.
- La licencia Apache 2.0 permite uso comercial, pero se remite a las model cards originales de Qwen para detalles y uso previsto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y esta creado y actualizado el mismo dia (2026-12-08); no hay evidencia de uso en produccion.
- Las variantes CUDA y WebGPU dependen de grafos especificos y de ONNX Runtime 1.32; cambios de version pueden requerir reexportacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DimQ1/Qwen3-TTS-0.6B-CV-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Tokenizer base: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- Motor .NET: https://github.com/DimQ1/qwen3-tts-onnx
