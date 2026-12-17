# fastforks/lw-detr-medium-coco-fp16

## Resumen

`fastforks/lw-detr-medium-coco-fp16` es una conversión a precisión FP16 del checkpoint `AnnaZhang/lwdetr_medium_60e_coco`, una implementación de LW-DETR (Lightweight DETR) para la librería Transformers. LW-DETR es un detector de objetos basado en arquitectura DETR (transformer con matching bipartito) desarrollado por Chen et al. (Atten4Vis), diseñado para reducir el coste computacional de los detectores DETR clásicos mediante un backbone ligero y un decoder simplificado. El modelo base fue entrenado sobre COCO y Objects365.

Esta variante concreta no introduce cambios de arquitectura ni reentrenamiento: es una conversión de pesos realizada por FastForks el 17 de diciembre de 2026 que reduce el tamaño del checkpoint de 113,02 MB a 59,76 MB manteniendo determinados tensores sensibles a precisión en FP32. Está pensada para despliegue en inferencia CUDA FP16, donde el autor reporta salidas idénticas a las del checkpoint original sobre una RTX 5060 Ti.

Su relevancia es acotada: se trata de un artefacto de optimización de almacenamiento y descarga para un detector de objetos de tamaño medio, no de un modelo de lenguaje. Resulta útil para quienes desplieguen LW-DETR en producción con requisitos de huella reducida y necesiten trazabilidad de la conversión (hashes y metadatos incluidos en `config.json`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LW-DETR (detector de objetos basado en transformer, familia DETR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 (con tensores seleccionados en FP32) |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (59,76 MB; original 113,02 MB) |

## Arquitectura y entrenamiento

LW-DETR pertenece a la familia de detectores DETR, que formulan la detección de objetos como un problema de predicción de conjuntos resuelto con un transformer y asignación bipartita entre predicciones y anotaciones reales. La variante "medium" emplea un backbone ligero y un decoder reducido respecto a DETR original, lo que disminuye el coste de entrenamiento e inferencia. El modelo base `AnnaZhang/lwdetr_medium_60e_coco` fue entrenado durante 60 épocas sobre COCO y Objects365 según indica la model card del checkpoint convertido.

La conversión realizada por FastForks no modifica la arquitectura ni reentrena pesos: transforma el checkpoint `model.safetensors` original a FP16, dejando vectores y tensores seleccionados sensibles a precisión en FP32 (el comando de conversión usa `--keep model.backbone.projector.`). El autor valida la equivalencia funcional comparando tensores materializados y salidas de referencia entre checkpoint original y convertido en inferencia CUDA FP16 sobre una NVIDIA RTX 5060 Ti, con 444 tensores en ambos modos (portable y kernels) y 1 o 2 llamadas de referencia respectivamente.

## Capacidades

- Detección de objetos en imágenes (bounding boxes y clases) sobre las categorías de COCO.
- Inferencia en precisión FP16 sobre GPU CUDA, con selección automática de esta copia en descargas CUDA FP16 frescas según la model card.
- Compatibilidad con el ecosistema Transformers a través de la implementación de LW-DETR distribuida por AnnaZhang.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni multilingüismo: es exclusivamente un detector de objetos.
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Detección de objetos en pipelines de visión por computador con restricciones de almacenamiento: el checkpoint de 59,76 MB frente a los 113,02 MB originales reduce el peso de la imagen de contenedor o del artefacto descargado en despliegues edge o en flotas con muchas réplicas.
- Inferencia en tiempo real sobre GPU de gama media: la naturaleza ligera de LW-DETR medium y la precisión FP16 permiten ejecutar detección sobre vídeo en GPUs consumer como la RTX 5060 Ti empleada en la validación del autor.
- Preprocesado de datasets de imágenes: etiquetado automático o filtrado de imágenes por presencia de clases COCO antes de entrenar otros modelos.
- Sistemas de conteo y localización en escenas controladas (retail, aforo, inventario) donde las clases de COCO cubren los objetos de interés.
- Integración en aplicaciones de accesibilidad o análisis de imagen que requieran localizar objetos con bounding boxes y no generación de texto.
- Reproducción y auditoría de conversiones: el repositorio incluye `config.json` con URLs y hashes fijados de los ficheros complementarios, el script `convert_fp16.py` y el SHA-256 esperado del checkpoint convertido, lo que facilita verificar la integridad en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación reportada es de equivalencia funcional entre checkpoint original y convertido (444 tensores idénticos y salidas de referencia coincidentes en CUDA FP16 sobre RTX 5060 Ti), no de precisión de detección (mAP u otras métricas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 59,76 MB en FP16, por lo que la huella de pesos es inferior a 100 MB y el consumo dominante será el de activaciones y el backbone en tiempo de ejecución.
- GPU recomendadas: el autor valida sobre NVIDIA RTX 5060 Ti en CUDA FP16; cualquier GPU CUDA con soporte FP16 debería ser suficiente dado el tamaño del modelo.
- Cabe en GPU consumer: sí, con margen amplio, al tratarse de un detector ligero de menos de 60 MB de pesos.
- Opciones de despliegue: la model card menciona FastForks como librería (`library_name: fastforks`) y la implementación de Transformers de AnnaZhang; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/lw-detr-medium-coco-fp16 | no disponible | no aplica | equivalencia funcional con el original en FP16; sin mAP publicado | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| AnnaZhang/lwdetr_medium_60e_coco | no disponible | no aplica | checkpoint de referencia del que deriva esta conversión | no disponible en la información | Hugging Face |
| xbsu/LW-DETR (pesos originales de Atten4Vis) | no disponible | no aplica | pesos originales publicados por los autores | no disponible en la información | Hugging Face |

No se dispone de datos suficientes para comparar métricas de detección con otras alternativas de la misma categoría (por ejemplo, otras variantes de DETR o detectores ligeros tipo YOLO).

## Limitaciones y advertencias

- Es un artefacto de conversión de precisión, no un modelo nuevo: hereda todas las limitaciones del checkpoint base `AnnaZhang/lwdetr_medium_60e_coco`.
- La licencia Apache-2.0 cubre los pesos, pero no otorga derechos sobre los datasets de entrenamiento (COCO y Objects365); el repositorio no incluye imágenes ni anotaciones.
- La conversión a FP16 puede degradar la precisión numérica en tensores no protegidos; para precisión completa debe usarse el checkpoint original.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026: no hay evidencia de uso en producción ni validación independiente más allá de la del autor.
- No se documentan sesgos, tasas de alucinación ni cobertura de idiomas porque el modelo es un detector de objetos y no genera texto.
- La validación de equivalencia se limita a una única GPU (RTX 5060 Ti) y a dos modos de ejecución; no se garantiza comportamiento idéntico en otras arquitecturas o versiones de CUDA.
- El uso en producción requiere verificar el SHA-256 del checkpoint y de los ficheros complementarios listados en `config.json`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/lw-detr-medium-coco-fp16
- Modelo base: https://huggingface.co/AnnaZhang/lwdetr_medium_60e_coco
- Checkpoint original (safetensors): https://huggingface.co/AnnaZhang/lwdetr_medium_60e_coco/resolve/f7e65ca24c5bdc13acdb230e3fb89cdb5bb363b8/model.safetensors
- Pesos originales de LW-DETR (Atten4Vis): https://huggingface.co/xbsu/LW-DETR/tree/449a4679fefcc3d8321fa4e4695cf8970c81cb18
- Repositorio LW-DETR en GitHub: https://github.com/Atten4Vis/LW-DETR/tree/d5e6e6c4add2d24dafb965ced8b50163c50b9788
- Script de conversión FastForks: https://github.com/kleinicke/fastforks/blob/687875142dbe1084af60cbc97b5eaf37354d4d9f/tools/convert_fp16.py
