# BigZ-DuCiel/hotosm-african-highway

## Resumen

`BigZ-DuCiel/hotosm-african-highway` es un conjunto de checkpoints de PyTorch para segmentación de carreteras en imágenes satelitales, entrenados para el reto HOTOSM African Highway Segmentation de Zindi (equipo BigZ, puesto 25 de 476 en la tabla privada). No es un modelo de lenguaje: es un ensemble de modelos de visión por computador orientados a extracción de redes viarias (mask y líneas centrales) sobre mosaicos aéreos/satélite de África.

El paquete incluye cuatro checkpoints "student" usados en inferencia (`hrnet_student_a`, `hrnet_student_b`, `satlas_student`, `dinov3_student`) y tres "teacher" que documentan la fase de pseudo-etiquetado. Las arquitecturas combinan HRNet-W48 U-Net, Satlas Swin-v2-B con stem U-Net y DINOv3 ViT-L/16 con ConvNeXt-Tiny U-Net, con ventanas de contexto de 3x3 y 5x5 tiles y TTA multi-escala (1.0 y 0.8).

Es relevante porque publica pesos entrenados con métricas verificables de leaderboard (F1 de línea central, APLS y TOPO F1) y porque la licencia es mixta heredada de cada backbone (MIT, ODC-BY, licencia DINOv3, Apache-2.0), lo que obliga a revisar condiciones por checkpoint antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de segmentación: HRNet-W48 U-Net, Satlas Swin-v2-B + stem U-Net, DINOv3 ViT-L/16 + ConvNeXt-Tiny U-Net |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de tiles: 3x3 (HRNet) y 5x5 (Satlas, DINOv3) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en float, sin versiones GGUF/INT8 publicadas) |
| Idiomas soportados | no aplica (modelo de visión; la model card no declara idiomas) |
| Licencia | Mixta: `mixed-mit-apache2-odcby-dinov3` (MIT para HRNet, ODC-BY para Satlas, DINOv3 License para DINOv3, Apache-2.0 para ConvNeXt-Tiny) |
| Formato de pesos | Checkpoints PyTorch (`.pt`); tamaño total del repo 4.3 GB |

## Arquitectura y entrenamiento

El modelo es un ensemble de segmentadores semánticos de carreteras sobre imágenes satelitales. Los checkpoints `hrnet_*` usan HRNet-W48 como backbone con cabeza U-Net, con contexto de 3x3 tiles y TTA a escalas 1.0 y 0.8. Los checkpoints `satlas_*` parten de SatlasPretrain aerial Swin-v2-B con un stem U-Net y contexto 5x5 tiles. Los `dinov3_*` usan DINOv3 ViT-L/16 combinado con ConvNeXt-Tiny en un U-Net, también con contexto 5x5 tiles y TTA a escala 1.0. El entrenamiento se hizo exclusivamente con las imágenes oficiales del reto HOTOSM/Zindi, sin etiquetas externas de carreteras.

El pipeline tiene dos fases: una etapa Stage 1 con tres modelos "teacher" (HRNet seed 403, Satlas Swin-v2-B y DINOv3 ViT-L/16) que generan pseudo-etiquetas, y una etapa Stage 2 con los cuatro "student" usados en inferencia (HRNet seeds 503 y 603, Satlas y DINOv3). La inferencia final es sliding-window multi-escala con TTA sobre los mosaicos reensamblados. No se documentan en la model card el número de épocas, el tamaño del dataset, la función de pérdida ni detalles de aumento de datos.

## Capacidades

- Segmentación semántica de carreteras sobre imágenes satelitales y aéreas (máscara de vía y línea central).
- Predicción de grafos viarios evaluables con métricas APLS y TOPO F1, orientadas a conectividad topológica.
- Ensemble de cuatro modelos student con TTA multi-escala (1.0 y 0.8) sobre ventanas de 3x3 y 5x5 tiles.
- Integración en pipeline reproducible mediante `inference.sh`, que descarga checkpoints y genera `submission.csv`.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión geoespacial.
- No incluye modo thinking, visión generalista, audio ni otras modalidades.

## Casos de uso

- Mapeo vial en países africanos: usar el ensemble para generar máscaras de carretera y líneas centrales a partir de mosaicos satelitales, aprovechando la ventana de 5x5 tiles de Satlas y DINOv3 para mantener continuidad en tramos largos.
- Actualización de datos de OpenStreetMap: el output de líneas centrales con buena métrica TOPO F1 (0.6463 en público) puede usarse como candidato para revisión humana y posterior edición en OSM.
- Análisis de conectividad rural: aplicar el modelo sobre regiones sin cartografía previa para estimar rutas y evaluar accesibilidad mediante grafos derivados de las predicciones.
- Planificación logística y humanitaria: generar capas de red viaria para modelos de rutas de suministro en zonas donde no hay datasets comerciales actualizados.
- Control de calidad de cartografía existente: comparar las predicciones del ensemble con capas oficiales para detectar carreteras nuevas o discontinuidades.
- Monitorización de cambios: ejecutar inferencia periódica sobre el mismo mosaico y comparar máscaras para detectar construcción o deterioro de vías a lo largo del tiempo.
- Reproducción de resultados de competición: usar `inference.sh` y los checkpoints student para replicar bit a bit el `submission.csv` del envío `s4cU9fBE` / `024a` y validar pipelines de evaluación APLS/TOPO F1.

## Benchmarks y rendimiento

| Split | Score | Centreline F1 | APLS | TOPO F1 |
|---|---:|---:|---:|---:|
| Public Leaderboard | 0.61471 | 0.6013 | 0.6160 | 0.6463 |
| Private Leaderboard | 0.59102 (25º / 476) | no disponible | no disponible | no disponible |
| Validación local (Fold 0) | 0.5691 | 0.5370 | 0.6628 | 0.5086 |

No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los checkpoints student suman 2.29 GB en disco (HRNet ~290 MB cada uno, Satlas ~369 MB, DINOv3 ~1.345 GB), por lo que con activaciones y ventanas de 5x5 tiles se recomienda al menos 8-12 GB de VRAM para ejecutar el ensemble completo en GPU.
- GPU recomendadas: no especificadas por el autor; por tamaño de modelo, tarjetas tipo RTX 3090/4090 (24 GB) o A10/A100 son adecuadas para inferencia del ensemble con TTA. No se documenta soporte en consumer GPU de gama baja.
- Opciones de despliegue: script `inference.sh` incluido en el paquete `solution/` con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). Tampoco se documenta exportación a ONNX o TensorRT.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de segmentación vial en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el resultado privado (0.59102, puesto 25 de 476) indica un rendimiento competitivo en el reto Zindi, pero sin números de otros equipos ni de modelos públicos no se puede construir una tabla comparativa fiable.

## Limitaciones y advertencias

- Licencia mixta: cada checkpoint hereda la licencia de su backbone (MIT, ODC-BY, DINOv3 License, Apache-2.0). El uso comercial de los checkpoints `dinov3_*` está sujeto a la licencia DINOv3 de Meta, que debe revisarse antes de producción. La etiqueta `license: other` en Hugging Face refleja esta mezcla.
- Entrenado exclusivamente con imágenes del reto HOTOSM/Zindi: la generalización a otras regiones, resoluciones o sensores no está validada.
- No se distribuyen datos ni etiquetas del reto; solo pesos. Reproducir el pipeline requiere disponer de los ficheros del challenge en `solution/data/`.
- Riesgo de sobreajuste al dominio del reto: la diferencia entre público (0.61471) y privado (0.59102) sugiere cierta varianza entre particiones.
- Sin cuantizaciones ni exportaciones optimizadas publicadas: el despliegue en entornos con restricciones de memoria o latencia requiere trabajo adicional.
- No hay información sobre sesgos geográficos (cobertura desigual de países o tipos de vía) ni sobre robustez ante nubes, sombras o imágenes de baja resolución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/BigZ-DuCiel/hotosm-african-highway
- Reto Zindi HOTOSM African Highway Segmentation: no disponible (no se incluye URL en la información proporcionada)
- Backbone HRNet-W48 (timm): `timm/hrnet_w48.ms_in1k` (MIT)
- Backbone SatlasPretrain: `allenai/satlas-pretrain` (ODC-BY, Allen Institute for AI)
- Backbone DINOv3: `timm/vit_large_patch16_dinov3.sat493m` (Meta DINOv3 License)
- Backbone ConvNeXt-Tiny: `timm/convnext_tiny.in12k_ft_in1k` (Apache-2.0)
