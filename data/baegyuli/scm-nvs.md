# baegyuli/sCM-NVS

## Resumen

sCM-NVS es un checkpoint experimental de síntesis de vistas novedosas (novel view synthesis, NVS) desarrollado por Gyu Li Bae (Universidad de Hanyang) que acompaña al artículo «Accelerating Diffusion-Based Novel View Synthesis via Consistency Distillation and VAE Decoder Fine-Tuning». Toma como entrada seis imágenes calibradas de una escena estática junto con la pose deseada de la cámara y genera una imagen RGB de 832 × 480 en una única pasada de estudiante destilado en cuatro pasos.

El modelo parte de Wan2.1-VACE-1.3B (un modelo base de vídeo/imagen de Wan-AI, aproximadamente 1.300 millones de parámetros), al que se añade una proyección de entrada de 420 canales para la condición de cámara, adaptadores LoRA para el estudiante, un VAE de un único fotograma con adaptadores LoCON entrenados con pérdidas Charbonnier (C) y LPIPS (P), y un embedding de condicionamiento fijo. El checkpoint empaqueta todo en un único fichero safetensors de unos 3,2 GB en BF16, sin necesidad de descargar profesor, codificador de texto ni el modelo base por separado.

Su relevancia práctica reside en la combinación de consistencia (destilación en cuatro pasos) con el ajuste del decodificador VAE para NVS: el modelo alcanza 16,62 dB PSNR, 0,4012 SSIM, 0,3262 LPIPS y 0,1568 DreamSim sobre 426 vistas objetivo de 10 escenas del subconjunto DL3DV-140 SEVA O-split. Es un checkpoint de investigación con 0 descargas y 0 likes en el momento de la consulta, recreado el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion derivado de Wan2.1-VACE-1.3B con destilacion de consistencia (estudiante de 4 pasos), proyeccion de entrada de 420 canales, LoRA en el transformer y LoCON en el decodificador VAE de un fotograma |
| Parametros totales | no disponible (el modelo base Wan2.1-VACE-1.3B tiene 1.300 millones; el checkpoint resultante no declara el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (es un modelo de imagen; la condicion es un conjunto de 6 imagenes mas la pose de camara) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en BF16 |
| Idiomas soportados | no aplica (sin entrada ni salida de texto) |
| Licencia | no disponible en la ficha de Hugging Face; el modelo base Wan2.1-VACE-1.3B se distribuye bajo Apache 2.0 |
| Formato de pesos | safetensors (`scm_nvs.safetensors`, 3.184.070.478 bytes) |

## Arquitectura y entrenamiento

El modelo es un estudiante de difusion por consistencia destilado a partir de un profesor Wan2.1-VACE-1.3B de 50 pasos, modificado con el condicionamiento de cámara de FrameCrafter. Sobre el transformer base se introduce una proyección de entrada de 420 canales que acompaña a las seis vistas calibradas y a la pose de cámara objetivo; los adaptadores LoRA se aplican al transformer y los LoCON al decodificador VAE de un único fotograma, que se entrena adicionalmente con pérdidas Charbonnier y LPIPS (C+P). La inferencia que se publica mantiene el estudiante y la ruta del VAE por vista en BF16 y omite los componentes de vídeo no utilizados del modelo original.

No se dispone de información sobre el número total de tokens o imágenes de entrenamiento, la composición del dataset, ni la existencia de fases de RLHF o DPO. La evaluación publicada en la memoria del proyecto cubre 426 vistas objetivo de 10 escenas del subconjunto DL3DV-140 SEVA O-split, con recorte central de 480 × 480; el profesor de 50 pasos mantuvo una distancia DreamSim menor (0,1081) que el estudiante, lo que indica que la aceleración conlleva una pérdida perceptible de fidelidad.

## Capacidades

- Síntesis de vistas novedosas: genera una imagen RGB de 832 × 480 para una cámara objetivo a partir de seis imágenes calibradas de una escena estática.
- Condicionamiento por cámara: requiere la pose objetivo explícitamente; la fotografía real de esa vista nunca se usa como entrada.
- Destilación de consistencia: el estudiante ejecuta cuatro pasos de muestreo en lugar de los 50 del profesor.
- Adaptación del decodificador: los LoCON del VAE están optimizados con Charbonnier y LPIPS para mejorar detalle perceptual.
- Empaquetado autónomo: un único checkpoint con pesos del transformer, LoRA, VAE de un fotograma, LoCON y embedding de condicionamiento fijo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No hay modo de pensamiento, visión de vídeo ni audio.

## Casos de uso

- Reconstrucción de escenas para investigación en NVS: un laboratorio puede reproducir el protocolo DL3DV-140 SEVA O-split alimentando seis vistas calibradas y comparando PSNR, SSIM, LPIPS y DreamSim frente a su profesor de 50 pasos, usando el script `infer.py` del repositorio.
- Generación de vistas aéreas intermedias en fotogrametría: a partir de seis fotografías de un dron sobre una parcela estática, el modelo sintetiza una cámara nueva de la trayectoria para rellenar huecos antes de pasar a un pipeline de reconstrucción 3D.
- Aumento de datos sintéticos para percepción robótica: se generan vistas nuevas consistentes de un objeto o entorno capturado con cámaras calibradas, ampliando el conjunto de entrenamiento sin volver a grabar físicamente.
- Prototipado rápido de recorridos virtuales: a partir de seis imágenes de una habitación o maqueta, se producen tomas adicionales de 832 × 480 para previsualizar el encuadre antes de grabar con cámara de vídeo o renderizar.
- Revisión de cobertura de un conjunto de imágenes de patrimonio: el modelo puede proponer vistas faltantes en un levantamiento fotográfico con poses conocidas, señalando dónde falta cobertura en una escena.
- Investigación sobre destilación de difusión: se usa como caso de estudio reproducible para comparar la combinación de consistencia y ajuste del decodificador VAE con pérdidas Charbonnier + LPIPS frente a otros métodos de aceleración.

## Benchmarks y rendimiento

Evaluación publicada en la model card sobre 426 vistas objetivo de 10 escenas del DL3DV-140 SEVA O-split, recorte central de 480 × 480:

| Metrica | sCM-NVS (estudiante 4 pasos) | Wan2.1-VACE-1.3B profesor 50 pasos |
|---|---:|---:|
| PSNR | 16,62 dB | no disponible |
| SSIM | 0,4012 | no disponible |
| LPIPS | 0,3262 | no disponible |
| DreamSim | 0,1568 | 0,1081 |

No se han publicado resultados en otras tablas comparativas dentro de la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 3,18 GB en BF16; con activaciones y el VAE de un fotograma, estimación práctica de 6-10 GB de VRAM, aunque el autor no publica una cifra oficial.
- GPU recomendadas: no disponibles en la documentación; por tamaño de pesos, cabe en GPUs de consumo con 12 GB o más, como RTX 3080/4070/4090, y sobradamente en A100, H100 o L40S.
- Cabe en GPU de consumo: previsiblemente en cualquier tarjeta con al menos 12 GB de VRAM en BF16; no hay datos oficiales que confirmen el margen exacto.
- Opciones de despliegue: el autor solo publica un runner propio en PyTorch (`infer.py` del repositorio `softwarerbfl/sCM-NVS`); no ofrece variantes GGUF, integración con vLLM, TGI, llama.cpp ni Ollama, ya que es un modelo de imagen, no de texto.
- Latencia y throughput: no disponibles; la destilación reduce el muestreo de 50 a 4 pasos, pero no se reportan tiempos por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / condicion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sCM-NVS | derivado de 1,3B (total exacto no disponible) | 6 imagenes calibradas + pose de camara | PSNR 16,62; SSIM 0,4012; LPIPS 0,3262; DreamSim 0,1568 | no disponible (base Apache 2.0) | Hugging Face + repo GitHub |
| Wan2.1-VACE-1.3B | 1,3B | condicion de video/imagen | referencia del modelo base; sin tabla NVS publicada | Apache 2.0 | Hugging Face |
| Profesor de 50 pasos en la tesis | no disponible | mismo protocolo NVS | DreamSim 0,1081 (resto no disponible) | no aplicable | no disponible como checkpoint separado |

## Limitaciones y advertencias

- El modelo puede sintetizar incorrectamente contenido no observado, especialmente cuando la vista objetivo tiene poco solapamiento con las seis vistas de entrada.
- Requiere exactamente seis imágenes sin distorsión de una escena estática y una pose de cámara objetivo; no acepta escenas dinámicas ni cámaras sin calibrar.
- El estudiante de 4 pasos empeora la fidelidad perceptiva frente al profesor de 50 pasos (DreamSim 0,1568 frente a 0,1081), por lo que no es adecuado cuando se exige máxima fidelidad.
- La licencia del checkpoint no está declarada en la ficha; solo el modelo base Wan2.1-VACE-1.3B es Apache 2.0, por lo que el uso comercial requiere aclarar los términos con el autor.
- No soporta entrada o salida de texto, ni control por prompt textual; no sirve para tareas de razonamiento, código, matemáticas o diálogo.
- Repositorio recién creado (30 de diciembre de 2026) con 0 descargas y 0 likes: no existe validación por parte de la comunidad ni mantenimiento verificado más allá del autor.
- No se publican tiempos de inferencia ni requisitos de GPU oficiales, lo que dificulta estimar costes de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/baegyuli/sCM-NVS
- Checkpoint safetensors: https://huggingface.co/baegyuli/sCM-NVS/blob/main/scm_nvs.safetensors
- Repositorio del proyecto y código de inferencia: https://github.com/softwarerbfl/sCM-NVS
- Guía de inicio rápido e imagen de ejemplo: https://github.com/softwarerbfl/sCM-NVS#quick-start
- Modelo base Wan2.1-VACE-1.3B: https://huggingface.co/Wan-AI/Wan2.1-VACE-1.3B
- Condicionamiento de cámara FrameCrafter: https://github.com/szqwu/FrameCrafter
