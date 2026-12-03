# Heatdh/PhysDNet

## Resumen

PhysDNet es una red neuronal convolucional ligera para la eliminación de niebla (dehazing) en imágenes, desarrollada por Rayen Dhahri, Lei Sun, Victor Javier Kartsch Morinigo, Alice Pagnoux, Luca Benini, Danda Pani Paudel y Luc Van Gool, y presentada en la main track de NeurIPS 2026. El modelo aborda la restauración de imágenes degradadas por niebla en escenarios de conducción autónoma y robótica, combinando información de una cámara con datos de profundidad opcionales procedentes de LiDAR, sensores RGB-D o estereoscopía. Su propuesta técnica central es la "amplificación de gradiente guiada por física" (physics-driven gradient amplification), junto con una fusión por compuertas sensible a máscaras entre un codificador de imagen y un codificador de profundidad.

La arquitectura emplea exclusivamente operadores estándar (convoluciones depthwise-separables, BatchNorm, ReLU6 y upsampling bilineal), lo que permite compilarla a TensorRT y desplegarla en NPUs INT8 de función fija con un consumo inferior a 4 W. Se distribuyen tres variantes de tamaño (S, M y L) con 0,72 M, 2,95 M y 6,59 M de parámetros respectivamente, y tres checkpoints según la configuración de sensores: cámara monocroma con LiDAR, solo RGB y RGB-D.

Es relevante ahora porque demuestra que un modelo de restauración de imagen de muy bajo coste computacional puede alcanzar calidad competitiva en entornos embebidos y de automoción, un nicho donde los modelos generativos de gran tamaño resultan inviables. No obstante, el autor advierte explícitamente de que los pesos publicados son puntos de partida para fine-tuning, no modelos listos para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con codificador de imagen, codificador de profundidad y fusión por compuertas sensible a máscaras; convoluciones depthwise-separables, BatchNorm, ReLU6, upsampling bilineal |
| Parametros totales | 0,72 M (S), 2,95 M (M), 6,59 M (L); RGB-D: 2,91 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | INT8 PTQ (validado en NPU de función fija); exportación a TensorRT FP16 e INT8; ONNX |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch, dict con `model` y `config`); exportación a ONNX y TensorRT |

## Arquitectura y entrenamiento

PhysDNet es una red convolucional de dos ramas: un codificador de imagen que procesa la entrada visual y un codificador de profundidad que procesa un mapa de profundidad disperso. Ambas ramas se combinan mediante una fusión por compuertas sensible a máscaras (mask-aware gated fusion), que permite al modelo ponderar la contribución de la profundidad según su disponibilidad y fiabilidad. El entrenamiento emplea un objetivo de doble cabeza guiado por física (physics-guided dual-head objective), aunque en la inferencia solo se utiliza la cabeza directa. La red usa exclusivamente operadores estándar, lo que garantiza compatibilidad con compiladores de TensorRT y NPUs INT8.

Los checkpoints se entrenaron sobre tres conjuntos de datos distintos según la configuración de sensores: Seeing Through Fog (STF) para el escenario monocromo con LiDAR, RESIDE-6K para solo RGB y SUN-RGBD (escenas Kinect v2) para RGB-D. Los modelos de STF se entrenaron por fases, no en una única ejecución hasta convergencia. En el caso RGB-D, el modelo se entrenó viendo solo el 3 % de los píxeles de profundidad, seleccionados aleatoriamente, para imitar un sensor de profundidad disperso. El checkpoint RGB-D se entrenó sin la cabeza de física porque esta variante obtuvo mejor puntuación en ese conjunto. No se especifica en la información disponible el número de tokens ni la composición detallada de los datasets, ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de imagen).

## Capacidades

- Eliminación de niebla en imágenes (dehazing) con restauración de contraste y color.
- Restauración de imagen en general (image-to-image), incluyendo escenas con degradación atmosférica.
- Fusión multimodal de cámara y profundidad: acepta LiDAR disperso, RGB-D o estereoscopía.
- Funcionamiento sin sensor de profundidad: la variante RGB pliega la rama de profundidad en constantes, dejando una única entrada de imagen.
- Robustez ante profundidad dispersa: mantiene calidad con solo el 3 % de píxeles de profundidad (31,41 dB) y hasta el 10 % (31,4 dB).
- Despliegue en hardware de borde: compilación a TensorRT y a NPUs INT8 de función fija.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica a su dominio).

## Casos de uso

- **Conducción autónoma en condiciones de niebla**: el modelo restaura la imagen de la cámara del vehículo usando LiDAR disperso para mejorar la visibilidad de la escena, lo que resulta adecuado por su entrenamiento en el dataset automotriz Seeing Through Fog y su latencia de 58,5 FPS en Jetson Orin Nano con la variante M.
- **Vigilancia y monitorización con cámaras IP**: la variante RGB-only (`physdnet_m_rgb.pth`) puede aplicarse a flujos de vídeo de cámaras convencionales para mejorar la visibilidad en días con niebla, sin necesidad de sensores adicionales, gracias a su bajo coste computacional (6,33 GMACs a 256²).
- **Robótica de interior con sensores RGB-D**: la variante RGB-D (`physdnet_m_rgbd.pth`) restaura escenas interiores de hasta 10 m de profundidad usando Kinect v2 o sensores similares, adecuada para robots de servicio que operan en entornos con niebla o humo.
- **Preprocesado en pipelines de percepción embebida**: al compilarse a TensorRT o NPU INT8, el modelo puede insertarse como etapa de preprocesado antes de un detector de objetos o un sistema de segmentación en dispositivos de bajo consumo (<4 W), mejorando la entrada visual sin penalizar el presupuesto energético.
- **Drones y UAVs con carga útil limitada**: la variante S (0,72 M de parámetros, 2,24 GMACs) permite dehazing en tiempo real (108,3 FPS en Jetson Orin Nano, 99 FPS en NPU INT8) en plataformas aéreas con restricciones de peso y energía.
- **Sistemas de asistencia a la conducción (ADAS) de gama media**: la variante M con LiDAR es el "default recomendado" por el autor para Jetson Orin, lo que la hace idónea para integrarse en unidades ECU de vehículos que ya disponen de LiDAR pero no de GPU de altas prestaciones.
- **Investigación en restauración de imagen multimodal**: los checkpoints sirven como inicialización para fine-tuning en nuevos sensores y condiciones de niebla, según indica el propio autor, lo que facilita experimentos académicos sobre fusión cámara-profundidad.

## Benchmarks y rendimiento

Los datos disponibles provienen de las tablas de la model card. Cada tabla corresponde a un dataset distinto y el autor advierte de que no deben compararse entre sí.

**Monocromo + LiDAR (STF, validación con niebla sintética, 256×256):**

| Variante | Params | GMACs | PSNR | SSIM | Jetson Orin Nano TensorRT FP16 | NPU INT8 PTQ (<4 W) |
|---|---|---|---|---|---|---|
| PhysDNet-L | 6,59 M | 18,98 | 36,46 dB | 0,9606 | 38,8 FPS | 29 FPS |
| PhysDNet-M | 2,95 M | 8,56 | 35,53 dB | 0,9569 | 58,5 FPS | 45 FPS |
| PhysDNet-S | 0,72 M | 2,24 | 32,80 dB | 0,9331 | 108,3 FPS | 99 FPS |

**Solo RGB (RESIDE-6K):**

| Variante | Params | GMACs | PSNR |
|---|---|---|---|
| PhysDNet-M | 2,95 M | 6,33 (rama de profundidad plegada) | 28,4 dB en SOTS-mix (1.000 imágenes) |

**RGB-D (SUN-RGBD, Kinect v2, niebla sintética):**

| Variante | Params | GMACs | PSNR | SSIM |
|---|---|---|---|---|
| PhysDNet-M (sin cabeza de física) | 2,91 M | 8,56 | 31,41 dB | 0,9614 |

Para la variante RGB-D, el rendimiento varía según la densidad de profundidad: 31,4 dB con el 10 % de píxeles, 28,7 dB con el 1 % y 19,3 dB con el 0,3 %.

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) por no ser benchmarks aplicables a este dominio.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita; dado el tamaño (0,72–6,59 M de parámetros), el modelo cabe holgadamente en cualquier GPU consumer, con huella de memoria inferior a 1 GB incluso en FP32.
- **GPU recomendadas**: Jetson Orin Nano (medido), GPUs de clase Jetson Orin, y por extensión cualquier GPU NVIDIA con soporte TensorRT (A100, H100, RTX 4090, etc.) para inferencia de altas prestaciones.
- **Consumer GPU**: sí, cabe en cualquier GPU consumer moderna; el cuello de botella no es la memoria sino el soporte de TensorRT.
- **Opciones de despliegue**: TensorRT (FP16 e INT8), ONNX, NPUs INT8 de función fija; el repositorio de GitHub proporciona los scripts de exportación y compilación. No se menciona soporte de llama.cpp, Ollama, vLLM ni TGI (no aplicables a un modelo de imagen).
- **Latencia y throughput**: medidos a 256×256 y batch 1: 108,3 FPS (S), 58,5 FPS (M) y 38,8 FPS (L) en Jetson Orin Nano con TensorRT FP16; 99, 45 y 29 FPS respectivamente en NPU INT8 con consumo inferior a 4 W.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables de dehazing (como FFA-Net, AECR-Net, DehazeFormer o D4) que permitan una comparación rigurosa de parámetros, contexto y licencia. La model card no incluye tabla comparativa con alternativas.

| Modelo | Params | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PhysDNet-S | 0,72 M | No aplica | MIT | Hugging Face (pesos) + GitHub |
| PhysDNet-M | 2,95 M | No aplica | MIT | Hugging Face (pesos) + GitHub |
| PhysDNet-L | 6,59 M | No aplica | MIT | Hugging Face (pesos) + GitHub |
| Alternativas de dehazing | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Los checkpoints son pesos iniciales, no modelos listos para producción**: el autor indica explícitamente que deben usarse para inicializar y luego hacer fine-tuning con datos del sensor propio.
- **Sobreajuste al sensor y dataset de entrenamiento**: cada checkpoint aprendió su cámara, su densidad y rango de profundidad y su tipo de niebla concretos; el rendimiento en sensores distintos será previsiblemente inferior.
- **Entrenamiento por fases en STF**: los modelos de STF no se entrenaron en una única ejecución hasta convergencia.
- **Dependencia de la densidad de profundidad**: en RGB-D, la calidad cae de 31,4 dB (10 % de píxeles) a 28,7 dB (1 %) y a 19,3 dB (0,3 %), lo que limita su uso con sensores de profundidad muy dispersos.
- **Riesgo de alucinación**: no aplica en el sentido de generación de texto, pero sí existe riesgo de artefactos o reconstrucciones incorrectas en zonas sin información visual o de profundidad suficiente.
- **Sesgos**: no documentados en la información disponible; los datasets (STF, RESIDE, SUN-RGBD) tienen sesgos de dominio (automoción, escenas sintéticas, interiores) que pueden trasladarse al modelo.
- **Licencia MIT**: permite uso comercial, pero el autor no ofrece garantías de rendimiento en producción; la responsabilidad del fine-tuning y validación recae en el usuario.
- **Actualizaciones previstas**: se planean checkpoints mejorados; conviene seguir el repositorio de GitHub para notificaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Heatdh/PhysDNet
- Paper (arXiv): https://arxiv.org/abs/2611.10376
- Página de NeurIPS 2026: https://neurips.cc/virtual/2026/loc/sydney/poster/152574
- Página del proyecto: https://rayendhahri.com/PhysDnet/
- Código y scripts de despliegue (GitHub): https://github.com/Heatdh/PhysDnet
- Perfil del autor principal: https://rayendhahri.com/
- Página de Lei Sun: https://ahupujr.github.io/
