# GoudaCouda/Direct3D-V3-1.1-bf16

## Resumen

Direct3D-V3-1.1-bf16 es una redistribución de los pesos del modelo Direct3D-V3-1.1 de wushuang98, un sistema de generación 3D a partir de una imagen (pipeline `image-to-3d`) orientado a reconstrucción y síntesis de geometría y apariencia. El autor de este repositorio, GoudaCouda, publica los checkpoints ya convertidos a bfloat16 en formato safetensors, mientras que el repositorio upstream almacena FP32 en disco y aplica la conversión a bf16 en tiempo de carga.

La relevancia de esta variante es operativa, no algorítmica: reduce el tamaño de descarga y disco de 22,86 GB a aproximadamente 11,43 GB (el repo ocupa 12,3 GB), elimina la conversión FP32→BF16 en el arranque en frío y mantiene exactamente el mismo tipo de inferencia que el modelo original, cuyo `model_index.json` ya declara `inference_dtype: bfloat16`. No hay cambios en la arquitectura ni en los pesos efectivos usados en inferencia.

Se distribuye bajo licencia MIT, igual que el modelo base. El repositorio no documenta detalles de arquitectura, número de parámetros, contexto, idiomas ni resultados de benchmarks, por lo que buena parte de la ficha se limita a lo que puede deducirse del pipeline declarado y de los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline declarado: `image-to-3d`) |
| Parametros totales | no disponible (tamaño en disco de los pesos bf16: ~11,43 GB; repo: 12,3 GB) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (checkpoints preconvertidos desde FP32); no disponible si existen otras variantes |
| Idiomas soportados | no disponible (no aplica a la entrada, que es una imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors, bfloat16 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo en la documentación proporcionada. Los metadatos únicamente indican que se trata de un modelo de la familia Direct3D-V3, etiquetado como `3d` e `image-to-3d`, con dependencia de `facebook/dinov3-vith16plus-pretrain-lvd1689m` como backbone de características visuales; el acceso a ese repositorio está restringido (gated), por lo que es necesario solicitarlo o disponer de permisos para ejecutar la inferencia.

Respecto al entrenamiento, no hay datos sobre número de tokens, composición del dataset, uso de RLHF/DPO ni detalles del proceso de ajuste. Lo único relevante desde el punto de vista técnico es que este repositorio es una conversión de precisión: los pesos en disco pasan de FP32 a bfloat16, el formato de seguro es safetensors y el tipo de inferencia no cambia respecto al upstream (`inference_dtype: bfloat16`). El beneficio medido que declara el autor es la reducción a la mitad del tamaño de descarga (22,86 GB → ~11,43 GB) y un arranque en frío más rápido al evitar la conversión FP32→BF16 en tiempo de carga.

## Capacidades

- Generación y reconstrucción 3D a partir de una imagen de entrada (pipeline `image-to-3d`).
- Uso de un backbone de visión DINOv3 (variante ViT-H/16 plus, preentrenada en LVD-1689M) para extraer características de la imagen.
- Inferencia en bfloat16 con checkpoints preconvertidos, sin paso de conversión en carga.
- Capacidades de texto, código, matemáticas, tool calling, agentes, multimodalidad texto-voz y razonamiento multi-paso: no disponibles o no aplicables según la documentación.
- Idiomas soportados: no disponible; la entrada es una imagen y no se documentan capacidades lingüísticas.

## Casos de uso

- Reconstrucción de objetos a partir de fotografías de producto: el modelo genera una representación 3D desde una única imagen, útil para activos de comercio electrónico o catálogos.
- Prototipado en diseño industrial: generar mallas o geometrías preliminares a partir de bocetos o renders para iterar rápidamente antes de modelado manual.
- Activos para videojuegos y realidad aumentada: obtención de modelos 3D iniciales desde referencias 2D para escenas, props o personajes, con posterior retopo y texturizado en herramientas convencionales.
- Escaneo y digitalización de bajo coste: convertir una foto tomada con el móvil en una representación 3D cuando no se dispone de escáner o fotogrametría.
- Despliegue en entornos con restricciones de almacenamiento o ancho de banda: la variante bf16 reduce a la mitad el tamaño de los pesos (22,86 GB → ~11,43 GB) y acelera el arranque en frío, adecuada para cargas bajo demanda o réplicas efímeras.
- Investigación en visión 3D: base para experimentos de image-to-3D con un checkpoint ligero en disco y licencia MIT, sin el coste de almacenar FP32 duplicado.
- Integración en pipelines de generación de contenido: al ser safetensors y bfloat16, encaja en flujos que ya cargan pesos directamente en GPU con precisión reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia de tamaño, los pesos bf16 ocupan ~11,43 GB en disco, por lo que la carga del modelo requiere al menos esa magnitud de memoria en GPU o en memoria compartida, más el overhead de activaciones y del backbone DINOv3, que no está cuantificado.
- GPU recomendadas: no disponible. Por volumen de pesos, encajan tarjetas con 24 GB o más (por ejemplo RTX 4090, A100 40/80 GB, H100); no se confirma el requisito real de VRAM.
- Cabe en GPU de consumo: probablemente en GPUs de 24 GB si el overhead de activaciones es moderado; no verificado en la documentación.
- Opciones de despliegue: no disponible de forma explícita; el pipeline `image-to-3d` y los safetensors sugieren ejecución con bibliotecas de difusión/transformers, no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (y por el tipo de tarea no son los habituales).
- Latencia y throughput: no disponibles. El único dato de rendimiento declarado es la mejora en arranque en frío por evitar la conversión FP32→BF16.
- Dependencia adicional con acceso restringido: `facebook/dinov3-vith16plus-pretrain-lvd1689m`, obligatoria para ejecutar el modelo.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GoudaCouda/Direct3D-V3-1.1-bf16 | image-to-3d | no disponible (~11,43 GB en bf16) | no disponible | MIT | Hugging Face |
| wushuang98/Direct3D-V3-1.1 (upstream) | image-to-3d | no disponible (22,86 GB en FP32) | no disponible | MIT | Hugging Face |
| Otros modelos image-to-3D | image-to-3d | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos, calidad de reconstrucción, ni el comportamiento del modelo ante entradas fuera de dominio.
- No hay información sobre alucinación geométrica o inconsistencias de malla; en modelos image-to-3D es un riesgo habitual y no se ha evaluado aquí.
- No se documentan idiomas ni capacidades textuales; no debe asumirse ningún comportamiento NLP.
- Licencia MIT heredada del upstream, pero el uso en producción sigue sujeto a los términos de la dependencia `facebook/dinov3-vith16plus-pretrain-lvd1689m`, que es gated y puede tener condiciones propias.
- La ejecución fallará si no se dispone de acceso concedido al repositorio DINOv3 de Facebook.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de uso o validación por terceros.
- El autor declara que los pesos en disco son bf16, pero no se incluye verificación de equivalencia numérica frente al upstream FP32; conviene contrastar salidas si la precisión es crítica.
- No hay información sobre límites de resolución de imagen de entrada, requisitos mínimos de calidad de la imagen ni formatos de malla de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GoudaCouda/Direct3D-V3-1.1-bf16
- Modelo base (upstream): https://huggingface.co/wushuang98/Direct3D-V3-1.1
- Dependencia de visión (acceso restringido): https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
