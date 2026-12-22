# Maximilian228/Geode-RIFE-4.25

## Resumen

Geode-RIFE-4.25 es una conversión a fp16 del modelo RIFE 4.25 (Real-Time Intermediate Flow Estimation), una red neuronal de interpolación de fotogramas de vídeo desarrollada originalmente por Zhewei Huang y colaboradores (ECCV 2022). El modelo estima el flujo óptico intermedio entre dos fotogramas consecutivos para sintetizar fotogramas intermedios, lo que permite aumentar la tasa de refresco de cualquier vídeo de forma perceptual. El repositorio lo publica Maximilian228 como parte del proyecto Geode, una aplicación Android de generación y reproducción de vídeo.

La relevancia de esta ficha radica en su enfoque de despliegue en dispositivo: con solo 5,4 millones de parámetros y 11 MB en fp16, RIFE 4.25 es lo bastante ligero para ejecutarse en la CPU, GPU (OpenCL) o NPU (Hexagon con unidad matricial) de un teléfono móvil. La model card reporta latencias de 52 ms por fotograma a 1280x736 en NPU de un Snapdragon 8 Elite y 231 ms a 4K, lo que lo convierte en un caso de estudio útil para inferencia de vídeo en tiempo real en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de estimación de flujo óptico (RIFE, basada en convoluciones y bloques residuales con factor beta) |
| Parametros totales | 5,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión por fotograma, no de texto) |
| Tipos de cuantizacion | fp16 (16 bits de coma flotante) |
| Idiomas soportados | no disponible (modelo de vídeo, sin componente lingüístico) |
| Licencia | MIT (Copyright (c) 2021 hzwer) |
| Formato de pesos | `rife_f16.bin` (binario personalizado) con `geode.json` describiendo la forma de la red y la ubicación de cada tensor |

## Arquitectura y entrenamiento

RIFE (Real-Time Intermediate Flow Estimation) es una red convolucional diseñada para estimar el flujo óptico intermedio entre dos fotogramas y sintetizar el fotograma intermedio a partir de ese flujo. La arquitectura emplea bloques residuales en los que el factor beta de cada bloque se multiplica dentro de la convolución, una simplificación que reduce operaciones en inferencia. El modelo original se describe en el artículo "Real-Time Intermediate Flow Estimation for Video Frame Interpolation" (ECCV 2022, arXiv:2011.06294).

Esta versión concreta no ha sido reentrenada: los cambios respecto al checkpoint original son exclusivamente de formato. Las convoluciones se redondean a fp16 y se reordenan a (salida, fila, columna, entrada); el factor beta de cada bloque residual se fusiona en su convolución; y se eliminan las partes utilizadas únicamente durante el entrenamiento. El checkpoint de origen es el que publica el proyecto vs-rife de HolyWu, derivado de Practical-RIFE de hzwer.

## Capacidades

- Interpolación de fotogramas de vídeo: sintetiza fotogramas intermedios entre dos fotogramas consecutivos para duplicar o aumentar la tasa de refresco.
- Estimación de flujo óptico intermedio entre pares de imágenes.
- Funciona a cualquier resolución, incluyendo 720p, 1080p y 4K.
- Ejecución en dispositivo: soporta CPU, GPU vía OpenCL y NPU Hexagon con unidad matricial en Android.
- Dos variantes de despliegue: carpeta `fp16/` (CPU, GPU o NPU) y carpeta `NPU/` (motor NPU de Geode, todo en la NPU).
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Mejora de vídeo generado por IA en móvil: Geode interpola fotogramas de los vídeos que genera la propia aplicación para suavizar el movimiento, aprovechando que el modelo cabe en 11 MB y corre en NPU a 52 ms por fotograma a 720p.
- Reproducción de vídeo a mayor tasa de refresco en Android: cualquier vídeo de 30 fps puede convertirse a 60 fps en el dispositivo, sin subir contenido a la nube, usando el motor NPU o GPU según el terminal.
- Interpolación de vídeo 4K en tiempo real: con 231 ms por fotograma en NPU (4,3 fps) o 290 ms en GPU, es adecuado para procesado por lotes de clips cortos en un teléfono de gama alta.
- Aceleración de vídeo para pantallas de alta frecuencia: los terminales con pantallas de 120 Hz pueden mostrar contenido de 30 o 60 fps con movimiento más fluido sin recodificar en servidor.
- Procesado offline de grabaciones de cámara: al no requerir conexión ni GPU de servidor, permite aplicar interpolación a grabaciones locales antes de compartirlas.
- Integración en pipelines de edición móvil: el formato binario con `geode.json` permite cargar la red en un motor propio y encadenarla con otros efectos de vídeo en la misma aplicación.

## Benchmarks y rendimiento

La model card reporta PSNR del fotograma sintetizado frente a la red del autor en coma flotante de 32 bits, medido en un RedMagic 10 Pro (Snapdragon 8 Elite) con la pantalla apagada:

| Resolución | `NPU/` (motor NPU de Geode) | `fp16/` (GPU) | `fp16/` (CPU) |
|---|---|---|---|
| 1280 x 736 | 52 ms, 74,0 dB, 160 MB | 116 ms, 69,0 dB, 187 MB | 1,4 s, 78,2 dB, 240 MB |
| 1920 x 1080 | 104 ms, 323 MB | 220 ms, 370 MB | no disponible |
| 3840 x 2160 | 231 ms, 78,9 dB, 551 MB | 290 ms, 71,8 dB, 681 MB | no disponible |

La red del autor en modo fp16 de PyTorch obtiene 74,7 dB a 1280 x 736, como referencia. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es de lenguaje.

## Requisitos de hardware

- Tamaño de pesos: 11 MB en fp16, por lo que cabe en cualquier dispositivo móvil.
- Memoria por inferencia según la model card: 160 MB (NPU, 720p), 323 MB (NPU, 1080p), 551 MB (NPU, 4K), 187 MB (GPU, 720p), 370 MB (GPU, 1080p), 681 MB (GPU, 4K) y 240 MB (CPU, 720p).
- GPU recomendadas: no hay datos para GPUs de escritorio; la model card solo documenta Snapdragon 8 Elite. Por tamaño, cualquier GPU de consumo moderna puede ejecutarlo.
- Cabe en GPU de consumo: sí, con 11 MB de pesos y menos de 1 GB de memoria de trabajo.
- Opciones de despliegue: motores propios de Geode (CPU, OpenCL, NPU Hexagon) y el formato binario `rife_f16.bin` con `geode.json`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 52 ms/fotograma en NPU a 720p (unos 19 fps), 104 ms a 1080p (unos 9,6 fps) y 231 ms a 4K (unos 4,3 fps); en GPU, 116 ms a 720p (unos 8,6 fps) y 220 ms a 1080p (unos 4,5 fps).

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Geode-RIFE-4.25 | 5,4 M | Interpolación de fotogramas en dispositivo (fp16, Android) | MIT | Hugging Face, repo de 0,0 GB |
| RIFE 4.25 original (Practical-RIFE) | 5,4 M | Interpolación de fotogramas en PyTorch | MIT | GitHub de hzwer |
| Checkpoint de vs-rife | 5,4 M | Interpolación de fotogramas para VapourSynth | MIT | GitHub de HolyWu |
| Red del autor en PyTorch fp16 | 5,4 M | Referencia de precisión (74,7 dB a 720p) | MIT | Incluida en Practical-RIFE |

La diferencia principal frente a las alternativas es el formato: Geode-RIFE-4.25 está empaquetado en fp16 con tensores reordenados y factor beta fusionado para motores móviles, mientras que los originales están orientados a PyTorch o VapourSynth. No se dispone de comparativas con otros modelos de interpolación (DAIN, FILM, EMA-VFI) en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo interpola fotogramas: no genera texto, no razona y no tiene capacidades lingüísticas.
- La precisión en fp16 es inferior a la referencia fp32: 74,0 dB frente a 74,7 dB a 720p en NPU, y 69,0 dB en GPU, lo que puede producir artefactos leves en escenas con movimiento complejo.
- El rendimiento reportado se ha medido únicamente en un Snapdragon 8 Elite; no hay datos de otros SoC ni de GPUs de escritorio.
- La carpeta `NPU/` solo funciona en teléfonos cuyo NPU sea compatible con el motor NPU de Geode; la aplicación lo comprueba con un modelo pequeño antes de usarla.
- La licencia MIT permite uso comercial, pero exige conservar el aviso de copyright de hzwer y el archivo `NOTICE.txt` con la atribución y los cambios realizados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0,0 GB, por lo que la disponibilidad y el mantenimiento del paquete no están contrastados.
- No se documentan sesgos ni riesgos de alucinación propios de modelos de lenguaje, pero sí el riesgo de artefactos visuales en interpolación de escenas con oclusiones o movimientos no rígidos.

## Enlaces

- Hugging Face: https://huggingface.co/Maximilian228/Geode-RIFE-4.25
- Aplicación Geode: https://geode.tifu.xyz
- Practical-RIFE (hzwer): https://github.com/hzwer/Practical-RIFE
- Licencia MIT de Practical-RIFE: https://github.com/hzwer/Practical-RIFE/blob/main/LICENSE
- vs-rife (HolyWu): https://github.com/HolyWu/vs-rife
- Artículo RIFE (arXiv:2011.06294): https://arxiv.org/abs/2011.06294
