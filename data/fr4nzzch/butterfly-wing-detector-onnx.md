# fr4nzzch/butterfly-wing-detector-onnx

## Resumen

Butterfly wing detector es un modelo de segmentación de instancias basado en YOLO26n-seg (variante nano) y distribuido en formato ONNX. Lo desarrolla fr4nzzch como primer eslabón del identificador offline de mariposas de la aplicación Ikiam Insectary, cuyo código web es público. Su función concreta es delimitar las alas y el cuerpo de una mariposa en una fotografía para que un segundo modelo (un codificador de imagen tipo BioCLIP) pueda recortar el ejemplar antes de clasificarlo. No es un modelo de lenguaje ni un modelo generativo: es un detector-segmentador de una sola clase, pensado para ejecutarse íntegramente en el navegador del usuario mediante onnxruntime-web, sin subir las fotos a ningún servidor.

El modelo resuelve un problema de preprocesado: en fotos de campo o de museo, la mariposa suele ocupar una fracción pequeña del encuadre, y alimentar al clasificador con la imagen completa degrada la identificación. Al producir máscaras y una caja envolvente, permite recortar y reescalar el ejemplar a 224 o 192 píxeles según el codificador que se use después. Es relevante para proyectos de ciencia ciudadana y taxonomía de lepidópteros que necesitan inferencia local, sin conectividad y con requisitos de privacidad estrictos.

Técnicamente es un modelo muy pequeño: el fichero ONNX pesa unos 11 MB (11.081.888 bytes para `wing_seg_s2.onnx`), con entrada fija de 640x640 píxeles y salida end-to-end sin NMS separado. La licencia AGPL-3.0, heredada de Ultralytics, condiciona fuertemente su reutilización en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n-seg (nano), cabeza end-to-end one-to-one con prototipos de máscara |
| Parametros totales | no disponible (peso del ONNX: 11.081.888 bytes en `wing_seg_s2.onnx`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 1x3x640x640) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen; sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`wing_seg_s2.onnx`, `wing_seg_v5n.onnx`) |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional de detección y segmentación de instancias de la familia YOLO, en su variante nano (YOLO26n-seg). La entrada es un tensor float32 de forma `[1, 3, 640, 640]` con RGB normalizado a 0..1 y letterboxing al estilo Ultralytics (redimensionado bilineal, centrado y relleno gris 114). La salida consta de dos tensores: detecciones `[1, 300, 38]` (x1, y1, x2, y2, score, clase y 32 coeficientes de máscara) procedentes de la cabeza end-to-end, que devuelve las 300 mejores detecciones sin paso separado de NMS, y prototipos de máscara `[1, 32, 160, 160]`. Hay una única clase, denominada `item`, que corresponde a la mariposa.

El entrenamiento parte de los pesos preentrenados de Ultralytics YOLO26n-seg y se afina con Ultralytics 8.4 sobre contornos de mariposa revisados manualmente: placas de alas desprendidas fotografiadas en el Sanger Institute y en Ikiam, además de fotos de campo y de museo de fuentes públicas, con aumento de rotación de cuarto de vuelta. La versión `wing_seg_s2.onnx` (5 de noviembre de 2026) reentrena la misma receta y semilla con unas 300 fotos adicionales de máscaras revisadas (fotos que el primer modelo no detectaba, fotos solo de etiqueta y de hábitat como fondo, y fotos con dos mariposas). La exportación se hizo con Ultralytics 8.4.132 y onnx 1.23.2 mediante `YOLO('wing_seg_s2.pt').export(format='onnx', imgsz=640)`; según el autor, coincide con el modelo PyTorch en 300 de 300 fotos de prueba (mismas cajas, IoU de la caja unión >= 0,99999). No se documenta uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión supervisado.

## Capacidades

- Segmentación de instancias de mariposas con alas abiertas o sobre placa, devolviendo máscara y caja envolvente.
- Detección de una única clase (`item`), sin distinción de especie ni de partes anatómicas.
- Salida end-to-end sin NMS: la cabeza one-to-one entrega directamente hasta 300 detecciones.
- Ejecución en navegador con onnxruntime-web 1.30.0, usando WebGPU cuando el dispositivo lo soporta y WebAssembly en caso contrario.
- Inferencia completamente local: las fotos no se suben a ningún servidor.
- Integración como paso de preprocesado para codificadores de imagen posteriores (recorte a 224 px para BioCLIP 2.5 ViT-H/14 o 192 px para el modelo pequeño).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Identificación offline de mariposas en aplicaciones móviles o web: el detector recorta el ejemplar y lo pasa al codificador y al clasificador, todo en el dispositivo, lo que permite usarlo en campo sin cobertura.
- Ciencia ciudadana y biodiversidad: procesar lotes de fotos de voluntarios para normalizar el encuadre antes de la clasificación taxonómica, reduciendo falsos negativos por sujetos pequeños en la imagen.
- Digitalización de colecciones entomológicas: segmentar especímenes sobre placa en fotos de museo para generar recortes homogéneos y facilitar la catalogación.
- Preprocesado en pipelines de visión: usar el modelo como etapa de detección/cropping dentro de un pipeline mayor (por ejemplo, en Python con onnxruntime) antes de un clasificador de especie.
- Aplicaciones educativas de entomología: resaltar automáticamente las alas y el cuerpo en una foto para ilustrar la morfología del ejemplar.
- Filtrado de imágenes en repositorios: descartar o marcar fotos donde no se detecta mariposa con claridad, avisando al usuario de que la foto no es adecuada para identificación.
- Prototipado rápido en web: al pesar unos 11 MB y ejecutarse con onnxruntime-web, encaja en aplicaciones que necesitan un primer paso de segmentación sin infraestructura de servidor GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor aporta únicamente métricas internas de validación: `wing_seg_s2.onnx` encuentra la mariposa en 112 de 161 fotos de campo que el primer modelo no detectaba, sin aumentar los recortes falsos en fotos de etiqueta (4 frente a 5 de 264), y coincide con el modelo PyTorch en 300 de 300 fotos de prueba. La versión anterior (`wing_seg_v5n.onnx`) coincidió con PyTorch en 12 de 12 fotos.

## Requisitos de hardware

- VRAM estimada: mínima; el fichero ONNX ocupa unos 11 MB y la entrada es 640x640, por lo que la inferencia cabe holgadamente en cualquier GPU consumer (menos de 1 GB de VRAM en la práctica).
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU para la ejecución en navegador; en servidor, cualquier GPU NVIDIA desde una GTX 10xx en adelante es sobrada.
- Cabe en GPU consumer: sí, en todas las gamas actuales; también funciona en CPU mediante WebAssembly.
- Opciones de despliegue: onnxruntime-web 1.30.0 (WebGPU o WebAssembly) para el navegador; onnxruntime para Python/C++ en servidor; conversión adicional a otros runtimes no documentada.
- Latencia y throughput: no disponibles de forma numérica; al ser un modelo nano de 11 MB y entrada 640x640, se espera latencia de decenas de milisegundos en GPU y de cientos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Butterfly wing detector (este modelo) | no disponible (ONNX de 11 MB) | 640x640 | Segmentación de instancias, 1 clase | AGPL-3.0 | Hugging Face (fr4nzzch) |
| Ultralytics YOLO26n-seg (base) | no disponible | 640x640 configurable | Detección/segmentación COCO, 80 clases | AGPL-3.0 | GitHub / Ultralytics |
| YOLOv8n-seg | no disponible | 640x640 configurable | Detección/segmentación COCO, 80 clases | AGPL-3.0 | Ultralytics |
| SAM (Segment Anything) | ~90 M (ViT-B) a ~636 M (ViT-H) | 1024x1024 | Segmentación promptable genérica | Apache-2.0 (código y pesos) | Meta AI |

La comparación con los YOLO genéricos es la más directa: este modelo es un afinado de YOLO26n-seg sobre una clase específica, por lo que pierde generalidad pero gana precisión en mariposas. Frente a SAM, la diferencia es de filosofía: SAM es promptable y genérico pero mucho más pesado, mientras que este detector es específico, ligero y apto para navegador. No se dispone de benchmarks comparativos publicados.

## Limitaciones y advertencias

- Entrenado para mariposas con alas abiertas o sobre placa; las alas cerradas, las fotos con varias mariposas, las polillas y otros insectos pueden producir contornos deficientes.
- Una sola clase: no distingue especie, sexo ni partes anatómicas; solo delimita el ejemplar.
- Riesgo de recortes falsos o de no detectar nada; la aplicación mitiga esto usando el 90 % central de la foto cuando no hay detección y avisando al usuario.
- Licencia AGPL-3.0: el uso en productos o servicios en red puede obligar a liberar el código fuente de la aplicación que lo integra; no es apta para productos propietarios sin cumplir la AGPL.
- Los datos de entrenamiento no se distribuyen (muchas fotos son de terceros con sus propias licencias), lo que limita la reproducibilidad exacta.
- Sin información sobre sesgos demográficos o geográficos más allá de la composición del dataset (fotos de campo y museo, sin desglose publicado).
- No hay métricas de precisión/recall publicadas sobre un conjunto de test independiente y estandarizado.
- El modelo se distribuye en float32; no se documentan versiones cuantizadas ni requisitos de calibración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fr4nzzch/butterfly-wing-detector-onnx
- Aplicación Ikiam Insectary (página de identificación): https://ithomiini-ikiam.com/identificar/
- Código de la aplicación web: https://github.com/rapidspeciation/Shiny_Ikiam_Database_Manager
- Licencia AGPL-3.0 de Ultralytics: https://github.com/ultralytics/ultralytics/blob/main/LICENSE
- Codificador BioCLIP 2.5 ViT-H/14 (INT8, ONNX): https://huggingface.co/fr4nzzch/bioclip-2.5-vith14-visual-int8-onnx
- Modelo pequeño de identificación: https://huggingface.co/fr4nzzch/butterfly-id-small-onnx
- Cabeza clasificadora: https://huggingface.co/fr4nzzch/butterfly-id-classifier
