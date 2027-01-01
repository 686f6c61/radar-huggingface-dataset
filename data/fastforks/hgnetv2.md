# fastforks/hgnetv2

## Resumen

HGNetV2 es una familia de clasificadores de imagen convolucionales publicada originalmente en PaddlePaddle (PP-HGNetV2). El repositorio `fastforks/hgnetv2` no aloja pesos: es una model card que documenta cómo la librería fastforks descarga los pesos de los autores desde Hugging Face (repos `timm/hgnetv2_b*`) y los valida mediante SHA-256.

La arquitectura emplea bloques de agregación con convoluciones ligeras de 5x5, destilación SSLD y ajuste fino posterior sobre ImageNet-1k. Se distribuye en siete variantes (b0 a b6) de tamaño creciente, todas con entrada fija de 224x224 y salida de logits para las 1.000 clases de ImageNet-1k.

Su relevancia actual es de infraestructura: fastforks ofrece dos backends (`portable` y `kernels`) con aceleraciones medidas de entre 9,5x y 11,4x frente a la implementación original en fp32, lo que reduce el tiempo de inferencia por imagen a menos de 1 ms en las variantes pequeñas y por debajo de 2 ms en la mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con bloques de agregacion y convoluciones ligeras 5x5 (HGNetV2 / PP-HGNetV2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen; entrada fija 224x224) |
| Tipos de cuantizacion | fp16 (probado); no se documentan otras |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (codigo y pesos de las siete variantes) |
| Formato de pesos | safetensors (alojados en los repos `timm/hgnetv2_b*`) |

## Arquitectura y entrenamiento

HGNetV2 es una red convolucional diseñada como backbone de clasificación. Su bloque característico combina agregación de características con convoluciones ligeras de 5x5, un compromiso entre el campo receptivo de un kernel grande y el coste computacional de uno pequeño. La familia cubre siete escalas (b0 a b6), pensadas para distintos presupuestos de cómputo.

El entrenamiento combina destilación SSLD (preentrenamiento con datos de ImageNet-21k / ImageNet-22k, versión completa de otoño de 2011) y ajuste fino posterior sobre ImageNet-1k (ILSVRC 2012). No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k, con salida de logits.
- Siete variantes de escala (b0 a b6) para ajustar el equilibrio entre precisión y coste.
- Entrada RGB de una sola imagen, redimensionada por el lado corto a 232 píxeles y recortada al centro a 224x224.
- Dos backends de ejecución: `portable` y `kernels`, con verificación de integridad de pesos mediante SHA-256.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Clasificación masiva de catálogos de producto: con tiempos de 0,44 a 1,73 ms por imagen en el backend `kernels` y consumo de memoria de 46 a 185 MiB, la familia permite etiquetar millones de imágenes en un único servidor con una GPU de gama media.
- Filtrado previo en pipelines de visión: usar b0 o b1 como etapa de descarte rápido (0,442 ms y 0,478 ms por imagen) antes de pasar las imágenes relevantes a un modelo mayor o a un detector.
- Validación de calidad de imagen en procesos industriales: la entrada fija de 224x224 simplifica el preprocesado y el bajo coste de memoria (77 MiB asignados en b0 con el backend portable) permite ejecutar varios modelos en paralelo en una sola GPU.
- Prototipado con timm: los pesos son los originales de `timm/hgnetv2_b*.ssld_stage2_ft_in1k`, de modo que un modelo entrenado con fastforks puede trasladarse a un entorno basado en timm sin conversión de pesos.
- Clasificación en el borde con requisitos de memoria estrictos: la variante b0 en fp16 ocupa 0,0 GiB de pico asignado según las mediciones del autor en una RTX 5060 Ti de 16 GB, lo que deja margen para otros procesos.
- Servicio de inferencia de baja latencia: el backend `kernels` arranca en 1,66 s (b0) y reduce el tiempo por llamada entre 9,5x y 11,4x respecto a la implementación original, adecuado para APIs con SLA por debajo del milisegundo por imagen.

## Benchmarks y rendimiento

No se han publicado resultados de precisión (top-1/top-5) en la información disponible. Los únicos datos medidos que aporta la model card son de velocidad y memoria, obtenidos con el backend portable y fp16 en una RTX 5060 Ti de 16 GB:

| Variante | Tiempo original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Memoria pico kernels (MiB asignados / reservados) |
|---|---|---|---|---|---|
| b0 | 4,45 | 0,660 | 0,442 | 10,1x | 46 / 70 |
| b1 | 4,57 | 0,698 | 0,478 | 9,6x | 48 / 92 |
| b2 | 6,25 | 0,916 | 0,549 | 11,4x | 57 / 92 |
| b3 | 7,16 | 1,04 | 0,644 | 11,1x | 67 / 96 |
| b4 | 7,06 | 1,10 | 0,724 | 9,8x | 74 / 98 |
| b5 | 11,4 | 1,65 | 1,05 | 10,9x | 113 / 132 |
| b6 | 16,5 | 2,77 | 1,73 | 9,5x | 185 / 206 |

Tiempos de carga y primera llamada (segundos):

| Variante | Carga original | Carga portable | Carga kernels | Primera llamada original | Primera llamada portable |
|---|---|---|---|---|---|
| b0 | 0,19 | 1,61 | 1,66 | 1,36 | 0,36 |

## Requisitos de hardware

- VRAM estimada: de 46 a 185 MiB de memoria pico asignada con el backend `kernels` en fp16 (b0 a b6), y hasta 490 MiB con la implementación original fp32 en b6.
- GPU recomendadas: las mediciones del autor se hicieron en una RTX 5060 Ti de 16 GB; la familia cabe holgadamente en cualquier GPU consumer moderna, incluidas RTX 3060 y superiores.
- Cabe en GPU consumer: sí, todas las variantes, incluso con memoria muy limitada en las gamas b0 a b4.
- Opciones de despliegue: librería fastforks con backends `portable` o `kernels` (CUDA/PyTorch); los pesos son compatibles con timm (`timm/hgnetv2_b*.ssld_stage2_ft_in1k`), por lo que también pueden cargarse desde timm. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, herramientas pensadas para modelos de lenguaje.
- Latencia y throughput estimados: 0,442 ms por imagen en b0 con kernels y 1,73 ms en b6, sin incluir el preprocesado; el arranque es de 1,66 s con kernels frente a 0,19 s con la implementación original. El throughput bruto se sitúa por encima de 2.000 imágenes por segundo en b0 en una sola GPU, sin tener en cuenta el batching real.

## Comparativa con modelos similares

| Modelo | Familia | Variantes | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HGNetV2 (este repo) | CNN con bloques de agregacion y conv. 5x5 | b0 a b6 | 224x224 fija | Apache-2.0 | Pesos en repos `timm/hgnetv2_b*`; card en fastforks |
| ResNet (referencia clasica) | CNN residual | 50, 101, 152 | 224x224 | BSD-3 / Apache-2.0 segun variante | Amplia en timm y torchvision |
| EfficientNet | CNN con compound scaling | b0 a b7 | 224x224 (configurable) | Apache-2.0 | Amplia en timm y torchvision |
| ConvNeXt | CNN modernizada, diseno tipo transformer | tiny a huge | 224x224 (configurable) | CC-BY-NC-4.0 en variantes originales; otras en timm | timm y Hugging Face |

No se dispone de datos de precision para HGNetV2 en la informacion proporcionada, por lo que la comparativa se limita a arquitectura, licencia y disponibilidad. La ventaja diferencial documentada de este repo es el backend `kernels` con aceleraciones de 9,5x a 11,4x sobre la implementación de referencia.

## Limitaciones y advertencias

- El repositorio no contiene pesos: la model card explica que fastforks descarga los archivos de los repos `timm/*` y los valida con SHA-256. Si esos repos desaparecen o cambian, la descarga falla.
- La entrada es fija de 224x224 con un preprocesado concreto (lado corto 232 y recorte central); no se documenta soporte para resoluciones superiores ni tareas de detección o segmentación.
- Los resultados de precisión no se publican en la información disponible; no debe asumirse una precisión concreta sobre ImageNet-1k sin consultar la model card original de las variantes en timm.
- Es un modelo solo de visión: no procesa texto, no dispone de ventana de contexto ni de capacidades multilingües.
- La model card se etiqueta como "Tier: experimental", por lo que conviene validar el comportamiento en producción antes de adoptarlo.
- La sección de licencia advierte de que el paquete es de uso de investigación y recomienda revisar las condiciones antes de otros usos, aunque tanto el código como los pesos figuran como Apache-2.0.
- Riesgo de sesgo y de alucinación: no se documentan análisis de sesgo en los datos disponibles; como clasificador, el riesgo de "alucinación" se traduce en etiquetas erróneas con confianza alta, por lo que se recomienda calibrar los logits antes de usarlos en decisiones automáticas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/hgnetv2
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernel-libs
- Código original en timm (commit `0df212b369a5`): https://github.com/huggingface/pytorch-image-models
- `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/hgnetv2/card.toml
- Pesos por variante:
  - https://huggingface.co/timm/hgnetv2_b0.ssld_stage2_ft_in1k
  - https://huggingface.co/timm/hgnetv2_b1.ssld_stage2_ft_in1k
  - https://huggingface.co/timm/hgnetv2_b2.ssld_stage2_ft_in1k
  - https://huggingface.co/timm/hgnetv2_b3.ssld_stage2_ft_in1k
  - https://huggingface.co/timm/hgnetv2_b4.ssld_stage2_ft_in1k
  - https://huggingface.co/timm/hgnetv2_b5.ssld_stage2_ft_in1k
  - https://huggingface.co/timm/hgnetv2_b6.ssld_stage2_ft_in1k
- Evidencia de licencia: https://huggingface.co/timm/hgnetv2_b0.ssld_stage2_ft_in1k/blob/9e0a904b210d65e4fcd6582f8ca6e0921fac2650/README.md
