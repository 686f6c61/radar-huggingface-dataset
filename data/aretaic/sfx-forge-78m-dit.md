# aretaic/SFX-Forge-78M-DiT

## Resumen

SFX-Forge-78M-DiT es un modelo de generación de efectos de sonido (SFX) y foley a partir de texto desarrollado por aretaic, diseñado específicamente para audio de videojuegos. Se trata de un Diffusion Transformer (DiT) unidimensional de 77,55 millones de parámetros que opera sobre espectrogramas log-mel de 100 bandas a 24 kHz, con una duración variable de entre 0,05 y 4,0 segundos por clip. El entrenamiento se realizó desde cero sobre un corpus 100 % CC0 y audio procedural, usando exclusivamente una iGPU AMD Radeon 8060S (Strix Halo) bajo ROCm.

El modelo emplea formulación de rectified flow con un backbone congelado de codificación textual (`google/flan-t5-base`) y un vocoder también congelado (`nvidia/bigvgan_v2_24khz_100band_256x`), de modo que los pesos entrenados se limitan a la parte difusora. Resulta relevante para desarrolladores de videojuegos y creadores de contenido que necesitan generar efectos de sonido rápidos y libres de restricciones de licencia sin depender de bancos de audio comerciales.

La versión recogida en el Hub es la v4, publicada el 22 de diciembre de 2026, con 84 descargas y licencia MIT. Su tamaño de repositorio es de 0,2 GB y los pesos se distribuyen en un único `model.safetensors` en BF16 (155 MB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT 1D de 20 capas con `d_model=512`, 8 cabezas, SwiGLU (`d_ff=1344`), RMSNorm + QK-Norm, 1D RoPE, AdaLN-Zero compartido y 10 capas de cross-attention sobre tokens de texto |
| Parámetros totales | 77.548.612 (77,55 M en pesos EMA) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionamiento textual vía flan-t5-base, 48 tokens contextuales) |
| Tipos de cuantización | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos, código y corpus 100 % CC0) |
| Formato de pesos | safetensors (BF16, 155 MB) |

## Arquitectura y entrenamiento

El backbone es un DiT unidimensional de 20 capas con dimensión de modelo 512, 8 cabezas de atención y FFN SwiGLU de dimensión 1344, normalizado con RMSNorm y QK-Norm y equipado con RoPE 1D. El condicionamiento temporal se realiza mediante AdaLN-Zero compartido más 10 capas de cross-attention dedicadas a los tokens de texto. La representación objetivo es un espectrograma log-mel natural de 100 bandas a 24 kHz (`hop=256`, `n_fft=1024`) con cuatro buckets estáticos de duración (`T ∈ {48, 96, 188, 376}`, equivalentes a 0,5–4,0 s), además de tiempo relativo por frame y una máscara suave de duración. El objetivo de entrenamiento es rectified flow con predicción de velocidad (`eps - x_0`) y muestreo de timesteps 80/20 logit-normal/uniforme.

El corpus de entrenamiento suma 83.820 clips (79.528 de entrenamiento y 4.292 de validación), todos CC0 o procedurales: foley y efectos reales de OpenGameArt, FSD50K CC0, Freesound-640k CC0, CueHarbor CC0 Instruments & Sound Library, más audio sintético determinista generado con `pyfxr`. Las anotaciones se normalizaron a prosa. El cómputo total fue de 40.000 pasos para el base v3 (6 h 20 min) más 30.000 pasos de warm-start hillclimb para v4 (4 h 06 min) sobre una única AMD Radeon 8060S con ROCm. El vocoder empleado es BigVGAN v2 a 24 kHz, congelado, elegido tras superar una puerta de reconstrucción de 48/48 clips con un error mediano de ataque de 0,37 dB, frente a Vocos-24kHz que falló en 37/48.

## Capacidades

- Generación de efectos de sonido a partir de prompts en lenguaje natural, con duraciones variables entre 0,05 y 4,0 segundos.
- Condicionamiento textual mediante `flan-t5-base` en modo dual: vector pooled de 768 dimensiones y tokens contextuales de cross-attention.
- Buckets de duración estáticos (0,5 s, 1,0 s, 2,0 s y 4,0 s aproximadamente) con control por máscara suave.
- Categorías cubiertas de forma explícita: retro/arcade, combate, foley, magia, percusión, instrumentos, UI/hápticos y efectos cinematográficos.
- Muestreo determinista reproducible por semilla con ODE de Heun de 24 pasos y guiado `cfg` configurable.
- No dispone de tool calling, razonamiento multi-paso, agentes ni modalidades adicionales (voz, música completa, visión).

## Casos de uso

- Generación de SFX en tiempo de diseño para videojuegos: un desarrollador puede crear un `coin_pickup`, un `retro_laser` o un `sword_clash` con prompts descriptivos y duraciones exactas de 0,4–0,9 s, evitando bancos de audio con licencias no permisivas.
- Prototipado rápido de interfaces de usuario: los efectos UI de 0,18 s (ticks, campanillas, sonidos de transición) se generan bajo demanda y se integran en maquetas de aplicación antes de contratar audio profesional.
- Variación de foley en pipelines de doblaje o post-producción: para escenas que requieren múltiples variantes de un mismo efecto (pasos sobre grava, cristales rompiéndose), el modelo permite regenerar tomas con semillas distintas sin recurrir a grabaciones reales.
- Creación de contenido para vídeo corto o redes: los clips de hasta 4 segundos con colas de reverberación (explosiones largas, arpas con decaimiento) cubren stingers y transiciones de montaje.
- Entrenamiento de datos sintéticos etiquetados: el modelo produce pares texto-audio limpios que pueden servir para aumentar datasets de clasificación de audio o de modelos de captioning.
- Integración en herramientas de autoría con licencia MIT: pesos, código y corpus son permisivos, por lo que se puede reempaquetar y distribuir en un editor de niveles o un plugin dentro de un producto comercial sin obligaciones adicionales.

## Benchmarks y rendimiento

Evaluados con `laion/clap-htsat-unfused` sobre 48 prompts congelados × 4 tomas (192 WAV), inferencia solo texto, ODE de Heun a 24 pasos:

| Suite / métrica | v2 (62,6 M) | v3 (77,5 M, T5) | v4 canónico (`cfg=2.0`) | v4 producto (`cfg=3.0, φ=0.6`) |
|---|---:|---:|---:|---:|
| Cos medio global (48 prompts) | 0,3488 | 0,3456 | 0,3555 | 0,3695 |
| R@1 global (48 vías) | 30,7 % | 40,1 % | 40,6 % | 44,8 % |
| R@3 global (48 vías) | 65,6 % | 62,0 % | 64,6 % | 70,3 % |
| Cos 1–16 retro/combate/foley | 0,4412 | 0,4496 | 0,4677 | 0,4721 |
| Cos 17–24 foley real | 0,2541 | 0,1762 | 0,2052 | 0,2289 |
| Cos 25–32 largos 3–4 s | 0,3591 | 0,3587 | 0,3685 | 0,3859 |
| R@1 25–32 largos 3–4 s | 56,2 % | 56,2 % | 50,0 % | 59,4 % |
| Cos 33–48 batería/inst./cinemático/UI | 0,2985 | 0,3197 | 0,3119 | 0,3291 |
| R@1 33–48 | 64,1 % | 65,6 % | 68,8 % | 73,4 % |

La configuración v4 Product supera a v2 en 11 de 13 categorías y a v3 en 10 de 13. No se publican resultados sobre benchmarks estándar como MMLU, HumanEval o GSM8K, dado que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica un valor explícito en la model card; los pesos ocupan 155 MB en BF16, a los que se suman los backbones congelados (`flan-t5-base` y `bigvgan_v2_24khz_100band_256x`), no cuantificados en la información proporcionada.
- GPU recomendadas: una AMD Radeon 8060S (Strix Halo, iGPU) con ROCm fue suficiente para entrenar el modelo; por tanto cualquier GPU discreta moderna de consumo debería poder con la inferencia.
- Consumer GPU: sí, cabe ampliamente en GPUs de consumo (la iGPU referida ya entrena la etapa completa).
- Opciones de despliegue: el repositorio incluye `sample.py`, `model.py`, `audio.py` y `vocoder.py` como referencia en PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles, aunque cada generación requiere 24 pasos de un ODE de Heun sobre un DiT de 20 capas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / duración | Métrica CLAP global | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SFX-Forge-78M-DiT (v4) | 77,55 M | 0,05–4,0 s por clip | 0,3695 Cos / 44,8 % R@1 | MIT | Hugging Face |
| SFX-Forge v3 (predecessor del autor) | 77,5 M | 0,05–4,0 s | 0,3456 Cos / 40,1 % R@1 | MIT | Incluido en la model card |
| SFX-Forge v2 (predecessor del autor) | 62,6 M | hasta 4 s | 0,3488 Cos / 30,7 % R@1 | MIT | Incluido en la model card |
| Otros modelos de text-to-audio (AudioLDM, AudioGen) | no disponibles | no disponibles | no disponibles | no disponibles | no disponibles |

No se dispone de comparaciones externas verificadas con modelos del mismo tamaño o tarea (por ejemplo, AudioLDM 2, Tango, AudioGen) en la información proporcionada.

## Limitaciones y advertencias

- Sólo se han publicado evaluaciones relativas (CLAP) frente a generaciones previas del mismo autor; no hay comparación con modelos externos de text-to-audio.
- Los pesos publicados están en BF16; no se ofrecen variantes cuantizadas (GGUF, INT8, etc.) pese a que el modelo es pequeño.
- El cómputo de entrenamiento se realizó íntegramente en una iGPU AMD bajo ROCm; no se documenta validación oficial en CUDA, aunque los componentes (`torch`, `transformers`) son estándar.
- Riesgo de alucinación o artefactos: la métrica de similitud CLAP en foley real (0,229) es notablemente inferior a la de categorías sintéticas o retro (0,472), lo que sugiere menor fidelidad en efectos acústicos complejos y realistas.
- La calidad depende fuertemente de la configuración de muestreo: la model card recomienda 24 pasos de Heun con `cfg=3.0` y `cfg_rescale=0.6`; otros valores pueden degradar resultados.
- El corpus, aunque 100 % permisivo, está sesgado hacia sonidos de videojuego y efectos procedurales; no está orientado a voz, música continua ni audio de larga duración.
- El texto condicionante se procesa en inglés mediante `flan-t5-base`; no se documenta soporte multilingüe pese a la etiqueta genérica de idiomas no disponibles.
- Las capas `flan-t5-base` (Apache-2.0) y `bigvgan_v2_24khz_100band_256x` (MIT) son dependencias externas congeladas: deben respetarse sus respectivas licencias al redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aretaic/SFX-Forge-78M-DiT
- Writeup y workbench: https://makoserve.com/research/sfx-forge
- Codificador textual congelado: https://huggingface.co/google/flan-t5-base
- Vocoder congelado: https://huggingface.co/nvidia/bigvgan_v2_24khz_100band_256x
- Evaluador CLAP citado: https://huggingface.co/laion/clap-htsat-unfused
