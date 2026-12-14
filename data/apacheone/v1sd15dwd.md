# ApacheOne/v1sd15dwd

## Resumen

v1sd15dwd es una cabeza de prediccion directa de pixeles (direct pixel prediction head) para SD 1.5 que elimina la necesidad del VAE en la fase de decodificacion. Desarrollada por el usuario ApacheOne, se construye sobre el modelo base Lykon/dreamshaper-8-lcm y se inspira en el paper "Decoding Without a Decoder" (DWD, arXiv:2611.22287). El modelo no modifica el U-Net de SD 1.5 en absoluto: mantiene el 100% de sus pesos congelados y anade un modulo ligero de 5,71 millones de parametros (11,45 MB en BF16) que decodifica directamente a RGB.

El problema que resuelve es el coste computacional y de memoria del VAE en pipelines de difusion. El VAE estandar de SD consume aproximadamente 99 MB y tarda unos 138 ms en decodificar una imagen de 512x512 en una NVIDIA L4; esta cabeza reduce el checkpoint a 11,45 MB y el tiempo de decodificacion a 2,52 ms, lo que supone una aceleracion de 54,6 veces. El modelo esta pensado para entornos de inferencia de text-to-image con SD 1.5 donde el cuello de botella sea la decodificacion latente-a-RGB.

La relevancia actual reside en que demuestra que es posible sustituir el VAE por un decodificador ligero y especifico sin reentrenar el U-Net ni degradar significativamente la calidad perceptiva (PSNR de 31,05 dB y VGG-LPIPS de 0,1042 frente al VAE estandar). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB, lo que sugiere que los pesos principales podrian no estar publicados o que el conteo es incorrecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de decodificacion directa a pixeles sobre U-Net SD 1.5 congelado (multi-tap, FiLM-ResBlocks, iDWT Haar) |
| Parametros totales | 5,71 M (cabeza); U-Net base no incluido |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | BF16 (formato de publicacion); no se documentan otras |
| Idiomas soportados | no disponible (los prompts dependen del text encoder de SD 1.5) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | .pt (PyTorch); checkpoint `sd15_dwd_l4_ema.pt` |
| Resolucion de salida | 512x512 nativa; soporta multiplos de 8 (p. ej. 768x512) |
| Pasos de inferencia | 4, 6, 8 o 12 (LCM) |
| CFG | 2,0 recomendado (rango de entrenamiento 1,15-2,5) |

## Arquitectura y entrenamiento

La cabeza `SD15L4DWDHeadFinal` toma multiples senales del U-Net congelado de SD 1.5: `h_up2` (640 canales a 64x64), `h_up3` (320 canales a 64x64), la estimacion denoised `z0_hat` (4 canales a 64x64) y el embedding de timestep `emb` (1280 dimensiones). Sobre estas entradas aplica `ChannelRMSNorm2d` invariante al recorte, bloques FiLM-ResBlocks densos 3x3 dilatados con un campo receptivo de 136x136 pixeles, un camino de upsampling `NearestUp2x` con highway multi-escala desde `z0_hat` (64 -> 128 -> 256), un skip de color `lat_to_rgb` inicializado por minimos cuadrados sobre la banda LL de una Haar en FP32, y una readout final mediante `haar_idwt_2d` exacta. Esta combinacion evita los problemas de costuras de 8 px y patrones de tablero de 2/4 px que aparecen con cabezas lineales 1x1 simples.

El entrenamiento consta de 4.500 pasos totales: 4.000 pasos validos con recortes de 256x256 y 500 pasos de pulido a 512x512 completos, sobre una mezcla 2:1 de fotos reales nitidas (mayores o iguales a 512 px, con `t` en [20, 65]) y rollouts on-policy de DreamShaper 8 LCM (pasos en {4, 6, 8}, CFG en [1,15, 2,5]). La funcion de perdida combina Charbonnier, wavelets Haar multi-escala a 2/4/8 px, continuidad de costuras a 8 px, LPIPS con VGG16 y un PatchGAN Haar de alta frecuencia sobre la banda LL desconectada. Todo el entrenamiento se realizo en una unica NVIDIA L4 con un pico de aproximadamente 10 GB de VRAM. El U-Net base permanece intacto, con un 0,00% de deriva en la trayectoria latente en los pasos 0..N-2.

## Capacidades

- Generacion de imagenes text-to-image a partir de prompts en lenguaje natural, usando el text encoder y el U-Net de SD 1.5 (DreamShaper 8 LCM).
- Decodificacion directa latente-a-RGB sin VAE, con latencia de 2,52 ms por imagen de 512x512 en L4.
- Soporte de recuentos de pasos arbitrarios (4, 6, 8, 12) dentro del regimen LCM.
- Soporte de relaciones de aspecto arbitrarias en multiplos de 8 (por ejemplo 768x512).
- Compatibilidad con el ecosistema diffusers (version 0.35.2), transformers 4.57.6 y accelerate 1.11.0.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un decodificador de imagenes.
- Capacidades multilingues: no documentadas; dependen del text encoder de SD 1.5, no de la cabeza.
- No incluye modo thinking, vision de entrada, audio ni otras modalidades.

## Casos de uso

- Servicios de generacion de imagenes de alta concurrencia: al sustituir el VAE por una cabeza de 2,52 ms frente a 137,98 ms, el throughput de un endpoint text-to-image con SD 1.5 puede multiplicarse, especialmente cuando la decodificacion es el cuello de botella y el U-Net ya esta optimizado.
- Despliegue en GPUs con VRAM limitada: el checkpoint de 11,45 MB frente a los ~99 MB del VAE libera memoria para lotes mayores o para mantener mas componentes del pipeline en GPU, lo que resulta util en instancias tipo L4, T4 o RTX consumer.
- Prototipado e investigacion en destilacion de decodificadores: el codigo de inferencia (`infer_sd15_dwd_l4.py`) y el checkpoint permiten reproducir el experimento DWD sobre SD 1.5 y comparar metricas PSNR/LPIPS frente al VAE.
- Pipelines de edicion o img2img sobre DreamShaper 8 LCM: al mantener el U-Net congelado y la trayectoria latente intacta, la cabeza puede insertarse en flujos existentes que ya usen ese modelo base sin reentrenar el generador.
- Generacion de imagenes en entornos de bajos recursos o edge: el reducido tamano de la cabeza y su bajo coste de decodificacion facilitan su integracion en dispositivos con presupuesto de computo ajustado, siempre que el U-Net base quepa en memoria.
- Evaluacion comparativa de decodificadores sin VAE: util para investigadores que quieran medir el impacto de cabezas alternativas en la calidad perceptiva (LPIPS 0,1042) y en artefactos de alta frecuencia (ratios de costura de 8 px de 0,888/0,921).

## Benchmarks y rendimiento

Resultados medidos por el autor en NVIDIA L4, 512x512, 8 pasos LCM, CFG=2:

| Metrica | SD-VAE estandar | v1sd15dwd (paso 4500) |
|---|---|---|
| Latencia de decodificacion (512x512, B=1, L4) | 137,98 ms | 2,52 ms (54,6x mas rapido) |
| Tamano del checkpoint (BF16) | ~99 MB | 11,45 MB |
| PSNR frente a SD-VAE estandar | — | 31,05 dB (hasta 34,98 dB en paredes/cielo lisos) |
| VGG-LPIPS frente a SD-VAE estandar | — | 0,1042 |
| Ratio de costura a 8 px (1,00 = sin rejilla) | ~1,00 | 0,888 / 0,921 |
| Ratio de costura a 2 px (1,00 = sin rejilla) | ~1,00 | 1,0155 |
| Deriva de trayectoria latente | 0,00% | 0,00% (U-Net intacto) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo text-to-image de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento uso un pico de ~10 GB en una L4; la inferencia requiere el U-Net de SD 1.5 completo mas la cabeza (11,45 MB), por lo que el consumo dominante es el del U-Net y el text encoder, no la cabeza.
- GPU recomendadas: NVIDIA L4 (referencia de las mediciones), A100, H100 para produccion de alta concurrencia; RTX 4090 y RTX 3090 para uso individual.
- Cabe en GPU consumer: si, siempre que quepa el U-Net de SD 1.5 (tipicamente 4-8 GB en FP16/BF16); la cabeza anade solo ~11 MB.
- Opciones de despliegue: el repositorio proporciona un script de inferencia propio (`infer_sd15_dwd_l4.py`) basado en diffusers 0.35.2, transformers 4.57.6 y accelerate 1.11.0. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: 2,52 ms por decodificacion de 512x512 con batch 1 en L4; el throughput agregado depende del U-Net y del text encoder, no de la cabeza.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| v1sd15dwd | Cabeza de decodificacion directa a pixeles sobre SD 1.5 | 5,71 M (cabeza) | 512x512, multiplos de 8 | creativeml-openrail-m | Hugging Face (ApacheOne/v1sd15dwd) |
| SD-VAE estandar (sd-vae-ft-mse) | VAE de decodificacion latente-a-RGB | ~83,7 M | 512x512 | creativeml-openrail-m | Ampliamente disponible |
| TAESD (Tiny AutoEncoder for SD) | Autoencoder ligero de decodificacion | ~0,4 M | 512x512 | MIT | Hugging Face (madebyollin/taesd) |

La comparativa se limita a alternativas de decodificacion, ya que v1sd15dwd no es un modelo generativo autonomo sino un componente del pipeline. No se dispone de datos comparativos de rendimiento frente a TAESD en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio figura con 0.0 GB de tamano y 0 descargas: los pesos principales podrian no estar efectivamente publicados o el conteo podria ser incorrecto, lo que impide verificar la reproducibilidad de los resultados.
- La cabeza esta acoplada especificamente a Lykon/dreamshaper-8-lcm; no se garantiza su funcionamiento con otros checkpoints de SD 1.5.
- El regimen de entrenamiento se limita a 4-12 pasos LCM y CFG entre 1,15 y 2,5; fuera de ese rango el comportamiento no esta documentado.
- PSNR de 31,05 dB y LPIPS de 0,1042 frente al VAE estandar implican una perdida de fidelidad medible; en escenas con detalle fino o alta frecuencia podrian aparecer diferencias perceptibles.
- Los ratios de costura a 8 px (0,888/0,921) y a 2 px (1,0155) no son exactamente 1,00, por lo que persisten artefactos residuales de rejilla en menor grado.
- Licencia creativeml-openrail-m: permite uso comercial con restricciones (incluye clausulas de uso aceptable y obligaciones de atribucion); es necesario revisar los terminos antes de desplegar en produccion.
- No se documentan sesgos especificos, pero al heredar el text encoder y el U-Net de SD 1.5, el modelo arrastra los sesgos conocidos de ese modelo base.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar contenido incoherente o no solicitado, especialmente con prompts ambiguos.
- No hay soporte multilingue documentado ni garantias de calidad con prompts en idiomas distintos del ingles.
- El modelo no es un generador autonomo: requiere el U-Net, el text encoder y el scheduler de SD 1.5 para funcionar.

## Enlaces

- Hugging Face: https://huggingface.co/ApacheOne/v1sd15dwd
- Modelo base: https://huggingface.co/Lykon/dreamshaper-8-lcm
- Paper de referencia (DWD): https://arxiv.org/abs/2611.22287
- Script de inferencia: `infer_sd15_dwd_l4.py` (incluido en el repositorio)
- Checkpoint: `sd15_dwd_l4_ema.pt` (incluido en el repositorio)
- Comparativa visual: `previews/verify_FINAL_step04500.png` (incluida en el repositorio)
- Curvas de entrenamiento: `training_curves.png` (incluidas en el repositorio)
