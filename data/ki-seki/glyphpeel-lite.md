# Ki-Seki/GlyphPeel-Lite

## Resumen

GlyphPeel-Lite es un modelo de segmentación de texto a nivel de píxel desarrollado por Ki-Seki, diseñado para aislar glifos y regiones de texto en imágenes de escena, carteles y material de diseño gráfico. Se trata de la variante pequeña de GlyphPeel (0,3B de parámetros) y reduce el tamaño a 35,4 millones de parámetros manteniendo una precisión cercana: 78,9 de fgIoU medio frente a 82,0 del modelo grande, con un coste de inferencia de aproximadamente 0,10 segundos por imagen.

El modelo se construye sobre BiRefNet-V2_lite-DIS5K de ZhengPeng7, una arquitectura de segmentación binaria de alta resolución, y se ajusta específicamente para la tarea de segmentación de texto. Su relevancia radica en que ofrece una alternativa ligera y desplegable en hardware modesto para tareas de extracción de texto en imágenes, un paso previo habitual en pipelines de OCR, edición de carteles y análisis de documentos.

Está publicado en Hugging Face con licencia MIT para el código y los pesos de BiRefNet-V2, aunque el backbone derivado de DINOv3 queda sujeto a la licencia DINOv3. El repositorio ocupa 0,1 GB y se distribuye en formato safetensors con código personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 (segmentación binaria de alta resolución) con backbone derivado de DINOv3 |
| Parametros totales | 35.393.527 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de segmentación de imagen, independiente del idioma) |
| Licencia | MIT (código y pesos BiRefNet-V2); backbone DINOv3 bajo DINOv3 License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

GlyphPeel-Lite se basa en BiRefNet-V2_lite-DIS5K, una arquitectura de segmentación binaria de alta resolución que emplea un backbone derivado de DINOv3. El modelo produce máscaras a nivel de píxel que delimitan las regiones de texto en la imagen, lo que permite separar glifos del fondo con precisión subpíxel. El ajuste fino se realizó sobre el checkpoint base para especializarlo en segmentación de texto en escena y diseño gráfico.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que el modelo no es un modelo de lenguaje. La evaluación se realizó sobre ocho conjuntos de test que suman 5.897 imágenes, incluyendo HierText, WAS-R, TextLogo3K, ICDAR13 FST, COCO-TS, MLT-S, Crello y MLD-TS.

## Capacidades

- Segmentación de texto a nivel de píxel en imágenes de escena, carteles y material de diseño gráfico.
- Generación de máscaras binarias que separan glifos y regiones de texto del fondo.
- Funcionamiento independiente del idioma del texto presente en la imagen.
- Inferencia rápida: aproximadamente 0,10 segundos por imagen en el modelo Lite.
- Integración con la librería `transformers` mediante código personalizado (`custom_code`).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto, al ser un modelo de visión especializado.

## Casos de uso

- Extracción de texto en carteles y material publicitario: el modelo genera máscaras de píxel que aíslan los glifos del fondo, lo que facilita el preprocesado antes de un OCR o la edición selectiva del texto en herramientas de diseño.
- Limpieza de imágenes para edición gráfica: al segmentar el texto, se puede eliminar o reemplazar tipografía en carteles y flyers sin afectar al resto de la composición, aprovechando la precisión de 78,9 de fgIoU medio.
- Preprocesado en pipelines de OCR: la máscara de texto permite recortar regiones relevantes y reducir el ruido de fondo antes de pasar la imagen a un motor de reconocimiento, lo que mejora la tasa de acierto en escenas complejas.
- Análisis de documentos y capturas: el modelo puede localizar texto en capturas de pantalla o documentos escaneados para su posterior indexación o extracción estructurada.
- Detección de texto superpuesto en vídeo o fotografía: con 0,10 segundos por imagen, es viable procesar fotogramas o lotes de imágenes en aplicaciones de análisis de contenido.
- Automatización de control de calidad en diseño: verificar que los textos de una plantilla están correctamente colocados y delimitados comparando las máscaras generadas con las esperadas.
- Segmentación de logotipos con texto (TextLogo3K): útil para separar marcas y tipografía en activos de branding, con un fgIoU de 80,4 en ese conjunto.

## Benchmarks y rendimiento

| Metrica | GlyphPeel (0,3B) | GlyphPeel-Lite (35M) |
|---|---:|---:|
| Mean fgIoU | 82,0 | 78,9 |
| F-score | 88,4 | 86,4 |
| Word miss rate | 5,0% | 6,4% |
| fgIoU en HierText | 85,8 | 82,6 |
| fgIoU en WAS-R | 85,5 | 80,4 |
| fgIoU en TextLogo3K | 83,0 | 80,4 |
| fgIoU en ICDAR13 FST | 74,7 | 71,5 |
| fgIoU en COCO-TS | 61,1 | 58,8 |
| fgIoU en MLT-S | 83,4 | 83,1 |
| fgIoU en Crello | 93,9 | 90,4 |
| fgIoU en MLD-TS | 88,5 | 83,9 |

Los resultados se obtuvieron sobre ocho conjuntos de test que suman 5.897 imágenes. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 35,4 millones de parámetros en precisión completa (fp32) el peso ronda los 140 MB, y en fp16 unos 70 MB, por lo que la memoria necesaria es muy reducida.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no se requiere hardware de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: librería `transformers` con código personalizado, endpoints de Hugging Face y el paquete `glyphpeel` (`pip install glyphpeel`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: aproximadamente 0,10 segundos por imagen según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Mean fgIoU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlyphPeel-Lite | 35M | Segmentación de texto | 78,9 | MIT (DINOv3 para backbone) | Hugging Face |
| GlyphPeel | 0,3B | Segmentación de texto | 82,0 | MIT (DINOv3 para backbone) | Hugging Face |
| BiRefNet-V2_lite-DIS5K | no disponible | Segmentación binaria general | no disponible | no disponible | Hugging Face |

La comparativa se limita al modelo grande de la misma familia y al checkpoint base, ya que no se dispone de datos de otros modelos de segmentación de texto en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento cae de forma notable en escenas complejas: fgIoU de 58,8 en COCO-TS y 71,5 en ICDAR13 FST, frente a más de 90 en Crello.
- La tasa de palabras perdidas es del 6,4%, superior al 5,0% del modelo grande, lo que puede afectar a pipelines que requieran recuperar todo el texto.
- El backbone deriva de DINOv3 y está sujeto a la DINOv3 License, además de la licencia MIT del código y pesos de BiRefNet-V2; es necesario revisar ambas antes de uso comercial.
- Al ser un modelo de segmentación de imagen, no procesa texto ni mantiene contexto lingüístico; su salida son máscaras, no transcripciones.
- No se dispone de información sobre sesgos, robustez frente a dominios no vistos ni comportamiento con idiomas o alfabetos específicos.
- El modelo tiene pocas descargas (46) y ningún like en el momento de la consulta, lo que indica una validación comunitaria limitada.
- Requiere código personalizado (`custom_code`) y el paquete `glyphpeel` para su uso, lo que añade dependencias no estándar respecto a un pipeline de `transformers` convencional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ki-Seki/GlyphPeel-Lite
- Modelo grande GlyphPeel: https://huggingface.co/Ki-Seki/GlyphPeel
- Modelo base BiRefNet-V2_lite-DIS5K: https://huggingface.co/ZhengPeng7/BiRefNet-V2_lite-DIS5K
- Repositorio de código, entrenamiento y evaluación: https://github.com/Ki-Seki/glyphpeel
