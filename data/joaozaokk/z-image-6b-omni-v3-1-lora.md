# JoaoZaokk/Z-Image-6B-Omni-v3.1-LoRA

## Resumen

Z-Image-6B-Omni-v3.1-LoRA es un adaptador LoRA de tipo PEFT (rank 64, BF16) publicado por el usuario JoaoZaokk sobre el modelo base Z-Image-6B-Omni-v3, que a su vez deriva del modelo Apache-2.0 Tongyi-MAI/Z-Image (6,15B parametros, arquitectura S3-DiT). El adaptador ocupa 317,59 MB, contiene 476 tensores (238 pares de adaptadores) y suma 158,76M parametros entrenables sobre las proyecciones de atencion (`to_q`, `to_k`, `to_v`, `to_out.0`) y las capas feed-forward (`w1`, `w2`, `w3`) del transformer de difusion.

El modelo resuelve tareas de edicion de imagen, mejora de calidad, superresolucion (1K a 4K), generacion de mapas de profundidad y edicion guiada por profundidad o bordes, todo dentro del pipeline `image-to-image` de diffusers. Su relevancia radica en que el autor publica metricas medidas (PSNR, SSIM, LPIPS, FFT de alta frecuencia en sombras) que documentan mejoras sustanciales frente a la version v3 del modelo base en tareas de edicion con mascara y control de fondo, ademas de diagnosticos de cuantizacion de 16 a 4 bits.

La ficha se centra en el adaptador LoRA y en el modelo base al que acompana, ya que el adaptador por si solo no es autonomo: requiere cargar Z-Image-6B-Omni-v3 para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | S3-DiT (transformer de difusion) con adaptador LoRA PEFT sobre el modelo base |
| Parametros totales | 6,15B en el modelo base; 158,76M parametros entrenables en el LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | BF16 (referencia), INT8 con rotacion de convolucion (`INT8_convrot`), y rung de 4 bits en el sondeo de cuantizacion |
| Idiomas soportados | no disponible (el modelo es de imagen; las etiquetas de idioma no estan declaradas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA, BF16), libreria diffusers |

## Arquitectura y entrenamiento

El modelo base es un S3-DiT (Scalable Sparse Structured Diffusion Transformer, segun la nomenclatura del autor) de 6,15B parametros derivado de Tongyi-MAI/Z-Image, con licencia Apache-2.0. El adaptador LoRA se aplica sobre las proyecciones de atencion (`to_q`, `to_k`, `to_v`, `to_out.0`) y sobre las capas feed-forward (`w1`, `w2`, `w3`), con rango 64 y `lora_alpha = 64`, lo que da 238 pares de adaptadores y 158,76M parametros entrenables. El adaptador se empaqueta en BF16 y pesa 317,59 MB.

El entrenamiento se realizo sobre una NVIDIA L4 con 500 pasos, `grad_accum = 4`, `lr = 8e-5`, 1.352 elementos curados por VLM (stock limpio y tareas Omni) y 185,04 minutos de tiempo de pared. La innovacion tecnica destacable es el "5-Step Progressive Colinha Curriculum" (100% a 75% a 50% a 25% a 0% de solo), combinado con regularizacion de grano en sombras (`shadow-grain-cure`) y una perdida de bloqueo de fondo con mascara espacial (`bg_lock`). El autor documenta tambien un sondeo de cuantizacion en vivo de 16 a 8 a 4 bits sobre el modelo fusionado Z-Image-6B-Omni-v3.1.

## Capacidades

- Edicion de imagen con mascara de region (`edit_region_mask`), con bloqueo de fondo (`bg_lock`) y edicion de primer plano (`fg_edit`).
- Mejora de calidad de imagen (`enhance`) a resolucion 2K.
- Superresolucion (`upscale`) de 1K a 4K.
- Generacion de mapas de profundidad (`depth`) y edicion guiada por profundidad (`edit_from_depth`).
- Edicion guiada por bordes (`edit_from_edges`).
- Eliminacion de objetos (`edit_remove`).
- Generacion texto-a-imagen (T2I) con control de grano en sombras (suite de 5 prompts con semilla identica).
- Cuantizacion progresiva de 16 a 8 a 4 bits con porcentaje de pesos protegidos en BF16.
- No se documentan capacidades de texto, codigo, tool calling, agentes ni multilingues: es un modelo de difusion de imagen.

## Casos de uso

- Edicion de producto con mascara: sustituir un objeto en una foto de catalogo manteniendo el fondo intacto gracias a la perdida `bg_lock`, que en el par E03 eleva el PSNR de fondo de 18,11 a 37,57 dB (+19,46 dB).
- Retoque y mejora de fotografia a 2K: aplicar `enhance` sobre imagenes de stock para reducir ruido y artefactos; en el par P02 el PSNR sube de 13,46 a 20,99 dB y el SSIM de 0,2226 a 0,7360.
- Superresolucion de 1K a 4K: ampliar imagenes de baja resolucion para impresion o visualizacion en pantalla grande; en el par P02 el PSNR pasa de 8,51 a 15,86 dB y se "cura" el colapso de la version anterior.
- Generacion de mapas de profundidad para pipelines de vision por computador: usar la salida `depth` como entrada para estimacion de pose, reiluminacion o composicion 3D; en el par P02 el PSNR sube de 11,44 a 13,87 dB.
- Edicion guiada por profundidad o bordes en flujos de diseno: controlar la geometria de la imagen editada a partir de un mapa de profundidad o un mapa de bordes extraido con un detector externo.
- Eliminacion de objetos no deseados en fotografias: usar `edit_remove` con mascara; en el par P02 el PSNR sube de 5,78 a 21,34 dB y el SSIM de 0,1629 a 0,8692, aunque el autor advierte de un parche gris en el primer plano en el par P04.
- Generacion de imagenes con control de grano en sombras: para escenas nocturnas o interiores con sombras profundas, donde el adaptador reduce la energia de alta frecuencia en sombras (hasta un -15,50% en el prompt `glass_house_plain`) y suaviza la varianza laplaciana de sombras oscuras 2,32 veces frente a Tongyi-MAI/Z-Image BF16.
- Despliegue con cuantizacion INT8 sobre GPU L4: el sondeo en vivo reporta PSNR de 24,57 dB, SSIM de 0,7651 y LPIPS de 0,2666 con solo un 2,254% de pesos protegidos en BF16, lo que permite reducir el peso estimado de 11.739,6 MB a 6.002,1 MB.

## Benchmarks y rendimiento

Los datos proceden de los informes del autor (`reports/zimage_v31_colinha_report.json`, `reports/diffusion_quant_probe_v31_live_report.json`, `reports/diffusion_quant_probe_live_report.json`). Todas las comparaciones usan semillas y prompts identicos entre v3 y v3.1.

Edicion con mascara, mejora, superresolucion y profundidad (pares retenidos):

| Tarea | Par | PSNR (v3 a v3.1) | Delta PSNR | SSIM (v3 a v3.1) | Delta SSIM | bg_lock_psnr (v3 a v3.1) | fg_edit_psnr (v3 a v3.1) | Estado |
|---|---|---:|---:|---:|---:|---:|---:|---|
| edit_region_mask | E03 | 17,20 a 23,31 dB | +6,11 dB | 0,6612 a 0,8942 | +0,2330 | 18,11 a 37,57 dB (+19,46 dB) | 13,74 a 14,36 dB (+0,62 dB) | Mejora fuerte |
| edit_region_mask | E09 | 14,45 a 17,20 dB | +2,75 dB | 0,5921 a 0,7378 | +0,1457 | 20,15 a 34,57 dB (+14,42 dB) | 9,97 a 11,71 dB (+1,74 dB) | Mejora fuerte |
| enhance (2K) | P02 | 13,46 a 20,99 dB | +7,53 dB | 0,2226 a 0,7360 | +0,5134 | no disponible | no disponible | Mejora fuerte |
| enhance (2K) | P04 | 25,94 a 26,93 dB | +0,99 dB | 0,8350 a 0,8323 | -0,0027 | no disponible | no disponible | Mejora |
| upscale (1K a 4K) | P02 | 8,51 a 15,86 dB | +7,35 dB | 0,0367 a 0,2327 | +0,1960 | no disponible | no disponible | Colapso curado |
| upscale (1K a 4K) | P04 | 19,20 a 18,57 dB | -0,63 dB | 0,5369 a 0,5075 | -0,0294 | no disponible | no disponible | Regresion leve |
| depth | P02 | 11,44 a 13,87 dB | +2,43 dB | 0,5910 a 0,6346 | +0,0436 | no disponible | no disponible | Mejora |
| depth | P04 | 9,75 a 10,24 dB | +0,49 dB | 0,3446 a 0,4083 | +0,0637 | no disponible | no disponible | Mejora |
| edit_from_depth | P02 | 11,38 a 11,80 dB | +0,42 dB | 0,1743 a 0,1731 | -0,0012 | no disponible | no disponible | Marginal |
| edit_from_edges | P02 | 12,93 a 13,32 dB | +0,39 dB | 0,2113 a 0,2394 | +0,0281 | no disponible | no disponible | Marginal |
| edit_remove | P02 | 5,78 a 21,34 dB | +15,56 dB | 0,1629 a 0,8692 | +0,7063 | 5,76 a 32,42 dB (+26,66 dB) | 5,93 a 12,40 dB (+6,47 dB) | Fondo corregido (con advertencia) |
| edit_remove | P04 | 9,03 a 10,98 dB | +1,95 dB | 0,4748 a 0,8139 | +0,3391 | 10,64 a 33,70 dB (+23,06 dB) | 5,39 a 3,80 dB (-1,59 dB) | Parche gris en primer plano |

Suite de diagnostico de grano en sombras (5 prompts T2I con semilla identica):

| Prompt | shadow_fft_hf_ratio (v3 a v3.1) | Delta FFT HF | lap_std_dark_interior (v3 a v3.1) | lap_var_dark_interior (v3 a v3.1) |
|---|---:|---:|---:|---:|
| glass_house_2k_50s (2048x1152) | 0,67387 a 0,64799 | -3,84% | 2,588 a 2,692 | 6,700 a 7,249 |
| glass_house_plain | 0,59813 a 0,50540 | -15,50% | 3,267 a 3,838 | 10,672 a 14,727 |
| watchmaker_shadows | 0,50653 a 0,50586 | -0,13% | 0,711 a 0,886 | 0,506 a 0,785 |
| rainy_alley_night | 0,53361 a 0,50918 | -4,58% | 2,558 a 2,572 | 6,544 a 6,615 |
| portrait_velvet_shadow | 0,20422 a 0,18845 | -7,72% | 0,826 a 0,911 | 0,681 a 0,831 |

Comparacion con el modelo de stock Tongyi-MAI/Z-Image BF16 (1024x1024, 36 pasos): la varianza laplaciana de sombras oscuras baja de 4,9986 a 2,1569, es decir, 2,32 veces mas suave.

Edicion libre sin mascara (HQ-Edit, 5 pares retenidos; limitacion reconocida por el autor):

| Par | PSNR (v3 a v3.1) | Delta PSNR | SSIM (v3 a v3.1) | Delta SSIM |
|---|---:|---:|---:|---:|
| hqedit_00407 | 6,06 a 8,23 dB | +2,17 dB | 0,1158 a 0,1266 | +0,0108 |
| hqedit_00583 | 10,30 a 10,20 dB | -0,10 dB | 0,2787 a 0,2736 | -0,0051 |
| hqedit_00198 | 7,68 a 7,53 dB | -0,15 dB | 0,2028 a 0,2095 | +0,0067 |
| hqedit_00151 | 10,89 a 10,91 dB | +0,02 dB | 0,2206 a 0,2267 | +0,0061 |
| hqedit_00520 | 6,91 a 6,91 dB | +0,00 dB | 0,0635 a 0,0638 | +0,0003 |

Sondeo de cuantizacion en vivo sobre Z-Image-6B-Omni-v3.1 fusionado (1024x1024, 36 pasos, L4):

| Escalon | BF16 protegido % | Peso estimado (MB) | PSNR (dB) | SSIM | LPIPS | shadow_lap_var (vs BF16) |
|---|---:|---:|---:|---:|---:|---|
| BF16 (referencia) | 100,0% | 11.739,6 | 99,00 | 1,0000 | 0,0000 | 2,1569 (1,00x) |
| INT8_convrot | 2,254% | 6.002,1 | 24,57 | 0,7651 | 0,2666 | no disponible en la informacion proporcionada |

No se han publicado resultados de benchmarks estandar de generacion de imagen (FID, CLIP score, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 6,15B parametros en BF16, con un peso estimado de 11.739,6 MB (unos 11,7 GB) segun el sondeo del autor. Con cuantizacion INT8 el peso baja a 6.002,1 MB (unos 6 GB). El adaptador LoRA anade 317,59 MB en BF16.
- GPU recomendadas: el autor entreno en una NVIDIA L4. Para inferencia en BF16 se necesita una GPU con al menos 12 GB de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090, A100, H100). Con INT8 el modelo cabe en GPUs de 8 GB (RTX 3070, RTX 4060 Ti 8 GB).
- Cabe en GPU de consumo: si, en BF16 en tarjetas de 12 GB o mas; en INT8 en tarjetas de 8 GB o mas.
- Opciones de despliegue: la libreria declarada es diffusers; el pipeline es `image-to-image` con adaptador PEFT LoRA. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de difusion de imagen en este formato).
- Latencia y throughput: no se proporcionan datos de latencia ni throughput de inferencia. El entrenamiento de 500 pasos con `grad_accum = 4` en una L4 tardo 185,04 minutos, pero no es una medida de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-6B-Omni-v3.1-LoRA (este) | 158,76M entrenables sobre base de 6,15B | 1K a 4K en superresolucion; 2K en mejora | PSNR y SSIM medidos frente a v3 en 12 tareas | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Z-Image-6B-Omni-v3 (base directo) | 6,15B | no disponible | Referencia de comparacion en todos los benchmarks del autor | Apache-2.0 | Hugging Face |
| Tongyi-MAI/Z-Image (base original) | 6,15B | no disponible | Var. laplaciana de sombras oscuras 4,9986 frente a 2,1569 de v3.1 | Apache-2.0 | Hugging Face |
| Otros modelos de edicion de imagen de ~6B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con modelos de terceros en la informacion proporcionada; la comparativa se limita a las variantes de la misma familia.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere cargar el modelo base Z-Image-6B-Omni-v3 (6,15B parametros) para funcionar. No puede usarse como modelo independiente.
- Edicion libre sin mascara: en los 5 pares de HQ-Edit el adaptador muestra mejoras marginales o nulas (delta PSNR entre -0,15 y +2,17 dB; delta SSIM entre -0,0051 y +0,0108). El autor lo reconoce como limitacion honesta.
- Eliminacion de objetos: en el par P04 de `edit_remove` el PSNR de primer plano empeora -1,59 dB (de 5,39 a 3,80 dB) y el autor documenta un parche gris en el primer plano. El par P02 tiene una advertencia similar ("BG Fixed (see caveat)").
- Superresolucion: en el par P04 de `upscale` hay una regresion leve de -0,63 dB de PSNR y -0,0294 de SSIM.
- Edicion guiada por profundidad y bordes: las mejoras son marginales (+0,42 dB y +0,39 dB en P02), por lo que no se recomienda como caso de uso principal.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de texto; en imagen, el riesgo es de artefactos y parches en regiones editadas, documentado en los pares P04 de `edit_remove` y `upscale`.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y el adaptador deben cumplir las condiciones de atribucion de Apache-2.0. No se documentan restricciones adicionales.
- Caveat de cuantizacion: el escalon INT8_convrot solo protege el 2,254% de los pesos en BF16 y degrada el PSNR a 24,57 dB, el SSIM a 0,7651 y el LPIPS a 0,2666 frente a la referencia BF16; para produccion con requisitos de calidad alta se recomienda BF16.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-17, por lo que no hay validacion de la comunidad ni soporte documentado.
- No se declaran idiomas soportados en las etiquetas del repositorio; al ser un modelo de imagen, la relevancia de este campo es limitada, pero no hay informacion sobre prompts en castellano.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/JoaoZaokk/Z-Image-6B-Omni-v3.1-LoRA
- Modelo base: https://huggingface.co/JoaoZaokk/Z-Image-6B-Omni-v3
- Modelo original Tongyi-MAI/Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- Informe de entrenamiento: `reports/zimage_v31_colinha_report.json` (en el repositorio)
- Informe de cuantizacion v3.1: `reports/diffusion_quant_probe_v31_live_report.json` (en el repositorio)
- Informe de cuantizacion base: `reports/diffusion_quant_probe_live_report.json` (en el repositorio)
- Imagen comparativa 2K v3 vs v3.1: `assets/zimage_v3_vs_v31_2K_TRUE_FULLRES_4096px.png` (en el repositorio)
- Recortes 1:1: `assets/zimage_v3_vs_v31_2K_TRUE_1to1_CROPS.png` (en el repositorio)
- Hoja de edicion y bloqueo de fondo: `assets/zimage_v3_vs_v31_edit_bglock_sheet.png` (en el repositorio)
- Comparativa de grano en sombras: `assets/zimage_v3_vs_v31_grain_comparison.png` (en el repositorio)
- Tira de diagnostico de cuantizacion: `assets/diagnostic_strip_z_image_v31.png` (en el repositorio)
