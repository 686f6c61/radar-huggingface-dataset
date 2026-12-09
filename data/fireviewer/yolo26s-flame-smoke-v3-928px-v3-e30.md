# fireviewer/yolo26s-flame-smoke-V3-928px-v3-e30

## Resumen
El modelo fireviewer/yolo26s-flame-smoke-V3-928px-v3-e30 es un detector de objetos especializado en la identificación de llamas y humo, desarrollado por el usuario fireviewer y publicado en Hugging Face. Se trata de un fine-tuning del checkpoint fireviewer/yolo26s-flame-smoke-V3-928px-v2, que a su vez parte de la familia YOLO26 de Ultralytics en su variante "s" (small). El modelo resuelve la tarea de detección de incendios y humo en imágenes, con dos clases de salida: 0 para llama y 1 para humo.

La relevancia de este checkpoint radica en su especialización y en la documentación detallada del proceso de entrenamiento: 30 épocas repartidas en dos campañas (E15 y E30), resolución de 928 px, aumentación extendida y un conjunto de datos combinado de 125.763 imágenes de entrenamiento y 16.023 de validación. Está pensado como un checkpoint de investigación privado, no como un modelo de producción listo para usar.

Al ser un detector de objetos y no un modelo de lenguaje, muchas de las especificaciones habituales de las fichas de modelos generativos (contexto, cuantización, idiomas) no aplican directamente y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato nativo PyTorch; exportable a otros formatos vía Ultralytics) |
| Idiomas soportados | no aplica (detección de objetos, sin componente lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | checkpoints PyTorch (.pt): best.pt y last.pt |
| Resolución de entrada | 928 px (solicitada y usada tras alineamiento de stride) |
| Clases | 0 = flame, 1 = smoke |
| Tamaño del repositorio | 1,4 GB |
| Librería | ultralytics |
| Modelo base | fireviewer/yolo26s-flame-smoke-V3-928px-v2 |

## Arquitectura y entrenamiento
Se trata de un detector de objetos de la familia YOLO26 en variante small, arquitectura de una etapa (single-stage) propia de Ultralytics, optimizada para inferencia en tiempo real. El modelo se inicializó desde el mejor checkpoint de la campaña anterior (E15) y se entrenó durante 14 o 15 épocas adicionales en una NVIDIA L4, con batch fijo de 20 y un nuevo ciclo coseno de AdamW con lr0 = 5e-5. La resolución de trabajo fue de 928 px, tanto solicitada como efectiva tras el alineamiento de stride.

El conjunto de datos combina 125.763 imágenes de entrenamiento y 16.023 de validación, con dos clases (llama y humo), y proviene de FireAndSmoke v1 (Catargiu et al., doi:10.3390/s24175597), con la versión V3 fijada en la procedencia. Sobre las aumentaciones estándar se añadieron, solo en entrenamiento, gamma, compresión JPEG, velo atmosférico, balance de blancos y rotaciones pequeñas. El nombre E30 contabiliza 30 épocas entre las dos campañas, no la historia completa del modelo. No se subieron datos de imagen al repositorio.

## Capacidades
- Detección de objetos en imágenes con dos clases: llama (clase 0) y humo (clase 1).
- Localización mediante cajas delimitadoras con puntuaciones de confianza, formato estándar de Ultralytics.
- Inferencia sobre imágenes de resolución de entrada de 928 px, adecuada para escenas con objetos pequeños o distantes.
- Entrenado con aumentaciones que mejoran la robustez ante condiciones de iluminación variable, compresión JPEG y presencia de velo atmosférico (humo o niebla).
- Integración con el ecosistema Ultralytics (API de Python, CLI, exportación a ONNX, TensorRT, etc.).
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso
- Vigilancia forestal automatizada: el modelo puede procesar fotogramas de cámaras fijas en torres de vigilancia para detectar columnas de humo tempranas, aprovechando su resolución de 928 px para identificar indicios a distancia.
- Monitorización de incendios en plantas industriales: integrado en cámaras de seguridad de almacenes o refinerías, detecta llamas y humo en tiempo real y dispara alertas al sistema de control.
- Detección en imágenes de satélite o dron: el entrenamiento con velo atmosférico y rotaciones pequeñas lo hace adecuado para vistas aéreas con condiciones de visibilidad degradadas.
- Preprocesado en pipelines de emergencias: como primer filtro en un sistema de triaje de imágenes recibidas de ciudadanos o de sensores, para priorizar la revisión humana de las escenas con posible fuego.
- Investigación en visión por computador: sirve como checkpoint de partida para experimentos de detección de humo y llama, con procedencia y configuración de entrenamiento documentadas.
- Validación de sistemas de extinción automática: permite probar la lógica de activación de rociadores o supresores a partir de detecciones en vídeo simulado o grabado.
- Análisis forense de grabaciones: procesado por lotes de vídeo histórico para localizar el inicio de un incendio y estimar su propagación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Las métricas de results.csv corresponden a validación durante el entrenamiento, no a un test independiente, y no se detallan en la información proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; al ser un YOLO26s, el consumo es moderado y cabe holgadamente en GPUs de consumo, aunque la resolución de 928 px incrementa la memoria de activaciones frente a 640 px.
- GPU recomendadas: NVIDIA L4 (usada en entrenamiento), así como A100, H100 o RTX 4090 para entrenamiento o inferencia de alto throughput.
- GPU de consumo: sí, previsiblemente cualquier GPU con 8 GB o más puede ejecutar inferencia a 928 px, aunque el dato exacto no está publicado.
- Opciones de despliegue: Ultralytics (Python/CLI), exportación a ONNX, TensorRT, OpenVINO y otros formatos soportados por la librería. No se documenta soporte nativo de vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Resolución | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fireviewer/yolo26s-flame-smoke-V3-928px-v3-e30 | YOLO26s | 928 px | llama, humo | AGPL-3.0 | Hugging Face (checkpoint privado de investigación) |
| fireviewer/yolo26s-flame-smoke-V3-928px-v2 | YOLO26s | 928 px | llama, humo | AGPL-3.0 | Hugging Face (modelo base) |
| YOLO26s estándar (Ultralytics) | YOLO26s | configurable (640 px por defecto) | 80 clases COCO | AGPL-3.0 | Ultralytics / Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias
- Checkpoint de investigación privado: el autor lo describe explícitamente como tal y pide respetar los términos de la fuente de datos.
- Las métricas de results.csv son de validación durante el entrenamiento, no de un test independiente, por lo que no garantizan generalización.
- Riesgo de falsos positivos y negativos en condiciones no representadas en el conjunto de datos (niebla densa, humo de otras fuentes, reflejos, atardeceres).
- Solo dos clases: no distingue entre tipos de llama, intensidad ni fase del incendio.
- La licencia AGPL-3.0 impone obligaciones copyleft para uso en red; conviene revisar su compatibilidad con despliegues comerciales.
- El modelo base es un fine-tuning de otro checkpoint del mismo autor; la procedencia completa del entrenamiento depende de la cadena de checkpoints previos.
- No se han subido datos de imagen, lo que limita la reproducibilidad exacta del entrenamiento.
- No aplica a tareas de lenguaje, razonamiento ni generación de texto.

## Enlaces
- Hugging Face: https://huggingface.co/fireviewer/yolo26s-flame-smoke-V3-928px-v3-e30
- Modelo base: https://huggingface.co/fireviewer/yolo26s-flame-smoke-V3-928px-v2
- Paper de la fuente de datos (FireAndSmoke v1, Catargiu et al.): https://doi.org/10.3390/s24175597
- Ultralytics (librería y familia YOLO26): https://github.com/ultralytics/ultralytics
