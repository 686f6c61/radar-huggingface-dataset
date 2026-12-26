# hubber3001/find-buildings-models

## Resumen
`hubber3001/find-buildings-models` es un repositorio de pesos en formato ONNX publicado por el usuario hubber3001 para el proyecto Building Style Finder (`web/buildings/` del repositorio GitHub photo-finder). No es un modelo entrenado desde cero: agrupa conversiones a ONNX en fp16 de dos modelos abiertos de Meta, DINOv2 ViT-B/14 para extracción de características de imagen a 224 px y SAM 3 para detección y segmentación de edificios con el prompt de texto fijo "building". El pipeline declarado en Hugging Face es `object-detection`.

Su relevancia es práctica y acotada: permite ejecutar la detección y el fingerprint visual de edificios enteramente en el navegador del usuario, con una descarga única de unos 1,2 GB y caché posterior. El interés para desarrolladores radica en el patrón de despliegue (conversiones ONNX fp16 más features de texto y máscara precomputadas para evitar la torre de texto en cliente), no en avances de entrenamiento.

No hay tl;dr adicional: el repositorio no aporta idiomas declarados, datos de entrenamiento ni benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT-B/14 (transformer de visión) para extracción de características; SAM 3 (encoder de imagen, detector y torre de texto) para detección/segmentación |
| Parametros totales | no disponible (no declarado; el repo pesa 1,2 GB en fp16) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica: modelos de visión; DINOv2 procesa imágenes a 224 px |
| Tipos de cuantizacion | fp16 (DINOv2 y encoder/decoder de SAM 3); f32 para las features de texto (`text_building.f32`); i64 para la máscara (`mask_building.i64`) |
| Idiomas soportados | no disponible (prompt de texto fijo en inglés: "building") |
| Licencia | `dinov2-apache-2.0-and-sam-license`: DINOv2 bajo Apache-2.0; ficheros SAM 3 bajo SAM License |
| Formato de pesos | ONNX, con ficheros de datos externos `.onnx.data` en SAM 3 |

## Arquitectura y entrenamiento
Los ficheros son conversiones de formato de liberaciones originales de Meta, no nuevos entrenamientos: PyTorch a ONNX y, en el caso de DINOv2 y del encoder visual y detector de SAM 3, a fp16. DINOv2 ViT-B/14 actúa como extractor de características de imagen para generar un "fingerprint" visual a 224 px, tal como se describe en la model card. SAM 3 se descompone en encoder de imagen fp16, cabeza detectora ONNX y ficheros precomputados de features de texto (`text_building.f32`) y máscara (`mask_building.i64`) para el prompt fijo "building".

No se detalla número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO, porque el repositorio no entrena modelos. Tampoco se documentan innovaciones técnicas propias: la única decisión relevante es el troceado y la precomputación de la torre de texto de SAM 3 para que el cliente solo ejecute las partes necesarias en navegador.

## Capacidades
- Generación de texto: no disponible; no es un modelo de lenguaje.
- Extracción de características de imagen (DINOv2 ViT-B/14) a 224 px para fingerprint visual de edificios.
- Detección de objetos y segmentación con SAM 3, restringida al prompt de texto fijo "building".
- Ejecución en navegador mediante ONNX, con descarga única y caché.
- Procesamiento local: no requiere envío de imágenes a servidores.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el prompt de texto está fijado en inglés.
- Modo thinking, visión generalista o audio: no disponible (solo visión para detección de edificios y fingerprint).

## Casos de uso
- Clasificación visual de estilos arquitectónicos en cliente: usar el fingerprint de DINOv2 a 224 px para comparar similitud entre edificios sin subir imágenes a un servidor, lo que encaja con el proyecto Building Style Finder.
- Recorte y máscara de edificios en aplicaciones web: emplear SAM 3 con el prompt fijo "building" para generar la máscara del edificio y aislarlo en fotografías de fachadas.
- Procesamiento de archivos fotográficos locales: integrar los ONNX en una web estática que descarga 1,2 GB una vez y cachea los pesos, útil para usuarios que no quieren depender de APIs externas.
- Catalogación de inventario patrimonial o inmobiliario: extraer fingerprints de imágenes y agruparlas por similitud para revisión posterior.
- Filtrado previo en pipelines de visión: detectar presencia de edificio en la imagen antes de pasar a modelos más pesados o a revisión humana.
- Herramienta educativa o demo técnica: mostrar cómo se combina un encoder de características con un detector prompteado en el navegador mediante ONNX.
- Edición fotográfica asistida: usar la máscara del edificio para aplicar ajustes de color o exposición solo sobre la construcción.
- Evaluación de despliegue edge: banco de pruebas para medir rendimiento de ONNX fp16 en navegador con encoders visuales de este tamaño.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de precisión, mAP, IoU, latencia ni throughput.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 1,2 GB en disco en fp16 entre DINOv2 y SAM 3, por lo que la huella de memoria será del orden de esa cifra más activaciones, sin cifra publicada.
- GPU recomendadas: no disponible; el uso declarado es en navegador (ONNX), no en servidor con GPU.
- Cabe en consumer GPU: previsiblemente sí en GPU de consumo actuales por el tamaño en fp16, pero no hay requisitos publicados.
- Opciones de despliegue: ONNX Runtime en navegador (WebAssembly/WebGPU según el entorno del cliente); no se documentan vLLM, llama.cpp, Ollama ni TGI, ya que no son modelos de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hubber3001/find-buildings-models | ONNX de DINOv2 + SAM 3 (detección de edificios) | no disponible | no aplica | no disponible | Apache-2.0 + SAM License | Hugging Face, 0 descargas |
| facebookresearch/dinov2 | Extractor de características | ViT-B/14 y variantes | no aplica | no disponible en la información | Apache-2.0 | GitHub y pesos originales |
| facebookresearch/sam3 | Segmentación prompteada | no disponible | no aplica | no disponible en la información | SAM License | GitHub y pesos originales |

No se dispone de otros modelos comparables documentados en la información proporcionada. Frente a los originales de Meta, este repositorio aporta únicamente la conversión a ONNX, el troceado en encoder/detector y las features de texto y máscara precomputadas.

## Limitaciones y advertencias
- Restricción de licencia: los ficheros de SAM 3 están sujetos a la SAM License; su uso comercial depende de los términos de esa licencia, cuya copia está en `sam3/LICENSE`. DINOv2 es Apache-2.0.
- El prompt de texto de SAM 3 está fijado a "building": no es un modelo generalista de segmentación con prompts arbitrarios en este paquete.
- No hay idiomas declarados ni evaluación multilingüe; el prompt solo funciona en inglés.
- No existe evaluación publicada de precisión, sesgos ni tasa de alucinación; no hay datos de mAP ni de falsos positivos en detección de edificios.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-26: es un paquete reciente y sin validación comunitaria.
- La descarga inicial de 1,2 GB es un coste relevante para usuarios de navegador; requiere caché persistente.
- Las imágenes a 224 px de DINOv2 pueden perder detalle en fachadas grandes; no se documenta el preprocesado exacto.
- No hay soporte de tool calling, agentes ni razonamiento multi-paso; no debe usarse como sustituto de un modelo de lenguaje.
- La única referencia web encontrada en la búsqueda no guarda relación con el modelo, por lo que no aporta información adicional.

## Enlaces
- Hugging Face: https://huggingface.co/hubber3001/find-buildings-models
- Proyecto Building Style Finder: https://github.com/jdragon3001/photo-finder
- DINOv2 (Meta): https://github.com/facebookresearch/dinov2
- SAM 3 (Meta): https://github.com/facebookresearch/sam3
