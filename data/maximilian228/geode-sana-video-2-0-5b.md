# Maximilian228/Geode-SANA-Video-2.0-5B

## Resumen

Geode-SANA-Video-2.0-5B es un paquete de pesos cuantizados y empaquetados para ejecución local en teléfonos Android del modelo de generación de vídeo SANA-Video 2.0 5B de NVIDIA (checkpoint 720p de 4 pasos). No es un modelo entrenado desde cero: es una conversión de cuatro componentes (transformer de vídeo, LoRA de primera/última imagen, VAE de LTX-2.3 y encoder de texto Gemma 2 2B it) orientada a los motores propios de la aplicación Geode, que permite generar vídeo silencioso de 3 a 10 segundos a 832x480 o 1280x736 sin salida de datos del dispositivo.

Su relevancia radica en el despliegue: cuantiza el transformer y el encoder de texto a 8 bits (con giro de Hadamard de 512 puntos en la variante NPU y escalas cada 32 entradas en la variante int8), mantiene VAE y LoRA en fp16 y almacena todo en el orden de lectura de los motores de Geode, sin reentrenamiento. El repositorio ocupa 17,2 GB y se divide en dos carpetas: `npu8/` (8,5 GB) para NPUs Snapdragon compatibles y `i8/` (8,7 GB) para el resto de teléfonos.

La licencia es un compuesto de tres acuerdos: Apache-2.0 para el transformer y la LoRA, LTX-2 Community License para el VAE y Gemma Terms of Use para el encoder de texto, con restricciones comerciales relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para video (SANA-Video 2.0) + VAE de LTX-2.3 + encoder de texto Gemma 2 2B it + LoRA de primera/ultima imagen |
| Parametros totales | 5B en el transformer de video (el resto de componentes no se detalla) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (transformer y text encoder, escala cada 32 entradas en `i8/`; 8 bits tras giro de Hadamard de 512 puntos en `npu8/`), fp16 (VAE, LoRA y capas pequenas del transformer) |
| Idiomas soportados | en |
| Licencia | other: Apache-2.0 (transformer y LoRA) + LTX-2 Community License (VAE) + Gemma Terms of Use (text encoder) |
| Formato de pesos | binarios propietarios de Geode (`dit_npu8.bin`, `f3_lora.bin`, `te_npu8.bin`, `vae_npu16.bin`, `tokenizer.bin`, `geode.json`) |

## Arquitectura y entrenamiento

El componente principal es el transformer de difusion SANA-Video 2.0 5B de NVIDIA en su variante 720p de 4 pasos, que genera vídeo a partir de ruido en cuatro pasos de muestreo. La conversión aplica el adaptador RL auxiliar del release a 0,85 de su intensidad y redondea los pesos a 8 bits; en `npu8/` los pesos van detrás de un giro de Hadamard de 512 puntos con una escala por salida, mientras que en `i8/` se usa int8 con una escala cada 32 entradas. Las capas pequeñas del transformer se mantienen en fp16.

El resto del pipeline lo componen una LoRA de primera y última imagen (First-Frame LoRA f3, fp16, aplicada en tiempo de ejecución solo cuando se aporta una imagen), el VAE de vídeo de LTX-2.3 en fp16 (con los kernels del encoder sumados sobre el tiempo, ya que solo codifica imágenes individuales) y el encoder de texto Gemma 2 2B it cuantizado a 8 bits. No hubo reentrenamiento: todo es cuantización y reordenación de pesos para los motores de Geode, con los ficheros de licencia y aviso legal junto a los pesos en cada carpeta.

## Capacidades

- Generación de vídeo texto a vídeo (text-to-video) silencioso de 3 a 10 segundos.
- Generación de vídeo imagen a vídeo (image-to-video) con primera imagen, última imagen o ambas, mediante la LoRA f3.
- Resoluciones de salida 832x480 y 1280x736, en orientación horizontal o vertical.
- Muestreo en 4 pasos, orientado a latencia baja en dispositivo.
- Ejecución completamente local en Android, sin envío de datos fuera del teléfono.
- Aceleración por NPU Snapdragon (carpeta `npu8/`, con test previo de compatibilidad en la app) o por CPU/GPU OpenCL/NPU Hexagon v79 o superior (carpeta `i8/`).
- Sin soporte de audio, tool calling, agentes ni capacidades multilingües más allá del inglés.

## Casos de uso

- Creación de vídeo corto en el propio teléfono sin conexión: la app convierte un texto en un clip de 3 a 10 segundos a 832x480 o 1280x736; adecuado para escenarios con requisitos de privacidad donde no puede salir contenido del dispositivo.
- Interpolación entre dos imágenes fijas: aportando primera y última imagen, la LoRA f3 genera la transición intermedia; útil para animar fotos o crear transiciones entre dos estados visuales.
- Prototipado de ideas en movilidad: generación rápida de clips de 5 segundos (19,9 s en un Snapdragon 8 Elite con `npu8/`) para validar conceptos antes de producir con modelos mayores en servidor.
- Aplicaciones de accesibilidad o educación sin conectividad: explicaciones visuales generadas localmente en dispositivos sin red fiable.
- Demos y pruebas de integración en pipelines Android: el paquete incluye manifiesto `geode.json` con tamaños y SHA-256 de cada fichero, lo que facilita verificar la integridad de la descarga en despliegues automatizados.
- Evaluación de cuantización en NPU: la comparativa de PSNR entre `npu8/` (33,0 dB) e `i8/` (42,1 dB) permite medir el impacto de la cuantización con giro de Hadamard frente a int8 estándar en un dispositivo concreto.

## Benchmarks y rendimiento

Datos medidos en un RedMagic 10 Pro (Snapdragon 8 Elite), desde línea de comandos y con la pantalla apagada, una ejecución por configuración. PSNR frente a los fotogramas que produce el original en coma flotante de 32 bits desde el mismo ruido.

| Video | Carpeta | Tiempo total | PSNR |
|---|---|---|---|
| 832x480, 5 s, desde texto | `npu8/` | 19,9 s | 33,0 dB |
| 832x480, 5 s, desde texto | `i8/` en NPU | 64,4 s | 42,1 dB |
| 832x480, 10 s, desde texto | `i8/` en NPU | 113,9 s | no medido |
| 1280x736, 10 s, desde dos imágenes (decoder antes de su última revisión) | `npu8/` | 122,6 s | 48,9 dB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Almacenamiento: 17,2 GB para el repositorio completo; 8,5 GB para `npu8/` y 8,7 GB para `i8/` por separado.
- NPU Snapdragon compatible con el motor NPU de Geode para `npu8/` (la app realiza primero un test con un modelo pequeño); `i8/` funciona sobre CPU, GPU OpenCL o NPU Hexagon v79 y posteriores.
- VRAM: no disponible; el despliegue objetivo es memoria unificada de teléfono, no GPU de escritorio.
- GPU de escritorio recomendadas: no disponible; no se documenta ejecución fuera de Android.
- Despliegue: exclusivamente mediante los motores de la app Geode; no se ofrecen pesos en safetensors, GGUF ni integración con vLLM, llama.cpp, Ollama o TGI.
- Rendimiento medido: 19,9 s para 5 s de vídeo a 832x480 en `npu8/` (Snapdragon 8 Elite); 64,4 s con `i8/` en NPU; 113,9 s para 10 s con `i8/`; 122,6 s para 10 s a 1280x736 desde dos imágenes con `npu8/`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Geode-SANA-Video-2.0-5B | 5B (transformer) | 3-10 s, 832x480 o 1280x736 | 19,9 s por 5 s en Snapdragon 8 Elite (npu8) | Apache-2.0 + LTX-2 Community + Gemma | Hugging Face, solo formato Geode |
| SANA-Video 2.0 5B 720p 4step (original) | 5B | no disponible | referencia fp32 del paquete | Apache-2.0 | Hugging Face, pesos originales |
| LTX-2.3 (VAE usado como componente) | no disponible | no disponible | no disponible | LTX-2 Community License | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de generación de vídeo en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el encoder de texto es Gemma 2 2B it y el pipeline está etiquetado únicamente para `en`.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación visual: el autor señala un artefacto propio del modelo, un tejido fino de color que puede aparecer sobre nieve o espuma en los primeros fotogramas de vídeos cortos y pequeños; el original lo dibuja en el mismo lugar.
- Restricciones de licencia: el VAE se rige por la LTX-2 Community License (párrafo 4 y Anexo A), que exige licencia de pago a Lightricks para entidades con ingresos anuales de 10 millones de USD o más y para cualquier producto que compita directamente con los comerciales de Lightricks, con independencia de los ingresos; el encoder de texto se rige por la sección 3.2 de los Gemma Terms of Use. Prohibido generar vídeos de personas reales sin consentimiento, contenido ilegal o dañino, y todo vídeo publicado debe declararse generado por una máquina.
- Los términos de licencia deben acompañar a cualquier copia de los ficheros.
- Formato propietario: los pesos solo son utilizables con los motores de Geode; no hay conversión documentada a safetensors ni a GGUF.
- Proyecto independiente: NVIDIA, Lightricks, Google y Josh Hughes no lo han hecho ni lo respaldan.
- El PSNR depende más de la escena que del motor; las cifras de rendimiento son de un único dispositivo y una única ejecución.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Maximilian228/Geode-SANA-Video-2.0-5B
- Aviso legal y licencias: https://huggingface.co/Maximilian228/Geode-SANA-Video-2.0-5B/blob/main/npu8/NOTICE.txt
- Modelo base: https://huggingface.co/Efficient-Large-Model/SANA-Video_2.0_5B_720p_4step
- LoRA de primera imagen: https://huggingface.co/JoshHughes/sana-video2-firstframe-lora
- VAE de LTX-2.3: https://huggingface.co/Lightricks/LTX-2.3
- Encoder de texto: https://huggingface.co/google/gemma-2-2b-it
- Aplicación Geode: https://geode.tifu.xyz
