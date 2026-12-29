# Maximilian228/Geode-FLUX.2-klein-4B

## Resumen

Geode-FLUX.2-klein-4B es una conversión optimizada para dispositivos móviles del modelo de generación de imágenes FLUX.2 [klein] 4B de Black Forest Labs, publicada por el usuario Maximilian228 como parte del proyecto Geode. Se trata de un transformer de flujo rectificado destilado a 4 pasos con 3.900 millones de parámetros (3,9 B) y el codificador de texto Qwen3-4B, reorganizado en ficheros independientes por etapa (codificador de texto, transformer y VAE) para que un teléfono Android pueda cargar cada componente, ejecutarlo y liberarlo antes de cargar el siguiente.

El objetivo es ejecutar generación de imágenes completamente en el dispositivo (procesador, GPU o NPU Snapdragon) sin enviar datos a la nube. La conversión no entrena ni ajusta ningún peso: solo reformatea, cuantiza y empaqueta los pesos originales en tres variantes (`fp16/`, `int8/` y `npu8/`) con distintos compromisos entre tamaño, calidad y velocidad.

Su relevancia radica en que demuestra que un modelo de difusión de 3,9 B parámetros puede caber y ejecutarse en hardware móvil mediante cuantización selectiva, transformadas Walsh-Hadamard y empaquetado específico para la unidad matricial de la NPU, manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flujo rectificado (DiT, rectified-flow) destilado a 4 pasos, con codificador de texto Qwen3-4B y VAE |
| Parametros totales | 3,9 B (con el codificador de texto Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (pipeline con padding a 512 tokens) |
| Tipos de cuantizacion | fp16 (transformer 7,2 GiB), int8 por grupo de 32 con transformada Walsh-Hadamard de 32 puntos y GPTQ (4,0 GiB), npu8 (8 bits + plano de 2 bits para NPU Snapdragon, 4,3 GiB); codificador de texto en Q4 (escala E4M3 por 16 valores) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (con TAEF2 bajo licencia MIT) |
| Formato de pesos | Binarios propios de Geode (`.bin`: `dit_f16.bin`, `v2/dit_i8g.bin`, `npu8/dit_img8_c.bin`, `te_q4.bin`, `vae_f16.bin`, etc.) y manifiesto `geode.json`; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es FLUX.2 [klein] 4B de Black Forest Labs, un transformer de flujo rectificado destilado a 4 pasos de muestreo con 3,9 B parámetros, acoplado a un codificador de texto Qwen3-4B y a un VAE. La conversión de Geode no entrena ni ajusta ningún peso: reformatea los pesos originales (revisión `e7b7dc27f91deacad38e78976d1f2b499d76a294`) mediante las herramientas `pack_image.py`, `pack_img8.py`, `pack_te4.py` y `pack_native_image.py`.

Los cambios técnicos principales son: almacenamiento de los pesos del transformer en fp16 desde bf16 (error relativo ~1e-8), cuantización int8 de las matrices por bloque y del `context_embedder` con una escala fp16 por cada 32 entradas tras una transformada Walsh-Hadamard normalizada de 32 puntos (los códigos se eligen con GPTQ en `int8/v2/dit_i8g.bin`, sobre 48 prompts de calibración en cada paso de muestreo), versión `npu8/` con 8 bits más un plano de 2 bits en el diseño que consume la unidad matricial de la NPU Snapdragon, recorte del codificador de texto a las capas 0-26 de 36 (el pipeline usa los estados ocultos 9, 18 y 27) y cuantización a 4 bits de ese codificador. También se incluyen decodificadores auxiliares empaquetados en fp16: el decodificador pequeño de FLUX.2 de BFL (Apache 2.0) y TAEF2 de madebyollin (MIT) para la previsualización por paso. El pipeline sigue la `Flux2KleinPipeline` de diffusers (plantilla de chat, padding a 512 tokens, planificador FlowMatchEuler con desplazamiento empírico y ruido de CPU de torch para la semilla), por lo que una semilla reproduce la imagen del pipeline original salvo la precisión indicada.

## Capacidades

- Generación de imágenes texto-a-imagen (text-to-image) con un pipeline de 4 pasos de muestreo.
- Edición de imágenes con hasta 4 imágenes de referencia (mediante `vae_enc_f16.bin`, añadido el 18 de noviembre de 2026).
- Previsualización en directo tras cada paso de muestreo gracias al decodificador TAEF2 incluido.
- Tres niveles de calidad/rendimiento seleccionables: fp16 (calidad equivalente al original, PSNR 76 dB, SSIM 1,000 a 512² y semilla 42), int8 (texturas finas diferentes, 33-47 dB, SSIM 0,98-0,999) y npu8 (detalles finos más divergentes, 20,3 dB / SSIM 0,785 en cadena completa sobre 12 prompts; su transformer aislado alcanza 47,3 dB frente a 39,9 dB del original).
- Ejecución en el procesador, la GPU o la NPU Snapdragon del teléfono, sin conexión ni envío de datos fuera del dispositivo.
- Formato de texto en inglés exclusivamente según la model card; no se menciona soporte multilingüe ni ninguna otra capacidad como razonamiento, código o audio.

## Casos de uso

- Edición de fotos en el teléfono sin conexión: el modelo permite introducir hasta 4 imágenes de referencia y generar variaciones editadas localmente con el motor Geode, sin subir las fotos a un servidor.
- Generación de imágenes privadas desde el móvil: al ejecutarse en procesador, GPU o NPU del dispositivo, los prompts y resultados permanecen en el teléfono, adecuado para aplicaciones con requisitos de privacidad.
- Integración en una pantalla "Images" de una app Android: la división por etapas (codificador de texto, transformer, VAE) permite cargar y liberar cada componente dentro de la memoria disponible del dispositivo.
- Aceleración mediante NPU en dispositivos Snapdragon: la variante `npu8/` usa el layout de la unidad matricial de la NPU, lo que ofrece una opción más rápida en hardware compatible.
- Prototipado de generación de imágenes en dispositivos con poca memoria: la variante `int8/` (4,0 GiB en el transformer, 6,7 GB de descarga) reduce los requisitos frente a la `fp16/` (10,2 GB de descarga) aceptando diferencias en textura fina.
- Despliegue de un pipeline de difusión de 4 pasos con decodificador ligero (TAEF2) para previsualizaciones rápidas en aplicaciones interactivas, aprovechando que cada paso emite una vista previa.
- Reproducibilidad de experimentos de conversión: el manifiesto `geode.json` incluye tamaños y SHA-256 de cada fichero y tensor, útil para verificar conversiones de modelos de cara a publicación.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.); los únicos datos son de fidelidad frente al original en calidad de imagen (PSNR y SSIM a 512², semilla 42):

| Variante | Transformer | Descarga | PSNR / SSIM frente al original (fp32, semilla 42, 512²) |
|---|---|---|---|
| `fp16/` (por defecto) | fp16, 7,2 GiB | 10,2 GB | 76 dB / SSIM 1,000 |
| `int8/` (opt-in, menor calidad) | int8 GPTQ por 32 con Hadamard-32, 4,0 GiB | 6,7 GB | 33-47 dB / SSIM 0,98-0,999 (antes del 2-12-2026, redondeo al más cercano: 30-41 dB) |
| `npu8/` (opt-in, más rápido, solo NPU) | 8 bits + plano de 2 bits, 4,3 GiB | 7,4 GB | 20,3 dB / SSIM 0,785 en cadena completa sobre 12 prompts; transformer aislado 47,3 dB frente a 39,9 dB del original |

No se han publicado resultados de benchmarks de propósito general en la información disponible.

## Requisitos de hardware

- Diseñado para ejecución en dispositivos Android con el motor propio de Geode; las tres variantes están pensadas para el teléfono, no para GPU de escritorio.
- Variante `fp16/`: transformer de 7,2 GiB y descarga total de 10,2 GB; requiere memoria suficiente para la etapa más grande en un momento dado (la card indica que solo la etapa más grande está en memoria).
- Variante `int8/`: transformer de 4,0 GiB y descarga de 6,7 GB; opción de menor memoria y calidad reducida en texturas.
- Variante `npu8/`: transformer de 4,3 GiB y descarga de 7,4 GB; requiere NPU Snapdragon compatible y es la opción más rápida.
- El codificador de texto Q4 es compartido por `fp16/` e `int8/`; el VAE (fp16), los embeddings y el tokenizador son idénticos en las tres variantes.
- No se proporcionan datos de latencia, throughput ni GPUs de escritorio recomendadas (A100, H100, RTX 4090) en la información disponible.
- Opciones de despliegue: exclusivamente el motor de Geode (manifiesto `geode.json`); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI, formatos que no se usan (binarios `.bin` propios).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|
| Geode-FLUX.2-klein-4B (esta ficha) | 3,9 B | Padding a 512 tokens; 4 pasos de muestreo | Apache 2.0 (TAEF2 MIT) | Hugging Face, motor Geode para Android |
| black-forest-labs/FLUX.2-klein-4B (original) | 3,9 B | Pipeline `Flux2KleinPipeline`, 4 pasos | Apache 2.0 | Hugging Face |
| TAEF2 (madebyollin/taef2) | No disponible | Decodificador ligero, incluido como accesorio | MIT | Hugging Face |
| FLUX.2 small decoder (BFL) | No disponible | Decodificador opcional más rápido | Apache 2.0 | Hugging Face |

No hay más datos comparativos de rendimiento disponibles en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: la model card lista solo inglés (`language: [en]`); no hay soporte multilingüe documentado.
- La variante `int8/` introduce diferencias en texturas finas (SSIM 0,98-0,999) y `npu8/` divergencias en detalles finos, con caída notable en cadena completa (SSIM 0,785).
- La licencia Apache 2.0 permite uso comercial, pero la model card remite a la del original de BFL sobre usos no previstos; consultar la card del modelo base antes de producción.
- El empaquetado es propietario del motor Geode: no es directamente usable con herramientas estándar (safetensors, GGUF, diffusers, vLLM, llama.cpp).
- Repositorio con 0 descargas y 1 like en el momento de la consulta; no hay garantía de mantenimiento ni de soporte comunitario.
- El codificador de texto está recortado a las capas 0-26 de 36 (no sirve como modelo de lenguaje autónomo).
- No se publican datos de latencia, memoria máxima en dispositivo ni benchmarks de calidad perceptual más allá de PSNR/SSIM.
- Aunque la cuantización int8/npu8 se calibra con prompts de referencia, se desconoce el comportamiento fuera de las condiciones medidas (512² y semilla 42).
- El proyecto depende de la app Geode concreta (versiones anteriores a 0.10.13 usan `int8/dit_i8r.bin`); incompatibilidades de versión pueden impedir la carga.

## Enlaces

- Hugging Face: https://huggingface.co/Maximilian228/Geode-FLUX.2-klein-4B
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Proyecto Geode: https://geode.tifu.xyz
- FLUX.2 small decoder: https://huggingface.co/black-forest-labs/FLUX.2-small-decoder
- TAEF2: https://huggingface.co/madebyollin/taef2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
