# Atlas3D/visual-diphthong-keys

## Resumen

Atlas3D/visual-diphthong-keys es un repositorio de claves espectrales ("visual diphthong keys") desarrollado por Atlas3D que actúa como adaptador residual de wavelets sobre decodificadores VAE congelados de modelos de difusión de terceros. El problema que aborda es la pérdida de detalle en alta frecuencia que introducen los VAE de producción (Flux2, SDXL, SD 1.5, Qwen-Image 2.1, Wan v2, MiniMax H3, Ostris DI16) al reconstruir píxeles: cerrar el error de reconstrucción hasta nivel bit-exact cuesta entre 3,81 y 6,00 bpd, más que comprimir la imagen original con LOCO-I (3,726 bpd).

Cada clave pesa entre 25,66 y 27,55 KB (formato `.key.xz`, cuantización `6-gon` a 3,0 bpw con compresión xz) y se aplica estrictamente después del decoder VAE congelado, sin tocar la subbanda LL y garantizando `Toggle-OFF = 0.0` bc bit-exacto cuando `strength = 0.0`. El repositorio incluye 7 claves para VAEs de producción y 5 claves adicionales para estilos ControlNet, con un total de 188 KB y 117 KB respectivamente.

Es relevante porque resuelve un cuello de botella concreto en pipelines de difusión: la restauración de detalle de alta frecuencia (energía Laplaciana, bordes Sobel, covarianza Diphthong-Gram entre canales Y/Co/Cg) con una huella de almacenamiento de decenas de KB y una latencia de aproximadamente 14 ms por imagen de 512×512 en RTX 4090, sin reentrenar el VAE ni el DiT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador residual de wavelets (CDF 5/3) sobre espacio YCoCg-R, aplicado tras decoder VAE congelado; cuantizacion `6-gon` a 3,0 bpw |
| Parametros totales | No disponible (claves de 25,66–27,55 KB en formato `.key.xz`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de procesamiento de imagen, no de texto) |
| Tipos de cuantizacion | `6-gon` a 3,0 bpw con compresion `xz` |
| Idiomas soportados | No aplica (modelo visual, no linguistico) |
| Licencia | MIT |
| Formato de pesos | `.key.xz` (claves comprimidas) |

## Arquitectura y entrenamiento

La arquitectura opera en el espacio de wavelets CDF 5/3 transformado a YCoCg-R, descomponiendo la imagen en subbandas LL, LH, HL y HH. Las claves actúan exclusivamente sobre las subbandas de alta frecuencia (LH, HL, HH), dejando la subbanda LL intacta para evitar deriva gruesa. El entrenamiento emplea fidelidad Charbonnier, alineación de bordes mediante operador Sobel, energía Laplaciana de parches locales y coincidencia de covarianza Diphthong-Gram entre los canales Y, Co y Cg. La cuantización `6-gon` se aplica con QAT continuo sin tablero de ajedrez (la versión v1, con muestreo categórico en 4 pasadas, fue rechazada tras QA visual por artefactos de puntos en la mejilla del loro de `kodim23`).

El conjunto de entrenamiento se limita a `kodim01..18` (recortes sin pérdida de 512×512 de Kodak24) y la evaluación se realiza exclusivamente sobre `kodim19..24` no vistas. La model card declara explícitamente `certifies_zero_unknowns: false`. No se indica en la información disponible el número de tokens, el uso de RLHF/DPO (no aplica a un adaptador de reconstrucción) ni detalles adicionales de la composición del dataset más allá de Kodak24.

## Capacidades

- Restauración de detalle en alta frecuencia tras decodificar imágenes con VAEs congelados de producción (Flux2, MiniMax H3, Qwen-Image 2.1, Wan v2, SD 1.5 `ft-mse`, SDXL `fp32`, Ostris DI16).
- Mejora de energía Laplaciana de alta frecuencia y nitidez de bordes Sobel en las subbandas LH, HL y HH.
- Coincidencia de covarianza Diphthong-Gram entre canales Y, Co y Cg para reducir la divergencia Jensen-Shannon (JSD) en transiciones locales de píxel.
- Restauración bit-exacta con interruptor de seguridad: `Toggle-OFF = 0.0` cuando `strength = 0.0`.
- Aplicación de estilos ControlNet específicos mediante claves adicionales (impasto palette knife, ukiyo woodblock ink).
- No soporta generación de texto, tool calling, agentes, capacidades multilingües, visión de alto nivel ni audio.

## Casos de uso

- Restauración de salidas de Flux2 VAE en pipelines de generación de imagen: aplicar `flux2_vae_diphthong_6gon_v2.key.xz` tras el decoder consigue `+0,204 dB` de ΔPSNR y `+0,531 dB` de ΔHF Lap PSNR con `-0,0599 bpd` en pérdida sin pérdida, a 14,59 ms por 512×512 en RTX 4090.
- Eliminación de ringing en MiniMax H3: la clave `minimax_h3_image_vae_diphthong_6gon_v2.key.xz` reduce la JSD un 20% (`0,02849 → 0,02282`) y aumenta `+0,482 dB` de PSNR, útil en pipelines de vídeo o imagen con VAE de 1,17 GB.
- Ajuste de nitidez y bordes en Qwen-Image 2.1: la clave `qwen_image_2p1_vae_diphthong_6gon_v2.key.xz` eleva la energía Laplaciana de `0,8522` a `0,9400` y la métrica Sobel de `0,9285` a `0,9807`, a cambio de `-0,305 dB` de PSNR (tradeoff documentado).
- Pipeline SDXL en `fp32`: usar `sdxl_vae_fp32_diphthong_6gon_v2.key.xz` con `stabilityai/sdxl-vae` decodificado en `fp32` (fp16 desborda a NaN/negro) para recuperar `+0,016` de energía Laplaciana y `+0,0038` de Sobel.
- Compresión sin pérdida de imágenes tras VAE: las claves reducen el coste de cierre bit-exacto (`ΔLossless bpd` negativo en 6 de las 7 VAEs), aplicable a archivado o pipelines que requieran reconstrucción exacta del píxel original.
- Aplicación de estilos artísticos ControlNet: las claves platónicas (`platonic_style_impasto_palette_knife_6gon.key.xz`, `platonic_style_ukiyo_woodblock_ink_6gon.key.xz`) mejoran la métrica `Curve-LL+Phase 15ch` de `0,8362` frente a `1,9918` de `Flat-LL 3ch` (`+58,02%`).
- Integración ligera en entornos de producción: el conjunto de 7 claves ocupa 188 KB y las 5 platónicas 117 KB, viable en dispositivos con almacenamiento muy restringido.

## Benchmarks y rendimiento

Resultados verificados en `kodim19..24` (`512×512`, RTX 4090, versión `v2`):

| VAE congelado | Clave (`xz`) | Infer (ms/512) | ΔPSNR (dB) | ΔHF Lap PSNR (dB) | HF Lap Energy (Base → Key) | Sobel Edge (Base → Key) | Diphthong JSD (Base → Key) | ΔLossless bpd | Toggle-OFF |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Flux2 VAE (336 MB) | `flux2_vae_diphthong_6gon_v2.key.xz` (27,31 KB) | 14,59 | +0,204 | +0,531 | 0,9896 → 0,9609 | 0,9859 → 0,9957 | 0,00842 → 0,02070 | -0,0599 | 0,0 |
| MiniMax H3 Image VAE (1,17 GB) | `minimax_h3_image_vae_diphthong_6gon_v2.key.xz` (25,66 KB) | 15,67 | +0,482 | +0,774 | 0,9891 → 0,8326 | 0,9995 → 0,9033 | 0,02849 → 0,02282 | -0,0597 | 0,0 |
| Qwen-Image 2.1 VAE (676 MB) | `qwen_image_2p1_vae_diphthong_6gon_v2.key.xz` (27,55 KB) | 14,33 | -0,305 | -0,170 | 0,8522 → 0,9400 | 0,9285 → 0,9807 | 0,03657 → 0,02552 | -0,0177 | 0,0 |
| Wan Alpha v2 RGB VAE | `wan_alpha_v2_vae_rgb_diphthong_6gon_v2.key.xz` (26,25 KB) | 14,11 | -0,063 | -0,348 | 0,8849 → 0,9532 | 0,7472 → 0,8437 | 0,07115 → 0,04789 | -0,0001 | 0,0 |
| SD 1.5 `ft-mse` VAE | `sd15_vae_ft_mse_diphthong_6gon_v2.key.xz` (26,83 KB) | 14,05 | +0,064 | +0,143 | 0,8770 → 0,8598 | 0,8748 → 0,8668 | 0,01176 → 0,02642 | -0,0285 | 0,0 |
| SDXL VAE (`fp32`) | `sdxl_vae_fp32_diphthong_6gon_v2.key.xz` (27,28 KB) | 14,84 | -0,024 | -0,140 | 0,8362 → 0,8617 | 0,8578 → 0,8616 | 0,01273 → 0,04879 | +0,0030 | 0,0 |
| Ostris Tokenizer DI16 v1 | `ostris_di16_v1_diphthong_6gon_v2.key.xz` (27,20 KB) | 14,68 | -0,029 | -0,060 | 0,8391 → 0,8550 | 0,8859 → 0,8992 | 0,01094 → 0,02890 | -0,0028 | 0,0 |

Claves platónicas (W10-21F v2):

| Clave | Tamaño (`xz`) | Benchmark (RTX 4090) | Toggle-OFF |
|---|---:|---|---:|
| `platonic_style_impasto_palette_knife_6gon.key.xz` | 24,35 KB | `Curve-LL+Phase 15ch` 0,8362 frente a `Flat-LL 3ch` 1,9918 (`+58,02%`) | 0,0 |
| `platonic_style_ukiyo_woodblock_ink_6gon.key.xz` | 23,54 KB | `unseen_HF_L1 = 1,2023`, `post_gamut_LL_L1 = 0,4043` | 0,0 |

No se publican benchmarks estándar de MMLU, HumanEval o GSM8K (no aplican a un adaptador de reconstrucción de imagen).

## Requisitos de hardware

- VRAM: no disponible en la model card; las claves son adaptadores de 25–27 KB que operan sobre subbandas de wavelets, por lo que la VRAM vendrá determinada principalmente por el VAE congelado que se decodifique (336 MB a 1,17 GB de pesos) y el tamaño del tensor de imagen.
- GPU recomendadas: RTX 4090 para los valores medidos (`~14 ms` por imagen 512×512 por clave, entre 14,05 y 15,67 ms según el VAE).
- Compatibilidad con GPU consumer: sí, siempre que el VAE congelado subyacente quepa en la VRAM disponible; no se especifican requisitos mínimos.
- Opciones de despliegue: no se documentan frameworks concretos (vLLM, llama.cpp, Ollama, TGI); el despliegue se realizaría integrando la clave en el pipeline de decodificación del VAE correspondiente mediante el código companion `Atlas3DSS/visual-diphthongs`.
- Latencia y throughput: ~14 ms por imagen de 512×512 y por clave en RTX 4090 (rango 14,05–15,67 ms). Para el conjunto de 7 claves se añade aproximadamente 100 ms si se aplican todas secuencialmente.
- SDXL requiere decodificar `stabilityai/sdxl-vae` en `fp32` (fp16 produce NaN/negro).

## Comparativa con modelos similares

| Alternativa | Parametros / tamaño | Contexto | Licencia | Tipo |
|---|---|---|---|---|
| visual-diphthong-keys (este) | Claves de 25–28 KB (188 KB totales 7 claves) | No aplica | MIT | Adaptador residual sobre VAE |
| VAE de producción (Flux2, SDXL, Qwen-Image 2.1, Wan v2, MiniMax H3) | 336 MB – 1,17 GB | No aplica | Según modelo (no disponible en la info) | Decoder VAE congelado |
| LOCO-I (compresor sin pérdida) | Algoritmo | No aplica | No disponible | Compresor 3,726 bpd |
| Motor wavelet biyectivo de 15M (referencia del autor) | 15M | No aplica | No disponible en la info | Compresor sin pérdida, 3,164 bpd |

La comparativa relevante es frente a los propios VAEs base (que no ofrecen restauración de HF sin reentrenamiento) y frente a compresores sin pérdida (LOCO-I y el motor biyectivo del propio autor, con 3,164 bpd). No se identifican adaptadores de terceros comparables en la información disponible.

## Limitaciones y advertencias

- Evaluación restringida a 6 imágenes no vistas (`kodim19..24`); la model card declara `certifies_zero_unknowns: false`.
- Tradeoffs de PSNR documentados: en Qwen-Image 2.1, Wan Alpha v2, SDXL fp32 y Ostris DI16, restaurar HF Laplaciana y Sobel reduce el PSNR entre `-0,024` y `-0,305 dB`; en MiniMax H3 la Ganancia de PSNR (`+0,482 dB`) reduce la energía Laplaciana (`0,989 → 0,833`), un tradeoff admitido explícitamente.
- La JSD Diphthong empeora en Flux2, SD 1.5, SDXL y Ostris DI16 (evolución al alza en la tabla) frente a la versión base.
- El uso de SDXL exige decodificación en `fp32`; `fp16` produce NaN/negro.
- Requiere un VAE congelado compatible de la lista concreta; no hay evidencia de transferencia a otros VAEs no listados.
- No es un modelo generativo lingüístico: no aplica MMLU, HumanEval ni tool calling.
- Licencia MIT sin restricciones conocidas de uso comercial más allá del texto de la propia licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; tamaño del repo 0.0 GB (solo descripción).
- La versión `v1` fue rechazada por artefactos visuales (tablero de ajedrez) detectados en QA manual; asegurarse de utilizar `v2`.
- La model card no documenta sesgos demográficos ni riesgos de alucinación (no son aplicables a un adaptador de reconstrucción), pero no deben deducirse garantías de comportamiento fuera de los corpus evaluados.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Atlas3D/visual-diphthong-keys
- Dataset companion: https://huggingface.co/datasets/Atlas3D/visual-diphthongs
- Repositorio de código y teoría: https://github.com/Atlas3DSS/visual-diphthongs
- Galería interactiva: https://github.com/Atlas3DSS/davincis-manifold-art-emporium
- Referencia VAE SDXL (decodificar en fp32): `stabilityai/sdxl-vae`
