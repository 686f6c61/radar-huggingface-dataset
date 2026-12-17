# isp-uv-es/CHRIS-PROBA1

## Resumen

CHRIS-PROBA1 es un modelo de segmentación semántica de imágenes de teledetección desarrollado por el grupo ISP-UV-ES (Image Processing Laboratory de la Universitat de València). Su tarea es etiquetar nubes y sombras de nube en escenas del sensor CHRIS a bordo del satélite PROBA-1 de la ESA, clasificando cada píxel como `clear`, `cloud`, `shadow` o `nodata` (255). El modelo se distribuye como un paquete `mlstac` con pesos en formato de checkpoint de PyTorch Lightning.

La relevancia del modelo radica en que CHRIS adquiere decenas de bandas estrechas cuyas longitudes de onda cambian según el modo de adquisición (hay seis modos: 1 a 5 y 20). El cargador incluido reconstruye cuatro bandas anchas equivalentes a Sentinel-2 (rojo, verde, azul y NIR) a partir de las bandas estrechas de cada modo, de forma que un único ensemble cubre todos los modos sin necesidad de modelos separados.

El modelo final es un ensemble de tres U-Nets (dos con encoder ConvNeXtV2-nano y una con RegNetY-004) que promedian sus salidas. Se entrenó con preentrenamiento en CloudSEN12+ y ajuste fino sobre 130 escenas CHRIS anotadas manualmente más 1.611 máscaras automáticas. El repositorio ocupa 1,4 GB, principalmente por el estado del optimizador incluido en los checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 3 U-Nets (2x ConvNeXtV2-nano, 1x RegNetY-004) con decoder de segmentation-models-pytorch |
| Parametros totales | no disponible (el repo incluye estado del optimizador, no solo pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); ventana de inferencia de 640 px con solape de 320 px |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch Lightning (`.ckpt`), cargados via `mlstac` |

## Arquitectura y entrenamiento

El modelo es un ensemble de tres redes U-Net con encoders preentrenados: `convnext_a.ckpt` y `convnext_b.ckpt` usan ConvNeXtV2-nano, y `regnety.ckpt` usa RegNetY-004. La inferencia divide la escena en ventanas de 640 px con 320 px de solape, ajusta la última ventana al borde para evitar padding, normaliza cada ventana por banda con z-score, promedia las softmax de los tres checkpoints y mezcla las ventanas con una máscara de gradiente. El modo 1, que está binned a 372x374, usa ventanas de 352 px.

El entrenamiento tuvo dos fases. Primero, preentrenamiento sobre CloudSEN12+ (50.247 parches remuestreados a 640x640 a 10 m con 13 bandas espectrales, etiquetados como clear/cloud/shadow). Se probaron once combinaciones de bandas con ConvNeXtV2-nano y RegNetY-004; las de cuatro bandas o más quedaban dentro de 0,008 mIoU entre sí, por lo que se mantuvo la de cuatro bandas. Después, ajuste fino sobre 130 escenas CHRIS anotadas a mano (cada una muestreada 15 veces con recortes aleatorios) más 1.611 máscaras automáticas de escenas sin etiquetar. Una segunda ronda reentrenó con las propias predicciones del modelo, conservando un píxel solo cuando la predicción era confiable y estable.

## Capacidades

- Segmentación semántica de nubes y sombras de nube en escenas CHRIS/PROBA-1 con tres clases más nodata.
- Cobertura de los seis modos de adquisición de CHRIS (1 a 5 y 20) con un único ensemble.
- Reconstrucción automática de las cuatro bandas anchas (rojo, verde, azul, NIR) desde las bandas estrechas del modo correspondiente, con pesos tabulados en `bands.json`.
- Acepta tres tipos de entrada: TOA (reflectancia x10000), radiancia (`rad`) y DN crudo (`dn`).
- Inferencia sobre pila de cuatro bandas propia mediante `predict_large`.
- Salida de probabilidades por píxel con `return_probs=True` para obtener confianza.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión por satélite).

## Casos de uso

- Enmascarado de nubes en pipelines de procesado de imágenes PROBA-1: el modelo genera una máscara `clear`/`cloud`/`shadow`/`nodata` que permite descartar píxeles contaminados antes de calcular índices de vegetación o reflectancias superficiales en series temporales de CHRIS.
- Control de calidad de archivos de la ESA: al procesar lotes de escenas CHRIS de distintos modos de adquisición, el ensemble único evita mantener seis modelos separados y simplifica el pipeline de validación.
- Generación de productos derivados de PROBA-1: para estudios de cobertura vegetal o cambios de uso del suelo con series de CHRIS, la máscara de nubes permite filtrar observaciones y construir composites libres de nubes.
- Investigación en teledetección con bandas estrechas: el modelo sirve como referencia para comparar métodos de detección de nubes en sensores hiperespectrales sin SWIR ni banda térmica, donde la sombra es especialmente difícil.
- Integración en servicios de catálogo STAC: el formato `mlm.json` y la librería `mlstac` permiten cargar el modelo directamente desde el repositorio y encadenarlo a flujos de procesado basados en STAC.
- Análisis de escenas de modo 20 (radiancia): el soporte explícito de entrada `rad` cubre los productos que se distribuyen en radiancia en lugar de reflectancia TOA.
- Docencia y prototipado: el notebook de Colab y los ejemplos por modo incluidos en el repo permiten reproducir la inferencia sobre una escena de cada modo con una instalación mínima de dependencias.

## Benchmarks y rendimiento

Evaluado sobre 55 escenas CHRIS anotadas a mano, divididas por fecha de adquisición (nunca por escena) y no vistas en entrenamiento:

| Metrica | Valor | Agregacion |
|---|---|---|
| mIoU | 0.708 | media por escena |
| IoU clear / cloud / shadow | 0.898 / 0.831 / 0.652 | píxeles agrupados |
| Macro F1 | 0.881 | píxeles agrupados |
| Cohen's kappa | 0.854 | píxeles agrupados |
| Accuracy | 0.921 | píxeles agrupados |

Por modo: 0.784 (12 escenas), 0.697 (5), 0.699 (12), 0.576 (5), 0.658 (3) y 0.711 (18) para los modos 1 a 5 y 20. Los modos 2, 4 y 5 tienen cinco escenas o menos, por lo que deben leerse como indicativos.

## Requisitos de hardware

- Inferencia en GPU: aproximadamente 0,3 s por escena de 748x744 en una RTX A5500.
- Inferencia en CPU: aproximadamente 4 s por escena de 748x744.
- VRAM estimada: no disponible en la información proporcionada; el repo ocupa 1,4 GB pero los checkpoints incluyen estado del optimizador, por lo que el peso real de las redes es menor.
- GPU recomendadas: cualquier GPU con CUDA capaz de ejecutar tres U-Nets con encoders ConvNeXtV2-nano y RegNetY-004; no se especifican requisitos mínimos.
- Cabe en GPU de consumo: sí, por el tamaño de los encoders (nano y 004), aunque no se publica una cifra de VRAM.
- Opciones de despliegue: `mlstac` con PyTorch Lightning, `segmentation-models-pytorch`, `timm` y `rasterio`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: 0,3 s/escena en RTX A5500 y 4 s/escena en CPU para escenas de 748x744.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia interna del propio desarrollo, el autor indica que en la fase de preentrenamiento sobre CloudSEN12+ las combinaciones de bandas con cuatro o más bandas quedaban dentro de 0,008 mIoU entre sí, y que el ensemble final combina dos encoders ConvNeXtV2-nano con uno RegNetY-004. No se dispone de datos de modelos alternativos de detección de nubes en CHRIS/PROBA-1.

## Limitaciones y advertencias

- La sombra es la clase débil (IoU 0.652): CHRIS cubre 406-1005 nm, sin SWIR ni banda térmica, por lo que una sombra y una superficie oscura se confunden; se esperan fallos sobre agua y vegetación densa.
- No hay clase de nube fina: nubes gruesas y finas se fusionan en `cloud`.
- Diferencias inferiores a 0,03 mIoU son ruido con 55 escenas de test.
- El modo 2 posterior a 2015 es inutilizable: esos productos almacenan un ajuste de ganancia de -1, de modo que la imagen calibrada no está calibrada y los números digitales no tienen sentido.
- Los tres checkpoints incluyen el estado del optimizador, lo que explica que pesen más que las redes.
- Los modos 2, 4 y 5 tienen cinco escenas de test o menos, por lo que sus métricas son indicativas.
- La entrada `dn` (DN crudo) se acepta pero es menos precisa que `toa` o `rad`.
- Licencia MIT: permite uso comercial, pero no se documentan sesgos geográficos ni de composición de escenas más allá de lo indicado.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de falsos positivos y negativos en la clasificación de píxeles, especialmente en la clase sombra.

## Enlaces

- Hugging Face: https://huggingface.co/isp-uv-es/CHRIS-PROBA1
- Notebook de Colab: https://colab.research.google.com/drive/1LAUnVlVkV7MnYBo9rqjj_kNxLOfkiShQ
- Repositorio del modelo (archivos `load.py`, `mlm.json`, `bands.json`, `checkpoints/`, `examples/`, `figures/`): https://huggingface.co/isp-uv-es/CHRIS-PROBA1/tree/main
- Librería `mlstac`: no se proporciona URL en la información disponible.
