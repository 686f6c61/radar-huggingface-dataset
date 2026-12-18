# AkmalGoldi/sawitgrade-vit-onnx

## Resumen

SawitGrade QC es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-Base, parche 16x16, resolución 224x224) afinado a partir de `google/vit-base-patch16-224` para clasificar la madurez de racimos de fruta fresca de palma aceitera (TBS, *Tandan Buah Segar*) en cinco clases: inmaduro, parcialmente maduro, maduro, sobremaduro y podrido. Lo desarrolla Akmal Goldi Bazarghan como proyecto académico y se publica bajo licencia MIT.

El modelo se distribuye exclusivamente en formato ONNX con cuantización dinámica INT8 (`vit_int8.onnx`, 82,96 MiB), lo que reduce el peso del repositorio a unos 0,1 GB y permite inferencia en CPU con una latencia media de 47,32 ms por imagen. Esta orientación a CPU y a un archivo único lo hace adecuado para despliegues en planta o en campo con hardware modesto, sin necesidad de GPU.

Su relevancia práctica radica en que automatiza una tarea de control de calidad agrícola que tradicionalmente se realiza de forma manual, con una precisión reportada del 92,48% sobre 718 imágenes de test oficiales y un F1 macro de 0,9325. El modelo no procesa texto ni tiene capacidades generativas: es un clasificador de imagen puro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16x16, 224x224) |
| Parametros totales | no disponible (base ViT-Base, ~86 M en el checkpoint original; no confirmado en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | INT8 dinamica (ONNX) |
| Idiomas soportados | no aplica (clasificacion de imagen, sin salida textual) |
| Licencia | MIT |
| Formato de pesos | ONNX (`vit_int8.onnx`, 82,96 MiB) |

## Arquitectura y entrenamiento

El modelo parte de `google/vit-base-patch16-224`, un Vision Transformer estándar con parches de 16x16 píxeles sobre entradas de 224x224, y se afina para una tarea de clasificación de 5 clases. El checkpoint resultante se exporta a ONNX con cuantización dinámica INT8, lo que reduce el tamaño del archivo a 82,96 MiB y acelera la inferencia en CPU.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset de entrenamiento, el uso de técnicas de aumento de datos, ni si se aplicó alguna estrategia de regularización o ajuste fino específica. Tampoco se detallan hiperparámetros de entrenamiento. La única métrica de evaluación reportada es sobre el conjunto de test oficial de 718 imágenes.

## Capacidades

- Clasificación de imágenes en 5 clases de madurez de racimos de palma aceitera: `0Immature`, `1PartiallyRipe`, `2FullyRipe`, `3OverRipe`, `4Decayed`.
- Inferencia en CPU con latencia media de 47,32 ms (p95 de 50,70 ms) por imagen.
- Ejecución mediante runtime ONNX, sin dependencias de GPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni generación de texto.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni otras modalidades.

## Casos de uso

- Control de calidad en planta de procesamiento: el modelo clasifica cada racimo que entra en la línea de recepción y permite descartar o separar automáticamente los racimos inmaduros y podridos, con 47,32 ms de latencia media por imagen en CPU.
- Clasificación en campo con hardware embebido: al ser un ONNX INT8 de 82,96 MiB, puede desplegarse en dispositivos de borde (Raspberry Pi, mini-PC industrial) para inspección en la propia plantación sin conexión a GPU.
- Monitorización de maduración en almacén: integrado en un pipeline de captura periódica de imágenes, permite seguir la evolución de la madurez de lotes almacenados y decidir el momento óptimo de procesado.
- Automatización de inventario y trazabilidad: cada clasificación puede registrarse junto con el lote y la fecha para generar informes de calidad y trazabilidad por proveedor.
- Filtrado previo en cadenas de selección: el modelo actúa como primera etapa de cribado antes de una inspección manual o de un clasificador más específico, reduciendo el volumen de revisión humana.
- Investigación agronómica: permite etiquetar grandes volúmenes de imágenes de racimos de forma automática para estudios de maduración, rendimiento de aceite o comparación entre variedades.
- Integración en aplicaciones móviles o web: el formato ONNX y la licencia MIT facilitan su inclusión en apps de campo para que los operarios fotografíen un racimo y obtengan la clase de madurez.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud en test (718 imagenes oficiales) | 92,48% (664/718) |
| F1 macro | 0,9325 |
| Latencia media en CPU | 47,32 ms |
| Latencia p95 en CPU | 50,70 ms |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas por clase, matrices de confusión o pruebas en otros datasets) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU; el modelo está pensado para ejecución en CPU con ONNX Runtime.
- GPU recomendadas: no aplica para el formato distribuido; cualquier GPU con soporte ONNX Runtime podría ejecutarlo, pero no se reportan datos de rendimiento en GPU.
- Cabe en cualquier CPU moderna; el tamaño del archivo (82,96 MiB) y la latencia reportada (47,32 ms media) indican que es viable en equipos de escritorio, servidores sin GPU y dispositivos de borde.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), y conversión a otros runtimes compatibles con ONNX si se requiere.
- Latencia y throughput estimados: 47,32 ms por imagen en CPU (media), 50,70 ms en p95; el throughput aproximado sería de unas 21 imágenes por segundo en un solo hilo, aunque no se especifica el hardware de referencia ni el número de hilos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el checkpoint base `google/vit-base-patch16-224` es el punto de partida, pero no se han publicado comparativas con otros clasificadores de madurez de palma aceitera ni con otros ViT afinados para tareas similares.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SawitGrade QC (este modelo) | no disponible (ViT-Base) | no aplica | 92,48% acc, F1 0,9325 | MIT | ONNX INT8 |
| `google/vit-base-patch16-224` (base) | ~86 M | no aplica | no disponible para esta tarea | Apache 2.0 | safetensors |
| Alternativas de clasificacion de palma aceitera | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado específicamente para racimos de palma aceitera; no es un clasificador de imagen general y no debe usarse fuera de ese dominio.
- No se documentan sesgos conocidos, pero al ser un modelo afinado con un dataset no descrito, puede presentar sesgos asociados a condiciones de iluminación, variedad de palma, fondo o calidad de imagen del conjunto de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en imágenes fuera de distribución o con condiciones de captura distintas a las de entrenamiento.
- No se especifica el hardware de referencia para las latencias reportadas, por lo que los tiempos pueden variar según la CPU y el número de hilos.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se publica como proyecto académico.
- No se dispone de información sobre el dataset de entrenamiento, por lo que no es posible evaluar su representatividad ni su cobertura geográfica o varietal.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AkmalGoldi/sawitgrade-vit-onnx
- Checkpoint base: https://huggingface.co/google/vit-base-patch16-224
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
