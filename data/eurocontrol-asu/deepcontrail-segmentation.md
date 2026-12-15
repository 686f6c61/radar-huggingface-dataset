# eurocontrol-asu/deepcontrail-segmentation

## Resumen

DeepContrail segmentation es un modelo de segmentación de estelas de condensación (contrails) desarrollado por Eurocontrol y Arizona State University (eurocontrol-asu). Toma como entrada una composición de color falso del sensor GOES-16 ABI y devuelve, para cada píxel de una escena de 256 × 256, la probabilidad de que pertenezca a una estela de condensación. El problema que resuelve es la detección automática de contrails en imágenes satelitales, una tarea relevante para la investigación sobre el impacto climático de la aviación y para la gestión del espacio aéreo.

El modelo combina un codificador CAFormer-B36 preentrenado en ImageNet-22k con un decodificador Unet++, sumando 102,6 millones de parámetros. Se entrenó sobre el conjunto de datos OpenContrails (exportación 20250305) con etiquetas suaves derivadas del acuerdo entre anotadores. La revisión v0.1.0 incluye además un paso de segmentación de instancias que separa las estelas individuales y las puntúa.

Es relevante ahora porque ofrece una línea base reproducible y de código abierto (licencia Apache 2.0) para una tarea de teledetección especializada, con métricas publicadas sobre un conjunto de test reservado y una integración directa en el paquete `deepcontrail` instalable desde PyPI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Unet++ (decodificador) + CAFormer-B36 (codificador, `timm` `caformer_b36.sail_in22k_ft_in1k_384`) con un stem convolucional adicional de dos convoluciones 3 × 3 de 64 canales |
| Parametros totales | 102.609.975 (102,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); entrada de 256 × 256 píxeles redimensionada a 512 px |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una red de segmentación semántica compuesta por un codificador CAFormer-B36 (preentrenado en ImageNet-22k y ajustado en ImageNet-1k a 384 px) y un decodificador Unet++ de `segmentation-models-pytorch`. CAFormer no produce un mapa de características a la mitad de la resolución de entrada, nivel que Unet++ necesita, por lo que `build_model` de DeepContrail añade un pequeño stem convolucional (dos convoluciones 3 × 3 de 64 canales) para ese nivel. Cargar los pesos fuera de DeepContrail requiere replicar ese stem.

La entrada es una composición RGB de color falso estándar "ash" de 3 canales en [0, 1] construida a partir de bandas GOES-16 ABI: R = banda 15 − banda 14 con límites [−4, 2] K; G = banda 14 − banda 11 con límites [−4, 5] K; B = banda 14 con límites [243, 303] K. La imagen se redimensiona a 512 px y se normaliza con media [0.485, 0.456, 0.406] y desviación [0.229, 0.224, 0.225]. La salida es un mapa de probabilidad de 256 × 256; el umbral recomendado es 0,5. Se recomienda test-time augmentation (promedio de 8 volteos y rotaciones).

El entrenamiento usó la exportación `20250305` de OpenContrails: de 20.088 escenas de entrenamiento, un 10 % (2.009, semilla 42) se reservó para validación, dejando 18.079 escenas de entrenamiento. Las etiquetas son la fracción de anotadores que marcaron cada píxel como estela (etiquetas suaves). La receta: 40 épocas a 512 px, batch 32, precisión mixta bf16, AdamW (lr 1e-4, weight decay 1e-2), schedule coseno con 3 épocas de warm-up, pérdida BCE + 0,2 × Dice, y aumentos de datos consistentes en volteos horizontales y verticales independientes, rotaciones de 90° y pequeñas traslaciones, escalados y rotaciones. Se seleccionó el checkpoint con mejor Dice de validación.

## Capacidades

- Segmentación semántica píxel a píxel de estelas de condensación en imágenes GOES-16 ABI, con salida de probabilidad en [0, 1].
- Segmentación de instancias: separa el mapa de probabilidad en estelas individuales, con una máscara y una puntuación por estela, mediante el pipeline `deepcontrail-instance` (detección de líneas estilo Mannstein y crecimiento) más un modelo de puntuación aprendido.
- Soporte de test-time augmentation (8 volteos y rotaciones) para mejorar la precisión.
- Procesamiento por lotes: `predict` acepta lotes de forma `(N, 256, 256, 3)`.
- Salida exportable a resultados COCO con máscaras RLE mediante `to_coco_results`.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Detección automática de contrails en archivos satelitales GOES-16: el modelo procesa escenas de 256 × 256 y devuelve máscaras binarias con umbral 0,5, lo que permite construir inventarios de estelas a partir de grandes volúmenes de imágenes ABI sin anotación manual.
- Investigación sobre el impacto climático de la aviación: las máscaras de instancia y sus puntuaciones permiten cuantificar la frecuencia y extensión de contrails por región y hora, alimentando estudios de forzamiento radiativo.
- Integración en pipelines de teledetección: el paquete `deepcontrail-segmentation` se instala desde PyPI y expone `load_pretrained` y `predict`, de modo que puede encadenarse a flujos existentes de lectura de bandas y composición de color falso.
- Evaluación comparativa de arquitecturas de segmentación: al publicar la receta completa (`experiment.yaml`) y métricas sobre un test reservado, sirve como línea base reproducible para comparar Unet++ frente a UPerNet u otras alternativas.
- Generación de conjuntos de datos etiquetados: las predicciones con TTA y el paso de instancias pueden usarse para preetiquetar escenas y acelerar la creación de nuevos datasets de contrails.
- Monitorización operativa de espacio aéreo: la detección de estelas individuales con puntuación permite priorizar escenas o regiones donde las estelas son más probables, reduciendo el coste de revisión manual.
- Conversión de datos OpenContrails: el conversor incluido en el repositorio transforma los TFRecords originales en el formato DeepContrail, facilitando la reproducción del entrenamiento y la evaluación.

## Benchmarks y rendimiento

Evaluación sobre el split de test reservado (1.879 escenas, shards de validación de OpenContrails nunca usados en entrenamiento ni selección de modelo), métrica Dice global:

| Inferencia | Umbral | Test Dice |
|---|---|---|
| Pasada única | 0,5 | 0,6890 |
| Pasada única | ajustado en validación | 0,6870 |
| Test-time augmentation | 0,5 | 0,6974 |
| Test-time augmentation | ajustado en validación | 0,6937 |

Comparación de arquitecturas con la misma receta (TTA, umbral 0,5), promediando varias ejecuciones por la no reproducibilidad bit a bit del entrenamiento en GPU:

| Arquitectura | Antes del arreglo de aumentos (PR #47) | Con el arreglo |
|---|---|---|
| Unet++ (este modelo) | 0,6992 y 0,6995 | 0,6974 |
| UPerNet | 0,6916–0,6960 | 0,6912 |

Para la segmentación de instancias sobre las 1.879 escenas de test, evaluada frente a las estelas de cada anotador (2.700 muestras de anotador con al menos una estela), la model card menciona métricas COCO de segmentación (mAP) pero el dato numérico no está disponible en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 102,6 M de parámetros en precisión completa el peso ronda los 0,4 GB, y el repositorio ocupa 0,8 GB.
- GPU recomendadas: no disponible. El entrenamiento se realizó con precisión mixta bf16, lo que sugiere GPUs con soporte bf16 (por ejemplo, serie A100/H100 o RTX 30/40), pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible de forma explícita; por tamaño de parámetros es plausible en GPUs de consumo con suficiente VRAM, pero no hay confirmación en la documentación.
- Opciones de despliegue: el modelo se usa mediante el paquete `deepcontrail-segmentation` (PyPI) con `deepcontrail-core`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (Dice test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepContrail segmentation (Unet++ + CAFormer-B36) | 102,6 M | Imagen 256 × 256 (redimensionada a 512) | 0,6974 con TTA | Apache 2.0 | Hugging Face + PyPI |
| DeepContrail UPerNet (misma receta) | No disponible | Imagen 256 × 256 | 0,6912 con TTA | Apache 2.0 | Repositorio DeepContrail |
| DeepContrail segmentation MTG-I1 FCI | No disponible | No disponible | No disponible | No disponible | Hugging Face (`eurocontrol-asu/deepcontrail-segmentation-mtg`) |

No se dispone de datos de otros modelos comparables de segmentación de contrails en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentación; el modelo se entrenó únicamente con datos GOES-16 ABI de OpenContrails, por lo que su comportamiento fuera de esa distribución (otros satélites, otras regiones o condiciones) no está caracterizado.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la segmentación; el umbral 0,5 es el recomendado y el ajuste en validación no mejora el Dice de test.
- Limitaciones de contexto o idioma: la entrada está fija a escenas de 256 × 256 píxeles y a la composición de color falso "ash" definida; no admite texto ni otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de pesos preentrenados de `timm` (CAFormer-B36) cuyas condiciones deben verificarse por separado.
- Caveats para producción: cargar los pesos fuera de DeepContrail exige replicar el stem convolucional adicional; el entrenamiento en GPU no es reproducible bit a bit; se recomienda TTA para obtener el mejor Dice (0,6974 frente a 0,6890 en pasada única); el modelo está entrenado solo para GOES-16 y existe una variante separada para MTG-I1 FCI.
- El repositorio cambió de nombre: hasta DeepContrail 0.4.0 se llamaba `eurocontrol-asu/deepcontrail-segmentation`; el nombre antiguo sigue funcionando, pero conviene usar el identificador actual en integraciones nuevas.

## Enlaces

- Hugging Face: https://huggingface.co/eurocontrol-asu/deepcontrail-segmentation
- Variante MTG-I1 FCI: https://huggingface.co/eurocontrol-asu/deepcontrail-segmentation-mtg
- Repositorio DeepContrail: https://github.com/eurocontrol-asu/deepcontrail
- Configuración del experimento: https://github.com/eurocontrol-asu/deepcontrail/blob/v0.1.0/packages/segmentation/configs/experiment.yaml
- Paquete de instancias: https://github.com/eurocontrol-asu/deepcontrail/tree/v0.3.0/packages/instance
- Conversor de OpenContrails: https://github.com/eurocontrol-asu/deepcontrail/tree/v0.1.0/tools/opencontrails
- Dataset OpenContrails: https://sites.research.google/gr/contrails/public-datasets/
