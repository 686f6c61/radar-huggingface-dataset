# fastforks/dedode-v2-g-fp16

## Resumen

`fastforks/dedode-v2-g-fp16` es un repositorio de pesos que contiene únicamente el backbone DINOv2 ViT-L/14 convertido a FP16 para su uso en FastForks DeDoDe-G, un pipeline de detección y descripción de puntos clave (feature matching) orientado a visión por computador. Lo publica el usuario `fastforks` el 17 de diciembre de 2026 y no es un modelo de lenguaje: es un extractor de características visuales derivado del checkpoint `dinov2_vitl14_pretrain.pth` de Meta (Oquab et al.), redistribuido bajo licencia Apache-2.0.

El propósito del repositorio es exclusivamente de empaquetado y optimización: reduce el tamaño del checkpoint de 1217,59 MB a 863,98 MB mediante la conversión a FP16 de la mayoría de tensores, manteniendo en FP32 las proyecciones de salida de atención y la segunda proyección del MLP porque el runner de FastForks pliega LayerScale en ellas antes del casting. No hay reentrenamiento ni ajuste fino: la validación reportada por el autor indica coincidencia bit a bit con el backbone original en modo CUDA sobre una RTX 5060 Ti.

Su relevancia es acotada pero práctica: quien ejecute DeDoDe-G en FastForks con CUDA y FP16 puede descargar este archivo automáticamente en lugar del DINOv2 original, ahorrando aproximadamente un 29 % de espacio en disco y ancho de banda de descarga sin pérdida numérica verificada en los tensores alcanzables por el runner.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/14) de DINOv2, usado como backbone en DeDoDe-G |
| Parametros totales | no disponible (el repo pesa 0,9 GB en FP16; el checkpoint original DINOv2 ViT-L/14 ronda los 300 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP16 (mayoría de tensores) con proyecciones `attn.proj` y `mlp.fc2` retenidas en FP32 |
| Idiomas soportados | no disponible (modelo visual, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`dedode-v2-g-fp16.safetensors`), generado desde `source.pth` |

## Arquitectura y entrenamiento

El componente empaquetado es el backbone DINOv2 ViT-L/14 preentrenado por Meta (Oquab et al.), un transformer de visión con parches de 14×14 que produce representaciones densas de imagen. En el pipeline DeDoDe-G, este backbone ocupa el tercer slot de pesos y alimenta al detector y al descriptor de puntos clave, que se descargan por separado desde el repositorio de Parskatt/DeDoDe. No se ha realizado ningún tipo de entrenamiento adicional en este repositorio: es una conversión de formato y precisión.

La única innovación técnica es la estrategia de casting selectivo. El script `convert_fp16.py` convierte a FP16 todos los tensores excepto las proyecciones `blocks.N.attn.proj` y `blocks.N.mlp.fc2` de los 24 bloques del transformer, que permanecen en FP32. El motivo es que el runner de FastForks pliega LayerScale en esas proyecciones antes de aplicar el casting, de modo que mantenerlas en FP32 evita pérdida de precisión en esa operación. El `config.json` del repositorio registra el hash intermedio y los prefijos FP32. La validación del autor reporta 627 tensores alcanzables en modo portable (1 llamada de referencia) y 972 en modo kernels (2 llamadas de referencia), todos coincidentes bit a bit con el backbone sin convertir.

## Capacidades

- Extracción de características visuales densas mediante DINOv2 ViT-L/14.
- Soporte como backbone del detector y descriptor de puntos clave DeDoDe-G en FastForks.
- Ejecución en CUDA en modos `portable` y `kernels`.
- Coincidencia bit a bit con el checkpoint original en los tensores alcanzables por el runner, según la validación del autor.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades de modelo de lenguaje.

## Casos de uso

- Emparejamiento de puntos clave en visión por computador: el backbone alimenta a DeDoDe-G para detectar y describir keypoints entre pares de imágenes, escenario típico de reconstrucción 3D, SLAM y estructura a partir de movimiento (SfM).
- Descarga reducida en entornos con ancho de banda limitado: al pasar de 1217,59 MB a 863,98 MB, el archivo es adecuado para imágenes de contenedor o despliegues donde el tamaño del artefacto importa.
- Ejecución en GPU de gama media: la validación se realizó en una RTX 5060 Ti, por lo que el checkpoint es viable en tarjetas consumer con soporte CUDA y FP16.
- Integración en FastForks: si una versión de FastForks lista este archivo en su model card, lo selecciona automáticamente para nuevas descargas CUDA FP16, simplificando la configuración del pipeline.
- Reproducibilidad de pipelines de visión: el repositorio incluye los scripts `flatten_checkpoint.py` y `convert_fp16.py` y los hashes SHA-256 esperados, lo que permite regenerar el archivo y verificar su integridad en entornos de CI.
- Investigación en feature matching: sirve como base para experimentos con DeDoDe-G que requieran el backbone DINOv2 en FP16 sin modificar el resto del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada por el autor es la validación de equivalencia numérica:

| Modo | Tensores alcanzables | Llamadas de referencia | Resultado |
|---|---:|---:|---|
| portable | 627 | 1 | coincidencia bit a bit con el backbone original |
| kernels | 972 | 2 | coincidencia bit a bit con el backbone original |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint en FP16 ocupa 863,98 MB en disco y el backbone completo en FP32 ronda los 1217,59 MB, por lo que la huella en VRAM es del orden de 1-2 GB sumando activaciones, aunque el dato exacto no se proporciona.
- GPU recomendadas: el autor validó en una RTX 5060 Ti con CUDA; cualquier GPU NVIDIA con soporte CUDA y FP16 es candidata.
- Cabe en GPU consumer: sí, según la validación del autor en RTX 5060 Ti.
- Opciones de despliegue: runner de FastForks en modo CUDA (`portable` o `kernels`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/dedode-v2-g-fp16 | Backbone DINOv2 ViT-L/14 en FP16 para DeDoDe-G | no disponible | no aplica | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| dinov2_vitl14_pretrain.pth (Meta) | Backbone DINOv2 ViT-L/14 en precisión original | no disponible | no aplica | Apache-2.0 | Descarga directa desde Meta |
| DeDoDe detector y descriptor (Parskatt) | Detector y descriptor de keypoints | no disponible | no aplica | no disponible en la informacion proporcionada | GitHub de Parskatt/DeDoDe |

## Limitaciones y advertencias

- El repositorio contiene solo el backbone; el detector y el descriptor de DeDoDe se descargan por separado y sin ellos el archivo no es funcional por sí solo.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- La conversión a FP16 no implica reentrenamiento; cualquier diferencia de comportamiento frente al original se limita a la precisión numérica, que el autor reporta como nula en los tensores alcanzables.
- Las proyecciones `attn.proj` y `mlp.fc2` permanecen en FP32 por requisito del runner de FastForks; usar el archivo fuera de ese runner puede requerir conversiones adicionales.
- La licencia Apache-2.0 cubre el código y los pesos de DINOv2 según la release de Meta, pero la licencia del detector y descriptor de DeDoDe no se detalla en la información proporcionada y debe verificarse antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 17 de diciembre de 2026, por lo que no hay evidencia comunitaria de uso en producción.
- No se proporcionan datos sobre sesgos, alucinación ni limitaciones de idioma porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/dedode-v2-g-fp16
- Checkpoint original DINOv2 ViT-L/14: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitl14/dinov2_vitl14_pretrain.pth
- Release de Meta DINOv2: https://raw.githubusercontent.com/facebookresearch/dinov2/7764ea0f912e53c92e82eb78a2a1631e92725fc8/README.md
- Repositorio DeDoDe (Parskatt): https://github.com/Parskatt/DeDoDe#license
- Herramientas de conversión de FastForks: https://github.com/kleinicke/fastforks/tree/f40eb074443e44542c03aa47bc4a35864f53cf1f/tools
