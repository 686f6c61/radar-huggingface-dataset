# ApacheOne/v1sd15dwd

## Resumen

v1sd15dwd es una cabeza de prediccion directa de pixeles (direct pixel prediction head) para Stable Diffusion 1.5, desarrollada por ApacheOne sobre el modelo base Lykon/dreamshaper-8-lcm. Su proposito es sustituir el decodificador VAE clasico de SD 1.5 por un modulo ligero de 11,45 MB en BF16 que decodifica directamente a RGB, inspirado en el enfoque DWD (Decoding Without a Decoder, arXiv:2611.22287).

El modelo mantiene el U-Net de SD 1.5 completamente congelado (0,00 % de deriva en la trayectoria latente en los pasos 0..N-2) y extrae caracteristicas multiescala de 64x64 (h_up2 de 640 canales, h_up3 de 320 canales y z0_hat de 4 canales) junto con condicionamiento FiLM del timestep en el paso final. La decodificacion se realiza mediante bloques residuales progresivos Nearest + 3x3 y una lectura analitica iDWT de Haar en FP32.

La relevancia practica es la latencia: en una NVIDIA L4 a 512x512 con B=1, la decodificacion tarda 2,52 ms frente a 137,98 ms del SD-VAE estandar, una mejora de 54,6x, con un checkpoint de 11,45 MB frente a ~99 MB. El modelo no tiene descargas ni likes en Hugging Face en el momento de la consulta y su licencia es CreativeML OpenRAIL-M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de decodificacion directa a pixeles sobre U-Net SD 1.5 congelado (ResBlocks 3x3 + iDWT de Haar analitico) |
| Parametros totales | No disponible en numero de parametros; checkpoint de 11,45 MB en BF16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | No disponible (checkpoint distribuido en BF16) |
| Idiomas soportados | No disponible (prompts en texto; no se declaran idiomas) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | Checkpoint .pt (sd15_dwd_l4_ema.pt) y script de inferencia infer_sd15_dwd_l4.py |

## Arquitectura y entrenamiento

La arquitectura es una cabeza de prediccion de pixeles que se acopla al U-Net de SD 1.5 sin modificarlo. En el paso final de muestreo, la cabeza toma caracteristicas multiescala de 64x64: h_up2 con 640 canales, h_up3 con 320 canales y z0_hat con 4 canales, ademas de condicionamiento FiLM del timestep. A partir de ahi decodifica a RGB mediante bloques residuales progresivos con operaciones Nearest + 3x3 optimizadas para Tensor Cores y una lectura final iDWT 2D de Haar en FP32. El objetivo de este diseno es eliminar las costuras de parche de 8 px y los patrones de tablero de 2 px y 4 px que aparecen en cabezas DWD lineales sobre SD 1.5.

El entrenamiento se documenta hasta el paso 7500 (curvas de entrenamiento incluidas en la model card). No se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO. El checkpoint evaluado es la EMA de 7500 pasos (sd15_dwd_l4_ema.pt). El U-Net permanece congelado al 100 %, lo que garantiza una deriva de trayectoria latente del 0,00 %.

## Capacidades

- Generacion text-to-image sobre SD 1.5 (base Lykon/dreamshaper-8-lcm) con decodificacion directa a RGB sin VAE.
- Soporte de conteos de pasos arbitrarios: --steps 4, 6, 8 o 12.
- Soporte de relaciones de aspecto arbitrarias en multiplos de 8 (por ejemplo, --height 768 --width 512).
- Compatibilidad con el pipeline LCM de 8 pasos y CFG=2.
- Decodificacion de baja latencia (2,52 ms a 512x512 en L4) y checkpoint reducido (11,45 MB).
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Generacion de imagenes en produccion con requisitos de latencia estrictos: al sustituir el SD-VAE por una cabeza de 2,52 ms, el cuello de botella de decodificacion desaparece y permite servir peticiones text-to-image con menor tiempo de respuesta por imagen.
- Servicio de generacion de imagenes en GPUs de gama media o consumer: el checkpoint de 11,45 MB y la decodificacion rapida reducen la huella de memoria y el coste por imagen en despliegues con L4 o GPUs similares.
- Pipelines de generacion por lotes en entornos con presupuesto de VRAM ajustado: al eliminar el VAE (~99 MB) se libera memoria para aumentar el tamano de lote o la resolucion.
- Prototipado e investigacion sobre decodificacion sin VAE: el modelo sirve como referencia reproducible del enfoque DWD con U-Net congelado y permite comparar metricas de fidelidad (PSNR 31,96 dB, LPIPS 0,0758) frente al VAE estandar.
- Generacion de imagenes con relaciones de aspecto personalizadas (por ejemplo, 768x512) para banners, miniaturas o formatos editoriales, aprovechando el soporte de resoluciones en multiplos de 8.
- Evaluacion de calidad de reconstruccion en tareas de imagen: las metricas de costura (8 px: 0,917/0,938; 2 px: 0,9858) permiten validar si la cabeza es adecuada para escenas con cielos, paredes o superficies lisas donde los artefactos de parche son visibles.

## Benchmarks y rendimiento

Resultados medidos en NVIDIA L4, 512x512, LCM de 8 pasos, CFG=2, paso 7500:

| Metrica | SD-VAE estandar | v1sd15dwd (paso 7500) |
|---|---|---|
| Latencia de decodificacion (512x512, B=1, L4) | 137,98 ms | 2,52 ms (54,6x mas rapido) |
| Tamano del checkpoint (BF16) | ~99 MB | 11,45 MB |
| PSNR frente a SD-VAE | — | 31,96 dB (Wall/Sky: 35,73 dB; Cat: 32,26 dB; Lighthouse: 30,98 dB; Bakery: 28,87 dB) |
| VGG-LPIPS frente a SD-VAE | — | 0,0758 |
| Ratio de costura de 8 px (1,00 = sin rejilla) | ~1,00 | 0,917 / 0,938 (Cat: 0,98 / 1,01) |
| Ratio de costura de 2 px (1,00 = sin rejilla) | ~1,00 | 0,9858 |
| Deriva de trayectoria latente | 0,00 % | 0,00 % (U-Net intacto) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint de la cabeza ocupa 11,45 MB en BF16 y se suma al U-Net de SD 1.5 y al codificador de texto del modelo base.
- GPU recomendadas: NVIDIA L4 (donde se midieron los resultados); no se especifican otras GPU en la informacion disponible.
- Cabe en GPU consumer: no se declara explicitamente, aunque el modelo base SD 1.5 es compatible con GPU consumer; el beneficio principal es la reduccion de memoria y latencia frente al VAE.
- Opciones de despliegue: script propio infer_sd15_dwd_l4.py con diffusers 0.35.2, transformers 4.57.6, accelerate 1.11.0 y pillow; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput estimados: 2,52 ms de decodificacion a 512x512 con B=1 en L4; no se proporciona throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| v1sd15dwd | Cabeza de 11,45 MB (BF16) sobre SD 1.5 | 512x512 y multiplos de 8 | Decodificacion 2,52 ms; PSNR 31,96 dB frente a SD-VAE | CreativeML OpenRAIL-M | Hugging Face (ApacheOne/v1sd15dwd) |
| Lykon/dreamshaper-8-lcm | Modelo base SD 1.5 completo | SD 1.5 (512x512) | No disponible en esta ficha | CreativeML OpenRAIL-M | Hugging Face |
| SD 1.5 con SD-VAE estandar | VAE de ~99 MB | SD 1.5 (512x512) | Decodificacion 137,98 ms en L4 | CreativeML OpenRAIL-M | Disponible como componente estandar de SD 1.5 |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una cabeza de decodificacion, no un generador autonomo: requiere el U-Net y el codificador de texto de Lykon/dreamshaper-8-lcm para funcionar.
- La fidelidad frente al SD-VAE no es perfecta: PSNR de 31,96 dB y LPIPS de 0,0758, con el peor caso en Bakery (28,87 dB).
- Los ratios de costura de 8 px (0,917/0,938) indican que la eliminacion de artefactos de rejilla no es total en todos los casos.
- Riesgo de sesgos y alucinacion visual heredado del modelo base SD 1.5 y de su dataset de entrenamiento; no se documentan analisis de sesgo en la informacion disponible.
- Restricciones de licencia: CreativeML OpenRAIL-M impone condiciones de uso (prohibiciones de uso malicioso y requisitos de atribucion y redistribucion de la licencia); revisar antes de uso comercial.
- No se declaran idiomas soportados ni evaluaciones multilingues de los prompts.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, por lo que no existe validacion comunitaria publica.
- La fecha de creacion indicada (2026-12-13) y la referencia arXiv:2611.22287 deben verificarse antes de citarlas en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ApacheOne/v1sd15dwd
- Modelo base: https://huggingface.co/Lykon/dreamshaper-8-lcm
- Paper de referencia (Decoding Without a Decoder): https://arxiv.org/abs/2611.22287
