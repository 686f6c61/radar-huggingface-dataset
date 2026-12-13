# Maximilian228/Geode-FLUX.2-klein-4B

## Resumen

Geode-FLUX.2-klein-4B es una conversión del modelo de generación de imágenes FLUX.2 [klein] 4B de Black Forest Labs, empaquetada por el proyecto Geode para su ejecución en dispositivos móviles Android. El modelo original es un transformer de flujo rectificado destilado a 4 pasos, con 3.900 millones de parámetros y un codificador de texto Qwen3-4B. Esta versión reorganiza los pesos en archivos separados por etapa (codificador de texto, transformer y VAE) para que el teléfono cargue cada componente, lo ejecute y libere la memoria antes de cargar el siguiente, de modo que solo la etapa más grande reside en memoria en cada momento.

La relevancia de esta conversión radica en que permite ejecutar un modelo de difusión de calidad en hardware de consumo sin conexión a la nube: todo el proceso ocurre en el dispositivo, sin enviar datos a servidores externos. El motor propio de Geode puede aprovechar la CPU, la GPU integrada (Adreno o Mali) o la NPU Snapdragon del teléfono. Se ofrecen dos variantes de pesos: una en fp16 (por defecto, 10,2 GB de descarga) y otra en int8 con cuantización GPTQ (6,7 GB, con pérdida de calidad en texturas finas).

La licencia Apache-2.0 del modelo original se mantiene, y la model card documenta los cambios respecto al checkpoint de origen, incluyendo la conversión de bf16 a fp16, la cuantización del codificador de texto a 4 bits (recortado a las capas 0-26 de 36) y la inclusión de decodificadores auxiliares (TAEF2 para vista previa y el decodificador pequeño de FLUX.2). No se ha entrenado ni ajustado ningún peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flujo rectificado (rectified-flow DiT) destilado a 4 pasos, con codificador de texto Qwen3-4B y VAE |
| Parametros totales | 3.900 millones (transformer); el codificador de texto Qwen3-4B se incluye por separado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de texto a imagen; el codificador de texto se rellena a 512 tokens) |
| Tipos de cuantizacion | fp16 (transformer, VAE, decodificadores), int8 con GPTQ y Hadamard-32 (transformer, variante opt-in), 4 bits con escala E4M3 por 16 valores (codificador de texto) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (modelo original y conversión); TAEF2 bajo MIT |
| Formato de pesos | Archivos binarios propietarios de Geode (.bin): `dit_f16.bin`, `v2/dit_i8g.bin`, `te_q4.bin`, `vae_f16.bin`, `vae_enc_f16.bin`, `taef2_f16.bin`, `vae_small_f16.bin`, `embed.bin`, `tokenizer.bin` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de difusión de flujo rectificado (rectified-flow) destilado para generar imágenes en 4 pasos de muestreo. La canalización sigue la implementación `Flux2KleinPipeline` de diffusers: plantilla de chat, relleno a 512 tokens, planificador FlowMatchEuler con el desplazamiento empírico y ruido de CPU de torch para una semilla determinada. El codificador de texto es Qwen3-4B, del que solo se conservan las capas 0-26 (de 36), ya que el pipeline de FLUX.2 [klein] toma los estados ocultos 9, 18 y 27; las capas 27-35, la normalización final y la cabeza LM se descartan.

La conversión realizada por Geode no entrena ni ajusta pesos. Los cambios documentados incluyen: almacenamiento de los pesos bf16 del transformer como fp16 (error relativo ~1e-8); cuantización int8 de las matrices de los bloques y del `context_embedder` con una escala fp16 por cada 32 entradas tras una transformada de Walsh-Hadamard normalizada de 32 puntos (los códigos se eligen por GPTQ en la versión `v2/dit_i8g.bin`, con redondeo al más cercano en versiones anteriores); cuantización a 4 bits del codificador de texto con escala E4M3 por cada 16 valores; y conversión del VAE y de los decodificadores auxiliares a fp16. Se incluyen además el codificador del VAE (para edición con hasta 4 imágenes de referencia), el decodificador pequeño de FLUX.2 de BFL y el decodificador TAEF2 de Ollin Boer Bohan para vista previa en vivo.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en resoluciones de 512x512 y 1024x1024, con 4 pasos de muestreo.
- Edición de imágenes con hasta 4 imágenes de referencia, gracias al codificador del VAE incluido (`vae_enc_f16.bin`).
- Vista previa en vivo tras cada paso de muestreo mediante el decodificador TAEF2.
- Decodificación rápida opcional con el decodificador pequeño de FLUX.2 de BFL.
- Ejecución en el dispositivo (on-device) en Android, sin conexión a la nube, usando CPU, GPU (Adreno 7xx o superior, Mali) o NPU Snapdragon.
- Determinismo por semilla: una semilla produce la misma imagen que el pipeline original dentro de la precisión indicada.
- Soporte de dos variantes de pesos (fp16 e int8) con la misma arquitectura de canalización.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.

## Casos de uso

- Generación de imágenes offline en Android: la aplicación Geode descarga el paquete y ejecuta el modelo íntegramente en el teléfono, útil en entornos sin conectividad o con requisitos de privacidad estrictos, ya que ningún dato sale del dispositivo.
- Edición de imágenes con referencias en el móvil: el codificador del VAE permite editar una imagen aportando hasta 4 referencias; en un RedMagic 10 Pro con NPU, una edición con una referencia tarda unos 23 s.
- Creación rápida de bocetos y previsualizaciones: con la NPU Snapdragon 8 Elite, una imagen de 512x512 se genera en 11-12 s, lo que permite iterar prompts con rapidez en un flujo de trabajo creativo móvil.
- Aplicaciones de privacidad por diseño: al no requerir servidor, encaja en apps de mensajería o notas que generan ilustraciones sin exponer el contenido del usuario a terceros.
- Prototipado de pipelines de difusión en hardware de consumo: investigadores pueden validar la canalización FlowMatchEuler y el comportamiento de la cuantización int8 (PSNR 33-47 dB, SSIM 0.98-0.999) sin acceso a GPU de datacenter.
- Despliegue en dispositivos de gama media: en un Redmi Note 9 Pro (Snapdragon 720G, 6 GB) se generan imágenes de 256x256 en 2,5-10 minutos, lo que sirve para casos de uso no interactivos o por lotes en segundo plano.
- Integración en aplicaciones Android mediante el motor de Geode: el manifiesto `geode.json` incluye tamaños y SHA-256 de cada archivo, lo que facilita la verificación de integridad en la descarga y el despliegue.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la conversión respecto al modelo original (fp32 en torch, semilla 42, 4 pasos), no benchmarks estándar de calidad de imagen (FID, CLIP score, etc.):

| Comparación | PSNR / SSIM |
|---|---|
| Transformer fp16 vs original (512²) | 76 dB PSNR, SSIM 1.000 (imagen idéntica) |
| Transformer int8 GPTQ (`v2/dit_i8g.bin`), embeddings originales, p0 512² | 47,09 dB / 0,9992 |
| Transformer int8 GPTQ, p1 512² | 33,47 dB / 0,9 (dato truncado en la información disponible) |
| Transformer int8 GPTQ, p2 512² | No disponible (truncado) |
| Transformer int8 GPTQ, p3 1024² | No disponible (truncado) |
| Transformer int8 redondeo al más cercano (antes de 2026-12-02) | 30-41 dB, SSIM 0,98-0,999 |

No se han publicado resultados de benchmarks estándar de generación de imágenes (FID, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el paquete fp16 ocupa 10,2 GB de descarga (transformer fp16 de 7,2 GiB); el paquete int8 ocupa 6,7 GB (transformer int8 de 4,0 GiB). La carga por etapas evita mantener todo en memoria a la vez.
- Dispositivos medidos: RedMagic 10 Pro (Snapdragon 8 Elite) genera 512x512 en 11-12 s con las tres etapas en NPU (por defecto), 23 s con una imagen de referencia para edición y 94 s con todo en CPU (paquete int8).
- Dispositivos de gama media: Redmi Note 9 Pro (Snapdragon 720G, 6 GB) tarda 2,5-10 minutos en una imagen de 256x256, según la temperatura del teléfono.
- GPU integradas: Adreno 7xx o superior, o Mali, en teléfonos sin NPU; en su defecto, CPU.
- Opciones de despliegue: motor propio de Geode en Android (CPU, GPU o NPU Snapdragon); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato de pesos es propietario (.bin) y el target es móvil.
- Latencia y throughput: los tiempos citados son de extremo a extremo (prompt a imagen); no se proporcionan métricas de throughput por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| Geode-FLUX.2-klein-4B (esta ficha) | 3.900 M (transformer) + Qwen3-4B | 512² y 1024², 4 pasos | Apache-2.0 | Hugging Face, formato .bin para Geode |
| FLUX.2 [klein] 4B (original, BFL) | 3.900 M | 512² y 1024², 4 pasos | Apache-2.0 | Hugging Face (black-forest-labs/FLUX.2-klein-4B) |
| FLUX.2 small decoder (BFL) | No disponible | Decodificador auxiliar | Apache-2.0 | Hugging Face (black-forest-labs/FLUX.2-small-decoder) |
| TAEF2 (madebyollin) | No disponible | Decodificador de vista previa | MIT | Hugging Face (madebyollin/taef2) |

No se dispone de datos de benchmarks comparativos de calidad de imagen entre estos modelos en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo soporta inglés (`language: [en]`); no se documentan capacidades multilingües.
- La variante int8 pierde calidad en texturas finas (PSNR 33-47 dB, SSIM 0,98-0,999 frente al original), por lo que no es adecuada cuando se requiere fidelidad máxima.
- El formato de pesos es propietario de Geode (.bin); no es directamente usable con diffusers, vLLM u otras herramientas estándar sin conversión.
- El modelo está pensado para ejecución en Android; no se documenta soporte para otros sistemas operativos ni para GPU de escritorio.
- La model card remite a las restricciones de uso del modelo original de BFL: no se permite contenido que viole la ley, explotación o daño a menores, contenido engañoso o fraudulento, acoso ni imágenes íntimas no consentidas.
- Riesgo de alucinación visual y de sesgos inherentes al dataset de entrenamiento del modelo original; no se documentan análisis de sesgo específicos en esta conversión.
- El rendimiento depende fuertemente del hardware: en dispositivos de gama media los tiempos pueden superar los varios minutos por imagen.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se han entrenado ni ajustado pesos; cualquier mejora o corrección debe provenir del modelo base de BFL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maximilian228/Geode-FLUX.2-klein-4B
- Modelo base FLUX.2 [klein] 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Decodificador pequeño de FLUX.2: https://huggingface.co/black-forest-labs/FLUX.2-small-decoder
- TAEF2: https://huggingface.co/madebyollin/taef2
- Proyecto Geode: https://geode.tifu.xyz
