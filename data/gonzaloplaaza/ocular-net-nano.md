# GonzaloPlaaza/OCULAR-Net-nano

## Resumen

OCULAR-Net-nano es un modelo de segmentación de imágenes retinales desarrollado por Gonzalo Plaza (con coautores en la publicación asociada) para segmentar arterias, venas y cruces arteriovenosas en fotografías de fondo de ojo en color. Se trata de la variante ligera de OCULAR-Net: un ensamblado de cinco U-Net con encoder RepVGG-A0, uno por cada fold de validación cruzada, con 7.3 millones de parámetros por modelo (36.5 millones en el ensamblado completo).

El modelo resuelve la segmentación semántica en cuatro clases (fondo, arteria, vena y cruce) sobre imágenes de 1024×1024 píxeles, con salida en logits. Su relevancia radica en que permite ejecutar análisis vascular retinal en CPU o GPU modesta, reduciendo la huella computacional frente a la versión completa de 104.9 millones de parámetros, y en que se publica bajo licencia MIT con código de inferencia reproducible.

La arquitectura es U-Net con encoder RepVGG-A0, y el entrenamiento se realizó sobre 14 conjuntos de datos in-distribution (1,097 imágenes) sin usar los conjuntos de test in-distribution ni out-of-distribution durante el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder RepVGG-A0 (`base_unet_repvgg_a0`), ensamblado de 5 modelos (uno por fold) |
| Parametros totales | 7.3M por modelo; 36.5M en el ensamblado completo de 5 modelos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 1024×1024 RGB) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de segmentación de imágenes, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` en archivos `.pth` (`nano_f1.pth` … `nano_f5.pth`), 29 MB cada uno |

## Arquitectura y entrenamiento

OCULAR-Net-nano emplea una U-Net con encoder RepVGG-A0, la misma configuración de entrada y pérdidas que OCULAR-Net, pero con un encoder más ligero. Cada uno de los cinco modelos del ensamblado tiene 7.3 millones de parámetros y produce cuatro logits de clase: fondo, arteria, vena y cruce. La entrada esperada es una imagen RGB de fondo de ojo recortada al campo de visión, redimensionada a 1024×1024, escalada a [0, 1] y normalizada con media y desviación estándar de ImageNet.

El entrenamiento utilizó las 14 bases de datos in-distribution de OCULAR (AVRDB, DRIVE, ENRICH, FIVES-AV, Fundus-AVSeg, GAVE, GRAPE, HRF, INSPIRE, LES-AV, Leuven-Haifa, MAGREBHIA, MESSIDOR-AV y PAPILA), con 1,097 imágenes en total divididas en 5 folds. Cada modelo `nano_fK` se entrenó con 4 folds (unas 878 imágenes) y se validó con el fold restante (unas 219 imágenes). La función de pérdida combinó cross-entropy y Dice, más una pérdida de conectividad CF y pérdidas auxiliares sobre regiones de cruce y bifurcación (peso 1.0) y sobre las arcadas vasculares mayores (peso 1.25). La optimización usó NAdam con tasa de aprendizaje 1e-4, reinicios cosenos cada 5 épocas, tamaño de lote 4, 30 épocas y precisión mixta (fp16). En cada fold se conservó el checkpoint con mejor Dice de validación, que resultó ser la última época en los cinco casos.

## Capacidades

- Segmentación semántica de imágenes de fondo de ojo en color en cuatro clases: fondo, arteria, vena y cruce arteriovenoso.
- Salida de logits por píxel, lo que permite obtener probabilidades por clase y mapas de segmentación en color (rojo = arteria, azul = vena, verde = cruce, negro = fondo).
- Inferencia por ensamblado con promedio de logits sobre 4 copias volteadas de cada imagen (20 predicciones por imagen en la configuración combinada).
- Opción de guardar las probabilidades por clase en archivos `.npy` mediante `--save_probs`.
- Procesamiento de imágenes de 1024×1024 píxeles con normalización ImageNet.
- Ejecución en GPU (CUDA) o CPU; el repositorio incluye scripts de inferencia que aceptan `--device`.
- No dispone de capacidad de generación de texto, tool calling, agentes, razonamiento multi-paso, visión general ni multilingüismo.

## Casos de uso

- Extracción de biomarcadores vasculares para investigación: el modelo segmenta arterias y venas de fondos de ojo y permite calcular calibre, tortuosidad y geometría de bifurcaciones en estudios retinales, gracias a la salida por píxel de cuatro clases.
- Procesamiento por lotes de colecciones grandes: con 7.3 millones de parámetros por modelo y 29 MB por archivo de pesos, el ensamblado completo ocupa unos 145 MB, por lo que puede ejecutarse sobre CPU o GPU modesta en volúmenes de imágenes elevados donde OCULAR-Net (104.9M parámetros) sería demasiado pesado.
- Análisis de cruces arteriovenosos en investigación clínica: la salida específica de clase "cruce" permite localizar puntos de cruce entre vasos, aunque con Dice notablemente inferior al de arterias y venas (54.9 % frente a 76.3 % y 80.5 %).
- Reproducción de resultados académicos: el código de inferencia del repositorio OCULAR, junto con los cinco checkpoints, permite reproducir la segmentación con ensamblado y test-time augmentation (4 copias volteadas por imagen, 20 predicciones por imagen).
- Integración en pipelines de investigación de imagen médica: los archivos `.pth` son `state_dict` de PyTorch estándar cargables con `torch.load`, y la función `get_model("base_unet_repvgg_a0", num_classes=4, in_c=3, encoder_weights=None)` facilita su integración en scripts propios.
- Generación de mapas de probabilidad para control de calidad: la opción `--save_probs` permite guardar probabilidades por clase en `.npy` y analizar incertidumbre o umbralizar mapas en etapas posteriores.

## Benchmarks y rendimiento

Resultados de validación cruzada (Dice en %) de cada modelo individual sobre su fold retenido, sin test-time augmentation; el ensamblado no está evaluado en la información disponible:

| Modelo | Macro | Arteria | Vena | Cruce |
|---|---|---|---|---|
| `nano_f1` | 70.7 | 76.6 | 80.3 | 55.2 |
| `nano_f2` | 70.6 | 76.3 | 80.5 | 55.0 |
| `nano_f3` | 70.5 | 76.2 | 80.3 | 55.1 |
| `nano_f4` | 70.6 | 76.3 | 80.8 | 54.8 |
| `nano_f5` | 70.4 | 75.9 | 80.6 | 54.6 |
| **Media** | **70.6** | **76.3** | **80.5** | **54.9** |

Los resultados del ensamblado completo sobre los conjuntos de test in-distribution (DualModal, UNAF) y out-of-distribution (AV-WIDE, IOSTAR-AV, MBRSET, RAVIR, TREND-AV) figuran como pendientes (TODO) en la model card, por lo que no están disponibles.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. Con 7.3 millones de parámetros por modelo (~29 MB en fp32 por checkpoint) y resolución de entrada 1024×1024, la inferencia es viable en hardware modesto; la model card indica que puede ejecutarse en CPU o en una GPU pequeña.
- GPU recomendadas: no disponible. El script de inferencia permite `--device cuda` o CPU.
- Cabe en GPU de consumo: sí, según la model card el modelo está pensado para entornos ligeros, incluida CPU; no se aportan cifras de rendimiento concretas.
- Opciones de despliegue: PyTorch con inferencia mediante el repositorio OCULAR (`inference.py`), carga directa de `state_dict` con `torch.load`, y soporte de precisión mixta (fp16) durante el entrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación de imágenes).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCULAR-Net-nano (este modelo) | 7.3M por modelo; 36.5M ensamblado | 1024×1024 RGB | 4 clases (fondo, arteria, vena, cruce) | MIT | Hugging Face (`GonzaloPlaaza/OCULAR-Net-nano`) |
| OCULAR-Net | 104.9M | 1024×1024 RGB (mismo pipeline) | 4 clases (fondo, arteria, vena, cruce) | No disponible | Hugging Face (`GonzaloPlaaza/OCULAR-Net`) |
| Otras alternativas de segmentación vascular retinal | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada solo permite comparar con OCULAR-Net, la versión completa del mismo autor, que comparte datos, pérdidas y esquema de entrenamiento, con un encoder más pesado (104.9M parámetros) y mayor precisión a costa de rendimiento.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigación: el modelo no es un dispositivo médico y no está validado para diagnóstico clínico.
- Las imágenes deben recortarse al campo de visión retinal antes de la inferencia; el modelo se desarrolló sobre fotografías de fondo de ojo en color de 30–50° y su rendimiento cae en imágenes distintas, como campo ultraancho u otras cámaras.
- La clase "cruce" es pequeña y difícil: su Dice (54.9 % de media en validación) es notablemente inferior al de arterias y venas.
- El encoder más pequeño sacrifica precisión a cambio de velocidad; para la máxima precisión debe usarse OCULAR-Net.
- Los resultados del ensamblado completo en test in-distribution y out-of-distribution están pendientes (TODO en la model card), por lo que no se dispone de cifras de evaluación final del ensamblado.
- No se ha publicado información sobre sesgos, robustez entre cámaras o poblaciones distintas, ni sobre comportamiento con imágenes de diferente calidad o patologías severas.
- No se dispone de datos sobre latencia, throughput ni cuantización, lo que dificulta planificar requisitos de producción.
- La licencia MIT permite uso comercial, pero la ausencia de validación clínica y la falta de resultados de test deben tenerse en cuenta antes de cualquier despliegue real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GonzaloPlaaza/OCULAR-Net-nano
- Versión completa OCULAR-Net: https://huggingface.co/GonzaloPlaaza/OCULAR-Net
- Repositorio de código: https://github.com/GonzaloPlaaza/OCULAR
- Artículo (MICCAI 2026 Workshops, OMIA): https://papers.miccai.org/miccai-2026-sat/paper/OMIA_030.pdf
