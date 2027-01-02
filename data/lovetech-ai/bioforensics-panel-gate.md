# lovetech-ai/bioforensics-panel-gate

## Resumen

`bioforensics-panel-gate` es un clasificador de imágenes de 3,3 millones de parámetros desarrollado por lovetech-ai que actúa como puerta de triaje (gate) en la primera etapa de la suite BioForensics. Su tarea es binaria: distinguir paneles biológicos reales (western blots, geles, citometría de flujo, macroscopía) de gráficos y diagramas no biológicos (barras, líneas, tablas, esquemas) presentes en figuras de artículos científicos.

El problema que resuelve es de coste computacional: entre el 50 % y el 70 % de los paneles de un artículo son gráficos o diagramas, y procesarlos con modelos de recuperación o verificación desperdicia cómputo y llena el índice con imágenes visualmente casi idénticas. Este gate descarta el 74,29 % de los gráficos no biológicos con una latencia de 80,7 ms por panel en 4 hilos de CPU, conservando el 97,67 % de los paneles biológicos y el 98,70 % de los de citometría de flujo.

El modelo está pensado para integrarse al inicio de un pipeline de integridad científica y reutilización de figuras a gran escala. Su relevancia radica en que ofrece pesos abiertos bajo Apache-2.0 con un coste de inferencia 30 veces menor que SigLIP zero-shot y 14,6 veces menor que una sonda lineal sobre DINOv2, empaquetado en un ONNX de 12,93 MB y un safetensors de 12,89 MB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt Atto (`convnext_atto.d2_in1k`), red convolucional para clasificación de imagen |
| Parámetros totales | 3.375.162 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de imagen RGB 224×224) |
| Tipos de cuantización | no disponible (los artefactos publicados son ONNX y safetensors en precisión original, 12,9 MB) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, 12,93 MB), safetensors (`model.safetensors`, 12,89 MB) y PyTorch/timm |

## Arquitectura y entrenamiento

El modelo se basa en `convnext_atto.d2_in1k`, un backbone convolucional ConvNeXt de la familia Atto preentrenado en ImageNet-1k y adaptado a clasificación binaria de imágenes. La entrada es una imagen RGB normalizada con estadísticas de ImageNet de tamaño `(B, 3, 224, 224)` y la salida son 2 logits con el orden `[chart_diagram, bio_image]`. El umbral operativo por defecto es `P(bio_image) >= 0,16`, calibrado en validación para priorizar el recuerdo biológico, y puede subirse a `0,35–0,50` para un filtrado más estricto.

Los detalles concretos del entrenamiento son escasos en la información disponible: se indica que se usó una función de pérdida con peso 3× para la clase biológica y sobremuestreo de paneles de FACS y macroscopía (es decir, de citometría de flujo y de imagen macroscópica), y que los datos proceden de BioFors más paneles CC-BY de PMC con separación por artículo ("paper-disjoint") para evitar fuga de información entre entrenamiento y test. No se documentan en la información disponible el número de imágenes de entrenamiento, el régimen de aumento de datos, si hubo ajuste fino completo o solo de la cabeza, ni el esquema de optimización. La paridad entre formatos está verificada por el autor: diferencia máxima absoluta de `7,15e-07` entre ONNX y PyTorch y `0,0` entre safetensors y PyTorch.

## Capacidades

- Clasificación binaria de imagen: asigna cada panel a `chart_diagram` (gráfico, diagrama, tabla, esquema) o `bio_image` (panel biológico).
- Detección específica de paneles de citometría de flujo / FACS, con recuerdo declarado del 98,70 %.
- Preservación de paneles de western blot, geles y macroscopía, con recuerdo biológico global del 97,67 %.
- Inferencia sobre CPU: 80,7 ms por panel con 4 hilos, lo que permite filtrar lotes grandes sin GPU.
- Uso como etapa previa de triaje en pipelines de recuperación de figuras científicas.
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni audio.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Triaje previo de corpus de figuras científicas: antes de indexar paneles de un repositorio de artículos PMC, el modelo descarta los gráficos y diagramas (74,29 % de los no biológicos) para que los modelos de recuperación y verificación de etapas posteriores solo procesen paneles biológicos reales, reduciendo el coste de cómputo y el tamaño del índice.
- Detección de reutilización de imágenes en auditorías de integridad científica: en un sistema que compara paneles entre artículos, este gate elimina el ruido de gráficos de barras y diagramas que, de otro modo, generarían coincidencias falsas por su similitud visual entre publicaciones.
- Filtrar paneles de citometría de flujo en estudios de inmunología: el recuerdo del 98,70 % en paneles FACS permite construir un subconjunto fiable de citometrías para análisis posteriores sin revisión manual excesiva.
- Clasificación por lotes en servidores sin GPU: con 80,7 ms por panel en 4 hilos de CPU, un único núcleo multihilo puede procesar decenas de miles de paneles al día, útil en entornos de laboratorio con infraestructura limitada.
- Preliminar de un pipeline de verificación geométrica: los modelos de la suite BioForensics que hacen alineamiento y verificación de ediciones extremas consumen mucha más memoria; el gate evita pasarles imágenes que no son biológicas.
- Segmentación de figuras compuestas: combinado con un divisor de figuras compuestas (el ejemplo de la model card divide una figura PMC en 9 subpaneles y marca 2 como KEEP y 7 como SKIP), permite etiquetar automáticamente qué subpaneles de una figura merecen análisis.
- Control de calidad en repositorios de datos biomédicos: al ingerir un conjunto de imágenes de un laboratorio, el modelo separa paneles experimentales de gráficos de resumen, evitando que diagramas esquemáticos entren en conjuntos de entrenamiento o evaluación.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados de forma independiente) sobre 1.966 paneles de test con separación estricta por artículo, en el conjunto BioFors + PMC CC-BY Paper-Disjoint Triage Suite:

| Métrica | Valor |
|---|---|
| AUROC | 0,9700 |
| Recuerdo de panel biológico | 97,67 % |
| Recuerdo de FACS / citometría de flujo | 98,70 % |
| Gráficos no biológicos descartados (especificidad) | 74,29 % |

Comparativa de la etapa de triaje publicada por el autor en el mismo conjunto de test:

| Contendiente | Licencia | AUROC test | Recuerdo bio | Recuerdo FACS | Gráficos descartados | CPU 4 hilos (ms/panel) | Tamaño |
|---|---|---|---|---|---|---|---|
| `bioforensics-panel-gate` | Apache-2.0 | 0,9700 | 97,67 % | 98,70 % | 74,29 % | 80,7 | 12,9 MB |
| DINOv2-S linear probe | Apache-2.0 | 0,9844 | 98,50 % | 96,70 % | 84,70 % | 1.177,8 | 88,0 MB |
| SigLIP-B zero-shot | Apache-2.0 | 0,8845 | 98,35 % | 97,30 % | 45,43 % | 2.412,9 | 340,0 MB |
| Heurística de color y bordes | Apache-2.0 | 0,9274 | 99,85 % | 100,00 % | 15,46 % | 40,9 | 0 MB |

Dentro de la propia suite BioForensics, el autor sitúa este gate como la etapa 1 de un conjunto de 7 modelos; el resto (nano, ConvNeXtV2-tiny, DINOv2-small, DINOv2-large, ConvNeXtV2-large y patch-nano) cubren tareas de recuperación y verificación más exigentes, con tamaños de 1,88 M a 306 M de parámetros y tasas en RTX 3090 en bf16 de 79,4 a 873,2 imágenes por segundo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 3,3 M de parámetros en FP32 el peso ocupa unos 13 MB y las activaciones de un lote de 224×224 son mínimas, por lo que cabe en cualquier GPU moderna incluso con lotes grandes.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor no publica tiempos en GPU para este modelo, solo en CPU.
- Cabe en GPU de consumo: sí, en cualquier RTX o equivalente, y también en CPU sin GPU.
- Despliegue: ONNX Runtime (artefacto principal, medido a 80,7 ms por panel en 4 hilos de CPU), PyTorch/timm con safetensors, y exportación a otros runtimes compatibles con ONNX. No se documenta soporte de llama.cpp ni Ollama por no ser un modelo de lenguaje.
- Latencia y throughput: 80,7 ms por panel en CPU de 4 hilos según el autor; 30× más rápido que SigLIP zero-shot y 14,6× más rápido que una sonda lineal DINOv2 en el mismo hardware. El throughput en GPU no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Puntos fuertes | Limitaciones |
|---|---|---|---|---|---|
| `bioforensics-panel-gate` | 3,3 M | no aplica (imagen 224×224) | Apache-2.0 | 80,7 ms en CPU, 12,9 MB, AUROC 0,9700, recuerdo FACS 98,70 % | Descarta menos gráficos que DINOv2-S (74,29 % frente a 84,70 %) |
| DINOv2-S linear probe | 22,6 M (88 MB) | no aplica | Apache-2.0 | AUROC 0,9844 y 84,70 % de gráficos descartados | 1.177,8 ms en CPU, 14,6× más lento |
| SigLIP-B zero-shot | no disponible (340 MB) | no aplica | Apache-2.0 | No requiere entrenamiento específico | 2.412,9 ms en CPU y solo 45,43 % de gráficos descartados |
| Heurística de color y bordes | 0 | no aplica | Apache-2.0 | 40,9 ms en CPU y 100 % de recuerdo bio | Solo descarta el 15,46 % de los gráficos, insuficiente como filtro |

## Limitaciones y advertencias

- La especificidad es la métrica más débil del modelo: descarta el 74,29 % de los gráficos no biológicos, por lo que aproximadamente una cuarta parte de los gráficos sigue pasando el filtro y consumiendo cómputo en etapas posteriores.
- El umbral por defecto (`0,16`) prioriza el recuerdo biológico frente a la precisión; subirlo a `0,35–0,50` reduce falsos negativos de gráficos a costa de descartar más paneles biológicos. Cualquier despliegue en producción debe recalibrar el umbral con datos propios.
- Los resultados de benchmark están declarados por el autor y marcados como `verified: false`; no hay validación independiente publicada en la información disponible.
- El conjunto de evaluación procede de BioFors y de artículos PMC CC-BY; el rendimiento en figuras de editoriales con estilos de figura muy distintos, o en paneles con anotaciones superpuestas densas, no está documentado.
- No es un modelo de lenguaje: no acepta instrucciones, no genera texto y no tiene capacidades multilingües; la etiqueta de idiomas del Hub no está disponible porque no aplica.
- Al ser un clasificador binario, no distingue tipos de panel biológico entre sí (solo biológico frente a gráfico); para esa tarea deben usarse los modelos de etapas posteriores de la suite.
- La información de entrenamiento es incompleta: no se publican número de muestras, composición del conjunto ni detalles del optimizador, lo que dificulta reproducir el modelo.
- Aunque la licencia Apache-2.0 permite uso comercial, los datos de entrenamiento proceden de fuentes CC-BY y de BioFors, por lo que conviene revisar los términos de atribución de las publicaciones originales si se redistribuyen resultados derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lovetech-ai/bioforensics-panel-gate
- `bioforensics-nano`: https://huggingface.co/lovetech-ai/bioforensics-nano
- `bioforensics-convnextv2-tiny`: https://huggingface.co/lovetech-ai/bioforensics-convnextv2-tiny
- `bioforensics-dinov2-small`: https://huggingface.co/lovetech-ai/bioforensics-dinov2-small
- `bioforensics-dinov2-large`: https://huggingface.co/lovetech-ai/bioforensics-dinov2-large
- `bioforensics-convnextv2-large`: https://huggingface.co/lovetech-ai/bioforensics-convnextv2-large
- `bioforensics-patch-nano`: https://huggingface.co/lovetech-ai/bioforensics-patch-nano (referencia truncada en la información disponible)
- No se han encontrado otros enlaces a papers, blogs, repositorios o demos en la información disponible.
