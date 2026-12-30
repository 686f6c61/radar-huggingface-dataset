# micklee17/t5gemma-2-100m-hk-cantonese

## Resumen

`t5gemma-2-100m-hk-cantonese` es un modelo seq2seq derivado de `google/t5gemma-2-270m-270m` y afinado por el usuario micklee17 para reescribir chino escrito estándar (simplificado o tradicional) en cantonés coloquial hablado con caracteres tradicionales. Con 100,7 millones de parámetros y una arquitectura encoder-decoder de 12 capas de encoder y 4 de decoder, resuelve una tarea muy concreta: convertir texto escrito formal en la variante oral del cantonés de Hong Kong.

Su relevancia práctica está en el despliegue en el borde: el repositorio incluye pesos PyTorch en BF16 (`model.safetensors`) y una exportación ONNX en FP16 de 239,1 MiB, lo que permite inferencia en CPU, GPU, escritorio, móvil y navegador (onnxruntime-web con WASM). Está pensado para frases cortas cotidianas (hasta 64 tokens de origen) y es una alternativa ligera frente a modelos generativos grandes para normalización y transliteración de cantonés.

La licencia es Gemma Terms of Use y el modelo está orientado a producción de bajo coste, prototipado y aplicaciones de accesibilidad lingüística, no a razonamiento general ni a generación libre de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5Gemma-2), 12 capas de encoder / 4 de decoder |
| Parametros totales | 100.730.752 (100,7M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no especificada como ventana formal; recomendado `max_src_tokens=64` para frases cortas |
| Tipos de cuantizacion | BF16 (pesos PyTorch) y FP16 (ONNX); cuantizaciones adicionales no disponibles |
| Idiomas soportados | chino (`zh`) y cantonés (`yue`, caracteres tradicionales) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors (PyTorch BF16) y ONNX FP16 (`onnx/encoder_model_fp16.onnx`, `onnx/decoder_model_fp16.onnx`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de `google/t5gemma-2-270m-270m`, una arquitectura T5Gemma-2 de tipo encoder-decoder. El checkpoint publicado es solo texto: los submódulos de visión (`vision_tower` y `multi_modal_projector`) están ausentes y deben anularse en la carga con `transformers`. El vocabulario está podado a 18k tokens, lo que reduce el tamaño del embedding y del head de salida respecto al modelo base. Los parámetros publicados en el Hub suman 100.730.752.

La model card no documenta el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esos datos no están disponibles. La exportación ONNX incluye caché KV explícita: 12 capas de cross-attention del encoder (`cross_k_0..11`, `cross_v_0..11`) y 4 capas de self-attention del decoder (`past_self_k_0..3`, `past_self_v_0..3`) con `head_dim=256`. La decodificación recomendada es greedy con `no_repeat_ngram_size=3`, `<bos>=2`, `<eos>=1`, `<pad>=0`.

## Capacidades

- Traducción/reescritura de chino escrito estándar (simplificado o tradicional) a cantonés coloquial hablado en caracteres tradicionales.
- Conversión de registro escrito a hablado (written-to-spoken) para frases cotidianas cortas.
- Generación texto a texto (seq2seq) con salida determinista mediante decodificación greedy y control de repeticiones.
- Inferencia en CPU, GPU y navegador mediante ONNX Runtime y ONNX Runtime Web (WASM).
- Integración nativa con la librería `transformers` (`T5Gemma2ForConditionalGeneration`).
- No dispone de visión, audio, tool calling ni modo de razonamiento; la model card no documenta ninguna de esas capacidades.

## Casos de uso

- Subtitulado y doblaje de bajo coste: reescribir guiones en chino estándar a cantonés hablado para vídeos cortos o contenido de redes sociales, usando el modelo en local con ONNX en CPU.
- Aplicaciones web de accesibilidad lingüística: integrar el modelo en el navegador mediante onnxruntime-web (WASM) para que usuarios conviertan texto escrito a cantonés oral sin enviar datos a un servidor.
- Normalización de entradas para asistentes de voz en cantonés: preprocesar texto introducido por escrito antes de pasarlo a un sistema TTS de cantonés, aprovechando las 64 tokens de origen recomendadas.
- Preservación y didáctica del cantonés: herramienta educativa que muestre la versión coloquial de frases formales en tiendas, transporte o trámites de Hong Kong.
- Traducción de menús, señales y avisos breves: sustituir frases formales en paneles o interfaces por su forma oral cantonés para uso en comercios y transporte público.
- Procesamiento por lotes en dispositivos de borde: ejecutar el modelo en Raspberry Pi o portátiles sin GPU dentro de una app de escritorio que traduzca lotes de frases cortas (el ONNX FP16 ocupa 239,1 MiB).
- Prototipado y evaluación comparativa frente al hermano `t5gemma-2-145m-cantonese` en tareas de frases más complejas, para elegir el equilibrio velocidad/calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint PyTorch BF16 ocupa aproximadamente 0,2 GB de pesos; la exportación ONNX FP16 ocupa 239,1 MiB. Por tanto cabe holgadamente en GPU de consumo con 4 GB o más, y también en CPU.
- GPU recomendadas: cualquier GPU NVIDIA con 4 GB o más (RTX 3060, RTX 4090, A100, H100) para lotes de frases cortas; no hay requisitos de GPU de datacenter.
- Encaje en GPU de consumo: sí, en cualquier RTX actual con 4 GB de VRAM o más; también se recomienda ejecución en CPU mediante ONNX Runtime.
- Opciones de despliegue: `transformers` (PyTorch, `T5Gemma2ForConditionalGeneration`), ONNX Runtime en Python, ONNX Runtime Web (WASM) para navegador y aplicaciones de escritorio/móvil.
- Latencia y throughput: no disponibles; la model card solo indica el uso de decodificación greedy con `no_repeat_ngram_size=3` y recomienda el proveedor de ejecución CPU/WASM en lugar de WebGPU para onnxruntime-web.

## Comparativa con modelos similares

| Modelo | Parametros | Capas (E/D) | ONNX FP16 | Contexto recomendado | Licencia | Idoneidad |
|---|---:|---:|---|---|---|---|
| `micklee17/t5gemma-2-100m-cantonese` | 100,7M | 12 / 4 | 239,1 MiB | 64 tokens de origen | Gemma Terms of Use | Equilibrio velocidad/calidad (recomendado) |
| `micklee17/t5gemma-2-145m-cantonese` | 145,3M | 18 / 6 | 325,5 MiB | no disponible | Gemma Terms of Use | Mayor precisión en frases complejas |
| Otras alternativas de traducción a cantonés | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Diseñado para frases cortas: el autor recomienda `max_src_tokens=64`; no se especifica comportamiento en contextos largos.
- El idioma de salida es cantonés con caracteres tradicionales; entradas en chino simplificado funcionan mejor tras una normalización previa de simplificado a tradicional.
- Es un modelo de 100,7M de parámetros centrado en traducción de registro, no en razonamiento ni generación creativa; la probabilidad de salidas poco naturales aumenta en frases complejas.
- Riesgo de alucinación en la reescritura: puede alterar contenido semántico de frases ambiguas; se recomienda revisión humana en contenidos sensibles.
- Sesgos: la model card no documenta sesgos conocidos, pero el ajuste a un dominio de frases cotidianas implica cobertura limitada de registro formal o especializado.
- Licencia: Gemma Terms of Use, con condiciones y restricciones de uso que el desplegador debe revisar antes de producción; no es una licencia permisiva tipo Apache o MIT.
- Checkpoint solo de texto: hay que anular `vision_tower` y `multi_modal_projector` al cargar el modelo en `transformers`; no admite entradas multimodales.
- Para onnxruntime-web se desaconseja WebGPU y se recomienda CPU/WASM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micklee17/t5gemma-2-100m-hk-cantonese
- Modelo relacionado (145M): https://huggingface.co/micklee17/t5gemma-2-145m-cantonese
- Demo en vivo: https://micklee17.github.io/cantonese-transliteration-app/
- Colección de modelos: https://huggingface.co/collections/micklee17/cantonese-t5gemma-2-6b3107a56393c14d173acf53
- Modelo base: https://huggingface.co/google/t5gemma-2-270m-270m
