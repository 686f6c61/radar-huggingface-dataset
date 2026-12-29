# ImmortalPie/Pie-H3-Fast24-MT-VAE

## Resumen

Pie-H3-Fast24-MT-VAE es un VAE de vídeo en un único archivo safetensors para ComfyUI, derivado del ecosistema MiniMax H3. Lo publica el usuario ImmortalPie sobre la base de Efficient-Large-Model/Sol-H3-VAE y lovartai/H3-VAE-MT, y su propósito es acelerar la fase de decodificación latente→píxel de los pipelines de generación de vídeo (text-to-video, image-to-video, reference-to-video y video-to-video) sin sacrificar calidad visual.

La clave técnica es un decodificador ViT3D no causal de 24 capas destilado frente al profesor H3-VAE-MT de 36 capas, cuantizado nativamente en int8 con el formato `int8_convrot` de `comfy_kitchen`, e incluye además el encoder completo de 116 tensores de MiniMax H3 en el mismo archivo. El resultado son 1.87 GiB en disco (frente a 2.62 GiB del VAE de referencia INT8 y 6.03 GiB del decodificador FP32) y una decodificación de 124 fotogramas a 896×1184 en 2.0–2.2 s sobre una RTX 5090, aproximadamente 2.7–3.0 veces más rápida que la referencia de 36 capas.

Su relevancia es práctica: permite usar el nodo estándar Load VAE de ComfyUI sin nodos personalizados, manteniendo el encoder completo para todos los modos de condicionamiento y reduciendo el tiempo de la fase VAE de un ciclo completo de generación a 1 MP de 7.5–8.4 s a 3.6–3.9 s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE de vídeo con decodificador ViT3D no causal de 24 capas y encoder MiniMax H3 completo (116 tensores) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; ventana temporal validada con 124 fotogramas) |
| Tipos de cuantizacion | int8_convrot nativo (comfy_kitchen); referencias de comparacion en FP16 y FP32 |
| Idiomas soportados | no disponible (modelo de vídeo, no de texto) |
| Licencia | minimax-h3-community-license-agreement (etiquetada como "other") |
| Formato de pesos | safetensors (archivo único, 1.87 GiB) |

## Arquitectura y entrenamiento

El modelo es un VAE de vídeo para el espacio latente de MiniMax H3. El decodificador es una arquitectura ViT3D no causal de 24 capas, tomada de la base `fast_h3_vae_v2_24l`, y se ha ajustado por destilación usando el VAE-MT de 36 capas como profesor. El encoder incluye los 116 tensores del encoder oficial de MiniMax H3, lo que permite que el archivo funcione de forma autónoma en T2V, I2V, Ref2V y V2V dentro del nodo Load VAE estándar de ComfyUI.

La cuantización utiliza `int8_convrot` de `comfy_kitchen`, con una pérdida de cuantización declarada de aproximadamente 0.002 dB frente a BF16. Se publican dos variantes del mismo tamaño: `crisp`, orientada a máxima nitidez perceptual (VMAF 90.75, 97.1 % de la nitidez del profesor MT), y `smooth`, con mayor PSNR bruto (43.95 dB) y 94.0 % de la nitidez del profesor. No se detallan en la información disponible el número de pasos de destilación, la composición del conjunto de datos de ajuste ni si se emplearon técnicas de alineación como RLHF o DPO.

## Capacidades

- Decodificación de latentes de vídeo a píxeles en pipelines de text-to-video, image-to-video, reference-to-video y video-to-video.
- Codificación de vídeo a latentes gracias al encoder completo de MiniMax H3 incluido en el archivo.
- Compatibilidad directa con el nodo Load VAE estándar de ComfyUI, sin nodos personalizados.
- Cuantización int8 nativa con pérdida despreciable frente a BF16 (≈0.002 dB).
- Dos perfiles de salida intercambiables: `crisp` (mayor detalle en poros, pestañas, cabello, tejido y neón) y `smooth` (mayor PSNR y grano más suave).
- Estabilidad temporal verificada en 124 fotogramas con una dispersión de PSNR mínima-máxima de ≈2.1 dB y sin picos de parpadeo.
- Fidelidad de croma alta (SSIM U/V > 0.993) y ausencia de halo o sobrenitidez.
- Soporte de offload automático de VAE en flujos con memoria limitada.

## Casos de uso

- Generación T2V en producción con ComfyUI: al sustituir el VAE de referencia por este archivo en el nodo Load VAE, la decodificación de 124 fotogramas a 1 MP pasa de 5.4–6.1 s a 2.0–2.2 s, lo que reduce el tiempo total de un ciclo de 41–44 s a 37–38 s.
- Flujos I2V con condicionamiento por imagen: el encoder completo incluido permite codificar la imagen de referencia sin cargar un segundo archivo de VAE.
- Ref2V sin imágenes de referencia (modo validado por el autor): funciona con el mismo archivo y mantiene el pico de VRAM del flujo completo en 27.1–27.3 GB sobre 31.8 GB en una RTX 5090.
- Extensiones de vídeo y V2V de 1 a 3 turnos: la variante `crisp` conserva el 97.1 % de la energía de alta frecuencia del profesor, adecuada para mantener detalle en piel, cabello y tejidos tras varias pasadas.
- Bucles V2V de 3 a 5 turnos o más: la variante `smooth`, con 94.0 % de nitidez y mayor PSNR (43.95 dB), evita la acumulación de artefactos de sobrenitidez en iteraciones sucesivas.
- Despliegue en entornos con VRAM ajustada: el archivo de 1.87 GiB reduce la huella del VAE un 29 % respecto a la referencia INT8 de 36 capas y un 69 % respecto al decodificador FP32 (6.03 GiB).
- Prototipado e investigación en generación de vídeo: la licencia comunitaria y el formato de archivo único facilitan pruebas comparativas de calidad (VMAF, PSNR, SSIM) frente a otros VAE del ecosistema H3.

## Benchmarks y rendimiento

Decodificación en vivo en ComfyUI sobre RTX 5090, 124 fotogramas a 896×1184, flujo Ref2V con DiT INT8 de 18.81 GB y audio VAE FP32:

| VAE | Tamano | Carga en caliente | Decodificacion | Offload | Fase VAE total | Pico VRAM | Fin a fin |
|---|---:|---:|---:|---:|---:|---:|---:|
| minimax_h3_mt_video_vae_int8_convrot (36L, ref.) | 2.62 GiB | 0.42–0.51 s | 5.42–6.06 s | 1.64–1.79 s | 7.48–8.36 s | 25.3 / 31.8 GB | 41.26–44.30 s |
| pie_h3_fast24_mt_crisp_int8_convrot_fullenc | 1.87 GiB | 0.34 s | 2.01–2.18 s | 1.50 s | 3.85 s | 27.2–27.3 / 31.8 GB | 38.28 s |
| pie_h3_fast24_mt_int8_convrot_fullenc | 1.87 GiB | 0.30 s | 2.00–2.27 s | 1.28 s | 3.58 s | 27.1–27.2 / 31.8 GB | 36.81 s |

Calidad frente a la referencia MT en una prueba de estrés de semilla fija (124 fotogramas, 896×1184, MP4 con FFmpeg):

| Metrica | minimax_h3_mt (ref.) | fast24_mt_crisp | fast24_mt_smooth |
|---|---:|---:|---:|
| Tiempo de decodificacion | 6.06 s | 2.18 s (2.78×) | 2.27 s (2.67×) |
| VMAF frente a MT | 100 | 90.75 | 90.07 |
| PSNR frente a MT (media / min-max) | infinito | 43.87 dB (42.96–45.15) | 43.95 dB (43.07–45.20) |
| SSIM (All / Y / U / V) | 1.0000 | 0.9846 (0.9804 / 0.9931 / 0.9928) | 0.9847 (0.9805 / 0.9931 / 0.9928) |
| Nitidez de paso alto (media Laplaciana) | 1.2594 (100 %) | 1.2233 (97.1 %) | 1.1840 (94.0 %) |
| Actividad temporal (diferencia entre fotogramas) | 3.3591 (100 %) | 3.3493 (99.7 %) | 3.2969 (98.1 %) |
| Bitrate MP4 | 5,851 kbps | 6,072 kbps | 5,913 kbps |

Otras cifras publicadas por el autor: 37.98–38.04 dB de PSNR en tensores de prueba no vistos con el modelo base de 24 capas sin destilar, es decir, +1.2 dB respecto a esa base; 49.19 dB de PSNR y 0.9929 de SSIM entre `crisp` y `smooth`; y una comparación de tiempo de decodificación de 2.0–2.2 s frente a 11.97 s del stock FP16 (6.2× más rápido) y 1.99 s del `lightvae_lite` de 12 capas, este último con bloques de parche 16×16 visibles.

## Requisitos de hardware

- El archivo pesa 1.87 GiB (2.00 GB), por lo que cabe en cualquier GPU de consumo con al menos 4 GB de VRAM si se usa aislado, y en tarjetas de gama media (RTX 3060, 4060, 4070) en flujos con offload.
- Con el flujo completo de MiniMax H3 a 896×1184 y 124 fotogramas, el pico medido es de 27.1–27.3 GB sobre una GPU de 31.8 GB (RTX 5090), con offload automático de VAE activado.
- La referencia de 36 capas consumía 25.3–31.8 GB en el mismo flujo, por lo que esta versión de 24 capas no empeora el pico de forma significativa pese a incluir el encoder.
- Despliegue: ComfyUI con el nodo estándar Load VAE. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: decodificación de 124 fotogramas a 1 MP en 2.0–2.27 s, equivalente a 57–65 FPS sobre RTX 5090. No hay mediciones publicadas para otras GPU.

## Comparativa con modelos similares

| Modelo | Tamano | Arquitectura | Contexto / fotogramas | Rendimiento decodificacion | Licencia | Disponibilidad |
|---|---:|---|---|---:|---|---|
| Pie-H3-Fast24-MT-VAE (este) | 1.87 GiB | ViT3D no causal 24L destilado + encoder 116 tensores | 124 fotogramas probados | 2.0–2.2 s (RTX 5090) | minimax-h3-community-license-agreement | Hugging Face, archivo unico |
| minimax_h3_mt_video_vae_int8_convrot | 2.62 GiB | ViT3D 36L tiled (profesor) | 124 fotogramas probados | 5.42–6.06 s | licencia MiniMax H3 | Kijai/MiniMax-H3-experimental |
| lightvae_lite (12L) | no disponible | ViT3D 12L | no disponible | 1.99 s | no disponible | mencionado en la model card |
| VAE FP16 de stock (H3) | no disponible | no disponible | 124 fotogramas probados | 11.97 s | licencia MiniMax H3 | ecosistema MiniMax H3 |

En rendimiento frente a calidad, la referencia de 36 capas es el techo perceptual (VMAF 100 por definición) y la variante de 12 capas `lightvae_lite` empata en velocidad pero con artefactos de bloque 16×16; este modelo se sitúa en 97–99 % de la nitidez del profesor con una velocidad similar a la de 12 capas.

## Limitaciones y advertencias

- Licencia: el uso está sujeto al MiniMax H3 Community License Agreement, con enlace a https://huggingface.co/MiniMaxAI/MiniMax-H3; se deben revisar sus restricciones comerciales antes de desplegar en producción.
- No dispone de idiomas ni capacidades de texto: es exclusivamente un VAE de vídeo, aunque Hugging Face lo etiqueta con el pipeline `text-to-video` por pertenecer a un flujo de generación.
- La ventana temporal validada publicada es de 124 fotogramas; para bucles V2V de 5 a 10 o más turnos el propio autor recomienda el profesor de 36 capas tiled.
- Se observa una diferencia leve de relleno de borde derecho de unos 2–4 píxeles, visible solo con amplificación ×12 de la imagen de diferencia.
- La variante `smooth` pierde un 3 % adicional de nitidez de alta frecuencia frente a `crisp` (94.0 % frente a 97.1 % del profesor), apreciable en texturas finas.
- No hay datos publicados sobre parámetros totales, número de tokens de entrenamiento, composición del dataset de destilación ni sesgos del modelo.
- Al ser una fusión y destilación comunitaria sobre dos modelos base, la reproducibilidad exacta del ajuste no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ImmortalPie/Pie-H3-Fast24-MT-VAE
- Licencia MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base: https://huggingface.co/Efficient-Large-Model/Sol-H3-VAE
- Modelo base (profesor MT): https://huggingface.co/lovartai/H3-VAE-MT
- Referencia INT8 de 36 capas: https://huggingface.co/Kijai/MiniMax-H3-experimental
