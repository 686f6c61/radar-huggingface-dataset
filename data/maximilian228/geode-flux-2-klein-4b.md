# Maximilian228/Geode-FLUX.2-klein-4B

## Resumen

Geode-FLUX.2-klein-4B es una conversión del modelo de generación de imágenes FLUX.2 [klein] 4B de Black Forest Labs, empaquetada por el proyecto Geode para ejecutarse en dispositivos móviles Android. Se trata de un transformer de flujo rectificado (rectified-flow) destilado a 4 pasos, con 3.900 millones de parámetros y el codificador de texto Qwen3-4B. El objetivo es permitir la generación de imágenes completamente en el dispositivo (procesador, GPU o NPU Snapdragon), sin que ningún dato salga del teléfono.

La relevancia de esta conversión radica en su formato de empaquetado: los pesos están divididos en etapas independientes (codificador de texto, transformer, VAE) de modo que el motor de Geode solo mantiene en memoria la etapa más grande en cada momento. Se ofrecen tres variantes de cuantización (`fp16/`, `int8/` y `npu8/`) con distintos compromisos entre fidelidad, tamaño de descarga y aceleración por NPU. No se ha entrenado ni ajustado ningún peso: es una conversión de precisión y formato de la revisión `e7b7dc27f91deacad38e78976d1f2b499d76a294` del modelo original.

El modelo se distribuye bajo licencia Apache 2.0, con el codificador de texto recortado a las capas 0-26 (de 36) y cuantizado a 4 bits, y el transformer en fp16 o int8 según la variante elegida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de flujo rectificado (rectified-flow DiT) destilado a 4 pasos + codificador de texto Qwen3-4B + VAE |
| Parámetros totales | 3.900 millones (transformer); el codificador de texto Qwen3-4B se incluye recortado a capas 0-26 |
| Parámetros activos | No es MoE |
| Longitud de contexto | No disponible (padding a 512 tokens según el pipeline Flux2KleinPipeline) |
| Tipos de cuantización | fp16, int8 (GPTQ con transformada Walsh-Hadamard-32), npu8 (8 bits + plano de 2 bits), Q4 para el codificador de texto |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (con LICENSE-TAEF2 MIT para el decodificador TAEF2) |
| Formato de pesos | Archivos binarios propietarios de Geode (`.bin`) con manifiesto `geode.json`; no usa safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una conversión del FLUX.2 [klein] 4B de Black Forest Labs, un transformer de flujo rectificado destilado a 4 pasos con 3.900 millones de parámetros y el codificador de texto Qwen3-4B. El pipeline sigue a `Flux2KleinPipeline` de diffusers: plantilla de chat, padding a 512 tokens, planificador FlowMatchEuler con el desplazamiento empírico y ruido de CPU de torch para la semilla. El codificador de texto se recorta a las capas 0-26 (de 36), ya que FLUX.2 [klein] toma los estados ocultos 9, 18 y 27; las capas 27-35, la normalización final y la cabeza LM se descartan.

No se ha entrenado ni ajustado ningún peso en este repositorio: las modificaciones son exclusivamente de precisión y formato. El transformer se almacena en fp16 (error relativo ~1e-8) o, en la variante `int8/`, sus matrices de bloque y `context_embedder` se cuantizan a int8 con una escala fp16 por cada 32 entradas tras una transformada de Walsh-Hadamard normalizada de 32 puntos por grupo; desde el 2 de diciembre de 2026 los códigos los elige GPTQ (por matriz, sobre las entradas del transformer en cada paso de muestreo de 48 prompts de calibración). La variante `npu8/` añade una cuantización específica para la unidad de matriz entera de la NPU Snapdragon (8 bits más un plano de 2 bits) y el codificador de texto en 4 bits en el diseño de la NPU. El VAE se guarda en fp16 y se incluyen los decodificadores TAEF2 (MIT) para previsualización en vivo y el decodificador pequeño de FLUX.2 (Apache-2.0).

## Capacidades

- Generación de texto a imagen (text-to-image) destilada a 4 pasos de muestreo.
- Edición de imágenes con hasta 4 imágenes de referencia, gracias al codificador VAE incluido en `vae_enc_f16.bin`.
- Previsualización en vivo tras cada paso mediante el decodificador TAEF2.
- Ejecución en el dispositivo en procesador, GPU o NPU Snapdragon, sin conexión a red.
- Empaquetado por etapas que permite cargar y liberar codificador de texto, transformer y VAE de forma independiente.
- Soporte de tres niveles de calidad/rendimiento: fp16 (calidad máxima), int8 (menor tamaño) y npu8 (acelerado por NPU).
- Sin capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de audio o vídeo.

## Casos de uso

- Generación de imágenes privada en móvil: el modelo ejecuta todo el pipeline localmente en Android, lo que permite crear ilustraciones o fondos sin transmitir prompts ni imágenes a servidores externos.
- Aplicaciones de edición fotográfica en el dispositivo: el codificador VAE incluido admite hasta 4 imágenes de referencia, útil para modificar o combinar imágenes existentes sin salir del teléfono.
- Prototipado de experiencias de IA generativa en Android: al estar empaquetado para el motor de Geode, sirve para probar text-to-image local en dispositivos con NPU Snapdragon usando la variante `npu8/`.
- Previsualización creativa en tiempo real: el decodificador TAEF2 permite mostrar una vista previa tras cada paso de muestreo, adecuado para interfaces donde el usuario ajusta el prompt y ve el resultado progresivamente.
- Despliegue con presupuesto de almacenamiento limitado: la variante `int8/` (6,7 GB de descarga frente a 10,2 GB de `fp16/`) se adapta a dispositivos con poco espacio, aceptando pequeñas diferencias en texturas finas.
- Evaluación de cuantizaciones en pipelines de imagen: las tres variantes con métricas de PSNR/SSIM frente al original fp32 permiten medir el impacto de int8 y npu8 en un caso concreto antes de integrarlas en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible. El autor sí ofrece comparativas de fidelidad frente a la imagen del original en fp32 (semilla 42, 512×512):

| Variante | Descarga | Transformer | PSNR/SSIM frente a fp32 | Notas |
|---|---|---|---|---|
| `fp16/` | 10,2 GB | fp16, 7,2 GiB | 76 dB / SSIM 1.000 | La misma imagen |
| `int8/` | 6,7 GB | int8 GPTQ, 4,0 GiB | 33-47 dB / SSIM 0,98-0,999 | Texturas finas distintas; antes del 2026-12-02: 30-41 dB |
| `npu8/` | 7,4 GB | 8 bits + plano 2 bits, 4,3 GiB | 20,3 dB / SSIM 0,785 (cadena completa, 12 prompts) | Transformer solo: 47,3 dB frente a 39,9 dB de `int8/` |

## Requisitos de hardware

- VRAM/almacenamiento: la variante `fp16/` requiere 10,2 GB de descarga (transformer de 7,2 GiB); `int8/` 6,7 GB (transformer de 4,0 GiB); `npu8/` 7,4 GB (transformer de 4,3 GiB).
- GPU recomendadas: no disponible para escritorio; el modelo está orientado a Android y al motor de Geode.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: motor propio de Geode para Android; no es compatible con vLLM, llama.cpp, Ollama ni TGI por su formato binario específico.
- Latencia y throughput estimados: no disponibles; la variante `npu8/` está marcada como más rápida en NPU Snapdragon, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|
| Geode-FLUX.2-klein-4B | 3,9 B (transformer) | 4 pasos, padding a 512 tokens | Apache 2.0 | Hugging Face (repo de 26,8 GB) |
| FLUX.2-klein-4B (original) | 3,9 B | 4 pasos | Apache 2.0 | Hugging Face (black-forest-labs) |
| TAEF2 (decodificador) | No disponible | No disponible | MIT | Hugging Face (madebyollin) |

El modelo base FLUX.2-klein-4B es la referencia directa; Geode-FLUX.2-klein-4B se diferencia por el empaquetado por etapas y las cuantizaciones int8/npu8 para móvil, no por arquitectura o rendimiento generativo. No se dispone de comparativas con otros modelos de texto a imagen en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; el comportamiento con otros idiomas no está documentado.
- Riesgo de alucinación visual y errores de coherencia propios de modelos text-to-image de 4 pasos destilados.
- La variante `int8/` altera texturas finas (SSIM 0,98-0,999 frente a fp32); la `npu8/` degrada más los detalles finos en la cadena completa (SSIM 0,785).
- Los archivos tienen formato binario propietario de Geode: no se pueden cargar con frameworks estándar sin conversión.
- La model card remite a la del original de Black Forest Labs para los usos no previstos; conviene revisarla antes de uso comercial.
- Restricciones de licencia: Apache 2.0 para el modelo y el decodificador pequeño de BFL; TAEF2 bajo MIT (Copyright (c) 2023 Ollin Boer Bohan).
- El repositorio ocupa 26,8 GB, de los cuales la aplicación solo descarga una variante.
- Sin datos de latencia, throughput ni requisitos de memoria en dispositivo documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Maximilian228/Geode-FLUX.2-klein-4B
- Modelo original: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Decodificador pequeño de FLUX.2: https://huggingface.co/black-forest-labs/FLUX.2-small-decoder
- TAEF2: https://huggingface.co/madebyollin/taef2
- Proyecto Geode: https://geode.tifu.xyz
