# berkimren/agroguard-trap-insect-yolo26s-640-v1

## Resumen

`agroguard-trap-insect-yolo26s-640-v1` es un modelo de detección de objetos basado en Ultralytics YOLO26S, publicado por el usuario berkimren, orientado a la detección y el conteo genérico de insectos sobre la superficie de una trampa de campo (dispositivo AgroGuard RPI-01, una única clase `insect`). Se entrenó desde pesos preentrenados en COCO a una resolución de 640 px durante hasta 100 épocas en una sola GPU, sobre el conjunto de datos `berkimren/agroguard-trap-insect-yolo`.

El propio autor advierte en la model card de que el entrenamiento no produjo un detector utilizable: todas las métricas de validación (mAP@50, mAP@50-95, precisión y recall) son 0,0 %. El modelo se publica únicamente por transparencia, no para realizar predicciones. Por tanto, su interés no es funcional sino documental: sirve como registro de un intento fallido de entrenamiento y como referencia negativa para quienes trabajen con detección de insectos en trampas agrícolas.

No se dispone de información sobre el número de parámetros, la longitud de contexto (no aplica a un detector) ni los idiomas soportados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de detección de objetos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo visual, no lingüístico) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (PyTorch, formato Ultralytics) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de la familia YOLO26S de Ultralytics, inicializado desde pesos preentrenados en COCO y ajustado a 640 px durante hasta 100 épocas en una única GPU. La tarea es detección de objetos con una sola clase (`insect`), pensada para localizar y contar insectos en la superficie de una trampa de campo, no para identificar especies.

El conjunto de entrenamiento es `berkimren/agroguard-trap-insect-yolo` (CC BY 4.0, DOI 10.5281/zenodo.23972919), con 100 imágenes diurnas de fotograma completo, 4.572 cajas verificadas por humanos de la clase `insect` y 7 imágenes verificadas como vacías. Se mantuvo la partición por día de captura (65 / 16 / 19). El entrenamiento se realizó en la plataforma EVREN. No se dispone de información sobre composición detallada del dataset, técnicas de aumento de datos, funciones de pérdida ni innovaciones técnicas adicionales.

## Capacidades

- Detección de objetos de una sola clase (`insect`) sobre imágenes de trampas de campo, en principio orientada al conteo.
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no aplica a un detector).
- No se ha documentado capacidad multilingüe (modelo visual).
- Capacidades especiales: no disponible.
- Advertencia explícita del autor: el modelo no aprendió un detector utilizable; las métricas de validación son 0,0 % en todas las medidas, por lo que no debe emplearse para predicciones.

## Casos de uso

- Registro documental de experimentos fallidos: el modelo puede citarse como referencia negativa en estudios sobre entrenamiento de detectores de insectos en trampas agrícolas, dado que el autor lo publica por transparencia.
- Línea base de comparación en investigación: sirve como punto de partida (con rendimiento nulo) frente a futuros entrenamientos sobre el mismo dataset `berkimren/agroguard-trap-insect-yolo`.
- Auditoría de pipelines de entrenamiento: permite reproducir el flujo Ultralytics (carga de `best.pt`, `model.predict(..., imgsz=640)`) para depurar configuraciones antes de lanzar entrenamientos reales.
- Docencia y formación: útil como ejemplo práctico de cómo se manifiesta un colapso de entrenamiento (métricas a cero) en un detector YOLO.
- Validación de infraestructura de despliegue: puede usarse para probar la integración de Ultralytics con `huggingface_hub` y verificar que el pipeline de inferencia funciona, sin esperar detecciones correctas.
- No es adecuado para monitorización de plagas en producción, conteo automático de insectos ni ninguna aplicación que requiera detecciones fiables, dado que todas las métricas son 0,0 %.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,0 |
| box mAP@50-95 | 0,0 |
| Precision | 0,0 % |
| Recall | 0,0 % |

Por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| insect | no disponible | 0,0 % | 0,0 % |

Dataset de evaluación: "Generic insect detection and counting on a field trap surface (AgroGuard RPI-01, 1 class)" (`berkimren/agroguard-trap-insect-yolo`). No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de un YOLO26S a 640 px, el consumo es bajo en comparación con modelos de lenguaje, pero no se aportan cifras.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una sola GPU sin especificar el modelo.
- Compatibilidad con GPU de consumo: no disponible de forma explícita, aunque el tamaño del repositorio (0,0 GB) y la arquitectura YOLO26S sugieren que cabría en GPU de consumo; no se confirma en la información.
- Opciones de despliegue: Ultralytics (carga de `best.pt` mediante `huggingface_hub` y `YOLO(...)`), con `model.predict("image.jpg", imgsz=640)`. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI (no aplican a un detector).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, cualquier otro detector YOLO de una etapa entrenado sobre el mismo dataset sería el comparador natural, pero no se aportan datos de alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agroguard-trap-insect-yolo26s-640-v1 | no disponible | no aplica | mAP@50 = 0,0 | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no aprendió un detector utilizable: mAP@50, mAP@50-95, precisión y recall son 0,0 %. El autor indica explícitamente que no debe usarse para predicciones.
- Sesgos conocidos: no disponible; el dataset contiene únicamente imágenes diurnas de fotograma completo, lo que limita su aplicabilidad a condiciones nocturnas o de baja luz, aunque el modelo no funcione en ningún caso.
- Riesgo de alucinación: no aplica en el sentido lingüístico; en detección, el riesgo es la ausencia total de detecciones correctas.
- Limitaciones de idioma: no aplica (modelo visual).
- Restricciones de licencia: los pesos están bajo AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores (Zentrix Lab y Mancic, D., 2026).
- Caveat para producción: no desplegar en ningún entorno productivo; el modelo se publica solo por transparencia.
- El dataset está pensado para localizar y contar insectos, no para identificar especies.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/agroguard-trap-insect-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/agroguard-trap-insect-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.23972919
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/tarla-tuzaginda-bocek-tespiti-ve-sayimi-agrog-yolo26s
