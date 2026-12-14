# mikasa0231/Irodori-TTS-v4.1-Small-MF-ONNX

## Resumen

Irodori-TTS-v4.1-Small-MF-ONNX es la conversion a formato ONNX del modelo de sintesis de voz Irodori-TTS v4.1 Small MF, desarrollado originalmente por Aratako y convertido por el usuario mikasa0231. Se trata de un sistema text-to-speech en japones que combina un modelo de difusion basado en Diffusion Transformer (DiT) con un codec de audio neural (DACVAE) y un encoder de texto derivado de modernbert-ja-310m. El modelo esta pensado para ejecutarse mediante ONNX Runtime tanto en CPU como en WebGPU, lo que facilita su integracion en aplicaciones de escritorio y servidores ligeros sin depender de PyTorch.

La relevancia de esta version radica en su empaquetado: el repositorio incluye variantes cuantizadas en int8 y fp16 de los componentes principales (DiT, decoder DACVAE) para reducir requisitos de memoria en inferencia, mientras que las versiones en punto flotante se reservan para WebGPU. El pipeline completo cubre prediccion de duracion, codificacion de texto, generacion de latentes de audio mediante difusion y decodificacion a forma de onda. El tamano total del repositorio es de 4,1 GB.

El modelo esta orientado a un caso de uso muy concreto: el servidor `irodori-tts-server` del proyecto Irodori-TTS-csharp, que descarga automaticamente estos pesos y los ejecuta con ONNX Runtime. Su licencia es una combinacion de MIT (Aratako y SB Intuitions) y Apache 2.0 (Meta, para el componente DACVAE), con restricciones eticas adicionales heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) para generacion de latentes + encoder de texto ModernBERT-ja-310m + codec neural DACVAE |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8, fp16, float (sin cuantizar) |
| Idiomas soportados | japones (ja) |
| Licencia | other (MIT y Apache 2.0 combinadas; ver LICENSES/README.md) |
| Formato de pesos | ONNX, safetensors (pesos auxiliares del decoder DACVAE) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de sintesis de voz por difusion. El texto de entrada se procesa con un encoder basado en `sbintuitions/modernbert-ja-310m` junto con capas de proyeccion del modelo base de Aratako. La prediccion de la duracion de la locucion se realiza con un modulo `duration` dedicado. La generacion del audio se lleva a cabo mediante un Diffusion Transformer (DiT) con dos componentes diferenciados: `dit_context` y `dit_step_kv`, que gestionan el contexto de condicionamiento y la cache de clave-valor por paso de difusion. Finalmente, un codec neural DACVAE (derivado de `facebook/dacvae-watermarked` y adaptado por Aratako como `Semantic-DACVAE-Japanese-32dim`) convierte los latentes en forma de onda.

La conversion a ONNX se realizo con el script `tools/onnx_export/export_onnx.py` del proyecto Irodori-TTS-csharp (commit 0036ec1). Los pesos no se han modificado, salvo las variantes con sufijo `_int8` y `_fp16` y los pesos convolucionales de `dacvae_decoder_weights.safetensors`, que se redondearon a int8 o fp16. Las versiones `*_int8.onnx` y `dacvae_decoder_weights.safetensors` estan pensadas para CPU, mientras que las versiones en punto flotante se usan en WebGPU. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) en japones a partir de texto.
- Prediccion de duracion de la locucion mediante modulo dedicado.
- Condicionamiento por caracteristicas de hablante mediante `speaker_encoder` (permite control de timbre o voz de referencia).
- Generacion de audio mediante difusion iterativa con cache KV por paso (`dit_step_kv`).
- Ejecucion en CPU y en WebGPU a traves de ONNX Runtime.
- Integracion con el servidor `irodori-tts-server` del proyecto Irodori-TTS-csharp.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision ni audio de entrada.

## Casos de uso

- Sintesis de voz para aplicaciones de escritorio en japones: el modelo se integra en `irodori-tts-server` con backend ONNX y se invoca mediante `--onnx-dir`, lo que permite anadir lectura de texto en voz alta a aplicaciones C# sin dependencias de PyTorch.
- Generacion de audio en navegador o cliente ligero: las variantes en punto flotante funcionan en WebGPU, habilitando TTS en el cliente sin enviar texto a un servidor externo.
- Servidores de bajo coste en CPU: las variantes `_int8` y los pesos convolucionales redondeados reducen el consumo de memoria y permiten desplegar TTS en maquinas sin GPU dedicada.
- Accesibilidad y lectura de contenido: conversion de articulos, notificaciones o interfaces en japones a voz para usuarios con discapacidad visual.
- Prototipado de asistentes conversacionales en japones: el `speaker_encoder` permite fijar o variar la voz del asistente en funcion del contexto.
- Generacion de locuciones para contenido multimedia: produccion de narraciones en japones para videos, podcasts o audiolibros a partir de guiones de texto.
- Investigacion en modelos de difusion para audio: el repositorio expone los componentes por separado (DiT, duration, speaker encoder, DACVAE), lo que facilita experimentar con cada modulo de forma aislada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 4,1 GB en disco, y las variantes `_int8` y `_fp16` reducen el consumo en memoria respecto a los pesos en punto flotante.
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo soporta ejecucion en WebGPU y en CPU mediante ONNX Runtime.
- Compatibilidad con GPU de consumo: si, mediante las variantes cuantizadas y la ejecucion en CPU; no se especifican modelos concretos de GPU.
- Opciones de despliegue: ONNX Runtime (CPU y WebGPU) a traves de `irodori-tts-server` del proyecto Irodori-TTS-csharp, invocado con `--backend onnx --onnx-dir <carpeta>`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo base es `Aratako/Irodori-TTS-v4.1-Small-MF`, del que esta version es una conversion ONNX con cuantizacion parcial; el encoder de texto deriva de `sbintuitions/modernbert-ja-310m` y el codec de `facebook/dacvae-watermarked`. No se han encontrado comparativas publicadas con otros sistemas TTS en japones en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta japones; no hay soporte multilingue documentado.
- Riesgo de alucinacion o artefactos de audio propio de los modelos de difusion para TTS; no se documentan metricas de calidad.
- Sesgos: no se documentan sesgos especificos, pero el modelo se entrena con datos en japones y puede reflejar sesgos de ese corpus.
- Restricciones eticas heredadas del modelo base: no clonar ni suplantar voces de personas reales (actores de voz, celebridades, figuras publicas) sin consentimiento explicito; no generar deepfakes enganosos ni desinformacion con voz sintetica.
- La voz generada sin audio de referencia puede parecerse accidentalmente a una persona real; no es un comportamiento aprendido intencionadamente.
- Licencia combinada: MIT (Aratako y SB Intuitions) y Apache 2.0 (Meta, DACVAE). El uso comercial esta permitido por ambas licencias, pero deben respetarse las condiciones de atribucion y las restricciones eticas del modelo base.
- Nota sobre DACVAE: la model card de `facebook/dacvae-watermarked` menciona "SAM License" en el texto, pero no existe archivo LICENSE correspondiente; el repositorio lo trata como Apache 2.0 segun los metadatos de Hugging Face y el LICENSE de GitHub.
- La conversion modifica la precision de algunos pesos (int8/fp16), lo que puede afectar ligeramente a la calidad del audio respecto al modelo original.
- El modelo esta disenado para el servidor `irodori-tts-server`; su uso fuera de ese ecosistema requiere gestionar manualmente los archivos ONNX y el tokenizer.
- No se documentan requisitos de contexto ni limites de longitud de texto de entrada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mikasa0231/Irodori-TTS-v4.1-Small-MF-ONNX
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small-MF
- Encoder de texto: https://huggingface.co/sbintuitions/modernbert-ja-310m
- Codec DACVAE (adaptacion japonesa): https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Codec DACVAE original: https://huggingface.co/facebook/dacvae-watermarked
- Proyecto Irodori-TTS-csharp: https://github.com/nmori/irodori-TTS-csharp
- Repositorio DACVAE en GitHub: https://github.com/facebookresearch/dacvae
- Licencias del repositorio: https://huggingface.co/mikasa0231/Irodori-TTS-v4.1-Small-MF-ONNX/blob/main/LICENSES/README.md
