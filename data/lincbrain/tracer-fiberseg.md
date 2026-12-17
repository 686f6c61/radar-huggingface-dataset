# lincbrain/tracer-fiberseg

## Resumen

`lincbrain/tracer-fiberseg` es un conjunto de cinco modelos de segmentación de imagen 2D publicados por lincbrain para segmentar haces de fibras marcados con trazadores en portaobjetos histológicos de campo oscuro (`.jp2`). El paquete cubre la tarea completa de neurociencia de trazado de vías: desde la decodificación del portaobjetos a 1/16 de su resolución nativa (~7 µm/px en escaneos de 0,44 µm/px, nivel 4 de OME-Zarr) hasta la exportación de contornos en formato `.ASC` de Neurolucida.

Los cinco modelos incluidos son: nnU-Net v2 (configuración 2D, ensamblado de 5 folds), DINOv3 ViT-B/16 con encoder congelado más decoder tipo U-Net, un U-Net entrenado sobre datos sintéticos generados por Syntract, un U-Net con pérdida BCE y un U-Net con preentrenamiento autosupervisado. Todos se entrenaron sobre Dataset301, compuesto por 59 secciones anotadas de 3 cerebros (MR256, MF191 y MN115).

Su relevancia radica en que ofrece una alternativa reproducible y con pesos abiertos (MIT salvo el subconjunto `dino/`, bajo licencia DINOv3) para una tarea de segmentación histológica especializada, con inferencia práctica en GPU (1–7 minutos por portaobjetos grande) y soporte para exportación directa a herramientas de reconstrucción neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cinco variantes: nnU-Net v2 2D; DINOv3 ViT-B/16 congelado + decoder U-Net; U-Net 2D (nnU-Net-style, 32–512 features) en tres variantes |
| Parametros totales | No disponible (tamaños de checkpoint: 0,2 GB `synthetic`; 1,2 GB `nnunet`, `unet`, `unet_pretrained`; 1,8 GB `dino`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); ventana deslizante de 1024 px |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de segmentación de imagen) |
| Licencia | MIT para `nnunet/`, `synthetic/`, `unet/`, `unet_pretrained/`; DINOv3 License (Meta) para `dino/` |
| Formato de pesos | Checkpoints PyTorch Lightning (`.ckpt`) y nnU-Net (`.pth`), basados en pickle |

## Arquitectura y entrenamiento

El paquete agrupa cinco modelos con enfoques distintos. `nnunet/` usa nnU-Net v2 en configuración 2D con el plan `nnUNetPlans` y un ensamblado de 5 folds. `dino/` combina un encoder DINOv3 ViT-B/16 congelado (pesos originales de Meta, `facebook/dinov3-vitb16-pretrain-lvd1689m`) con un decoder tipo U-Net entrenado con pérdida BCE más Topograph (pérdida topológica), también en ensamblado de 5 folds. Los tres U-Net restantes comparten la misma arquitectura 2D (32–512 features): `synthetic/` se entrenó con 70 % imágenes sintéticas de Syntract (a partir de tractografía MF278 y MF191 1–30) y 30 % parches reales de MF191; `unet/` usa BCE sobre Dataset301; `unet_pretrained/` aplica preentrenamiento autosupervisado sobre portaobjetos sin etiquetar de LINC y después fine-tuning sobre Dataset301.

Dataset301 consta de 59 secciones anotadas de 3 cerebros (MR256 1–32, MF191 1–16, MN115 17–27), con las anotaciones densas, moderadas y ligeras de LINC fusionadas en una única etiqueta. Los ensamblados se entrenaron con validación cruzada de 5 folds sobre estas secciones; `synthetic` se validó en 27 secciones de MR256. La salida es una probabilidad por píxel que se umbraliza (0,5 por defecto; 0,2 en `dino`) y se limpia de componentes pequeños, con opción de exportar contornos y el borde del tejido a `.ASC` de Neurolucida.

## Capacidades

- Segmentación binaria de haces de fibras en portaobjetos histológicos de campo oscuro en formato `.jp2`.
- Procesamiento mediante ventana deslizante de 1024 px sobre imágenes decodificadas a 1/16 de la resolución nativa.
- Exportación de máscaras PNG (blanco = haz de fibras) y de contornos en `.ASC` de Neurolucida en micrómetros.
- Comparación lado a lado de los cinco modelos sobre un mismo portaobjetos (`run_test.py`) y superposición de contornos (`overlay.py`).
- Soporte de inferencia por lotes sobre carpetas de portaobjetos.
- No incluye tool calling, razonamiento multi-paso, capacidades multilingües ni modalidades distintas de imagen.

## Casos de uso

- Reconstrucción de vías de trazado en neurociencia: el modelo segmenta automáticamente haces marcados con trazadores en secciones de campo oscuro, sustituyendo la anotación manual densa en estudios de conectividad.
- Exportación a Neurolucida: la salida `.ASC` en micrómetros permite llevar los contornos detectados directamente a flujos de reconstrucción neuronal existentes en laboratorio.
- Selección de modelo por cerebro: `run_test.py` genera una imagen comparativa con los contornos de los cinco modelos sobre el mismo portaobjetos, útil para decidir qué variante funciona mejor en un tejido concreto.
- Procesamiento por lotes de colecciones histológicas: `segment.py` acepta una carpeta completa de `.jp2` y produce máscaras para cada portaobjetos, adecuado para digitalizar series enteras de un cerebro.
- Análisis de densidad y morfología de haces: la máscara binaria resultante alimenta métricas de área, longitud y orientación de haces en pipelines de análisis cuantitativo.
- Validación de anotaciones existentes: la superposición de contornos (`overlay.py`) permite revisar visualmente las máscaras del modelo sobre cada portaobjetos para detectar discrepancias frente a anotaciones humanas.
- Prototipado con datos sintéticos: `synthetic/` (0,2 GB, un único modelo) permite probar el pipeline con un coste de descarga y cómputo reducido antes de desplegar los ensamblados completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los modelos hacen compromisos distintos y que ninguno es mejor en todos los cerebros, y recomienda ejecutar los cinco sobre un portaobjetos representativo para compararlos visualmente.

## Requisitos de hardware

- GPU recomendada para inferencia: 1–7 minutos por portaobjetos grande según la model card; no se especifica el modelo de GPU.
- Memoria RAM: ~16 GB para decodificar un portaobjetos grande.
- Tamaño de pesos por variante: 0,2 GB (`synthetic`), 1,2 GB (`nnunet`, `unet`, `unet_pretrained`), 1,8 GB (`dino`); 5,4 GB en total.
- VRAM estimada: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado explícitamente; el tamaño de los checkpoints (≤1,8 GB) es compatible con GPUs de consumo, pero no se aportan cifras de VRAM.
- Opciones de despliegue: código propio del repositorio `lincbrain/tracer-fiberseg` (entorno conda con `environment.yml`, scripts `segment.py`, `run_test.py` y `overlay.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 1–7 min por portaobjetos grande en GPU; sin datos de throughput por imagen pequeña.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamaño de pesos | Licencia | Notas |
|---|---|---|---|---|
| `lincbrain/tracer-fiberseg` (`nnunet/`) | nnU-Net v2 2D, ensamblado 5 folds | 1,2 GB | MIT | Entrenado en Dataset301 |
| `lincbrain/tracer-fiberseg` (`dino/`) | DINOv3 ViT-B/16 congelado + decoder U-Net | 1,8 GB | DINOv3 License | Encoder original de Meta sin cambios |
| `lincbrain/tracer-fiberseg` (`synthetic/`) | U-Net 2D, modelo único | 0,2 GB | MIT | 70 % sintético + 30 % real |
| `lincbrain/tracer-fiberseg` (`unet/`, `unet_pretrained/`) | U-Net 2D, ensamblado 5 folds | 1,2 GB cada uno | MIT | Con y sin preentrenamiento autosupervisado |

No se dispone de datos de modelos externos comparables en la información proporcionada; la comparativa se limita a las cinco variantes del propio paquete.

## Limitaciones y advertencias

- Licencia mixta: `dino/` contiene pesos originales de DINOv3 ViT-B/16 de Meta y se distribuye bajo la DINOv3 License, no bajo MIT; su uso comercial queda sujeto a los términos de esa licencia. Descargar o usar esos pesos implica aceptar sus condiciones.
- Los checkpoints son archivos basados en pickle (`.ckpt` y `.pth`): deben cargarse con el código del repositorio, no con cargadores genéricos sin revisión de seguridad.
- Los modelos están entrenados específicamente para portaobjetos de campo oscuro con haces marcados con trazadores; no se ha validado su uso en otras modalidades histológicas ni en otras tareas de segmentación.
- El umbral de binarización depende del modelo (0,5 por defecto; 0,2 en `dino`), lo que introduce una decisión de configuración que afecta al resultado.
- No hay un modelo único óptimo para todos los cerebros; la model card recomienda comparar los cinco sobre un portaobjetos representativo antes de elegir.
- La decodificación de portaobjetos grandes requiere ~16 GB de RAM, lo que puede ser un cuello de botella en máquinas con poca memoria.
- No se han publicado resultados de benchmarks cuantitativos, por lo que no es posible comparar el rendimiento con otras soluciones de forma numérica.
- No se dispone de información sobre sesgos, tasas de alucinación (no aplica a segmentación) ni límites de idioma (no aplica).

## Enlaces

- Hugging Face: https://huggingface.co/lincbrain/tracer-fiberseg
- Repositorio de código: https://github.com/lincbrain/tracer-fiberseg
- Encoder DINOv3 original: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Licencia DINOv3: incluida en el repositorio como `dino/LICENSE_DINOv3.md`
- Licencia MIT: incluida en el repositorio como `LICENSE`
