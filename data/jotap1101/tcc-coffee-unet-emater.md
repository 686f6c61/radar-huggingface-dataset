# jotap1101/tcc-coffee-unet-emater

## Resumen

El modelo `jotap1101/tcc-coffee-unet-emater` es una U-Net convolucional entrenada para segmentación binaria de cultivos de café sobre imágenes multiespectrales Sentinel-2. Lo desarrolla João Pedro Alves en el marco de su trabajo de fin de grado (TCC) en el IFSULDEMINAS, comparando redes convolucionales frente a Vision Transformers (SegFormer) en agricultura de precisión. El modelo resuelve la delimitación de parcelas cafeteras a partir de cuatro bandas espectrales (B2, B3, B4 y B8) con parches de 512x512 píxeles.

La relevancia del modelo es acotada: se trata de un artefacto académico con cero descargas y cero interacciones en Hugging Face, entrenado sobre un único conjunto de referencia (emater, 2018, región 310044), con una validación espacial k-fold de cinco doblados. No es un modelo de lenguaje ni un modelo fundacional; es un segmentador semántico de propósito específico, con pesos publicados en formato PyTorch (`state_dict`) y licencia MIT.

Su interés práctico reside en la reproducibilidad del pipeline (configuración JSON con hashes de fingerprint, métricas por doblado y pesos SHA256) y en la posibilidad de reutilizar la arquitectura como línea base para tareas de segmentación de cultivos con datos Sentinel-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net convolucional con canales [32, 64, 128, 256] y 4 canales de entrada |
| Parametros totales | no disponible (no se declara el recuento; el repo pesa 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de parches de 512x512 píxeles con 4 bandas |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT (pesos y código) |
| Formato de pesos | PyTorch `state_dict` por doblado (`fold_i.pt`), cargado con `torch.load` |

## Arquitectura y entrenamiento

Se trata de una U-Net clásica de tipo encoder-decoder con conexiones de salto, compuesta por cuatro niveles de canales (32, 64, 128 y 256) y una primera capa de proyección que acepta cuatro canales de entrada correspondientes a las bandas B2, B3, B4 y B8 de Sentinel-2. La salida es una máscara binaria de café con umbral de decisión fijado en 0,5. El modelo se entrena por doblados independientes: cada `fold_i.pt` contiene el `state_dict` de la dobra `i`, entrenada sobre las demás, dentro de un esquema de validación espacial k-fold de cinco particiones.

El entrenamiento usa una función de pérdida compuesta con pesos iguales (1,0) para los términos Dice, Focal y de frontera (boundary), optimizador con `lr` 1e-4, `weight_decay` 1e-4, 100 épocas y `batch_size` 16. El conjunto de datos proviene de la fuente de referencia emater (2018), región 310044, con parches de 512 píxeles; el número de parches por doblado varía entre 18 y 31. No se documenta el número total de tokens ni la composición completa del dataset más allá de esta fuente. La configuración incluye hashes de fingerprint de manifiesto, split y configuración, lo que facilita la trazabilidad del experimento.

## Capacidades

- Segmentación semántica binaria de café sobre imágenes Sentinel-2 con cuatro bandas (B2, B3, B4, B8).
- Procesamiento de parches de 512x512 píxeles con normalización según `normalization_stats_emater.json`.
- Validación espacial k-fold con cinco doblados y métricas por doblado (IoU, F1, precisión, recall).
- Generación de máscaras binarias con umbral configurable (0,5 por defecto).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües, de texto, audio ni modo thinking: es exclusivamente un modelo de visión.
- Uso previsto como línea base reproducible para comparación con arquitecturas tipo transformer (SegFormer).

## Casos de uso

- Monitorización de parcelas cafeteras: el modelo genera máscaras binarias de café sobre imágenes Sentinel-2 de 512x512 píxeles, lo que permite estimar la extensión del cultivo en una región concreta (310044) a partir de las bandas B2, B3, B4 y B8.
- Línea base para investigación en agricultura de precisión: sirve como referencia U-Net frente a SegFormer en el mismo pipeline, con métricas por doblado y fingerprints reproducibles para comparaciones rigurosas.
- Evaluación de pipelines de segmentación multiespectral: al aceptar cuatro bandas de entrada y documentar la normalización, permite validar preprocesados y órdenes de bandas antes de escalar a modelos mayores.
- Prototipado de sistemas de alerta temprana de deforestación o cambio de uso del suelo: la máscara de café puede combinarse con series temporales para detectar pérdida de cultivo, siempre que se reentrene o valide en la región objetivo.
- Docencia y formación en segmentación semántica: el paquete `src` y las instrucciones del repositorio permiten reproducir el entrenamiento y la inferencia con `build_unet()` y `torch.load`, útil en cursos de deep learning aplicado a teledetección.
- Integración en flujos de análisis geoespacial: los pesos pueden cargarse en CPU o GPU y combinarse con librerías de lectura de rásters para generar cartografía de cultivo a escala de parche, con la cautela de que el modelo solo se ha validado en la fuente emater.

## Benchmarks y rendimiento

Métricas de validación por doblado reportadas en la model card:

| Fold | Parches | IoU | F1 | Precisión | Recall |
|---|---|---|---|---|---|
| 0 | 18 | 0,4783 | 0,6471 | 0,5317 | 0,8263 |
| 1 | 21 | 0,6222 | 0,7671 | 0,7341 | 0,8033 |
| 2 | 25 | 0,6282 | 0,7716 | 0,7781 | 0,7653 |
| 3 | 30 | 0,5949 | 0,7460 | 0,6198 | 0,9368 |
| 4 | 31 | 0,6844 | 0,8126 | 0,7810 | 0,8469 |

Agregado micro: IoU 0,6173, F1 0,7633, precisión 0,6936, recall 0,8487. Media por doblado ± desviación: IoU 0,6016 ± 0,0682, F1 0,7489 ± 0,0553. No se han publicado resultados frente a otros modelos en la información disponible más allá de la comparación cualitativa con SegFormer mencionada en el título del TCC.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repo (0,2 GB) y la arquitectura (cuatro niveles con hasta 256 canales), la inferencia en FP32 cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para parches de 512x512; una RTX 3060 o superior es adecuada. Para entrenamiento, se recomienda una GPU con 8-16 GB (RTX 4070, RTX 4090, A100) según el tamaño de lote.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con 4 GB o más de VRAM.
- Opciones de despliegue: PyTorch nativo (`torch.load` + `build_unet()`), exportación a TorchScript u ONNX no documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Contexto/parche | Métricas reportadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tcc-coffee-unet-emater | U-Net (canales 32-256) | 4 bandas Sentinel-2 | 512x512 px | IoU 0,6173 (micro), F1 0,7633 | MIT | Hugging Face, 0 descargas |
| SegFormer (mismo TCC) | Vision Transformer | 4 bandas Sentinel-2 | 512x512 px (reamuestreo) | no disponible en esta ficha | no disponible | Referenciado en el mismo repositorio |
| U-Net estándar (Ronneberger et al.) | U-Net original | RGB | variable | no aplica a este dataset | no disponible | Pública |

La comparación cuantitativa con SegFormer no está disponible en la información proporcionada; el TCC la aborda, pero sus resultados no se incluyen aquí.

## Limitaciones y advertencias

- Entrenado sobre una única fuente de referencia (emater, 2018, región 310044): la generalización a otras regiones, años o sensores no está validada.
- Métricas moderadas y alta varianza entre doblados (IoU 0,6016 ± 0,0682; desviación de precisión de 0,098), lo que indica sensibilidad al particionado espacial.
- El doblado 0 presenta el peor rendimiento (IoU 0,4783) con solo 18 parches, señal de posible inestabilidad con pocos datos.
- Riesgo de falsos positivos y negativos en la máscara binaria: precisión agregada de 0,6936 implica que cerca de un 30 % de las detecciones positivas pueden ser incorrectas.
- Sin capacidades de texto, tool calling ni agentes; no debe emplearse fuera de tareas de segmentación de imágenes.
- No se documentan sesgos demográficos ni lingüísticos por no aplicar, pero sí existe un sesgo geográfico y temporal derivado del dataset único.
- Licencia MIT permite uso comercial, pero la ausencia de validación externa desaconseja su uso en producción sin reentrenamiento y validación en el dominio objetivo.
- El umbral de decisión está fijado en 0,5; no se documenta calibración por región ni ajuste por clase.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/jotap1101/tcc-coffee-unet-emater
- Repositorio del TCC: https://github.com/jotap1101/tcc-lab
- Cita del autor: Alves, João Pedro. "Análise comparativa entre Redes Neurais Convolucionais (U-Net) e Vision Transformers (SegFormer) na agricultura de precisão". IFSULDEMINAS, 2026.
