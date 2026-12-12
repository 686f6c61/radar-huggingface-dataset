# ducvh5/wan21-a5b5x4c5-tf-fm-u5-qt-fw-hd-item-wanneg

## Resumen

Este repositorio contiene un fine-tuning experimental del modelo Wan2.1-T2V-1.3B de Alibaba, un modelo de difusión para generación de vídeo a partir de texto. El autor (ducvh5) parte de los pesos oficiales de Wan-AI y aplica un esquema de entrenamiento poco convencional descrito de forma muy críptica en la model card: una transformación de bloques denominada "A5 → B5×4 → C5" con 15 bloques únicos y 30 ejecutados, lo que sugiere una arquitectura recurrente o con pesos compartidos entre bloques.

El modelo se presenta como un checkpoint de investigación (no un modelo listo para producción), con 27 archivos de pesos en formato safetensors que incluyen variantes EMA y no EMA, y un estado de entrenamiento en `step0004500/state.pt`. El tamaño del repositorio es de 83,8 GB, muy superior al de un modelo de 1.300 millones de parámetros en precisión completa, lo que indica acumulación de múltiples checkpoints intermedios.

La relevancia es limitada y acotada al ámbito de la experimentación: cero descargas y cero likes en el momento de la consulta, licencia no especificada y una model card que documenta hiperparámetros de entrenamiento pero no resultados cualitativos ni cuantitativos. No debe confundirse con el modelo base oficial de Wan2.1, que sí cuenta con documentación y benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión para vídeo, derivado de Wan2.1-T2V-1.3B; esquema recurrente con pesos compartidos entre bloques (A5 → B5×4 → C5, 15 bloques únicos / 30 ejecutados) |
| Parametros totales | 1.300 millones (heredados del modelo base Wan2.1-T2V-1.3B); el esquema recurrente puede reducir el número de parámetros únicos efectivos, no confirmado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende de la resolución y número de frames de vídeo; no documentado en la model card) |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene safetensors; no se publican variantes GGUF, FP8 ni INT8) |
| Idiomas soportados | no disponible (los prompts de texto dependen del codificador de texto del modelo base, presumiblemente inglés y chino, no confirmado) |
| Licencia | no disponible |
| Formato de pesos | safetensors (27 archivos EMA y no EMA) más `state.pt` de entrenamiento |

## Arquitectura y entrenamiento

La arquitectura parte del transformer de difusión de Wan2.1-T2V-1.3B, pero el autor aplica una reestructuración de bloques descrita como "A5 → B5×4 → C5" con 15 bloques únicos y 30 ejecutados. La interpretación más plausible es que los bloques B se reutilizan en cuatro pasadas (recurrent transformer, como indica la etiqueta del repositorio), de modo que el cómputo total equivale a 30 bloques pero solo se almacenan 15 conjuntos de pesos. La inicialización copia el ciclo 1 del profesor en las capas 11 a 15, lo que sugiere una destilación por recurrencia a partir del modelo original.

El entrenamiento combina dos objetivos de pérdida ("TF+FM", presumiblemente teacher forcing y flow matching), con un muestreo de sigma uniforme en (0,1), shift de 5 y t = 1000·sigma. Los datos se describen con abreviaturas no explicadas: "OV", captions "QT" con mezcla 50/50 entre "VB" y texto completo, proporción 50/50 entre "OV" y "FW-HD" por ítem y dropout "WN". No se especifica el número de tokens, el volumen del dataset ni si hubo etapas de refinamiento por preferencias. El checkpoint final corresponde al paso 4500.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video), heredada del pipeline de difusión de Wan2.1.
- Soporte de pesos EMA y no EMA, lo que permite comparar la estabilidad del entrenamiento frente al estado final.
- Recurrencia de bloques que reduce el número de parámetros únicos almacenados a costa de mayor cómputo por paso de difusión.
- No se documenta soporte de image-to-video, control de movimiento, tool calling, agentes ni modo de razonamiento.
- Capacidades multilingües: no documentadas.
- No se documentan capacidades de audio, visión general ni edición de vídeo.

## Casos de uso

- Investigación sobre transformers recurrentes en difusión: el checkpoint permite reproducir el esquema A5 → B5×4 → C5 y medir el impacto de compartir pesos entre bloques en la calidad del vídeo generado.
- Estudio de destilación por recurrencia: al inicializar desde las capas 11 a 15 del profesor, sirve para analizar cómo se degrada o preserva la calidad al comprimir la profundidad efectiva.
- Comparación de objetivos de pérdida en difusión: la combinación TF+FM con shift de 5 y muestreo uniforme de sigma puede evaluarse frente al entrenamiento estándar del modelo base.
- Evaluación de checkpoints EMA frente a no EMA: los 27 archivos del snapshot permiten trazar la evolución del entrenamiento y detectar inestabilidades.
- Reproducción de experimentos académicos: útil para grupos que investigan eficiencia paramétrica en modelos generativos de vídeo.
- No se recomienda su uso en producción, demostraciones comerciales ni generación de contenido para clientes, dada la ausencia de licencia y de evaluación de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; un modelo de difusión de vídeo de 1.300 millones de parámetros en FP16 requiere del orden de 3 a 4 GB solo para pesos, pero el pipeline completo de Wan2.1 con VAE y codificador de texto suele necesitar 12-16 GB o más según resolución y número de frames.
- GPU recomendadas: no documentadas por el autor; por tamaño, cabría en RTX 4090 (24 GB), A100 (40/80 GB) y H100.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 y RTX 3090 (24 GB) para resoluciones moderadas; no confirmado.
- Opciones de despliegue: al ser un repositorio de diffusers, podría cargarse con la librería `diffusers`, pero la reestructuración recurrente de bloques probablemente requiere código personalizado no incluido en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|
| ducvh5/wan21-a5b5x4c5-tf-fm-u5-qt-fw-hd-item-wanneg | 1.300 M (base) | no disponible | no disponible | Hugging Face, 0 descargas |
| Wan-AI/Wan2.1-T2V-1.3B-Diffusers | 1.300 M | vídeo de hasta 480p, duración no confirmada | Apache 2.0 (modelo base oficial) | Hugging Face, ampliamente descargado |
| Modelos T2V de la familia LTX-Video | ~2.000 M | 512×768, clips cortos | licencia abierta (consultar) | Hugging Face |

No se dispone de datos de rendimiento del modelo evaluado para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia no especificada: no hay autorización explícita para uso comercial ni para redistribución; tratar como no apto para producción.
- Model card críptica: abreviaturas como OV, QT, VB, FW-HD y WN no se definen, lo que impide reproducir el entrenamiento con exactitud.
- Sin evaluación cualitativa ni cuantitativa: no hay vídeos de muestra, métricas FVD, CLIP score ni comparaciones con el modelo base.
- Riesgo de artefactos y alucinación visual: al ser un fine-tuning experimental sin validación publicada, la coherencia temporal y la fidelidad al prompt no están garantizadas.
- Tamaño del repositorio de 83,8 GB: la descarga incluye 27 checkpoints, lo que complica el despliegue y el almacenamiento.
- Posible dependencia de código personalizado: la recurrencia de bloques puede no ser compatible con el pipeline estándar de `diffusers`.
- Idiomas no documentados: el comportamiento con prompts en castellano es desconocido.
- Fecha de creación futura en los metadatos (2026): conviene verificar la integridad y procedencia de los archivos antes de su uso.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ducvh5/wan21-a5b5x4c5-tf-fm-u5-qt-fw-hd-item-wanneg
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Repositorio oficial de Wan2.1 (GitHub): https://github.com/Wan-Video/Wan2.1
- Documentación de diffusers: https://huggingface.co/docs/diffusers
