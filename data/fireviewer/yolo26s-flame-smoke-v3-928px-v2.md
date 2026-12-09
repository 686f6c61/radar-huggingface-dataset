# fireviewer/yolo26s-flame-smoke-V3-928px-v2

## Resumen

YOLO26s Flame & Smoke V3 v2 es un checkpoint de deteccion de objetos derivado de la familia YOLO26 de Ultralytics, especializado en la deteccion de llamas y humo en imagenes. Lo publica el usuario fireviewer como continuacion de su propio checkpoint V3 de 928 px, sobre el que se han aplicado 15 epocas adicionales de ajuste fino. El modelo resuelve una tarea concreta de vision por computador: localizar y clasificar dos clases (0 llama, 1 humo) en escenas visuales, con aplicaciones directas en vigilancia forestal, monitorizacion industrial y sistemas de alerta temprana de incendios.

El checkpoint se entrena sobre el conjunto FireAndSmoke v1 (Catargiu et al., 2024), con 125.763 imagenes de entrenamiento y 16.023 de validacion combinadas. La resolucion de entrada solicitada es de 920 px, que tras el alineamiento por stride queda en 928 px efectivos. El modelo se distribuye en formato de pesos de Ultralytics (best.pt y last.pt) y ocupa 1,5 GB en el repositorio.

Es relevante por dos motivos: por un lado, la escasez de checkpoints publicos especializados en deteccion de fuego y humo con trazabilidad de datos y procedencia; por otro, la licencia AGPL-3.0, que condiciona fuertemente su uso en productos propietarios. Se trata de un checkpoint de investigacion privado, no de un modelo de proposito general ni de un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (Ultralytics, deteccion de objetos, single-stage) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (checkpoints .pt en precision de entrenamiento; exportaciones estandar de Ultralytics no documentadas) |
| Idiomas soportados | no disponible (no procesa texto; clases en ingles: flame, smoke) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch .pt (best.pt, last.pt) via Ultralytics |
| Resolucion de entrada | 920 px solicitada, 928 px efectiva tras alineamiento por stride |
| Clases | 0 = flame, 1 = smoke |
| Modelo base | fireviewer/yolo26s-flame-smoke-V3-928px |
| Tamano del repositorio | 1,5 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a YOLO26 en su variante "s" (small) de Ultralytics, un detector de objetos single-stage que predice cajas delimitadoras y clases en una sola pasada. No se dispone de detalles adicionales sobre la composicion interna de la red (backbone, neck, cabeza) en la informacion proporcionada; se remite a la documentacion oficial de Ultralytics para la familia YOLO26.

El entrenamiento consistio en 15 epocas adicionales de ajuste fino sobre el checkpoint V3 de 928 px, ejecutadas en una NVIDIA L4. El conjunto de datos es FireAndSmoke v1 (Catargiu et al., DOI 10.3390/s24175597), con 125.763 imagenes de entrenamiento y 16.023 de validacion. La procedencia (provenance) esta fijada a la version V3 del dataset. No se especifica si hubo aumento de datos, balanceo de clases ni estrategia de validacion cruzada. Las metricas registradas en results.csv corresponden a validacion durante el entrenamiento, no a un test independiente.

## Capacidades

- Deteccion de objetos en imagenes con dos clases: llama (flame) y humo (smoke).
- Localizacion mediante cajas delimitadoras con puntuaciones de confianza por clase.
- Inferencia a resolucion de 928 px, adecuada para objetos pequenos o distantes como columnas de humo incipientes.
- Integracion con el ecosistema Ultralytics (API Python, CLI, exportacion a ONNX, TensorRT, CoreML, entre otros formatos soportados por la libreria).
- Recuperacion de entrenamiento interrumpido mediante last.pt.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Vigilancia forestal con camaras fijas: el modelo puede procesar fotogramas a 928 px para detectar columnas de humo a distancia y disparar alertas tempranas antes de que el fuego se propague; la clase smoke es especialmente util en esta fase.
- Monitorizacion industrial de plantas y almacenes: integrado en circuitos cerrados de television, permite detectar conatos de incendio en zonas de riesgo (almacenes de materiales inflamables, plantas quimicas) y activar protocolos automaticos.
- Sistemas de alerta en infraestructuras criticas: tuneles, aparcamientos y plantas de residuos donde la deteccion temprana de humo reduce el tiempo de respuesta de los servicios de emergencia.
- Drones de patrulla: al ser un modelo "s" de YOLO26, su coste computacional es compatible con plataformas embarcadas; puede ejecutarse en la propia aeronave para transmitir solo alertas en lugar de video continuo.
- Investigacion en vision por computador aplicada a incendios: punto de partida reproducible (con dataset y procedencia documentados) para experimentos de deteccion temprana, comparacion de arquitecturas o ajuste fino adicional.
- Preprocesado en pipelines de analisis forense o post-incendio: etiquetado automatico de grandes volumenes de imagenes para identificar presencia de llama o humo y priorizar la revision humana.
- Prototipado rapido con Ultralytics: exportacion a ONNX o TensorRT para desplegar en servidores o dispositivos edge en pocas lineas de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las metricas de results.csv corresponden a validacion durante el entrenamiento y no a un test independiente, por lo que no se presentan como comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del checkpoint (1,5 GB en el repositorio, que incluye estado de entrenamiento) y la variante "s" de YOLO26, es esperable que la inferencia en FP16 quepa holgadamente en GPUs de consumo, aunque no se confirma en la informacion proporcionada.
- GPU de entrenamiento utilizada: NVIDIA L4 (15 epocas).
- GPU recomendadas: no disponibles de forma especifica; cualquier GPU compatible con PyTorch y Ultralytics deberia poder ejecutar la inferencia. Para entrenamiento adicional, se recomienda al menos una GPU con memoria suficiente para el lote y la resolucion de 928 px.
- Cabe en GPU de consumo: probablemente si, dado el tamano de la variante "s", pero no confirmado en la informacion disponible.
- Opciones de despliegue: Ultralytics (Python/CLI), exportacion a ONNX, TensorRT, CoreML y otros formatos soportados por la libreria; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no aplican a un detector de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fireviewer/yolo26s-flame-smoke-V3-928px-v2 | no disponible (variante s) | 928 px | Deteccion llama/humo | AGPL-3.0 | Hugging Face |
| fireviewer/yolo26s-flame-smoke-V3-928px (modelo base) | no disponible (variante s) | 928 px | Deteccion llama/humo | AGPL-3.0 (presumible) | Hugging Face |
| YOLO26s estandar (Ultralytics) | no disponible (variante s) | configurable | Deteccion de objetos generica (COCO) | AGPL-3.0 | Ultralytics |
| FireAndSmoke v1 (Catargiu et al.) | no disponible | no disponible | Dataset de llama/humo | segun publicacion | DOI 10.3390/s24175597 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion privado: la model card lo califica explicitamente como tal; no esta pensado como producto listo para produccion sin validacion adicional.
- Metricas de validacion, no de test independiente: los valores de results.csv no garantizan generalizacion a escenas, camaras o condiciones de iluminacion distintas.
- Licencia AGPL-3.0: el uso comercial en productos propietarios exige cumplir con las obligaciones de la AGPL (publicacion del codigo fuente derivado, entre otras); conviene revisar con asesoria legal antes de integrarlo en un servicio.
- Procedencia de datos: el dataset FireAndSmoke v1 tiene sus propios terminos de uso que deben respetarse; la model card lo indica expresamente.
- Sin datos de sesgo: no se documenta el balance de clases ni la distribucion geografica o de condiciones de las imagenes, lo que puede introducir sesgos hacia determinados entornos (por ejemplo, vegetacion o iluminacion concretas).
- Riesgo de falsos positivos y negativos: no se han publicado curvas precision-recall ni umbrales recomendados; en un sistema de alerta real es necesario calibrar el umbral de confianza.
- No procesa texto: no tiene capacidades multilingues, de razonamiento ni de agente; cualquier descripcion de ese tipo seria incorrecta.
- Sin datos de cuantizacion: no se documentan versiones cuantizadas ni su impacto en precision.
- Versionado: el repositorio se creo y actualizo en diciembre de 2026 segun los metadatos; verificar que la version descargada coincide con la deseada (V3 v2 frente a V3).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fireviewer/yolo26s-flame-smoke-V3-928px-v2
- Modelo base: https://huggingface.co/fireviewer/yolo26s-flame-smoke-V3-928px
- Dataset de origen (paper): https://doi.org/10.3390/s24175597
- Ultralytics (libreria y documentacion de YOLO26): https://docs.ultralytics.com
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
