# JakeJamesDev/Kokoro-82M-v1.0-ONNX-Formamorph

## Resumen

Kokoro-82M-v1.0-ONNX-Formamorph es una exportacion ONNX en fp32 del modelo de sintesis de voz Kokoro-82M v1.0, desarrollado originalmente por hexgrad y exportado a ONNX por onnx-community. Este repositorio, mantenido por JakeJamesDev, no entrena ni ajusta pesos: aplica una unica modificacion en el grafo de computacion para corregir un fallo de inferencia observado en determinadas tarjetas graficas AMD al ejecutar el modelo con onnxruntime-web sobre WebGPU. El problema se manifiesta como audio distorsionado con zumbidos, manteniendo el ritmo correcto pero alterando el tono.

La causa identificada es la segunda capa de sobremuestreo del vocoder, concretamente el nodo ConvTranspose `/decoder/decoder/generator/ups.1/ConvTranspose` (kernel 12, stride 6, padding 3), cuya salida es incorrecta en hardware afectado pese a recibir una entrada correcta. La solucion reescribe esa unica capa como una secuencia equivalente de operaciones (Unsqueeze, Pad, Reshape, Transpose, Slice y Conv) que produce el mismo resultado numerico pero evita el camino problematico del backend.

El modelo base Kokoro-82M es un TTS de 82 millones de parametros basado en la arquitectura StyleTTS 2, con licencia Apache-2.0. Este repositorio es relevante para desarrolladores que despliegan TTS en navegador con transformers.js o kokoro-js sobre WebGPU y encuentran artefactos de audio en GPUs AMD concretas. El paquete incluye unicamente el archivo ONNX fp32; las voces deben cargarse por separado desde el repositorio oficial de onnx-community.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 (TTS), exportada a ONNX |
| Parametros totales | 82M (modelo base Kokoro-82M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | solo fp32 en este repositorio (el base ofrece otras variantes ONNX) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fp32, 325.534.541 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es Kokoro-82M, un sistema de sintesis de voz basado en StyleTTS 2 (Li et al., arXiv:2306.07691). La arquitectura combina un codificador de estilo, un decodificador y un vocoder con multiples capas ConvTranspose para el sobremuestreo de la senal. Este repositorio no entrena ni ajusta pesos: los tensores de pesos y sesgos son identicos a los del modelo original. La unica modificacion es estructural: la capa ConvTranspose 1-D de kernel 12, stride 6 y padding 3 se sustituye por una composicion equivalente de nodos (insercion de ceros, reordenacion y convolucion estandar con padding 8 y 3), que lee los mismos tensores in situ.

La validacion incluida en la model card indica que en CPU el archivo parcheado y el oficial producen audio identico (error relativo 1.3e-6, atribuible a redondeo en coma flotante). En una GPU sin el fallo (RTX 4090), ambos archivos se desvian de la salida CPU en la misma magnitud y se ejecutan a la misma velocidad. No se documentan datos de entrenamiento adicionales, tokens, ni procesos de RLHF/DPO, ya que no se realizo entrenamiento alguno en este repositorio.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en ingles.
- Generacion de audio con estilo controlable mediante embeddings de voz (las voces se cargan desde el repositorio oficial `onnx-community/Kokoro-82M-v1.0-ONNX`, carpeta `voices/`).
- Ejecucion en navegador mediante transformers.js, kokoro-js y onnxruntime-web con backend WebGPU o CPU.
- Compatibilidad con el mismo flujo de carga que el archivo ONNX oficial (misma API `KokoroTTS.from_pretrained`).
- Correccion de artefactos de audio en GPUs AMD afectadas por el fallo del ConvTranspose.
- No soporta tool calling, agentes, vision, audio de entrada, razonamiento multi-paso ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Sintesis de voz en aplicaciones web: integracion con kokoro-js y WebGPU para generar audio en el navegador sin backend, usando este archivo cuando el hardware del usuario sea una GPU AMD afectada por el fallo del ConvTranspose.
- Lectura accesible de contenido: conversion de articulos, documentacion o interfaces a voz en ingles para usuarios con discapacidad visual, ejecutandose localmente en el cliente.
- Narracion de asistentes conversacionales: generacion de respuestas habladas en ingles dentro de chatbots web, con carga de voces desde el repositorio oficial.
- Pruebas de regresion en pipelines de audio: uso del checksum SHA-256 documentado para verificar que el archivo parcheado produce audio equivalente al oficial en CPU.
- Prototipado de TTS en dispositivos de gama consumer: despliegue en equipos con GPU AMD Radeon RX 9070 XT u otras afectadas, donde el archivo oficial genera zumbidos y este produce audio limpio.
- Educacion y demos interactivas: generacion de voz en tiempo real en notebooks o demos web que requieran inferencia sin servidor dedicado, aprovechando el tamano reducido (0.3 GB de repositorio).
- Investigacion sobre portabilidad ONNX: referencia de como reescribir una capa problematica manteniendo equivalencia numerica, reproducible mediante `scripts/patchKokoroModel.mjs`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta una validacion de equivalencia numerica: error relativo de 1.3e-6 entre el archivo parcheado y el oficial en CPU, y comportamiento identico en velocidad y desviacion respecto a CPU en una GeForce RTX 4090.

## Requisitos de hardware

- VRAM estimada: el archivo ONNX fp32 ocupa aproximadamente 325 MB; la inferencia requiere espacio adicional para activaciones, no cuantificado en la informacion disponible.
- GPU recomendadas: cualquier GPU compatible con WebGPU; se ha verificado funcionamiento en Radeon RX 9070 XT (hardware afectado por el fallo) y GeForce RTX 4090 (hardware sin el fallo).
- Cabe en GPU consumer: si, dado el tamano reducido del modelo (82M de parametros, fp32 de ~325 MB).
- Opciones de despliegue: transformers.js, kokoro-js, onnxruntime-web con backend WebGPU o CPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo TTS).
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card indica que en RTX 4090 ambos archivos (oficial y parcheado) se ejecutan a la misma velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Kokoro-82M-v1.0-ONNX-Formamorph (este) | 82M | no disponible | en | Apache-2.0 | ONNX fp32 | Parche de una capa para GPUs AMD |
| hexgrad/Kokoro-82M (original) | 82M | no disponible | en | Apache-2.0 | safetensors / otros | Modelo base sin parche |
| onnx-community/Kokoro-82M-v1.0-ONNX | 82M | no disponible | en | Apache-2.0 | ONNX (varias precisiones) | Exportacion oficial; presenta el fallo en GPUs AMD afectadas |

No se dispone de datos de benchmarks para comparar rendimiento cualitativo con otras alternativas TTS en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- No es un modelo original: los pesos son identicos a Kokoro-82M v1.0; cualquier sesgo o limitacion del modelo base se hereda.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero la calidad de sintesis depende de la voz cargada y del texto de entrada; no se documentan evaluaciones de naturalidad.
- El repositorio no incluye voces; es necesario cargarlas desde `voices/` en `onnx-community/Kokoro-82M-v1.0-ONNX`.
- Solo se distribuye la variante fp32; no hay cuantizaciones en este repositorio.
- La correccion esta dirigida especificamente a un fallo de onnxruntime-web sobre WebGPU en ciertas GPUs AMD; en otros backends o hardware el archivo oficial puede ser suficiente.
- El repositorio no esta afiliado ni respaldado por hexgrad ni por onnx-community.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base y de las voces utilizadas.
- El checksum SHA-256 del archivo esta documentado y permite verificar integridad; no se documentan otras garantias de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JakeJamesDev/Kokoro-82M-v1.0-ONNX-Formamorph
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Exportacion ONNX oficial: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Paper StyleTTS 2: https://arxiv.org/abs/2306.07691
- Repositorio Formamorph (script de parcheo): https://github.com/JakeJamesDev/formamorph
- Paquete kokoro-js: https://www.npmjs.com/package/kokoro-js
